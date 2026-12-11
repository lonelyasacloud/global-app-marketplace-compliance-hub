#!/usr/bin/env python3
"""Validate bilingual topic pairs, KB metadata contract, GitHub navigation bars, and orphans.

This validator is intentionally conservative. It checks document hygiene,
traceability, and GitHub reading ergonomics — not legal correctness.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from pathlib import Path
import re
import sys
from typing import Any, Optional
from urllib.parse import parse_qsl, unquote, urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kb_core  # noqa: E402


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
REQUIRED = ("id", "platform", "language", "authority", "status")
TRACKING = ("kb_checked_at", "review_due", "regions", "topics")

KNOWN_AUTHORITIES = kb_core.KNOWN_AUTHORITIES
KNOWN_STATUSES = kb_core.KNOWN_STATUSES
KNOWN_PLATFORMS = kb_core.KNOWN_PLATFORMS
KNOWN_RISKS = kb_core.KNOWN_RISKS
KNOWN_COVERAGE_STATUSES = kb_core.KNOWN_COVERAGE_STATUSES
KNOWN_OWNERS = kb_core.KNOWN_OWNERS
LANGUAGE_SUFFIXES = kb_core.LANGUAGE_SUFFIXES

REPO_SELF_PREFIX = "https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub"
MARKDOWN_LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
GFM_SEPARATOR_CELL_RE = re.compile(r"^:?-{3,}:?$")


def _split_gfm_table_cells(line: str) -> list[str]:
    """Split a GFM table row while ignoring literal pipes in code or escapes."""
    cells: list[str] = []
    start = 0
    code_ticks = 0
    index = 0
    while index < len(line):
        char = line[index]
        if char == "`":
            end = index
            while end < len(line) and line[end] == "`":
                end += 1
            run_length = end - index
            if code_ticks == 0:
                code_ticks = run_length
            elif run_length == code_ticks:
                code_ticks = 0
            index = end
            continue
        if char == "|" and code_ticks == 0:
            backslashes = 0
            escape_index = index - 1
            while escape_index >= 0 and line[escape_index] == "\\":
                backslashes += 1
                escape_index -= 1
            if backslashes % 2 == 0:
                cells.append(line[start:index])
                start = index + 1
        index += 1
    cells.append(line[start:])
    if cells and not cells[0].strip():
        cells.pop(0)
    if cells and not cells[-1].strip():
        cells.pop()
    return cells


def _is_gfm_separator_row(line: str) -> bool:
    cells = _split_gfm_table_cells(line)
    return len(cells) >= 2 and all(GFM_SEPARATOR_CELL_RE.fullmatch(cell.strip()) for cell in cells)


def _validate_gfm_tables(path: Path, text: str) -> list[str]:
    """Check GFM table separator/data rows against each table header width."""
    _, body = kb_core.split_front_matter(text)
    clean_body = kb_core.strip_fenced_code(body)
    lines = clean_body.splitlines()
    errors: list[str] = []
    index = 0
    while index + 1 < len(lines):
        header_cells = _split_gfm_table_cells(lines[index])
        separator = lines[index + 1]
        if len(header_cells) < 2 or not _is_gfm_separator_row(separator):
            index += 1
            continue
        expected = len(header_cells)
        separator_count = len(_split_gfm_table_cells(separator))
        if separator_count != expected:
            errors.append(
                f"{path}: GFM table separator row at body line {index + 2} has "
                f"{separator_count} columns; expected {expected}"
            )
        row_index = index + 2
        while row_index < len(lines) and lines[row_index].strip() and "|" in lines[row_index]:
            actual = len(_split_gfm_table_cells(lines[row_index]))
            if actual != expected:
                errors.append(
                    f"{path}: GFM table data row at body line {row_index + 1} has "
                    f"{actual} columns; expected {expected}"
                )
            row_index += 1
        index = row_index
    return errors


def parse_front_matter(text: str) -> dict[str, str]:
    return kb_core.parse_front_matter_scalars(text)


def _is_chinese_primary_source_url(source_url: str) -> bool:
    """Reject only Chinese locale routes in the frontmatter primary source field."""
    if re.search(r"developer\.apple\.com/cn/", source_url, flags=re.IGNORECASE):
        return True
    try:
        query = parse_qsl(urlsplit(source_url).query, keep_blank_values=True)
    except ValueError:
        return False
    return any(key.lower() == "hl" and value.lower().startswith("zh") for key, value in query)


def _has_snapshot_package(text: str) -> bool:
    """Detect imported snapshot metadata in front matter or the generated audit block."""
    return bool(re.search(r"(?im)(?:^snapshot_package\s*:|`snapshot_package`\s*:)", text))


def validate_page(
    path: Path,
    language: str,
    *,
    strict_vocab: bool = False,
    check_navigation: bool = False,
) -> tuple[list[str], dict[str, Any]]:
    errors: list[str] = []
    text = path.read_text(encoding="utf-8")
    errors.extend(_validate_gfm_tables(path, text))
    structured = kb_core.parse_front_matter_structured(text)
    metadata = kb_core.parse_front_matter_scalars(text)

    missing = [f"{field}:" for field in REQUIRED if field not in structured]
    if missing:
        return [f"{path}: missing metadata {', '.join(missing)}"], structured

    declared_language = str(structured.get("language", ""))
    authority = str(structured.get("authority", ""))
    status = str(structured.get("status", ""))
    platform = str(structured.get("platform", ""))

    if declared_language != language:
        errors.append(
            f"{path}: language metadata {declared_language!r} does not match filename language {language!r}"
        )
    if authority not in KNOWN_AUTHORITIES:
        errors.append(
            f"{path}: unknown authority {authority!r}; expected one of {sorted(KNOWN_AUTHORITIES)}"
        )
    if status not in KNOWN_STATUSES:
        errors.append(
            f"{path}: unknown status {status!r}; expected one of {sorted(KNOWN_STATUSES)}"
        )
    if platform not in KNOWN_PLATFORMS:
        errors.append(
            f"{path}: unknown platform {platform!r}; expected one of {sorted(KNOWN_PLATFORMS)}"
        )

    missing_tracking = [f"{field}:" for field in TRACKING if field not in structured]
    if missing_tracking:
        errors.append(f"{path}: missing tracking metadata {', '.join(missing_tracking)}")

    source_url = str(structured.get("source_url", ""))
    if source_url and _is_chinese_primary_source_url(source_url):
        errors.append(
            f"{path}: primary source_url points to a Chinese-localized route; "
            "use an English official URL and keep the Chinese convenience URL in source_url_zh"
        )
    has_external_body_link = bool(
        re.search(r"\[[^\]]+\]\(https?://(?!github\.com/lonelyasacloud/global-app-marketplace-compliance-hub)", text)
    )
    if authority != "editorial":
        if not source_url and not re.search(r"\[[^\]]+\]\(https?://", text):
            errors.append(f"{path}: no front-matter or Markdown source link found")
        elif strict_vocab and source_url.startswith(REPO_SELF_PREFIX) and not has_external_body_link:
            errors.append(f"{path}: non-editorial page uses repository self-URL as its only source_url")

    checked_at = str(structured.get("kb_checked_at", ""))
    review_due = str(structured.get("review_due", ""))
    checked_date = kb_core.parse_iso_date(checked_at)
    review_date = kb_core.parse_iso_date(review_due)
    if checked_at and checked_date is None:
        errors.append(f"{path}: kb_checked_at is not an ISO date: {checked_at!r}")
    if review_due and review_date is None:
        errors.append(f"{path}: review_due is not an ISO date: {review_due!r}")
    if checked_date and review_date and review_date < checked_date:
        errors.append(f"{path}: review_due {review_due} is earlier than kb_checked_at {checked_at}")

    snapshot_checked_at = str(structured.get("snapshot_checked_at", ""))
    live_checked_at = str(structured.get("live_checked_at", ""))
    if _has_snapshot_package(text) and not snapshot_checked_at:
        errors.append(f"{path}: snapshot pages require snapshot_checked_at metadata")
    if snapshot_checked_at and kb_core.parse_iso_date(snapshot_checked_at) is None:
        errors.append(f"{path}: snapshot_checked_at is not an ISO date: {snapshot_checked_at!r}")
    if live_checked_at and kb_core.parse_iso_date(live_checked_at) is None:
        errors.append(f"{path}: live_checked_at is not an ISO date: {live_checked_at!r}")

    if status == "future-dated" and not structured.get("effective_date"):
        errors.append(
            f"{path}: future-dated status requires effective_date metadata or an explicit effective-date boundary"
        )

    if strict_vocab:
        risk = str(structured.get("risk", ""))
        coverage_status = str(structured.get("coverage_status", ""))
        owner = str(structured.get("owner", ""))
        if not risk or risk not in KNOWN_RISKS:
            errors.append(f"{path}: invalid or missing risk {risk!r}; expected one of {sorted(KNOWN_RISKS)}")
        if not coverage_status or coverage_status not in KNOWN_COVERAGE_STATUSES:
            errors.append(
                f"{path}: invalid or missing coverage_status {coverage_status!r}; "
                f"expected one of {sorted(KNOWN_COVERAGE_STATUSES)}"
            )
        if not owner or owner not in KNOWN_OWNERS:
            errors.append(f"{path}: invalid or missing owner {owner!r}; expected one of {sorted(KNOWN_OWNERS)}")

    if check_navigation:
        counterpart_name = (
            path.name[:-9] + ".en-US.md"
            if language == "zh-CN"
            else path.name[:-9] + ".zh-CN.md"
        )
        _, body = kb_core.split_front_matter(text)
        clean_body = kb_core.strip_fenced_code(body)
        local_targets = {
            unquote(raw.strip().strip("<>").split("#", 1)[0])
            for raw in MARKDOWN_LINK_RE.findall(clean_body)
            if raw.strip() and not raw.strip().startswith(("http://", "https://", "mailto:", "//", "#"))
        }
        resolved_names = {(path.parent / target).name for target in local_targets}
        if counterpart_name not in resolved_names:
            errors.append(f"{path}: missing in-page language switch link to {counterpart_name}")

    return errors, {
        "id": str(structured.get("id", "")),
        "platform": platform,
        "authority": authority,
        "status": status,
        "language": declared_language,
        "risk": str(structured.get("risk", "")),
        "owner": str(structured.get("owner", "")),
        "coverage_status": str(structured.get("coverage_status", "")),
        "regions": structured.get("regions", []),
        "snapshot_checked_at": snapshot_checked_at,
        "live_checked_at": live_checked_at,
    }


def _find_orphan_localized_pages(root: Path) -> list[str]:
    """Ensure every localized page in docs/ is reachable from root entry indexes."""
    all_localized = {
        path.resolve()
        for path in root.rglob("*.md")
        if kb_core.page_language(path) is not None
    }
    seeds = {
        (root / "README.zh-CN.md").resolve(),
        (root / "README.en-US.md").resolve(),
        (root / "README.md").resolve(),
    }
    referenced: set[Path] = {s for s in seeds if s in all_localized}
    for md_file in root.rglob("*.md"):
        _, body = kb_core.split_front_matter(md_file.read_text(encoding="utf-8"))
        clean_body = kb_core.strip_fenced_code(body)
        for raw_target in MARKDOWN_LINK_RE.findall(clean_body):
            target = raw_target.strip().strip("<>").split("#", 1)[0]
            if not target or target.startswith(("http://", "https://", "mailto:", "//")):
                continue
            resolved = (md_file.parent / unquote(target)).resolve()
            if resolved in all_localized:
                referenced.add(resolved)
    orphans = sorted(all_localized - referenced)
    return [f"{orphan}: orphan localized page (not linked from any index or document)" for orphan in orphans]


def validate_docs(
    root: Path,
    *,
    strict_vocab: bool = False,
    check_navigation: bool = False,
) -> list[str]:
    errors: list[str] = []
    zh: dict[str, Path] = {}
    en: dict[str, Path] = {}
    metadata: dict[str, dict[str, dict[str, Any]]] = {}
    ids_to_stems: dict[str, list[str]] = defaultdict(list)

    for path in sorted(root.rglob("*.md")):
        language = kb_core.page_language(path)
        if path.name.endswith(".zh-CN.md"):
            zh[path.relative_to(root).as_posix()[:-9]] = path
        if path.name.endswith(".en-US.md"):
            en[path.relative_to(root).as_posix()[:-9]] = path
        if language:
            page_errors, page_metadata = validate_page(
                path,
                language,
                strict_vocab=strict_vocab,
                check_navigation=check_navigation,
            )
            errors.extend(page_errors)
            stem = path.relative_to(root).as_posix()[:-9]
            metadata.setdefault(stem, {})[language] = page_metadata

    for stem in sorted(set(zh) ^ set(en)):
        errors.append(f"bilingual pair missing: {stem}")

    parity_fields = ("id", "platform", "authority", "status", "snapshot_checked_at", "live_checked_at")
    if strict_vocab:
        parity_fields = parity_fields + ("risk", "owner", "coverage_status", "regions")

    for stem in sorted(set(zh) & set(en)):
        pair = metadata.get(stem, {})
        english = pair.get("en-US", {})
        chinese = pair.get("zh-CN", {})
        topic_id = english.get("id") or chinese.get("id")
        if topic_id:
            ids_to_stems[str(topic_id)].append(stem)
        for field in parity_fields:
            if english.get(field) != chinese.get(field):
                errors.append(
                    f"{stem}: metadata mismatch for {field}: "
                    f"en-US={english.get(field)!r}, zh-CN={chinese.get(field)!r}"
                )

    for topic_id, stems in sorted(ids_to_stems.items()):
        if len(stems) > 1:
            errors.append(f"duplicate topic id {topic_id!r} shared by stems: {', '.join(stems)}")

    if check_navigation:
        errors.extend(_find_orphan_localized_pages(root))

    return errors


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--docs", type=Path, default=None)
    parser.add_argument("--no-strict-vocab", action="store_true")
    parser.add_argument("--no-navigation-check", action="store_true")
    args = parser.parse_args(argv)

    target_docs = args.docs if args.docs is not None else DOCS
    is_default_repo_docs = target_docs.resolve() == (ROOT / "docs").resolve()
    strict_vocab = is_default_repo_docs and not args.no_strict_vocab
    check_nav = is_default_repo_docs and not args.no_navigation_check

    errors = validate_docs(
        target_docs,
        strict_vocab=strict_vocab,
        check_navigation=check_nav,
    )

    if errors:
        print("\n".join(errors))
        return 1

    en = {path.relative_to(target_docs).as_posix()[:-9] for path in target_docs.rglob("*.en-US.md")}
    zh = {path.relative_to(target_docs).as_posix()[:-9] for path in target_docs.rglob("*.zh-CN.md")}
    print(
        f"KB validation passed: {len(en)} English pages, "
        f"{len(zh)} Chinese pages, {len(set(en) & set(zh))} pairs."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
