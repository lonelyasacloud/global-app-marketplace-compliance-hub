#!/usr/bin/env python3
"""Build a deterministic Markdown/JSON coverage and review report."""

from __future__ import annotations

import argparse
from collections import Counter
from datetime import date, timedelta
import json
from pathlib import Path
from typing import Optional


LANGUAGE_SUFFIXES = {
    ".zh-CN.md": "zh-CN",
    ".en-US.md": "en-US",
}


def parse_front_matter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---", 4)
    if end == -1:
        return {}
    values: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        values[key.strip()] = value.strip().strip("\"'")
    return values


def _page_language(path: Path) -> Optional[str]:
    for suffix, language in LANGUAGE_SUFFIXES.items():
        if path.name.endswith(suffix):
            return language
    return None


def _page_stem(path: Path, root: Path) -> str:
    relative = path.relative_to(root).as_posix()
    for suffix in LANGUAGE_SUFFIXES:
        if relative.endswith(suffix):
            return relative[: -len(suffix)]
    return relative


def _date(value: str) -> Optional[date]:
    try:
        return date.fromisoformat(value)
    except (TypeError, ValueError):
        return None


def build_report(root: Path, today: Optional[date] = None) -> dict:
    today = today or date.today()
    pages = []
    by_language = {"en-US": {}, "zh-CN": {}}
    for path in sorted(root.rglob("*.md")):
        language = _page_language(path)
        if language is None:
            continue
        metadata = parse_front_matter(path.read_text(encoding="utf-8"))
        stem = _page_stem(path, root)
        due = _date(metadata.get("review_due", ""))
        if due is None:
            bucket = "missing"
        elif due < today:
            bucket = "overdue"
        elif due <= today + timedelta(days=30):
            bucket = "due_30_days"
        else:
            bucket = "future"
        row = {
            "path": path.relative_to(root).as_posix(),
            "stem": stem,
            "language": language,
            "id": metadata.get("id", ""),
            "platform": metadata.get("platform", ""),
            "authority": metadata.get("authority", ""),
            "status": metadata.get("status", ""),
            "review_due": metadata.get("review_due", ""),
            "review_bucket": bucket,
            "source_url": metadata.get("source_url", ""),
            "coverage_status": metadata.get("coverage_status", ""),
            "risk": metadata.get("risk", ""),
            "owner": metadata.get("owner", ""),
        }
        pages.append(row)
        by_language[language][stem] = row

    english_stems = set(by_language["en-US"])
    chinese_stems = set(by_language["zh-CN"])
    report = {
        "generated_on": today.isoformat(),
        "docs_root": str(root),
        "localized_pages": len(pages),
        "english_pages": len(english_stems),
        "chinese_pages": len(chinese_stems),
        "pairs": len(english_stems & chinese_stems),
        "missing_english": sorted(chinese_stems - english_stems),
        "missing_chinese": sorted(english_stems - chinese_stems),
        "by_platform": dict(Counter(row["platform"] for row in pages)),
        "by_authority": dict(Counter(row["authority"] for row in pages)),
        "by_status": dict(Counter(row["status"] for row in pages)),
        "review_buckets": dict(Counter(row["review_bucket"] for row in pages)),
        "missing_source_url": sum(not row["source_url"] for row in pages),
        "missing_coverage_status": sum(not row["coverage_status"] for row in pages),
        "missing_owner": sum(not row["owner"] for row in pages),
        "review_queue": [
            {
                "path": row["path"],
                "review_due": row["review_due"],
                "status": row["status"],
                "risk": row["risk"],
                "owner": row["owner"],
            }
            for row in pages
            if row["review_bucket"] in {"overdue", "due_30_days", "missing"}
        ],
    }
    return report


def render_markdown(report: dict) -> str:
    lines = [
        "# Knowledge Base Coverage Report / 知识库覆盖报告",
        "",
        f"Generated: {report.get('generated_on', 'unknown')}",
        "",
        "| Metric | Value |",
        "| --- | ---: |",
        f"| English pages | {report.get('english_pages', 0)} |",
        f"| Chinese pages | {report.get('chinese_pages', 0)} |",
        f"| Bilingual pairs | {report.get('pairs', 0)} |",
        f"| Missing English pages | {len(report.get('missing_english', []))} |",
        f"| Missing Chinese pages | {len(report.get('missing_chinese', []))} |",
        f"| Missing `source_url` | {report.get('missing_source_url', 0)} |",
        f"| Missing `coverage_status` | {report.get('missing_coverage_status', 0)} |",
        f"| Missing `owner` | {report.get('missing_owner', 0)} |",
        "",
        "## By platform",
        "",
        "| Platform | Pages |",
        "| --- | ---: |",
    ]
    lines.extend(f"| {key or '(missing)'} | {value} |" for key, value in sorted(report.get("by_platform", {}).items()))
    lines.extend(
        [
            "",
            "## By status",
            "",
            "| Status | Pages |",
            "| --- | ---: |",
        ]
    )
    lines.extend(f"| {key or '(missing)'} | {value} |" for key, value in sorted(report.get("by_status", {}).items()))
    lines.extend(
        [
            "",
            "## Review buckets",
            "",
            "| Bucket | Pages |",
            "| --- | ---: |",
        ]
    )
    lines.extend(f"| {key} | {value} |" for key, value in sorted(report.get("review_buckets", {}).items()))
    lines.extend(["", "## Review queue", ""])
    queue = report.get("review_queue", [])
    if not queue:
        lines.append("No pages are due or missing review dates.")
    else:
        lines.extend(
            f"- `{row['path']}` — due `{row['review_due'] or 'missing'}`, status `{row['status'] or 'missing'}`, owner `{row['owner'] or 'missing'}`"
            for row in queue
        )
    lines.append("")
    return "\n".join(lines)


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--docs", type=Path, default=Path("docs"))
    parser.add_argument("--output-dir", type=Path, default=Path("build/coverage"))
    parser.add_argument("--today", type=date.fromisoformat)
    args = parser.parse_args(argv)
    report = build_report(args.docs, args.today)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    (args.output_dir / "coverage-report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (args.output_dir / "coverage-report.md").write_text(render_markdown(report), encoding="utf-8")
    print(render_markdown(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

