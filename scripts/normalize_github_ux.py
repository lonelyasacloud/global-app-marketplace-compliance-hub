#!/usr/bin/env python3
"""Idempotently normalize all localized KB pages for native GitHub web reading."""

from __future__ import annotations

import argparse
import os
from pathlib import Path
import re
import sys
from typing import Any, Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))
import backfill_metadata  # noqa: E402
import kb_core  # noqa: E402


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"

KEEP_FRONT_MATTER_KEYS = {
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
}

AUTHORITY_LABEL_ZH = {
    "normative": "官方强制规则",
    "operational": "官方操作指南",
    "regulatory": "法规与监管来源",
    "implementation-note": "工程实现参考",
    "implementation": "工程实现参考",
    "community": "社区个案记录（非官方政策）",
    "historical": "历史归档记录",
    "editorial": "编辑导航与索引",
}

AUTHORITY_LABEL_EN = {
    "normative": "Official normative rule",
    "operational": "Official operational guidance",
    "regulatory": "Regulatory / legal source",
    "implementation-note": "Technical implementation note",
    "implementation": "Technical implementation note",
    "community": "Community record (non-official)",
    "historical": "Historical archive",
    "editorial": "Editorial index",
}

NAV_BLOCK_RE = re.compile(r"<!-- kb-nav-start -->.*?<!-- kb-nav-end -->\n*", re.DOTALL)
ALERT_BLOCK_RE = re.compile(r"<!-- kb-alert-start -->.*?<!-- kb-alert-end -->\n*", re.DOTALL)
IMPORT_NOTE_RE = re.compile(
    r"(?m)^>\s*\*\*(?:Import note|导入说明)[^\n]*(?:\n>[^\n]*)*\n+"
)
DESCENDANT_SECTION_RE = re.compile(
    r"(?ms)^## (Direct body links and descendants|正文直链与后代核验)\n+(.*?)(?=^## |\Z)"
)


def _rel_link(from_dir: Path, target: Path) -> str:
    return os.path.relpath(target, start=from_dir).replace(os.sep, "/")


def _normalize_google_source_url_zh(url: str) -> str:
    """Use Google's readable Simplified Chinese locale only on the convenience field."""
    if not re.match(r"^https?://support\.google\.com/", url, flags=re.IGNORECASE):
        return url
    return re.sub(r"([?&]hl=)zh-cn(?=(&|#|$))", r"\1zh-Hans", url, flags=re.IGNORECASE)


def _section_map_for(path: Path, docs_root: Path, lang: str) -> tuple[str, Path]:
    rel = path.relative_to(docs_root).as_posix()
    mapping = [
        ("apple-app-store/", ("Apple 平台地图" if lang == "zh-CN" else "Apple App Store Map"), docs_root / f"apple-app-store/README.{lang}.md"),
        ("google-play/", ("Google Play 专题地图" if lang == "zh-CN" else "Google Play Map"), docs_root / f"google-play/README.{lang}.md"),
        ("regions/", ("地区合规地图" if lang == "zh-CN" else "Regional Map"), docs_root / f"regions/README.{lang}.md"),
        ("shared/", ("共性合规控制" if lang == "zh-CN" else "Shared Controls"), docs_root / f"shared/README.{lang}.md"),
    ]
    for prefix, label, target in mapping:
        if rel.startswith(prefix) and path.resolve() != target.resolve():
            return label, target
    docs_home = docs_root / f"README.{lang}.md"
    return ("文档目录" if lang == "zh-CN" else "Docs Index"), docs_home


def _build_nav_bar(path: Path, docs_root: Path, repo_root: Path, lang: str) -> str:
    other_lang = "en-US" if lang == "zh-CN" else "zh-CN"
    other_label = "English" if lang == "zh-CN" else "简体中文"
    sibling_name = path.name[:-9] + f".{other_lang}.md"

    links: list[str] = []
    sec_label, sec_target = _section_map_for(path, docs_root, lang)
    if sec_target.resolve() != path.resolve():
        links.append(f"[{sec_label}]({_rel_link(path.parent, sec_target)})")

    kb_map = docs_root / f"navigation/knowledge-base-map.{lang}.md"
    if kb_map.resolve() != path.resolve():
        map_label = "知识库总导航" if lang == "zh-CN" else "Knowledge-Base Map"
        links.append(f"[{map_label}]({_rel_link(path.parent, kb_map)})")

    repo_home = repo_root / f"README.{lang}.md"
    home_label = "仓库首页" if lang == "zh-CN" else "Repo Home"
    links.append(f"[{home_label}]({_rel_link(path.parent, repo_home)})")

    nav_sep = " · "
    if lang == "zh-CN":
        line = f"🌐 **语言 / Language：** [{other_label}]({sibling_name}) · 📍 **导航：** {nav_sep.join(links)}"
    else:
        line = f"🌐 **Language:** [{other_label}]({sibling_name}) · 📍 **Navigate:** {nav_sep.join(links)}"
    return f"<!-- kb-nav-start -->\n{line}\n<!-- kb-nav-end -->"


def _build_alert_banner(fields: dict[str, Any], lang: str) -> str:
    authority = str(fields.get("authority", ""))
    if authority == "editorial":
        return ""

    status = str(fields.get("status", "current"))
    checked = str(fields.get("kb_checked_at", ""))
    snapshot_checked = str(fields.get("snapshot_checked_at", ""))
    live_checked = str(fields.get("live_checked_at", ""))
    due = str(fields.get("review_due", ""))
    eff = str(fields.get("effective_date", ""))
    src = str(fields.get("source_url", ""))
    src_en = str(fields.get("source_url_en", ""))
    src_zh = str(fields.get("source_url_zh", ""))

    if authority == "community":
        alert_kind = "CAUTION"
    elif status in ("future-dated", "historical", "superseded"):
        alert_kind = "WARNING"
    else:
        alert_kind = "NOTE"

    src_links: list[str] = []
    if lang == "zh-CN":
        if src:
            src_links.append(f"[主来源]({src})")
        if src_en and src_en != src:
            src_links.append(f"[英文原文]({src_en})")
        if src_zh and src_zh != src:
            src_links.append(f"[中文官方页]({src_zh})")
        auth_desc = AUTHORITY_LABEL_ZH.get(authority, authority)
        if snapshot_checked:
            meta_parts = [
                f"**证据等级：** `{authority}`（{auth_desc}）",
                f"**状态：** `{status}`",
                f"**仓库更新 / Hub updated：** `{checked}`",
                f"**快照核对 / Snapshot checked：** `{snapshot_checked}`",
            ]
            if live_checked:
                meta_parts.append(f"**实时核查 / Live checked：** `{live_checked}`")
        else:
            meta_parts = [
                f"**证据等级：** `{authority}`（{auth_desc}）",
                f"**状态：** `{status}`",
                f"**核查日：** `{checked}`",
                f"**下次复核：** `{due}`",
            ]
        if snapshot_checked:
            meta_parts.append(f"**下次复核：** `{due}`")
        if eff and eff != "current-policy":
            meta_parts.append(f"**生效日：** `{eff}`")
        if src_links:
            meta_parts.append(f"**官方入口：** {' · '.join(src_links)}")

        if status == "future-dated":
            note_line = "> 本页包含**尚未全面生效的政策预告/迁移期限**，请勿直接混同为当前已生效强制要求；发版前请核对实时官方原文。"
        elif status == "historical":
            note_line = "> 本页为**历史归档/已退役项目记录**，仅供变更追溯，不作为现行上架强制规则。"
        elif authority == "community":
            note_line = "> 本页包含**从业者/社区个案经验**，仅用于排查参考，不代表 Apple 或 Google 官方政策或豁免承诺。"
        elif snapshot_checked:
            note_line = (
                "> 本页基于历史快照导入；**仓库更新 / Hub updated** 不等于整页实时官方页面重核。"
                " 发布决策前请重新核对实时官方原文。"
            )
        else:
            note_line = "> 本页为原创合规摘要与执行核对清单，英文官方页面与当前开发者协议是效力基准；发布决策前请重新核对实时原文。"
    else:
        if src:
            src_links.append(f"[Primary Source]({src})")
        if src_en and src_en != src:
            src_links.append(f"[English Official]({src_en})")
        if src_zh and src_zh != src:
            src_links.append(f"[Simplified Chinese]({src_zh})")
        auth_desc = AUTHORITY_LABEL_EN.get(authority, authority)
        if snapshot_checked:
            meta_parts = [
                f"**Authority:** `{authority}` ({auth_desc})",
                f"**Status:** `{status}`",
                f"**Hub updated:** `{checked}`",
                f"**Snapshot checked:** `{snapshot_checked}`",
            ]
            if live_checked:
                meta_parts.append(f"**Live checked:** `{live_checked}`")
        else:
            meta_parts = [
                f"**Authority:** `{authority}` ({auth_desc})",
                f"**Status:** `{status}`",
                f"**Checked:** `{checked}`",
                f"**Review due:** `{due}`",
            ]
        if snapshot_checked:
            meta_parts.append(f"**Review due:** `{due}`")
        if eff and eff != "current-policy":
            meta_parts.append(f"**Effective:** `{eff}`")
        if src_links:
            meta_parts.append(f"**Official source:** {' · '.join(src_links)}")

        if status == "future-dated":
            note_line = "> This page documents **upcoming or preview requirements**—keep future effective dates separate from current enforcement and verify the live official source before release."
        elif status == "historical":
            note_line = "> This page is a **historical archive / retired program record** retained for audit history, not a current store requirement."
        elif authority == "community":
            note_line = "> This page records **practitioner/community evidence** for test discovery only; it is not official Apple or Google policy."
        elif snapshot_checked:
            note_line = (
                "> This page is imported from a historical snapshot; **Hub updated** does not mean the full live official page was reread. "
                "Re-verify the live official source before making a release decision."
            )
        else:
            note_line = "> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision."

    return (
        f"<!-- kb-alert-start -->\n"
        f"> [!{alert_kind}]\n"
        f"> {' · '.join(meta_parts)}\n"
        f"{note_line}\n"
        f"<!-- kb-alert-end -->"
    )


def _rewrite_snapshot_import_note(text: str, lang: str) -> str:
    """Make an imported note distinguish the snapshot date from the Hub update date."""
    if lang == "zh-CN":
        replacements = {
            "`kb_checked_at` 使用快照源文件记录的核对日；本次导入没有重新打开线上官方页面。":
                "`snapshot_checked_at` 记录快照源文件的核对日；`kb_checked_at` 表示仓库更新 / Hub updated，不代表本次完成整页线上重核；本次导入没有重新打开线上官方页面。",
            "`kb_checked_at` 是快照源文件记录的核对日；本次导入没有重新打开线上官方页面。":
                "`snapshot_checked_at` 记录快照源文件的核对日；`kb_checked_at` 表示仓库更新 / Hub updated，不代表本次完成整页线上重核；本次导入没有重新打开线上官方页面。",
            "`kb_checked_at` 使用 YAML 记录的核对日；本次导入没有重新打开线上官方页面。":
                "`snapshot_checked_at` 记录快照 YAML 的核对日；`kb_checked_at` 表示仓库更新 / Hub updated，不代表本次完成整页线上重核；本次导入没有重新打开线上官方页面。",
        }
    else:
        replacements = {
            "`kb_checked_at` is the review date recorded in the snapshot source file; this import did not re-open the live official pages.":
                "`snapshot_checked_at` records the review date from the imported snapshot; `kb_checked_at` is the repository update / Hub updated date, not a full live reread; this import did not re-open the live official pages.",
            "`kb_checked_at` uses the YAML review date; this import did not re-open the live official pages.":
                "`snapshot_checked_at` records the review date from the imported snapshot YAML; `kb_checked_at` is the repository update / Hub updated date, not a full live reread; this import did not re-open the live official pages.",
        }
    for old, new in replacements.items():
        text = text.replace(old, new)
    if lang == "zh-CN":
        text = text.replace(
            "知识库核查日 `kb_checked_at` 使用快照核对日",
            "快照核对日 `snapshot_checked_at`",
        )
        text = re.sub(
            r"`kb_checked_at`[^。\n]*(?:快照|YAML|包)[^。\n]*。",
            "`snapshot_checked_at` 记录导入快照的核对日；`kb_checked_at` 表示仓库更新 / Hub updated。",
            text,
        )
    else:
        text = re.sub(
            r"`kb_checked_at`[^.\n]*(?:snapshot|YAML)[^.\n]*\.",
            "`snapshot_checked_at` records the imported snapshot review date; `kb_checked_at` is the repository update / Hub updated date, not a full live reread.",
            text,
            flags=re.IGNORECASE,
        )
    return text


def _build_snapshot_audit_note(fields: dict[str, Any], lang: str) -> str:
    """Return one explicit audit note for pages imported from a historical snapshot."""
    snapshot_checked = str(fields.get("snapshot_checked_at", ""))
    live_checked = str(fields.get("live_checked_at", ""))
    if lang == "zh-CN":
        if live_checked:
            return (
                f"> **日期轨道说明。** `snapshot_checked_at` 为导入快照核对日 `{snapshot_checked}`；"
                f"`kb_checked_at` 为仓库更新 / Hub updated 日期；完整实时官方页面复核记录为 `live_checked_at` `{live_checked}`。"
            )
        return (
            f"> **日期轨道说明。** `snapshot_checked_at` 为导入快照核对日 `{snapshot_checked}`；"
            "`kb_checked_at` 为仓库更新 / Hub updated 日期，不表示本次完成整页线上重核；"
            "本页未记录 `live_checked_at`，因为本次导入没有重新打开线上官方页面。"
        )
    if live_checked:
        return (
            f"> **Date-track note.** `snapshot_checked_at` is the imported snapshot review date `{snapshot_checked}`; "
            f"`kb_checked_at` is the repository update / Hub updated date; the complete live reread is recorded as `live_checked_at` `{live_checked}`."
        )
    return (
        f"> **Date-track note.** `snapshot_checked_at` is the imported snapshot review date `{snapshot_checked}`; "
        "`kb_checked_at` is the repository update / Hub updated date, not a full live reread; "
        "this page has no `live_checked_at` because this import did not reopen the live official pages."
    )


def normalize_page_text(
    text: str,
    path: Path,
    *,
    docs_root: Path = DOCS,
    repo_root: Path = ROOT,
) -> str:
    fm_raw, body = kb_core.split_front_matter(text)
    if not fm_raw:
        return text

    fields = kb_core.parse_front_matter_structured(text)
    lang = str(fields.get("language", kb_core.page_language(path) or "en-US"))
    authority = str(fields.get("authority", ""))
    topic_id = str(fields.get("id", ""))

    # 1. Normalize coverage_status & editorial source_url
    raw_cov = str(fields.get("coverage_status", ""))
    if raw_cov in backfill_metadata.COVERAGE_NORMALIZATION:
        fields["coverage_status"] = backfill_metadata.COVERAGE_NORMALIZATION[raw_cov]
    elif not raw_cov:
        fields["coverage_status"] = "editorial-index" if authority == "editorial" else "detailed-summary"

    if authority == "editorial":
        src_val = str(fields.get("source_url", ""))
        if src_val.startswith("https://github.com/lonelyasacloud/") or topic_id in {
            "navigation.knowledge-base-map",
            "navigation.operations-rejection-appeals",
        }:
            fields.pop("source_url", None)

    if topic_id == "operations.pre-submission.quick-check":
        fields["owner"] = "release"
        fields["risk"] = "high"

    if "source_url_zh" in fields:
        fields["source_url_zh"] = _normalize_google_source_url_zh(str(fields["source_url_zh"]))

    # 2. Separate extra front-matter crawl metadata so top YAML stays sleek on GitHub
    extra_meta_lines: list[str] = []
    clean_fields: dict[str, Any] = {}
    for key, val in fields.items():
        if key in KEEP_FRONT_MATTER_KEYS:
            clean_fields[key] = val
        elif val not in ("", None, []):
            val_str = str(val)
            if val_str.startswith(("http://", "https://")):
                extra_meta_lines.append(f"- `{key}`: [{val_str}]({val_str})")
            else:
                extra_meta_lines.append(f"- `{key}`: {val_str}")

    # 3. Clean body: strip prior generated nav/alert blocks so run is idempotent
    body = NAV_BLOCK_RE.sub("", body)
    body = ALERT_BLOCK_RE.sub("", body)

    # Extract existing audit block if re-running so we preserve earlier extracted notes
    existing_audit_inner = ""
    audit_re = re.compile(r"\n*<!-- kb-audit-start -->\n<details>\n<summary>[^\n]+</summary>\n+(.*?)\n</details>\n<!-- kb-audit-end -->\s*$", re.DOTALL)
    audit_match = audit_re.search(body)
    if audit_match:
        existing_audit_inner = audit_match.group(1).strip()
        body = body[: audit_match.start()].rstrip() + "\n"

    # Extract top Import note / 导入说明 (only before first H2 heading)
    first_h2 = body.find("\n## ")
    head_slice = body[:first_h2] if first_h2 != -1 else body
    tail_slice = body[first_h2:] if first_h2 != -1 else ""

    extracted_import = ""
    imp_match = IMPORT_NOTE_RE.search(head_slice)
    if imp_match:
        extracted_import = imp_match.group(0).strip()
        head_slice = head_slice[: imp_match.start()] + head_slice[imp_match.end() :]

    if clean_fields.get("snapshot_checked_at"):
        existing_audit_inner = _rewrite_snapshot_import_note(existing_audit_inner, lang)
        extracted_import = _rewrite_snapshot_import_note(extracted_import, lang)

    # Remove legacy standalone single-line switcher immediately after H1 if present
    head_slice = re.sub(
        r"(?m)^(#\s+.+\n+)\[(?:English|简体中文)[^\]]*\]\([^)]+\)\s*\n+",
        r"\1",
        head_slice,
        count=1,
    )

    body = _rewrite_snapshot_import_note(head_slice + tail_slice, lang) if clean_fields.get("snapshot_checked_at") else head_slice + tail_slice

    # 4. Fold huge descendant link-audit section into <details> if not already folded
    def _wrap_descendant_section(match: re.Match[str]) -> str:
        heading = match.group(1).strip()
        content = match.group(2).strip()
        if content.startswith("<details>"):
            return match.group(0)
        summary = (
            "🔗 点击展开正文直链与后代核验明细（Direct Link & Descendant Audit）"
            if lang == "zh-CN"
            else "🔗 Click to expand direct body links & descendant audit table"
        )
        return f"## {heading}\n\n<details>\n<summary>{summary}</summary>\n\n{content}\n\n</details>\n\n"

    body = DESCENDANT_SECTION_RE.sub(_wrap_descendant_section, body)

    # 5. Inject Nav bar and Alert banner right after H1
    nav_block = _build_nav_bar(path, docs_root, repo_root, lang)
    alert_block = _build_alert_banner(clean_fields, lang)
    injected = nav_block + ("\n\n" + alert_block if alert_block else "")

    h1_match = re.search(r"(?m)^#\s+.+$", body)
    if h1_match:
        insert_pos = h1_match.end()
        rest = body[insert_pos:].lstrip("\n")
        body = body[:insert_pos] + "\n\n" + injected + "\n\n" + rest
    else:
        body = injected + "\n\n" + body.lstrip("\n")

    # 6. Append bottom collapsible Snapshot & Audit Metadata block if needed
    audit_parts: list[str] = []
    if existing_audit_inner:
        audit_parts.append(existing_audit_inner)
    if extracted_import and extracted_import not in existing_audit_inner:
        audit_parts.append(extracted_import)
    if extra_meta_lines:
        new_lines = [line for line in extra_meta_lines if line not in existing_audit_inner]
        if new_lines:
            header = "**附加快照与子链接元数据：**" if lang == "zh-CN" else "**Additional snapshot & sub-source metadata:**"
            audit_parts.append(header + "\n\n" + "\n".join(new_lines))

    if clean_fields.get("snapshot_checked_at"):
        snapshot_note = _build_snapshot_audit_note(clean_fields, lang)
        audit_text = "\n\n".join(audit_parts)
        if "**日期轨道说明。**" not in audit_text and "**Date-track note.**" not in audit_text:
            audit_parts.append(snapshot_note)

    body = body.rstrip() + "\n"
    if audit_parts:
        summary_title = (
            "📋 查看来源快照、批次说明与附加元数据（点击展开）"
            if lang == "zh-CN"
            else "📋 View source snapshot, import batch notes & additional metadata (Click to expand)"
        )
        joined_audit = "\n\n".join(audit_parts)
        body += (
            f"\n<!-- kb-audit-start -->\n"
            f"<details>\n"
            f"<summary>{summary_title}</summary>\n\n"
            f"{joined_audit}\n\n"
            f"</details>\n"
            f"<!-- kb-audit-end -->\n"
        )

    return kb_core.format_front_matter(clean_fields) + "\n\n" + body.lstrip("\n")


def normalize_tree(docs_root: Path = DOCS, repo_root: Path = ROOT, *, dry_run: bool = False) -> list[Path]:
    changed: list[Path] = []
    for path in sorted(docs_root.rglob("*.md")):
        if kb_core.page_language(path) is None:
            continue
        original = path.read_text(encoding="utf-8")
        updated = normalize_page_text(original, path, docs_root=docs_root, repo_root=repo_root)
        if updated != original:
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

    changed = normalize_tree(args.docs, args.repo_root, dry_run=args.dry_run)
    verb = "would normalize" if args.dry_run else "normalized"
    print(f"GitHub UX normalization {verb} {len(changed)} localized pages.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
