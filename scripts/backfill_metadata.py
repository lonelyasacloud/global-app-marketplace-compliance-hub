#!/usr/bin/env python3
"""Backfill and normalize operational metadata on localized Markdown pages."""

from __future__ import annotations

import argparse
from pathlib import Path
import re
import sys
from typing import Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kb_core  # noqa: E402


LOCALIZED = ("*.en-US.md", "*.zh-CN.md")
MARKDOWN_LINK = re.compile(r"(?<!!)[^\[]*\[[^\]]+\]\((https?://[^)]+)\)")

OWNER_BY_PLATFORM = {
    "apple": "platform-apple",
    "google-play": "platform-google",
    "shared": "privacy",
    "regional": "regional",
    "operations": "operations",
}

COVERAGE_NORMALIZATION = {
    "detailed-summary": "detailed-summary",
    "snapshot-summary": "detailed-summary",
    "source-backed-summary": "detailed-summary",
    "detailed-reference-summary": "detailed-summary",
    "detailed-summary-faq-and-direct-links-reviewed-partial-descendants": "detailed-summary",
    "detailed-reference-summary;direct-links-partially-reviewed;descendants-open": "detailed-summary",
    "regional-and-entitlement-summary": "detailed-summary",
    "official requirement plus community-recorded exception workflow": "partial-summary",
    "partial-summary": "partial-summary",
    "partial-recursive-summary": "partial-summary",
    "partial-training-resource-index": "partial-summary",
    "graph-boundary-summary": "partial-summary",
    "platform-and-regulatory-entry-map": "entry-map",
    "regulatory-and-platform-entry-map": "entry-map",
    "platform-program-entry-map": "entry-map",
    "regional-index": "entry-map",
    "editorial-platform-map": "entry-map",
    "entry-map": "entry-map",
    "editorial-index": "editorial-index",
    "operational-index": "editorial-index",
    "operational-router": "editorial-index",
    "operational-catalog": "editorial-index",
    "operational-register": "editorial-index",
    "directory-summary": "editorial-index",
    "governance-summary": "governance-doc",
    "governance-checklist": "governance-doc",
    "governance-policy": "governance-doc",
    "governance-doc": "governance-doc",
    "historical-record": "historical-record",
    "superseded-record": "historical-record",
    "detailed-archive-index": "historical-record",
    "announcement-digest": "historical-record",
    "comparison-summary": "comparison-matrix",
    "comparison-matrix": "comparison-matrix",
}


def _source_from_body(body: str) -> str:
    for match in MARKDOWN_LINK.finditer(body):
        url = match.group(1).strip()
        if not url.startswith("https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub"):
            return url
    return ""


def backfill_text(text: str) -> tuple[str, bool]:
    fm_raw, body = kb_core.split_front_matter(text)
    if not fm_raw:
        return text, False

    fields = kb_core.parse_front_matter_structured(text)
    original_repr = kb_core.format_front_matter(fields)

    authority = str(fields.get("authority", ""))
    if authority == "editorial":
        src = str(fields.get("source_url", ""))
        if src.startswith("https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub"):
            fields.pop("source_url", None)
    elif not fields.get("source_url"):
        source_url = _source_from_body(body)
        if source_url:
            fields["source_url"] = source_url

    raw_cov = str(fields.get("coverage_status", ""))
    if not raw_cov:
        status = str(fields.get("status", "current"))
        fields["coverage_status"] = {
            "historical": "historical-record",
            "partial": "partial-summary",
            "superseded": "historical-record",
        }.get(status, "editorial-index" if authority == "editorial" else "detailed-summary")
    elif raw_cov in COVERAGE_NORMALIZATION:
        fields["coverage_status"] = COVERAGE_NORMALIZATION[raw_cov]

    if not fields.get("owner"):
        fields["owner"] = OWNER_BY_PLATFORM.get(str(fields.get("platform", "")), "docs-ops")

    if not fields.get("risk"):
        fields["risk"] = "medium"

    # Drop verbose crawl-artifact keys from front matter; audit notes live in body <details>
    fields.pop("snapshot_package", None)
    fields.pop("snapshot_id", None)

    new_fm = kb_core.format_front_matter(fields)
    updated = new_fm + "\n\n" + body.lstrip("\n")
    if updated == text and new_fm == original_repr:
        return text, False
    return updated, updated != text


def backfill_tree(root: Path, *, dry_run: bool = False) -> list[Path]:
    changed_paths: list[Path] = []
    paths = sorted(path for pattern in LOCALIZED for path in root.rglob(pattern))
    for path in paths:
        original = path.read_text(encoding="utf-8")
        updated, changed = backfill_text(original)
        if not changed:
            continue
        changed_paths.append(path)
        if not dry_run:
            path.write_text(updated, encoding="utf-8")
    return changed_paths


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("docs"))
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)
    changed = backfill_tree(args.root, dry_run=args.dry_run)
    action = "would update" if args.dry_run else "updated"
    print(f"Metadata backfill {action} {len(changed)} localized pages.")
    for path in changed:
        print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
