#!/usr/bin/env python3
"""Generate a bilingual compliance digest draft and IM broadcast snippet from recently updated KB topics."""

from __future__ import annotations

import argparse
from datetime import date, timedelta
from pathlib import Path
import re
import sys
from typing import Any, Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kb_core  # noqa: E402
import normalize_github_ux  # noqa: E402


REPO_BLOB = "https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub/blob/main"
DIGEST_DATE_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})-biweekly-digest\.zh-CN\.md$")


def _extract_h1(text: str) -> str:
    _, body = kb_core.split_front_matter(text)
    m = re.search(r"(?m)^#\s+(.+?)\s*$", body)
    return m.group(1).strip() if m else "Untitled"


def resolve_since(docs_root: Path, today: date) -> date:
    digest_dir = docs_root / "operations" / "digests"
    prior_dates: list[date] = []
    for path in digest_dir.glob("*-biweekly-digest.zh-CN.md"):
        match = DIGEST_DATE_RE.match(path.name)
        if not match:
            continue
        parsed = kb_core.parse_iso_date(match.group(1))
        if parsed is not None and parsed < today:
            prior_dates.append(parsed)
    return max(prior_dates) if prior_dates else today - timedelta(days=14)


def collect_digest_entries(
    docs_root: Path,
    since: date,
    *,
    include_upcoming: bool = False,
    today: Optional[date] = None,
) -> list[dict[str, Any]]:
    today = today or date.today()
    items: list[dict[str, Any]] = []
    for zh_path in sorted(docs_root.rglob("*.zh-CN.md")):
        zh_text = zh_path.read_text(encoding="utf-8")
        fm = kb_core.parse_front_matter_structured(zh_text)
        if str(fm.get("authority", "")) == "editorial":
            continue
        topic_id = str(fm.get("id", ""))
        if topic_id.startswith("operations.digests."):
            continue
        checked = kb_core.parse_iso_date(str(fm.get("kb_checked_at", "")))
        en_path = zh_path.with_name(zh_path.name[:-9] + ".en-US.md")
        if not en_path.exists():
            continue
        en_title = _extract_h1(en_path.read_text(encoding="utf-8"))
        zh_rel = f"docs/{zh_path.relative_to(docs_root).as_posix()}"
        en_rel = f"docs/{en_path.relative_to(docs_root).as_posix()}"
        status = str(fm.get("status", ""))
        effective_date = str(fm.get("effective_date", ""))
        checked_is_recent = checked is not None and checked >= since
        effective = kb_core.parse_iso_date(effective_date)
        is_upcoming = (
            include_upcoming
            and status == "future-dated"
            and effective is not None
            and effective >= today
        )
        if not checked_is_recent and not is_upcoming:
            continue
        items.append(
            {
                "id": topic_id,
                "platform": str(fm.get("platform", "")),
                "status": status,
                "risk": str(fm.get("risk", "")),
                "checked": str(fm.get("kb_checked_at", "")),
                "effective_date": effective_date,
                "source_url": str(fm.get("source_url", "")),
                "title_zh": _extract_h1(zh_text),
                "title_en": en_title,
                "zh_rel": zh_rel,
                "en_rel": en_rel,
            }
        )
    return sorted(items, key=lambda x: (x["risk"] != "high", x["platform"], x["id"]))


def _digest_relative_link(entry: dict[str, Any], lang: str) -> str:
    rel = entry["zh_rel"] if lang == "zh-CN" else entry["en_rel"]
    if rel.startswith("docs/"):
        rel = rel[5:]
    return f"../../{rel}"


def _effective_label(entry: dict[str, Any]) -> str:
    effective = entry["effective_date"]
    return effective if effective and effective != "current-policy" else "-"


def _broadcast_entries(entries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [
        entry
        for entry in entries
        if entry["status"] == "future-dated" or entry["risk"] == "high"
    ][:10]


def _render_broadcast_language(
    entries: list[dict[str, Any]], generated_on: date, lang: str
) -> str:
    selected = _broadcast_entries(entries)
    lines: list[str] = []
    if lang == "zh-CN":
        lines.append(f"【应用商店合规更新速递｜截至 {generated_on.isoformat()}】")
        for idx, entry in enumerate(selected, 1):
            eff_note = (
                f"（生效/截止：{entry['effective_date']}）"
                if entry["effective_date"] and entry["effective_date"] != "current-policy"
                else ""
            )
            lines.append(f"{idx}. [{entry['platform'].upper()}] {entry['title_zh']}{eff_note}")
            if entry["source_url"]:
                lines.append(f"   - 官方来源：{entry['source_url']}")
            lines.append(f"   - 内部指南：{REPO_BLOB}/{entry['zh_rel']}")
    else:
        lines.append(f"[Mobile Store Compliance Digest | As of {generated_on.isoformat()}]")
        for idx, entry in enumerate(selected, 1):
            eff_note = (
                f" (Effective/Due: {entry['effective_date']})"
                if entry["effective_date"] and entry["effective_date"] != "current-policy"
                else ""
            )
            lines.append(f"{idx}. [{entry['platform'].upper()}] {entry['title_en']}{eff_note}")
            if entry["source_url"]:
                lines.append(f"   - Official Source: {entry['source_url']}")
            lines.append(f"   - Hub Guide: {REPO_BLOB}/{entry['en_rel']}")
    return "\n".join(lines)


def render_broadcast_text(entries: list[dict[str, Any]], generated_on: date) -> str:
    return "\n\n".join(
        [
            _render_broadcast_language(entries, generated_on, "zh-CN"),
            _render_broadcast_language(entries, generated_on, "en-US"),
        ]
    ) + "\n"


def _render_digest_table(entries: list[dict[str, Any]], lang: str) -> list[str]:
    if lang == "zh-CN":
        lines = [
            "| 平台 | 中文专题 | English Topic | 状态 | 生效/截止 | 核查日 |",
            "| --- | --- | --- | --- | --- | --- |",
        ]
    else:
        lines = [
            "| Platform | 中文专题 | English Topic | Status | Effective | Checked |",
            "| --- | --- | --- | --- | --- | --- |",
        ]
    for entry in entries:
        if lang == "zh-CN":
            lines.append(
                f"| `{entry['platform']}` | [{entry['title_zh']}]({_digest_relative_link(entry, 'zh-CN')}) | "
                f"{entry['title_en']} | `{entry['status']}` | "
                f"`{_effective_label(entry)}` | `{entry['checked']}` |"
            )
        else:
            lines.append(
                f"| `{entry['platform']}` | {entry['title_zh']} | "
                f"[{entry['title_en']}]({_digest_relative_link(entry, 'en-US')}) | `{entry['status']}` | "
                f"`{_effective_label(entry)}` | `{entry['checked']}` |"
            )
    return lines


def render_digest_document(
    entries: list[dict[str, Any]], since: date, generated_on: date, lang: str
) -> str:
    if lang == "zh-CN":
        title = f"# 双周合规动态简报（{generated_on.isoformat()} 期）"
        intro = f"本期汇总自 `{since.isoformat()}` 起核验或即将生效的 **{len(entries)}** 个专题。"
        table_heading = "## 1. 近期核验与新规汇总"
        broadcast_heading = "## 2. 一键复制：群通知卡"
        broadcast_note = "> 以下代码块保留 GitHub 直链，可直接转发至飞书、企业微信、钉钉、Slack 或邮件群。"
        related_heading = "## 3. 相关入口"
        related = [
            "- [政策截止日期与近期里程碑总表](../deadlines/README.zh-CN.md)",
            "- [提交前快速检查门禁](../pre-submission/quick-check.zh-CN.md)",
        ]
    else:
        title = f"# Bi-Weekly Compliance Digest ({generated_on.isoformat()})"
        intro = f"This issue covers **{len(entries)}** topics verified or becoming effective since `{since.isoformat()}`."
        table_heading = "## 1. Updated & Upcoming Topics"
        broadcast_heading = "## 2. Ready-to-Copy Team Broadcast Card"
        broadcast_note = "> The code block keeps clickable GitHub links for forwarding to Slack, Teams, Feishu, WeCom, or email."
        related_heading = "## 3. Related References"
        related = [
            "- [Policy Deadlines & Upcoming Timeline](../deadlines/README.en-US.md)",
            "- [Pre-Submission Quick Check](../pre-submission/quick-check.en-US.md)",
        ]

    lines = [title, "", intro, "", table_heading, ""]
    lines.extend(_render_digest_table(entries, lang))
    lines.extend(["", broadcast_heading, "", broadcast_note, "", "```text"])
    lines.extend(_render_broadcast_language(entries, generated_on, lang).splitlines())
    lines.extend(["```", "", related_heading, "", *related, ""])
    return "\n".join(lines)


def _digest_front_matter(generated_on: date, lang: str) -> dict[str, Any]:
    return {
        "id": f"operations.digests.{generated_on.isoformat()}",
        "platform": "operations",
        "language": lang,
        "authority": "operational",
        "status": "current",
        "kb_checked_at": generated_on.isoformat(),
        "review_due": (generated_on + timedelta(days=45)).isoformat(),
        "regions": ["global"],
        "topics": ["digests", "changelog", "release", "operations"],
        "source_url": "https://developer.apple.com/news/",
        "source_url_google": "https://support.google.com/googleplay/android-developer/announcements/13412212?hl=en",
        "coverage_status": "detailed-summary",
        "risk": "high",
        "owner": "operations",
    }


def _default_digest_index(lang: str, generated_on: Optional[date] = None) -> str:
    generated_on = generated_on or date.today()
    if lang == "zh-CN":
        title = "# 双周合规动态简报与产研通知中心"
        headers = "| 期次日期 | 覆盖窗口与核心事项 | 中文简报 | English Digest |\n| --- | --- | --- | --- |"
        body = "每期简报提供结构化影响矩阵与一键复制群通知卡。"
    else:
        title = "# Bi-Weekly Compliance Digests & Team Broadcast Hub"
        headers = "| Issue Date | Window & Key Updates | English Digest | 中文简报 |\n| --- | --- | --- | --- |"
        body = "Each issue pairs an impact matrix with a ready-to-copy team broadcast card."
    fields = {
        "id": "operations.digests.index",
        "platform": "operations",
        "language": lang,
        "authority": "editorial",
        "status": "current",
        "kb_checked_at": generated_on.isoformat(),
        "review_due": (generated_on + timedelta(days=90)).isoformat(),
        "regions": ["global"],
        "topics": ["digests", "changelog", "announcements", "release", "operations"],
        "coverage_status": "editorial-index",
        "risk": "medium",
        "owner": "operations",
    }
    return f"{kb_core.format_front_matter(fields)}\n\n{title}\n\n{body}\n\n{headers}\n"


def _update_digest_index(
    index_path: Path, generated_on: date, since: date, entry_count: int, lang: str
) -> None:
    if index_path.exists():
        text = index_path.read_text(encoding="utf-8")
    else:
        text = _default_digest_index(lang, generated_on)
    date_text = generated_on.isoformat()
    if lang == "zh-CN":
        row = (
            f"| **{date_text}** | {since.isoformat()} ～ {date_text}：自动汇总 {entry_count} 个近期核验与未来节点 | "
            f"[阅读与复制群通知]({date_text}-biweekly-digest.zh-CN.md) | "
            f"[English]({date_text}-biweekly-digest.en-US.md) |"
        )
    else:
        row = (
            f"| **{date_text}** | {since.isoformat()} – {date_text}: {entry_count} recently verified and upcoming topics | "
            f"[Read & Copy Broadcast]({date_text}-biweekly-digest.en-US.md) | "
            f"[简体中文]({date_text}-biweekly-digest.zh-CN.md) |"
        )
    row_re = re.compile(rf"(?m)^\| \*\*{re.escape(date_text)}\*\* \|.*(?:\n|$)")
    if row_re.search(text):
        text = row_re.sub(row + "\n", text, count=1)
    else:
        separator = re.search(r"(?m)^\| ---.*\n", text)
        if separator:
            insert_at = separator.end()
            text = text[:insert_at] + row + "\n" + text[insert_at:]
        else:
            text = text.rstrip() + "\n\n" + row + "\n"
    index_path.parent.mkdir(parents=True, exist_ok=True)
    index_path.write_text(text, encoding="utf-8")


def write_digest_documents(
    docs_root: Path, repo_root: Path, entries: list[dict[str, Any]], since: date, generated_on: date
) -> tuple[Path, Path]:
    digest_dir = docs_root / "operations" / "digests"
    digest_dir.mkdir(parents=True, exist_ok=True)
    paths: dict[str, Path] = {}
    for lang in ("zh-CN", "en-US"):
        path = digest_dir / f"{generated_on.isoformat()}-biweekly-digest.{lang}.md"
        raw = kb_core.format_front_matter(_digest_front_matter(generated_on, lang))
        raw += "\n\n" + render_digest_document(entries, since, generated_on, lang)
        normalized = normalize_github_ux.normalize_page_text(
            raw, path, docs_root=docs_root, repo_root=repo_root
        )
        path.write_text(normalized, encoding="utf-8")
        paths[lang] = path

        _update_digest_index(
            digest_dir / f"README.{lang}.md", generated_on, since, len(entries), lang
        )
        index_path = digest_dir / f"README.{lang}.md"
        index_text = index_path.read_text(encoding="utf-8")
        index_text = normalize_github_ux.normalize_page_text(
            index_text, index_path, docs_root=docs_root, repo_root=repo_root
        )
        index_path.write_text(index_text, encoding="utf-8")
    return paths["zh-CN"], paths["en-US"]


def render_bilingual_digest(entries: list[dict[str, Any]], since: date, generated_on: date) -> str:
    lines = [
        f"# Compliance Digest Draft / 合规动态简报草稿 (`{since.isoformat()}` → `{generated_on.isoformat()}`)",
        "",
        f"Matched updated/verified topics: **{len(entries)}**",
        "",
        "## 1. Updated & Upcoming Topics / 近期核验与新规汇总",
        "",
        "| Platform | 中文专题 | English Topic | Status | Effective | Checked |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for e in entries:
        eff = e["effective_date"] if e["effective_date"] and e["effective_date"] != "current-policy" else "-"
        lines.append(
            f"| `{e['platform']}` | [{e['title_zh']}]({REPO_BLOB}/{e['zh_rel']}) | "
            f"[{e['title_en']}]({REPO_BLOB}/{e['en_rel']}) | `{e['status']}` | `{eff}` | `{e['checked']}` |"
        )

    high_or_future = [e for e in entries if e["status"] == "future-dated" or e["risk"] == "high"][:10]
    lines.extend(["", "## 2. Ready-to-Copy Broadcast Snippet (中文群通知草稿)", "", "```text"])
    lines.append(f"【应用商店合规更新速递｜截至 {generated_on.isoformat()}】")
    for idx, e in enumerate(high_or_future, 1):
        eff_note = f"（生效/截止：{e['effective_date']}）" if e["effective_date"] and e["effective_date"] != "current-policy" else ""
        lines.append(f"{idx}. [{e['platform'].upper()}] {e['title_zh']}{eff_note}")
        if e["source_url"]:
            lines.append(f"   - 官方来源：{e['source_url']}")
        lines.append(f"   - 内部指南：{REPO_BLOB}/{e['zh_rel']}")
    lines.extend(["```", "", "## 3. Ready-to-Copy Broadcast Snippet (English)", "", "```text"])
    lines.append(f"[Mobile Store Compliance Digest | As of {generated_on.isoformat()}]")
    for idx, e in enumerate(high_or_future, 1):
        eff_note = f" (Effective/Due: {e['effective_date']})" if e["effective_date"] and e["effective_date"] != "current-policy" else ""
        lines.append(f"{idx}. [{e['platform'].upper()}] {e['title_en']}{eff_note}")
        if e["source_url"]:
            lines.append(f"   - Official Source: {e['source_url']}")
        lines.append(f"   - Hub Guide: {REPO_BLOB}/{e['en_rel']}")
    lines.extend(["```", ""])
    return "\n".join(lines)


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--docs", type=Path, default=Path("docs"))
    parser.add_argument("--since", type=date.fromisoformat, default=None)
    parser.add_argument("--auto-since", action="store_true")
    parser.add_argument("--today", type=date.fromisoformat, default=date.today())
    parser.add_argument("--output", type=Path, default=None)
    parser.add_argument("--include-upcoming", action="store_true")
    parser.add_argument("--write-docs", action="store_true")
    parser.add_argument("--skip-if-empty", action="store_true")
    parser.add_argument("--broadcast-out", type=Path, default=None)
    args = parser.parse_args(argv)

    if args.since is None and not args.auto_since:
        parser.error("one of --since or --auto-since is required")
    since = args.since or resolve_since(args.docs, args.today)
    include_upcoming = args.include_upcoming or args.write_docs
    entries = collect_digest_entries(
        args.docs, since=since, include_upcoming=include_upcoming, today=args.today
    )
    if args.write_docs and not entries and args.skip_if_empty:
        print("No digest entries matched; skipping document generation.")
        return 0

    rendered = render_bilingual_digest(entries, since=since, generated_on=args.today)
    if args.write_docs:
        write_digest_documents(args.docs.resolve(), args.docs.resolve().parent, entries, since, args.today)
    if args.broadcast_out:
        args.broadcast_out.parent.mkdir(parents=True, exist_ok=True)
        args.broadcast_out.write_text(
            render_broadcast_text(entries, args.today), encoding="utf-8"
        )
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
