#!/usr/bin/env python3
"""Monitor authoritative Apple & Google Play policy feeds, page fingerprints, and review_due queues."""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta, timezone
import hashlib
from html import unescape
import json
from pathlib import Path
import re
import sys
from typing import Any, Callable, Optional
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin, urlsplit, urlunsplit
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kb_core  # noqa: E402


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DOCS = ROOT / "docs"
DEFAULT_CONFIG = ROOT / "data" / "watch" / "sources.json"
DEFAULT_BASELINE = ROOT / "data" / "watch" / "baseline.json"
REPO_BLOB_BASE = "https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub/blob/main"

Fetcher = Callable[[str], tuple[int, str, str]]

NOISE_BLOCKS_RE = re.compile(
    r"(?is)<(script|style|noscript|svg|nav|header|footer|aside|form)\b[^>]*>.*?</\1>|<!--.*?-->"
)
HTML_TAG_RE = re.compile(r"<[^>]+>")
ANCHOR_HREF_RE = re.compile(r"""(?is)<a\b[^>]*?\bhref=["']([^"']+)["'][^>]*>(.*?)</a>""")
DECLARED_DATE_RE = re.compile(
    r"(?i)(?:Updated|Effective(?:\s+as\s+of)?|Last\s+updated|Last\s+modified)\s*:?\s*"
    r"((?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2},\s+\d{4}|\d{4}-\d{2}-\d{2})"
)


def fetch_url(url: str, timeout: float = 15.0) -> tuple[int, str, str]:
    req = Request(
        url,
        headers={
            "User-Agent": "global-app-marketplace-compliance-hub/policy-watch (+https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub)",
            "Accept-Language": "en-US,en;q=0.9",
        },
    )
    with urlopen(req, timeout=timeout) as resp:
        raw = resp.read()
        return resp.status, resp.geturl(), raw.decode("utf-8", errors="replace")


def normalize_html_for_fingerprint(html: str) -> tuple[str, Optional[str]]:
    """Extract normalized article text and any declared 'Updated / Effective' date."""
    main_match = re.search(r"(?is)<(?:main|article)\b[^>]*>(.*?)</(?:main|article)>", html)
    target_html = main_match.group(1) if main_match else html
    stripped = NOISE_BLOCKS_RE.sub(" ", target_html)
    plain = unescape(HTML_TAG_RE.sub(" ", stripped))
    # Strip dynamic timestamps / session tokens / excessive whitespace
    plain = re.sub(r"\b[0-9a-f]{24,}\b", "", plain)
    plain = re.sub(r"\s+", " ", plain).strip()
    date_match = DECLARED_DATE_RE.search(plain)
    declared_date = date_match.group(1) if date_match else None
    digest = hashlib.sha256(plain.encode("utf-8")).hexdigest()
    return digest, declared_date


def extract_matching_links(html: str, base_url: str, url_pattern: str) -> list[dict[str, str]]:
    """Extract canonicalized outbound/child URLs matching url_pattern with anchor titles."""
    compiled = re.compile(url_pattern)
    discovered: dict[str, str] = {}
    for raw_href, raw_inner in ANCHOR_HREF_RE.findall(html):
        resolved = urljoin(base_url, unescape(raw_href.strip()))
        parts = urlsplit(resolved)
        # Canonicalize by stripping fragment and locale/tracking query params
        canonical = urlunsplit((parts.scheme, parts.netloc, parts.path.rstrip("/"), "", ""))
        if not compiled.search(canonical):
            continue
        label = re.sub(r"\s+", " ", unescape(HTML_TAG_RE.sub(" ", raw_inner))).strip()
        if canonical not in discovered or (not discovered[canonical] and label):
            discovered[canonical] = label or canonical
    return [{"url": u, "title": discovered[u]} for u in sorted(discovered)]


def parse_rss_announcements(xml_text: str, keywords: list[str], max_items: int = 20) -> list[dict[str, str]]:
    """Parse RSS 2.0 / Atom items matching compliance keywords."""
    root = ET.fromstring(xml_text.strip())
    lowered_kw = [kw.lower() for kw in keywords]
    matched: list[dict[str, str]] = []

    items = root.findall(".//item")
    if not items:
        items = root.findall(".//{http://www.w3.org/2005/Atom}entry")

    for elem in items:
        title = (
            elem.findtext("title")
            or elem.findtext("{http://www.w3.org/2005/Atom}title")
            or ""
        ).strip()
        link = (elem.findtext("link") or "").strip()
        if not link:
            atom_link = elem.find("{http://www.w3.org/2005/Atom}link")
            if atom_link is not None:
                link = atom_link.attrib.get("href", "").strip()
        guid = (
            elem.findtext("guid")
            or elem.findtext("{http://www.w3.org/2005/Atom}id")
            or link
            or title
        ).strip()
        pub_date = (
            elem.findtext("pubDate")
            or elem.findtext("{http://www.w3.org/2005/Atom}updated")
            or ""
        ).strip()
        description = (
            elem.findtext("description")
            or elem.findtext("{http://www.w3.org/2005/Atom}summary")
            or ""
        ).strip()

        haystack = f"{title} {description}".lower()
        if not lowered_kw or any(kw in haystack for kw in lowered_kw):
            matched.append(
                {
                    "guid": guid,
                    "title": title,
                    "link": link,
                    "pub_date": pub_date,
                }
            )
        if len(matched) >= max_items:
            break
    return matched


def index_local_topics(docs_root: Path) -> dict[str, dict[str, Any]]:
    """Map stable topic ID -> localized paths, review_due, risk, owner, title."""
    topic_index: dict[str, dict[str, Any]] = {}
    for zh_path in sorted(docs_root.rglob("*.zh-CN.md")):
        text = zh_path.read_text(encoding="utf-8")
        fm = kb_core.parse_front_matter_structured(text)
        topic_id = str(fm.get("id", ""))
        if not topic_id:
            continue
        en_path = zh_path.with_name(zh_path.name[:-9] + ".en-US.md")
        topic_index[topic_id] = {
            "id": topic_id,
            "zh_rel": f"docs/{zh_path.relative_to(docs_root).as_posix()}",
            "en_rel": f"docs/{en_path.relative_to(docs_root).as_posix()}" if en_path.exists() else "",
            "review_due": str(fm.get("review_due", "")),
            "kb_checked_at": str(fm.get("kb_checked_at", "")),
            "risk": str(fm.get("risk", "")),
            "owner": str(fm.get("owner", "")),
            "platform": str(fm.get("platform", "")),
        }
    return topic_index


def collect_review_due_queue(
    topic_index: dict[str, dict[str, Any]],
    today: date,
    window_days: int = 14,
) -> list[dict[str, Any]]:
    due_items: list[dict[str, Any]] = []
    horizon = today + timedelta(days=window_days)
    for topic_id, info in sorted(topic_index.items()):
        due_date = kb_core.parse_iso_date(info["review_due"])
        if due_date is None:
            state = "MISSING_DUE_DATE"
        elif due_date < today:
            state = "OVERDUE"
        elif due_date <= horizon:
            state = "DUE_SOON"
        else:
            continue
        due_items.append({**info, "due_state": state})
    return due_items


def validate_watch_config(config: dict[str, Any], topic_index: dict[str, dict[str, Any]]) -> list[str]:
    errors: list[str] = []
    seen_ids: set[str] = set()
    for src in config.get("sources", []):
        sid = src.get("id", "")
        if not sid or sid in seen_ids:
            errors.append(f"duplicate or empty watch source id: {sid!r}")
        seen_ids.add(sid)
        for tid in src.get("impacted_topic_ids", []):
            if tid not in topic_index:
                errors.append(f"watch source {sid!r} references unknown local topic id {tid!r}")
    return errors


def evaluate_upstream(
    config: dict[str, Any],
    baseline: dict[str, Any],
    topic_index: dict[str, dict[str, Any]],
    *,
    today: Optional[date] = None,
    fetcher: Optional[Fetcher] = None,
    offline_only: bool = False,
    workers: int = 6,
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Run upstream watch and return (report_dict, updated_baseline_candidate)."""
    today = today or date.today()
    checked_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    config_errors = validate_watch_config(config, topic_index)
    review_queue = collect_review_due_queue(topic_index, today=today)

    prior_entries: dict[str, Any] = baseline.get("entries", {})
    next_entries: dict[str, Any] = json.loads(json.dumps(prior_entries))
    keywords = config.get("rss_keywords", [])
    sources = config.get("sources", [])

    source_results: list[dict[str, Any]] = []
    if not offline_only and sources:
        active_fetcher = fetcher or fetch_url

        def _probe(src: dict[str, Any]) -> dict[str, Any]:
            sid = src["id"]
            url = src["url"]
            kind = src.get("kind", "html_fingerprint")
            prior = prior_entries.get(sid, {})
            impacted_files = [
                topic_index[tid]["zh_rel"]
                for tid in src.get("impacted_topic_ids", [])
                if tid in topic_index
            ]
            try:
                status, final_url, body = active_fetcher(url)
                if status == 429 or status >= 500:
                    fails = int(prior.get("consecutive_failures", 0)) + 1
                    signal = "ACCESS_ALERT" if fails >= 3 else "ACCESS_TRANSIENT"
                    return {
                        "id": sid,
                        "title": src.get("title", sid),
                        "url": url,
                        "final_url": final_url,
                        "http_status": status,
                        "signal": signal,
                        "detail": f"HTTP {status} (consecutive failures: {fails})",
                        "impacted_files": impacted_files,
                        "next_state": {**prior, "consecutive_failures": fails, "last_attempt_at": checked_at},
                    }
                if status >= 400:
                    return {
                        "id": sid,
                        "title": src.get("title", sid),
                        "url": url,
                        "final_url": final_url,
                        "http_status": status,
                        "signal": "ACCESS_ALERT",
                        "detail": f"HTTP {status} client error",
                        "impacted_files": impacted_files,
                        "next_state": {**prior, "consecutive_failures": int(prior.get("consecutive_failures", 0)) + 1},
                    }

                if kind == "rss":
                    items = parse_rss_announcements(body, keywords=keywords)
                    seen_guids = set(prior.get("seen_guids", []))
                    current_guids = [it["guid"] for it in items]
                    if not prior:
                        signal = "BASELINE_INITIALIZED"
                        new_items: list[dict[str, str]] = []
                    else:
                        new_items = [it for it in items if it["guid"] not in seen_guids]
                        signal = "NEW_ANNOUNCEMENT" if new_items else "UNCHANGED"
                    merged_guids = list(dict.fromkeys(current_guids + list(seen_guids)))[:50]
                    return {
                        "id": sid,
                        "title": src.get("title", sid),
                        "url": url,
                        "final_url": final_url,
                        "http_status": status,
                        "signal": signal,
                        "new_announcements": new_items,
                        "detail": f"{len(new_items)} new compliance announcements" if new_items else f"{len(items)} matched feed items checked",
                        "impacted_files": impacted_files,
                        "next_state": {
                            "kind": "rss",
                            "checked_at": checked_at,
                            "seen_guids": merged_guids,
                            "consecutive_failures": 0,
                        },
                    }

                if kind == "link_inventory":
                    pattern = src.get("url_pattern", r"^https?://")
                    links = extract_matching_links(body, final_url or url, pattern)
                    seen_urls = set(prior.get("seen_urls", []))
                    current_urls = [item["url"] for item in links]
                    if not prior or not seen_urls:
                        signal = "BASELINE_INITIALIZED"
                        new_links: list[dict[str, str]] = []
                    else:
                        new_links = [item for item in links if item["url"] not in seen_urls]
                        signal = "NEW_LINK_DISCOVERED" if new_links else "UNCHANGED"
                    merged_urls = sorted(set(current_urls) | seen_urls)
                    return {
                        "id": sid,
                        "title": src.get("title", sid),
                        "url": url,
                        "final_url": final_url,
                        "http_status": status,
                        "signal": signal,
                        "new_links": new_links,
                        "detail": (
                            f"{len(new_links)} new article URLs discovered (total {len(current_urls)})"
                            if new_links
                            else f"{len(current_urls)} cataloged URLs checked"
                        ),
                        "impacted_files": impacted_files,
                        "next_state": {
                            "kind": "link_inventory",
                            "checked_at": checked_at,
                            "seen_urls": merged_urls,
                            "consecutive_failures": 0,
                        },
                    }

                content_hash, declared_date = normalize_html_for_fingerprint(body)
                if not prior or not prior.get("content_hash"):
                    signal = "BASELINE_INITIALIZED"
                    detail = f"Initial fingerprint recorded (declared date: {declared_date or 'n/a'})"
                elif prior.get("content_hash") != content_hash or (
                    declared_date and prior.get("declared_date") and prior.get("declared_date") != declared_date
                ):
                    signal = "CONTENT_CHANGED"
                    detail = (
                        f"Declared date `{prior.get('declared_date')}` -> `{declared_date}`; "
                        f"hash `{str(prior.get('content_hash'))[:10]}` -> `{content_hash[:10]}`"
                    )
                else:
                    signal = "UNCHANGED"
                    detail = f"Matches baseline (declared date: {declared_date or 'n/a'})"

                return {
                    "id": sid,
                    "title": src.get("title", sid),
                    "url": url,
                    "final_url": final_url,
                    "http_status": status,
                    "signal": signal,
                    "declared_date": declared_date,
                    "content_hash": content_hash,
                    "detail": detail,
                    "impacted_files": impacted_files,
                    "next_state": {
                        "kind": "html_fingerprint",
                        "checked_at": checked_at,
                        "content_hash": content_hash,
                        "declared_date": declared_date,
                        "final_url": final_url,
                        "consecutive_failures": 0,
                    },
                }
            except HTTPError as err:
                fails = int(prior.get("consecutive_failures", 0)) + 1
                is_transient = err.code == 429 or err.code >= 500
                signal = "ACCESS_TRANSIENT" if (is_transient and fails < 3) else "ACCESS_ALERT"
                return {
                    "id": sid,
                    "title": src.get("title", sid),
                    "url": url,
                    "final_url": err.filename or url,
                    "http_status": err.code,
                    "signal": signal,
                    "detail": f"HTTP {err.code} (consecutive failures: {fails})",
                    "impacted_files": impacted_files,
                    "next_state": {**prior, "consecutive_failures": fails, "last_attempt_at": checked_at},
                }
            except (URLError, TimeoutError, ET.ParseError, OSError) as err:
                fails = int(prior.get("consecutive_failures", 0)) + 1
                signal = "ACCESS_ALERT" if fails >= 3 else "ACCESS_TRANSIENT"
                return {
                    "id": sid,
                    "title": src.get("title", sid),
                    "url": url,
                    "final_url": None,
                    "http_status": None,
                    "signal": signal,
                    "detail": f"{type(err).__name__}: {err}",
                    "impacted_files": impacted_files,
                    "next_state": {**prior, "consecutive_failures": fails, "last_attempt_at": checked_at},
                }

        with ThreadPoolExecutor(max_workers=max(1, workers)) as pool:
            for item in pool.map(_probe, sources):
                next_entries[item["id"]] = item.pop("next_state")
                source_results.append(item)

    actionable_signals = [
        r
        for r in source_results
        if r["signal"] in {"CONTENT_CHANGED", "NEW_ANNOUNCEMENT", "NEW_LINK_DISCOVERED", "ACCESS_ALERT"}
    ]
    overdue_topics = [q for q in review_queue if q["due_state"] in {"OVERDUE", "MISSING_DUE_DATE"}]
    action_required = bool(config_errors or actionable_signals or overdue_topics)

    digest_payload = json.dumps(
        {
            "signals": [
                (r["id"], r["signal"], r.get("content_hash"), r.get("new_announcements"), r.get("new_links"))
                for r in actionable_signals
            ],
            "overdue": [q["id"] for q in overdue_topics],
            "config_errors": config_errors,
        },
        sort_keys=True,
    )
    alert_digest = hashlib.sha256(digest_payload.encode("utf-8")).hexdigest()[:12]

    report = {
        "generated_at": checked_at,
        "today": today.isoformat(),
        "offline_only": offline_only,
        "monitored_sources": len(sources),
        "config_errors": config_errors,
        "action_required": action_required,
        "alert_digest": alert_digest,
        "source_results": source_results,
        "review_queue": review_queue,
    }
    updated_baseline = {
        "schema_version": 1,
        "updated_at": checked_at,
        "note": baseline.get("note", ""),
        "entries": next_entries,
    }
    return report, updated_baseline


def render_report_markdown(report: dict[str, Any]) -> str:
    lines = [
        "# 📡 Upstream Policy Watch Report / 上游政策监控报告",
        "",
        f"- **Checked at:** `{report['generated_at']}`",
        f"- **Mode:** `{'offline-only' if report['offline_only'] else 'live-upstream'}`",
        f"- **Monitored authoritative sources:** `{report['monitored_sources']}`",
        f"- **Action required:** `{'YES' if report['action_required'] else 'NO'}` (digest `{report['alert_digest']}`)",
        "",
    ]
    if report["config_errors"]:
        lines.append("## ❌ Watch Configuration Errors")
        lines.extend(f"- {err}" for err in report["config_errors"])
        lines.append("")

    results = report.get("source_results", [])
    if results:
        lines.extend(
            [
                "## 🌐 Upstream Source Status",
                "",
                "| Source | Signal | HTTP | Details | Impacted Local Topics |",
                "| --- | --- | ---: | --- | --- |",
            ]
        )
        for r in results:
            files_md = ", ".join(f"[`{Path(f).name}`]({REPO_BLOB_BASE}/{f})" for f in r.get("impacted_files", []))
            lines.append(
                f"| [{r['title']}]({r['url']}) | `{r['signal']}` | {r['http_status'] or '-'} | {r['detail']} | {files_md or '-'} |"
            )
        lines.append("")

        announcements = [
            (r["title"], ann)
            for r in results
            if r["signal"] == "NEW_ANNOUNCEMENT"
            for ann in r.get("new_announcements", [])
        ]
        if announcements:
            lines.extend(["## 🟠 New Official Compliance Announcements", ""])
            for feed_title, ann in announcements:
                lines.append(f"- **[{ann['title']}]({ann['link']})** ({ann.get('pub_date', 'n/a')}) — via *{feed_title}*")
            lines.append("")

        discovered_links = [
            (r["title"], lnk)
            for r in results
            if r["signal"] == "NEW_LINK_DISCOVERED"
            for lnk in r.get("new_links", [])
        ]
        if discovered_links:
            lines.extend(["## 🆕 Newly Discovered Help / Guideline URLs", ""])
            for hub_title, lnk in discovered_links:
                lines.append(f"- **[{lnk['title']}]({lnk['url']})** (`{lnk['url']}`) — discovered in *{hub_title}*")
            lines.append("")

    queue = report.get("review_queue", [])
    lines.extend(["## 🗓️ Local Review Queue (Overdue or Due within 14 Days)", ""])
    if not queue:
        lines.append("All localized topics have current `review_due` dates beyond the 14-day horizon.")
    else:
        for item in queue:
            lines.append(
                f"- `{item['due_state']}` — [`{item['zh_rel']}`]({REPO_BLOB_BASE}/{item['zh_rel']}) "
                f"(due `{item['review_due']}`, risk `{item['risk']}`, owner `{item['owner']}`)"
            )
    lines.append("")
    return "\n".join(lines)


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--docs", type=Path, default=DEFAULT_DOCS)
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG)
    parser.add_argument("--baseline", type=Path, default=DEFAULT_BASELINE)
    parser.add_argument("--output-dir", type=Path, default=Path("build/policy-watch"))
    parser.add_argument("--offline-only", action="store_true")
    parser.add_argument("--update-baseline", action="store_true")
    parser.add_argument("--today", type=date.fromisoformat)
    parser.add_argument("--workers", type=int, default=6)
    args = parser.parse_args(argv)

    config = json.loads(args.config.read_text(encoding="utf-8"))
    baseline = json.loads(args.baseline.read_text(encoding="utf-8")) if args.baseline.exists() else {"entries": {}}
    topic_index = index_local_topics(args.docs)

    report, next_baseline = evaluate_upstream(
        config,
        baseline,
        topic_index,
        today=args.today,
        offline_only=args.offline_only,
        workers=args.workers,
    )

    if args.update_baseline and not args.offline_only:
        args.baseline.write_text(json.dumps(next_baseline, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    report_md = render_report_markdown(report)
    (args.output_dir / "watch-report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (args.output_dir / "watch-report.md").write_text(report_md, encoding="utf-8")
    if report["action_required"]:
        (args.output_dir / "issue-body.md").write_text(report_md, encoding="utf-8")

    print(report_md)
    return 1 if report["config_errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
