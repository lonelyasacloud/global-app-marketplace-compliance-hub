#!/usr/bin/env python3
"""Backfill page-level snapshot dates from the original import commits."""

from __future__ import annotations

import argparse
from pathlib import Path
import re
import subprocess
import sys
from typing import Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kb_core  # noqa: E402


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
GOOGLE_SNAPSHOT_DATES = {"2026-10-22", "2026-10-23", "2026-10-24"}
APPLE_SNAPSHOT_DATE = "2026-11-10"
SNAPSHOT_PACKAGE_RE = re.compile(
    r"(?im)(?:^snapshot_package\s*:\s*|`snapshot_package`\s*:\s*)(?:\"([^\"]+)\"|([^\s`]+))"
)


def _git(repo_root: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", *args],
        cwd=repo_root,
        check=True,
        capture_output=True,
        text=True,
    )
    return result.stdout


def _initial_google_snapshot_date(path: Path, repo_root: Path) -> str:
    relative = path.relative_to(repo_root).as_posix()
    commits = _git(
        repo_root,
        "log",
        "--diff-filter=A",
        "--follow",
        "--format=%H",
        "--",
        relative,
    ).splitlines()
    if not commits:
        raise ValueError(f"no initial import commit found for {relative}")

    initial_commit = commits[-1]
    initial_text = _git(repo_root, "show", f"{initial_commit}:{relative}")
    fields = kb_core.parse_front_matter_structured(initial_text)
    date = str(fields.get("kb_checked_at", ""))
    if date not in GOOGLE_SNAPSHOT_DATES:
        raise ValueError(
            f"{relative}: initial import kb_checked_at {date!r} is not one of "
            f"{sorted(GOOGLE_SNAPSHOT_DATES)}"
        )
    return date


def _snapshot_package_date(text: str) -> Optional[str]:
    match = SNAPSHOT_PACKAGE_RE.search(text)
    if not match:
        return None
    package = match.group(1) or match.group(2) or ""
    dates = re.findall(r"\b20\d{2}-\d{2}-\d{2}\b", package)
    return dates[-1] if dates else None


def snapshot_checked_at_for(path: Path, text: str, repo_root: Path = ROOT) -> str:
    platform = str(kb_core.parse_front_matter_structured(text).get("platform", ""))
    if platform == "google-play":
        return _initial_google_snapshot_date(path, repo_root)
    if platform == "apple":
        package_date = _snapshot_package_date(text)
        if package_date != APPLE_SNAPSHOT_DATE:
            raise ValueError(
                f"{path}: expected Apple snapshot package date {APPLE_SNAPSHOT_DATE}, got {package_date!r}"
            )
        return package_date
    raise ValueError(f"{path}: unsupported snapshot platform {platform!r}")


def sync_tree(docs_root: Path = DOCS, repo_root: Path = ROOT, *, dry_run: bool = False) -> list[Path]:
    changed: list[Path] = []
    for path in sorted(docs_root.rglob("*.md")):
        if kb_core.page_language(path) is None:
            continue
        original = path.read_text(encoding="utf-8")
        if "snapshot_package" not in original:
            continue

        fields = kb_core.parse_front_matter_structured(original)
        date = snapshot_checked_at_for(path, original, repo_root)
        if fields.get("snapshot_checked_at") == date:
            continue

        fields["snapshot_checked_at"] = date
        _, body = kb_core.split_front_matter(original)
        updated = kb_core.format_front_matter(fields) + "\n\n" + body.lstrip("\n")
        changed.append(path)
        if not dry_run:
            path.write_text(updated, encoding="utf-8")
    return changed


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--docs", type=Path, default=DOCS)
    parser.add_argument("--repo-root", type=Path, default=ROOT)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)

    changed = sync_tree(args.docs, args.repo_root, dry_run=args.dry_run)
    verb = "would sync" if args.dry_run else "synced"
    print(f"Snapshot metadata {verb} {len(changed)} localized pages.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
