#!/usr/bin/env python3
"""Shared zero-dependency parser, vocabulary, and GitHub slug utilities for KB scripts."""

from __future__ import annotations

from datetime import date
from pathlib import Path
import re
from typing import Any, Optional


KNOWN_PLATFORMS = {"apple", "google-play", "shared", "regional", "operations"}
KNOWN_AUTHORITIES = {
    "normative",
    "operational",
    "implementation",
    "editorial",
    "regulatory",
    "historical",
    "implementation-note",
    "community",
}
KNOWN_STATUSES = {"current", "future-dated", "historical", "partial", "superseded"}
KNOWN_RISKS = {"high", "medium", "low"}
KNOWN_COVERAGE_STATUSES = {
    "detailed-summary",
    "partial-summary",
    "entry-map",
    "editorial-index",
    "governance-doc",
    "historical-record",
    "comparison-matrix",
}
KNOWN_OWNERS = {
    "platform-apple",
    "platform-google",
    "privacy",
    "payments",
    "regional",
    "trust-safety",
    "release",
    "operations",
    "docs-ops",
}

LANGUAGE_SUFFIXES = {
    ".zh-CN.md": "zh-CN",
    ".en-US.md": "en-US",
}

CANONICAL_FIELD_ORDER = (
    "id",
    "platform",
    "language",
    "authority",
    "status",
    "kb_checked_at",
    "snapshot_checked_at",
    "live_checked_at",
    "review_due",
    "effective_date",
    "regions",
    "topics",
    "source_url",
    "source_url_en",
    "source_url_zh",
    "source_url_google",
    "source_ids",
    "coverage_status",
    "risk",
    "owner",
)

FENCED_BLOCK_RE = re.compile(r"(?ms)^(`{3,}|~{3,}).*?^\1\s*$")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$", re.MULTILINE)
HTML_ANCHOR_RE = re.compile(r"""<a\s+[^>]*?(?:id|name)=["']([^"']+)["']""", re.IGNORECASE)
INLINE_LINK_RE = re.compile(r"\[([^\]]+)\]\([^)]+\)")


def page_language(path: Path) -> Optional[str]:
    for suffix, lang in LANGUAGE_SUFFIXES.items():
        if path.name.endswith(suffix):
            return lang
    return None


def page_stem(path: Path, root: Path) -> str:
    rel = path.relative_to(root).as_posix()
    for suffix in LANGUAGE_SUFFIXES:
        if rel.endswith(suffix):
            return rel[: -len(suffix)]
    return rel


def split_front_matter(text: str) -> tuple[str, str]:
    """Return (front_matter_without_delimiters, body_after_closing_delimiter)."""
    if not text.startswith("---\n"):
        return "", text
    end = text.find("\n---", 4)
    if end == -1:
        return "", text
    after = end + 4
    if after < len(text) and text[after] == "\n":
        after += 1
    return text[4:end], text[after:]


def _unquote(value: str) -> str:
    val = value.strip()
    if len(val) >= 2 and val[0] == val[-1] and val[0] in ("'", '"'):
        return val[1:-1].strip()
    return val


def _strip_comment(raw: str) -> str:
    in_quote: Optional[str] = None
    for idx, ch in enumerate(raw):
        if ch in ("'", '"'):
            if in_quote is None:
                in_quote = ch
            elif in_quote == ch:
                in_quote = None
        elif ch == "#" and in_quote is None and (idx == 0 or raw[idx - 1].isspace()):
            return raw[:idx].rstrip()
    return raw.strip()


def parse_front_matter_structured(text: str) -> dict[str, Any]:
    """Parse YAML front matter scalars and simple inline/block lists without external deps."""
    fm, _ = split_front_matter(text)
    if not fm:
        return {}
    result: dict[str, Any] = {}
    current_list_key: Optional[str] = None
    for raw_line in fm.splitlines():
        if not raw_line.strip() or raw_line.lstrip().startswith("#"):
            continue
        if current_list_key and re.match(r"^\s*-\s+", raw_line):
            item = _unquote(_strip_comment(re.sub(r"^\s*-\s+", "", raw_line)))
            result[current_list_key].append(item)
            continue
        current_list_key = None
        if ":" not in raw_line:
            continue
        key_part, val_part = raw_line.split(":", 1)
        key = key_part.strip()
        cleaned = _strip_comment(val_part)
        if not cleaned:
            result[key] = []
            current_list_key = key
        elif cleaned.startswith("[") and cleaned.endswith("]"):
            inner = cleaned[1:-1].strip()
            result[key] = [_unquote(part) for part in inner.split(",") if part.strip()] if inner else []
        else:
            result[key] = _unquote(cleaned)
    return result


def parse_front_matter_scalars(text: str) -> dict[str, str]:
    """Return stringified values for front-matter fields."""
    structured = parse_front_matter_structured(text)
    scalars: dict[str, str] = {}
    for key, val in structured.items():
        if isinstance(val, list):
            scalars[key] = "[" + ", ".join(val) + "]"
        else:
            scalars[key] = str(val)
    return scalars


def format_yaml_value(value: Any) -> str:
    if isinstance(value, list):
        return "[" + ", ".join(str(item) for item in value) + "]"
    text = str(value)
    if any(ch in text for ch in (": ", "#")) and not text.startswith(("http://", "https://")):
        return f'"{text}"'
    return text


def format_front_matter(data: dict[str, Any]) -> str:
    lines = ["---"]
    emitted: set[str] = set()
    for key in CANONICAL_FIELD_ORDER:
        if key in data and data[key] not in ("", None, []):
            lines.append(f"{key}: {format_yaml_value(data[key])}")
            emitted.add(key)
    for key, value in data.items():
        if key not in emitted and value not in ("", None, []):
            lines.append(f"{key}: {format_yaml_value(value)}")
    lines.append("---")
    return "\n".join(lines)


def parse_iso_date(value: str) -> Optional[date]:
    if not value:
        return None
    try:
        return date.fromisoformat(value)
    except (TypeError, ValueError):
        return None


def strip_fenced_code(text: str) -> str:
    return FENCED_BLOCK_RE.sub("", text)


def github_slug(heading_text: str) -> str:
    """Compute GitHub's GFM heading anchor slug."""
    cleaned = INLINE_LINK_RE.sub(r"\1", heading_text)
    cleaned = re.sub(r"<[^>]+>", "", cleaned)
    cleaned = cleaned.replace("`", "").strip().lower()
    slug_chars: list[str] = []
    for ch in cleaned:
        if ch.isalnum() or ch in ("-", "_"):
            slug_chars.append(ch)
        elif ch.isspace():
            slug_chars.append("-")
    return "".join(slug_chars)


def extract_anchors(markdown_text: str) -> set[str]:
    """Return all valid #anchor targets in a Markdown file (GFM headings + HTML anchors)."""
    _, body = split_front_matter(markdown_text)
    clean_body = strip_fenced_code(body)
    anchors: set[str] = set(HTML_ANCHOR_RE.findall(clean_body))
    seen_counts: dict[str, int] = {}
    for _, raw_heading in HEADING_RE.findall(clean_body):
        heading = re.sub(r"\s+#+\s*$", "", raw_heading)
        base = github_slug(heading)
        if not base:
            continue
        if base not in seen_counts:
            seen_counts[base] = 0
            anchors.add(base)
        else:
            seen_counts[base] += 1
            anchors.add(f"{base}-{seen_counts[base]}")
    return anchors
