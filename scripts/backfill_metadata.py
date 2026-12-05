#!/usr/bin/env python3
"""Backfill conservative operational metadata on localized Markdown pages.

The migration is intentionally idempotent. It derives only a canonical source
URL already present in the page body and uses the page's existing platform and
status; it does not invent policy conclusions.
"""

from __future__ import annotations

import argparse
from pathlib import Path
import re
from typing import Optional


LOCALIZED = ("*.en-US.md", "*.zh-CN.md")
MARKDOWN_LINK = re.compile(r"(?<!!)[^\[]*\[[^\]]+\]\((https?://[^)]+)\)")

OWNER_BY_PLATFORM = {
    "apple": "platform-apple",
    "google-play": "platform-google",
    "shared": "privacy",
    "regional": "regional",
    "operations": "operations",
}


def _front_matter_end(text: str) -> Optional[int]:
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    return end if end != -1 else None


def _fields(frontmatter: str) -> dict[str, str]:
    values = {}
    for line in frontmatter.splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            values[key.strip()] = value.strip().strip("\"'")
    return values


def _append_field(lines: list[str], key: str, value: str) -> None:
    lines.append(f"{key}: {value}")


def _source_from_body(body: str) -> str:
    match = MARKDOWN_LINK.search(body)
    return match.group(1).strip() if match else ""


def backfill_text(text: str) -> tuple[str, bool]:
    end = _front_matter_end(text)
    if end is None:
        return text, False

    frontmatter = text[4:end]
    body = text[end + 4 :]
    fields = _fields(frontmatter)
    lines = frontmatter.splitlines()
    changed = False

    if not fields.get("source_url"):
        source_url = _source_from_body(body)
        if source_url:
            _append_field(lines, "source_url", source_url)
            changed = True

    if not fields.get("coverage_status"):
        status = fields.get("status", "current")
        coverage = {
            "historical": "historical-record",
            "partial": "partial-summary",
            "superseded": "superseded-record",
        }.get(status, "snapshot-summary")
        _append_field(lines, "coverage_status", coverage)
        changed = True

    if not fields.get("owner"):
        owner = OWNER_BY_PLATFORM.get(fields.get("platform", ""), "docs-ops")
        _append_field(lines, "owner", owner)
        changed = True

    if not fields.get("risk"):
        _append_field(lines, "risk", "medium")
        changed = True

    if not changed:
        return text, False
    return "---\n" + "\n".join(lines) + text[end:], True


def backfill_tree(root: Path, *, dry_run: bool = False) -> list[Path]:
    changed_paths = []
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
