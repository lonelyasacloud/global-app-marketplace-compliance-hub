#!/usr/bin/env python3
"""Validate bilingual topic pairs and basic KB metadata.

This validator is intentionally conservative. It checks document hygiene,
not legal correctness.
"""
from pathlib import Path
from datetime import date
import re
import sys
from typing import Optional

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
REQUIRED = ("id:", "platform:", "language:", "authority:", "status:")
TRACKING = ("kb_checked_at:", "review_due:", "regions:", "topics:")
KNOWN_AUTHORITIES = {"normative", "operational", "implementation", "editorial", "regulatory", "historical", "implementation-note", "community"}
KNOWN_STATUSES = {"current", "future-dated", "historical", "partial", "superseded"}
KNOWN_PLATFORMS = {"apple", "google-play", "shared", "regional", "operations"}
LANGUAGE_SUFFIXES = {
    ".zh-CN.md": "zh-CN",
    ".en-US.md": "en-US",
}


def front_matter(text: str) -> str:
    if not text.startswith("---\n"):
        return ""
    end = text.find("\n---", 4)
    return text[4:end] if end != -1 else ""


def scalar(fm: str, field: str) -> str:
    for line in fm.splitlines():
        if line.startswith(f"{field}:"):
            value = line.split(":", 1)[1].strip()
            return value.strip(chr(34) + chr(39))
    return ""


def parse_front_matter(text: str) -> dict[str, str]:
    """Return the scalar front-matter fields used by deterministic checks."""
    fm = front_matter(text)
    return {
        field[:-1]: scalar(fm, field[:-1])
        for field in REQUIRED + TRACKING + ("effective_date:", "source_url:", "source_ids:", "coverage_status:", "risk:", "owner:")
        if field in fm
    }


def _parse_date(value: str) -> Optional[date]:
    if not value:
        return None
    try:
        return date.fromisoformat(value)
    except ValueError:
        return None


def validate_page(path: Path, language: str) -> tuple[list[str], dict[str, str]]:
    errors = []
    text = path.read_text(encoding="utf-8")
    fm = front_matter(text)
    metadata = parse_front_matter(text)
    missing = [field for field in REQUIRED if field not in fm]
    if missing:
        return [f"{path}: missing metadata {', '.join(missing)}"], metadata

    declared_language = metadata.get("language", "")
    authority = metadata.get("authority", "")
    status = metadata.get("status", "")
    platform = metadata.get("platform", "")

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

    missing_tracking = [field for field in TRACKING if field not in fm]
    if missing_tracking:
        errors.append(f"{path}: missing tracking metadata {', '.join(missing_tracking)}")

    if not metadata.get("source_url") and not re.search(r"\[[^\]]+\]\(https?://", text):
        errors.append(f"{path}: no front-matter or Markdown source link found")

    checked_at = metadata.get("kb_checked_at", "")
    review_due = metadata.get("review_due", "")
    checked_date = _parse_date(checked_at)
    review_date = _parse_date(review_due)
    if checked_at and checked_date is None:
        errors.append(f"{path}: kb_checked_at is not an ISO date: {checked_at!r}")
    if review_due and review_date is None:
        errors.append(f"{path}: review_due is not an ISO date: {review_due!r}")
    if checked_date and review_date and review_date < checked_date:
        errors.append(f"{path}: review_due {review_due} is earlier than kb_checked_at {checked_at}")

    if status == "future-dated" and not metadata.get("effective_date"):
        errors.append(
            f"{path}: future-dated status requires effective_date metadata or an explicit effective-date boundary"
        )

    return errors, {
        "id": metadata.get("id", ""),
        "platform": platform,
        "authority": authority,
        "status": status,
        "language": declared_language,
    }


def validate_docs(root: Path) -> list[str]:
    errors = []
    zh = {}
    en = {}
    metadata = {}
    for path in sorted(root.rglob("*.md")):
        language = next(
            (value for suffix, value in LANGUAGE_SUFFIXES.items() if path.name.endswith(suffix)),
            None,
        )
        if path.name.endswith(".zh-CN.md"):
            zh[path.relative_to(root).as_posix()[:-9]] = path
        if path.name.endswith(".en-US.md"):
            en[path.relative_to(root).as_posix()[:-9]] = path
        if language:
            page_errors, page_metadata = validate_page(path, language)
            errors.extend(page_errors)
            stem = path.relative_to(root).as_posix()[:-9]
            metadata.setdefault(stem, {})[language] = page_metadata

    for stem in sorted(set(zh) ^ set(en)):
        errors.append(f"bilingual pair missing: {stem}")

    for stem in sorted(set(zh) & set(en)):
        pair = metadata.get(stem, {})
        english = pair.get("en-US", {})
        chinese = pair.get("zh-CN", {})
        for field in ("id", "platform", "authority", "status"):
            if english.get(field) != chinese.get(field):
                errors.append(
                    f"{stem}: metadata mismatch for {field}: "
                    f"en-US={english.get(field)!r}, zh-CN={chinese.get(field)!r}"
                )

    return errors


def main() -> int:
    errors = validate_docs(DOCS)

    if errors:
        print("\n".join(errors))
        return 1

    en = {path.relative_to(DOCS).as_posix()[:-9] for path in DOCS.rglob("*.en-US.md")}
    zh = {path.relative_to(DOCS).as_posix()[:-9] for path in DOCS.rglob("*.zh-CN.md")}
    print(
        f"KB validation passed: {len(en)} English pages, "
        f"{len(zh)} Chinese pages, {len(set(en) & set(zh))} pairs."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
