#!/usr/bin/env python3
"""Generate a bilingual compliance digest draft and IM broadcast snippet from recently updated KB topics."""

from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path
import re
import sys
from typing import Any, Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kb_core  # noqa: E402


REPO_BLOB = "https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub/blob/main"


def _extract_h1(text: str) -> str:
    _, body = kb_core.split_front_matter(text)
    m = re.search(r"(?m)^#\s+(.+?)\s*$", body)
    return m.group(1).strip() if m else "Untitled"


def collect_digest_entries(docs_root: Path, since: date) -> list[dict[str, Any]]:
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
        if checked is None or checked < since:
            continue
        en_path = zh_path.with_name(zh_path.name[:-9] + ".en-US.md")
        en_title = _extract_h1(en_path.read_text(encoding="utf-8")) if en_path.exists() else topic_id
        zh_rel = f"docs/{zh_path.relative_to(docs_root).as_posix()}"
        en_rel = f"docs/{en_path.relative_to(docs_root).as_posix()}" if en_path.exists() else zh_rel
        items.append(
            {
                "id": topic_id,
                "platform": str(fm.get("platform", "")),
                "status": str(fm.get("status", "")),
                "risk": str(fm.get("risk", "")),
                "checked": str(fm.get("kb_checked_at", "")),
                "effective_date": str(fm.get("effective_date", "")),
                "source_url": str(fm.get("source_url", "")),
                "title_zh": _extract_h1(zh_text),
                "title_en": en_title,
                "zh_rel": zh_rel,
                "en_rel": en_rel,
            }
        )
    return sorted(items, key=lambda x: (x["risk"] != "high", x["platform"], x["id"]))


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
    parser.add_argument("--since", type=date.fromisoformat, required=True)
    parser.add_argument("--today", type=date.fromisoformat, default=date.today())
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args(argv)

    entries = collect_digest_entries(args.docs, since=args.since)
    rendered = render_bilingual_digest(entries, since=args.since, generated_on=args.today)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
