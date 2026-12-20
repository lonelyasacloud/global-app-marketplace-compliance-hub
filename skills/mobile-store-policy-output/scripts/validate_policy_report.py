#!/usr/bin/env python3
"""Static checks for a single-file mobile app-store policy HTML report."""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("html", type=Path)
    args = parser.parse_args()
    path = args.html

    if not path.is_file():
        print(f"ERROR: file not found: {path}")
        return 2

    text = path.read_text(encoding="utf-8", errors="replace")
    ids = re.findall(r"\bid=[\"']([^\"']+)[\"']", text, re.I)
    checks = {
        "doctype": bool(re.search(r"<!doctype\s+html", text, re.I)),
        "title": bool(re.search(r"<title\b[^>]*>\s*[^<]+", text, re.I)),
        "heading": bool(re.search(r"<h1\b[^>]*>\s*[^<]+", text, re.I)),
        "inline_css": "<style" in text.lower(),
        "inline_js": "<script" in text.lower(),
        "print_css": bool(re.search(r"@media\s+print", text, re.I)),
        "mobile_css": bool(re.search(r"@media\s*(?:screen\s+and\s+)?\(max-width", text, re.I)),
        "source_or_reference": bool(re.search(r"来源|source|参考", text, re.I)),
        "platform_scope": bool(
            re.search(r"Apple\s+App\s+Store|Google\s+Play|Apple|Google|平台|store", text, re.I)
        ),
        "interactive_control": bool(
            re.search(r"<button\b|type=[\"']checkbox[\"']|<input\b|localStorage|window\.print", text, re.I)
        ),
        "no_external_script_dependency": not bool(
            re.search(r"<script\b[^>]+src=", text, re.I)
        ),
        "no_remote_runtime_dependency": not bool(
            re.search(
                r"<link\b[^>]+href=[\"']https?://|<img\b[^>]+src=[\"']https?://|@import\s+url\s*\(\s*[\"']?https?://|\b(fetch|XMLHttpRequest|WebSocket)\s*\(",
                text,
                re.I,
            )
        ),
        "version_marker": bool(re.search(r"\bv\d+\.\d+\b", text, re.I)),
        "duplicate_ids": len(ids) == len(set(ids)),
    }

    failed = [name for name, passed in checks.items() if not passed]
    for name, passed in checks.items():
        print(f"{'PASS' if passed else 'FAIL'}\t{name}")

    if failed:
        print("Failed checks:", ", ".join(failed))
        return 1

    print(f"OK: {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
