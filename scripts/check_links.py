#!/usr/bin/env python3
"""Check local Markdown links without making network requests."""

from __future__ import annotations

import argparse
from pathlib import Path
import re
import sys
from typing import Optional
from urllib.parse import unquote


FENCED_BLOCK = re.compile(r"(?ms)^```.*?^```\s*$")
MARKDOWN_LINK = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")


def _local_target(raw_target: str) -> Optional[str]:
    target = raw_target.strip().strip("<>").split("#", 1)[0]
    if not target or target.startswith(("http://", "https://", "mailto:", "//")):
        return None
    return unquote(target)


def check_tree(root: Path) -> list[str]:
    """Return file-level errors for missing local Markdown link targets."""
    errors: list[str] = []
    for path in sorted(root.rglob("*.md")):
        text = FENCED_BLOCK.sub("", path.read_text(encoding="utf-8"))
        for raw_target in MARKDOWN_LINK.findall(text):
            target = _local_target(raw_target)
            if target is None:
                continue
            resolved = (path.parent / target).resolve()
            if not resolved.exists():
                errors.append(f"{path}: missing local link target {raw_target}")
    return errors


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("docs"))
    args = parser.parse_args(argv)
    errors = check_tree(args.root)
    if errors:
        print("\n".join(errors))
        return 1
    print(f"Local Markdown link check passed: {len(list(args.root.rglob('*.md')))} files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

