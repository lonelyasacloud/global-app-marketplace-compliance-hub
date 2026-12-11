#!/usr/bin/env python3
"""Check local Markdown links, GFM heading anchors, and bilingual link hygiene offline."""

from __future__ import annotations

import argparse
from pathlib import Path
import re
import sys
from typing import Optional
from urllib.parse import unquote

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kb_core  # noqa: E402


MARKDOWN_LINK_WITH_LABEL = re.compile(r"(?<!!)\[([^\]]+)\]\(([^)]+)\)")
EXPLICIT_LOCALE_LABELS = {
    "english",
    "en",
    "en-us",
    "english version",
    "english / english version",
    "英文",
    "英文导航",
    "english navigation / 英文导航",
    "中文",
    "简体中文",
    "zh",
    "zh-cn",
}
SKIP_DIR_NAMES = {".git", ".superpowers", "build", "site", "__pycache__", ".pytest_cache"}


def _iter_markdown_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for path in sorted(root.rglob("*.md")):
        rel_parts = path.relative_to(root).parts
        if any(part in SKIP_DIR_NAMES for part in rel_parts):
            continue
        files.append(path)
    return files


def _parse_local_link(raw_target: str) -> Optional[tuple[str, str]]:
    """Return (file_part, anchor_part) for local links, or None for external links."""
    cleaned = raw_target.strip().strip("<>")
    if not cleaned:
        return None
    # Strip optional link title: path.md "title"
    if " " in cleaned and not cleaned.startswith("#"):
        cleaned = cleaned.split(" ", 1)[0]
    if cleaned.startswith(("http://", "https://", "mailto:", "tel:", "//")):
        return None
    if "#" in cleaned:
        path_part, anchor_part = cleaned.split("#", 1)
        return unquote(path_part), unquote(anchor_part)
    return unquote(cleaned), ""


def _strip_inline_code(text: str) -> str:
    """Remove inline code spans without hiding destinations of real links."""
    def in_link_label(start: int, content_end: int) -> bool:
        label_start = text.rfind("[", 0, start)
        if label_start == -1 or "]" in text[label_start + 1 : start]:
            return False
        label_end = text.find("]", content_end)
        return label_end != -1 and text[label_end + 1 : label_end + 2] == "("

    plain: list[str] = []
    index = 0
    while index < len(text):
        if text[index] == "`":
            end = index
            while end < len(text) and text[end] == "`":
                end += 1
            delimiter = text[index:end]
            closing = text.find(delimiter, end)
            if closing != -1:
                if in_link_label(index, closing):
                    plain.extend(text[end:closing].replace("[", " ").replace("]", " "))
                index = closing + len(delimiter)
                continue
        plain.append(text[index])
        index += 1
    return "".join(plain)


def check_tree(
    root: Path,
    *,
    check_anchors: bool = False,
    check_locale_consistency: bool = False,
) -> list[str]:
    """Return file-level errors for missing local link targets, anchors, or cross-locale drift."""
    errors: list[str] = []
    anchor_cache: dict[Path, set[str]] = {}
    md_files = _iter_markdown_files(root)

    def anchors_for(md_path: Path) -> set[str]:
        resolved = md_path.resolve()
        if resolved not in anchor_cache:
            anchor_cache[resolved] = kb_core.extract_anchors(resolved.read_text(encoding="utf-8"))
        return anchor_cache[resolved]

    for path in md_files:
        src_lang = kb_core.page_language(path)
        text = _strip_inline_code(kb_core.strip_fenced_code(path.read_text(encoding="utf-8")))
        for raw_label, raw_target in MARKDOWN_LINK_WITH_LABEL.findall(text):
            parsed = _parse_local_link(raw_target)
            if parsed is None:
                continue
            target_part, anchor_part = parsed
            if not target_part:
                if check_anchors and anchor_part:
                    if anchor_part.lower() not in anchors_for(path) and anchor_part not in anchors_for(path):
                        errors.append(f"{path}: missing same-page anchor #{anchor_part}")
                continue

            resolved = (path.parent / target_part).resolve()
            if not resolved.exists():
                errors.append(f"{path}: missing local link target {raw_target}")
                continue

            target_md: Optional[Path] = None
            if resolved.is_dir():
                readme = resolved / "README.md"
                if readme.exists():
                    target_md = readme
            elif resolved.suffix.lower() == ".md":
                target_md = resolved

            if check_anchors and anchor_part and target_md is not None:
                valid_anchors = anchors_for(target_md)
                if anchor_part not in valid_anchors and anchor_part.lower() not in valid_anchors:
                    errors.append(f"{path}: missing anchor #{anchor_part} in {target_part}")

            if check_locale_consistency and src_lang and target_md is not None:
                dst_lang = kb_core.page_language(target_md)
                if dst_lang and dst_lang != src_lang:
                    same_stem = target_md.parent == path.parent.resolve() and (
                        target_md.name[:-9] == path.name[:-9]
                    )
                    normalized_label = raw_label.strip().lower()
                    if not same_stem and normalized_label not in EXPLICIT_LOCALE_LABELS:
                        errors.append(
                            f"{path}: cross-locale link from {src_lang} page to {dst_lang} page ({raw_target})"
                        )

    return errors


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--no-anchors", action="store_true")
    parser.add_argument("--no-locale-check", action="store_true")
    args = parser.parse_args(argv)

    errors = check_tree(
        args.root,
        check_anchors=not args.no_anchors,
        check_locale_consistency=not args.no_locale_check,
    )
    if errors:
        print("\n".join(errors))
        return 1
    checked_count = len(_iter_markdown_files(args.root))
    print(f"Local Markdown link check passed: {checked_count} files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
