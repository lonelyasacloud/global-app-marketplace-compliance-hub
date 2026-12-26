#!/usr/bin/env python3
"""Validate and render the structured bilingual Store Compliance Calendar."""

from __future__ import annotations

import argparse
from datetime import date
import json
from pathlib import Path
import os
import re
import sys
from typing import Any, Iterable, Optional


SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = SCRIPT_DIR.parent
sys.path.insert(0, str(SCRIPT_DIR))
import normalize_github_ux  # noqa: E402


DEFAULT_EVENTS = Path("data/calendar/events.json")
DEFAULT_DOCS = Path("docs")
DEFAULT_HTML = Path("calendar/index.html")
CALENDAR_README = Path("calendar/README.md")
DATA_CALENDAR_README = Path("data/calendar/README.md")
CALENDAR_DIR = Path("operations/deadlines")
PAGES_URL = "https://lonelyasacloud.github.io/global-app-marketplace-compliance-hub/"
REPO_BLOB_BASE = "https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub/blob/main"
REPO_HOME = "https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub"
OUTPUT_NAMES = {
    "zh-CN": "README.zh-CN.md",
    "en-US": "README.en-US.md",
}
DAY_STATUSES = {"upcoming", "recently-passed"}
ALLOWED_PLATFORMS = {"apple", "google-play"}
PRECISIONS = {"day", "month", "window"}

FIELD_PLAYBOOKS = [
    {
        "title_zh": "Apple 年龄分级新问卷",
        "title_en": "Apple age-rating questionnaire",
        "summary_zh": "把官方年龄分级事实拆成适用性判断、负责人和最小关单证据。",
        "summary_en": "Translate the official age-rating update into scope, ownership, and minimum close-out proof.",
        "stem": "docs/operations/field-playbooks/apple-age-rating-2027-playbook",
    },
    {
        "title_zh": "Apple 中国大陆 AIGC 与合规声明",
        "title_en": "Apple China mainland AIGC and compliance declarations",
        "summary_zh": "围绕中国大陆 App Compliance 申报建立事实、分流与验证证据链。",
        "summary_en": "Build a fact, triage, and verification evidence chain for China mainland App Compliance declarations.",
        "stem": "docs/operations/field-playbooks/apple-cn-aigc-compliance-playbook",
    },
    {
        "title_zh": "Apple 订阅留存消息",
        "title_en": "Apple subscription retention messaging",
        "summary_zh": "将订阅取消流程中的留存消息拆成产品、服务端和回退路径检查。",
        "summary_en": "Review subscription retention messaging across product, server, and fallback paths.",
        "stem": "docs/operations/field-playbooks/apple-retention-messaging-playbook",
    },
    {
        "title_zh": "Apple 动态功能与审核一致性 A/B",
        "title_en": "Apple dynamic-feature and review-parity A/B governance",
        "summary_zh": "用审核时版本与实际用户体验的证据对照，治理远程配置与实验差异。",
        "summary_en": "Govern remote configuration and experiment drift with evidence comparing review-time and live experiences.",
        "stem": "docs/operations/field-playbooks/apple-oct-2026-ab-governance-playbook",
    },
    {
        "title_zh": "Google Play 自适应质量与 API 37",
        "title_en": "Google Play adaptive quality and API 37",
        "summary_zh": "把普通应用与游戏折叠屏、截图、Tier 3 和 API 37 轨道拆开验证。",
        "summary_en": "Separate General Apps and Games tracks for foldables, screenshots, Tier 3, and API 37 verification.",
        "stem": "docs/operations/field-playbooks/google-play-adaptive-foldables-api37-playbook",
    },
]


def calendar_counts(payload: dict[str, Any]) -> dict[str, int]:
    """Return card and public field-playbook counts from the structured data."""
    events = payload.get("events", [])
    precision_counts = {
        precision: sum(event.get("precision") == precision for event in events)
        for precision in PRECISIONS
    }
    return {
        "total": len(events),
        "day": precision_counts["day"],
        "month": precision_counts["month"],
        "window": precision_counts["window"],
        "playbooks": len(FIELD_PLAYBOOKS),
    }


def _replace_readme_line(text: str, pattern: str, replacement: str, path: Path) -> str:
    updated, replacements = re.subn(pattern, replacement, text, count=1, flags=re.MULTILINE)
    if replacements != 1:
        raise ValueError(f"{path}: expected one generated count line matching {pattern!r}")
    return updated


def _render_calendar_readme(text: str, counts: dict[str, int], path: Path) -> str:
    total = counts["total"]
    day = counts["day"]
    month = counts["month"]
    window = counts["window"]
    playbooks = counts["playbooks"]
    text = _replace_readme_line(
        text,
        r"^`calendar/index\.html` embeds the validated .*?$",
        f"`calendar/index.html` embeds the validated {total}-card dataset and {playbooks} public Field Playbook descriptors ({day} exact-day, {month} month-window, and {window} seasonal/TBD/trigger-based watchlist cards), so it works on GitHub Pages and offline via `file://` without a CDN or build step. The `deploy-calendar-pages.yml` workflow publishes only the calendar HTML and public calendar JSON.",
        path,
    )
    return _replace_readme_line(
        text,
        r"^`index\.html` 是由 .*?$",
        f"`index.html` 是由 [`data/calendar/events.json`](../data/calendar/events.json) 经 `python3 scripts/sync_calendar.py` 确定性生成的双语单文件月历；它内嵌 {total} 张排期卡与 {playbooks} 篇公开实战手册元数据（其中 {day} 张具体日、{month} 张月份窗口、{window} 张待定/触发型观察卡），在 GitHub Pages 和本地 `file://` 下均无需外部 CDN 或构建步骤。`deploy-calendar-pages.yml` 只部署公开日历 HTML 与 JSON。",
        path,
    )


def _render_data_calendar_readme(text: str, counts: dict[str, int], path: Path) -> str:
    total = counts["total"]
    day = counts["day"]
    month = counts["month"]
    window = counts["window"]
    text = _replace_readme_line(
        text,
        r"^`events\.json` 是商店合规日历的单一结构化来源。.*?$",
        f"`events.json` 是商店合规日历的单一结构化来源。当前包含 {total} 张纯 Apple App Store / Google Play 官方节点卡：{day} 张具体日、{month} 张月份窗口、{window} 张待定/触发型观察卡。它同时供双语 Markdown 日历与 GitHub Pages 月历使用，并保留稳定的 `event_id`、来源、政策专题和实战手册映射。",
        path,
    )
    text = _replace_readme_line(
        text,
        r"^`events\.json` is the single structured source .*?$",
        f"`events.json` is the single structured source for the Store Compliance Calendar. It currently contains {total} pure Apple App Store / Google Play official milestone cards: {day} exact-day, {month} month-window, and {window} seasonal/TBD/trigger-based watchlist cards. It feeds both the bilingual Markdown calendar and the GitHub Pages calendar while preserving stable `event_id`, source, policy-topic, and field-playbook mappings.",
        path,
    )
    text = _replace_readme_line(
        text,
        r"^- `events`: .*?$",
        f"- `events`: {total} 张独立排期卡数组；`platform` 仅允许 `apple` 或 `google-play`，每张卡必须有全局唯一、不可变的 `event_id`、状态、双语事项、已有 `kb_topic_stem` 与至少一个 Apple/Google 官方来源。",
        path,
    )
    return _replace_readme_line(
        text,
        r"^- `events`: .*?atomic work-item cards;.*?$",
        f"- `events`: {total} atomic work-item cards; `platform` is restricted to `apple` or `google-play`, and every card has a globally unique immutable `event_id`, status, bilingual descriptions, an existing `kb_topic_stem`, and at least one Apple/Google official source.",
        path,
    )


def _iso_date(value: Any, field: str) -> date:
    if not isinstance(value, str):
        raise ValueError(f"{field} must be an ISO YYYY-MM-DD string")
    try:
        return date.fromisoformat(value)
    except ValueError as exc:
        raise ValueError(f"{field} must be an ISO YYYY-MM-DD string: {value}") from exc


def _month(value: Any, field: str = "month") -> str:
    if not isinstance(value, str) or len(value) != 7 or value[4] != "-":
        raise ValueError(f"{field} must use YYYY-MM format")
    try:
        date.fromisoformat(value + "-01")
    except ValueError as exc:
        raise ValueError(f"{field} must use YYYY-MM format: {value}") from exc
    return value


def validate_events(payload: dict[str, Any]) -> None:
    """Validate the calendar schema and precision invariants."""
    if not isinstance(payload, dict):
        raise ValueError("calendar payload must be an object")
    if payload.get("schema_version") != 1:
        raise ValueError("schema_version must be 1")
    _iso_date(payload.get("snapshot_date"), "snapshot_date")
    if payload.get("timezone") != "Asia/Shanghai":
        raise ValueError("timezone must be Asia/Shanghai")
    events = payload.get("events")
    if not isinstance(events, list):
        raise ValueError("events must be a list")

    seen: set[str] = set()
    for index, event in enumerate(events):
        if not isinstance(event, dict):
            raise ValueError(f"events[{index}] must be an object")
        event_id = event.get("event_id")
        if not isinstance(event_id, str) or not event_id:
            raise ValueError(f"events[{index}] requires event_id")
        if event_id in seen:
            raise ValueError(f"duplicate event_id: {event_id}")
        seen.add(event_id)

        precision = event.get("precision")
        if precision not in PRECISIONS:
            raise ValueError(f"{event_id}: precision must be day, month, or window")
        platform = event.get("platform")
        if platform not in ALLOWED_PLATFORMS:
            raise ValueError(f"{event_id}: platform must be apple or google-play")
        if event.get("category") == "regulatory" or event.get("source_tier") == "regulatory-statute":
            raise ValueError(f"{event_id}: regulatory/statutory cards are not allowed in the store calendar")
        event_date = event.get("date")
        if precision == "window":
            if event_date is not None or event.get("month") is not None:
                raise ValueError(f"{event_id}: window precision requires date: null and month: null")
            for field in ("window_label_zh", "window_label_en"):
                if not isinstance(event.get(field), str) or not event[field].strip():
                    raise ValueError(f"{event_id}: window precision requires a non-empty {field}")
        else:
            event_month = _month(event.get("month"), f"{event_id}.month")
        if precision == "month":
            if event_date is not None:
                raise ValueError(f"{event_id}: month precision requires date: null")
        elif precision == "day":
            parsed_date = _iso_date(event_date, f"{event_id}.date")
            if parsed_date.strftime("%Y-%m") != event_month:
                raise ValueError(f"{event_id}: date does not match month")

        if event.get("status") not in DAY_STATUSES:
            raise ValueError(f"{event_id}: unsupported event status")
        if not isinstance(event.get("platform"), str) or not isinstance(event.get("category"), str):
            raise ValueError(f"{event_id}: platform and category are required")
        if not isinstance(event.get("title_zh"), str) or not isinstance(event.get("title_en"), str):
            raise ValueError(f"{event_id}: bilingual title fields are required")
        sources = event.get("official_sources")
        if not isinstance(sources, list) or not sources:
            raise ValueError(f"{event_id}: at least one official source is required")
        for source in sources:
            if not isinstance(source, dict) or not str(source.get("url", "")).startswith("https://"):
                raise ValueError(f"{event_id}: official source URLs must be https")
        if not isinstance(event.get("kb_topic_stem"), str):
            raise ValueError(f"{event_id}: kb_topic_stem is required")
        if event.get("playbook_stem") is not None and not isinstance(event.get("playbook_stem"), str):
            raise ValueError(f"{event_id}: playbook_stem must be a string when present")


def days_until(snapshot_date: str, target_date: str) -> int:
    """Return calendar-day difference, with no timezone or synthetic-day logic."""
    return (_iso_date(target_date, "target_date") - _iso_date(snapshot_date, "snapshot_date")).days


def partition_events(
    events: Iterable[dict[str, Any]], snapshot_date: str
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    """Return (upcoming day, month-only, window, recently-passed cards)."""
    baseline = _iso_date(snapshot_date, "snapshot_date")
    upcoming: list[dict[str, Any]] = []
    month_only: list[dict[str, Any]] = []
    windows: list[dict[str, Any]] = []
    recently_passed: list[dict[str, Any]] = []
    for event in events:
        if event["precision"] == "window":
            windows.append(event)
            continue
        if event["precision"] == "month":
            month_only.append(event)
            continue
        event_day = _iso_date(event["date"], f"{event['event_id']}.date")
        if event.get("status") == "recently-passed" or event_day < baseline:
            recently_passed.append(event)
        else:
            upcoming.append(event)
    upcoming.sort(key=lambda item: (item["date"], item["event_id"]))
    month_only.sort(key=lambda item: (item["month"], item["event_id"]))
    windows.sort(key=lambda item: (item["window_label_en"], item["event_id"]))
    recently_passed.sort(key=lambda item: (item["date"], item["event_id"]))
    return upcoming, month_only, windows, recently_passed


def find_missing_stems(events: Iterable[dict[str, Any]], docs_root: Path) -> list[str]:
    """Return missing bilingual policy/playbook stems without reading their contents."""
    missing: list[str] = []
    checked: set[str] = set()
    for event in events:
        for key in ("kb_topic_stem", "playbook_stem"):
            stem = event.get(key)
            if not stem or stem in checked:
                continue
            checked.add(stem)
            for language in ("zh-CN", "en-US"):
                path = _stem_target(docs_root, stem, language)
                if not path.is_file():
                    missing.append(f"{stem}.{language}.md")
    return sorted(missing)


def _stem_target(docs_root: Path, stem: str, language: str) -> Path:
    """Resolve either a repository-relative `docs/...` stem or a docs-relative stem."""
    base = docs_root.parent if stem.startswith("docs/") else docs_root
    return base / f"{stem}.{language}.md"


def _escape_cell(value: str) -> str:
    return value.replace("|", "\\|").replace("\n", " ").strip()


def _source_link(event: dict[str, Any], language: str) -> str:
    links = []
    for source in event["official_sources"]:
        label = source.get("label_zh" if language == "zh-CN" else "label_en", source["url"])
        links.append(f"[{_escape_cell(str(label))}]({source['url']})")
    return " · ".join(links)


def _topic_links(event: dict[str, Any], docs_root: Path, language: str) -> str:
    from_dir = docs_root / CALENDAR_DIR
    links: list[str] = []
    for key, label in (
        ("kb_topic_stem", "政策专题" if language == "zh-CN" else "Policy topic"),
        ("playbook_stem", "实战手册" if language == "zh-CN" else "Field playbook"),
    ):
        stem = event.get(key)
        if not stem:
            continue
        target = _stem_target(docs_root, stem, language)
        relative = os.path.relpath(target, from_dir).replace(os.sep, "/")
        links.append(f"[{label}]({relative})")
    return " · ".join(links)


def _work_item(event: dict[str, Any], language: str) -> str:
    title = event["title_zh" if language == "zh-CN" else "title_en"]
    applies = event["applies_to_zh" if language == "zh-CN" else "applies_to_en"]
    action = event["action_zh" if language == "zh-CN" else "action_en"]
    action_label = "动作：" if language == "zh-CN" else "Action:"
    return f"**{_escape_cell(title)}**<br>{_escape_cell(applies)}<br>**{action_label}** {_escape_cell(action)}"


def _platform_label(platform: str, language: str) -> str:
    if language == "en-US":
        return {"apple": "Apple", "google-play": "Google Play"}.get(platform, platform)
    return {"apple": "Apple", "google-play": "Google Play"}.get(platform, platform)


def _category_label(category: str, language: str) -> str:
    if language == "en-US":
        return {
            "tax-billing": "Tax & billing",
            "questionnaire-declaration": "Questionnaire / declaration",
            "technical-sdk": "Technical / SDK",
            "screenshots-assets": "Screenshots / assets",
        }.get(category, category)
    return {
        "tax-billing": "税务 / 计费",
        "questionnaire-declaration": "问卷 / 声明",
        "technical-sdk": "技术 / SDK",
        "screenshots-assets": "截图 / 资产",
    }.get(category, category)


def _source_tier_label(event: dict[str, Any], language: str) -> str:
    tier = event["source_tier"]
    note = event["channel_note_zh" if language == "zh-CN" else "channel_note_en"]
    return f"`{tier}`<br>{_escape_cell(note)}"


def _front_matter(language: str) -> str:
    title = "商店合规日历与关键节点倒计时" if language == "zh-CN" else "Store Compliance Calendar & Milestone Countdowns"
    return "\n".join(
        [
            "---",
            "id: navigation.operations-deadlines",
            "platform: operations",
            f"language: {language}",
            "authority: operational",
            "status: current",
            "kb_checked_at: 2026-12-09",
            "review_due: 2027-01-09",
            "regions: [global]",
            "topics: [deadlines, store-compliance-calendar, effective-date, release, maintenance]",
            "source_url: https://support.google.com/googleplay/android-developer/table/12921780?hl=en",
            "coverage_status: editorial-index",
            "risk: high",
            "owner: release",
            "---",
            "",
            f"# {title}",
            "",
            (
                f"> 🗓️ [在线交互式合规月历（支持月历网格、多维筛选与实时倒计时）]({PAGES_URL}?lang=zh)"
                if language == "zh-CN"
                else f"> 🗓️ [Interactive Monthly Calendar View (grid, multi-dimensional filters, and live countdowns)]({PAGES_URL}?lang=en)"
            ),
        ]
    )


def _render_date_table(events: list[dict[str, Any]], snapshot: str, docs_root: Path, language: str) -> list[str]:
    if language == "zh-CN":
        lines = [
            "| 日期 | 剩余天数 | 平台 | 分类 | 事项、适用对象与核心动作 | 渠道可信度 | 政策专题与实战手册 |",
            "| --- | ---: | --- | --- | --- | --- | --- |",
        ]
        for event in events:
            countdown = days_until(snapshot, event["date"])
            lines.append(
                "| "
                + " | ".join(
                    [
                        f"`{event['date']}`",
                        f"**{countdown} 天**",
                        _platform_label(event["platform"], language),
                        _category_label(event["category"], language),
                        _work_item(event, language),
                        _source_tier_label(event, language),
                        _topic_links(event, docs_root, language),
                    ]
                )
                + " |"
            )
    else:
        lines = [
            "| Date | Days left | Platform | Category | Requirement, scope & action | Channel confidence | Policy topic & field playbook |",
            "| --- | ---: | --- | --- | --- | --- | --- |",
        ]
        for event in events:
            countdown = days_until(snapshot, event["date"])
            lines.append(
                "| "
                + " | ".join(
                    [
                        f"`{event['date']}`",
                        f"**{countdown}d**",
                        _platform_label(event["platform"], language),
                        _category_label(event["category"], language),
                        _work_item(event, language),
                        _source_tier_label(event, language),
                        _topic_links(event, docs_root, language),
                    ]
                )
                + " |"
            )
    return lines


def _render_month_table(events: list[dict[str, Any]], docs_root: Path, language: str) -> list[str]:
    if language == "zh-CN":
        lines = [
            "| 平台 | 分类 | 独立排期事项 | 适用对象与动作 | 官源与核验日 | 政策专题与实战手册 |",
            "| --- | --- | --- | --- | --- | --- |",
        ]
    else:
        lines = [
            "| Platform | Category | Independent milestone card | Scope & action | Official source & checked | Policy topic & field playbook |",
            "| --- | --- | --- | --- | --- | --- |",
        ]
    for event in events:
        title = event["title_zh" if language == "zh-CN" else "title_en"]
        applies = event["applies_to_zh" if language == "zh-CN" else "applies_to_en"]
        action = event["action_zh" if language == "zh-CN" else "action_en"]
        action_label = "动作：" if language == "zh-CN" else "Action:"
        scope_action = f"{_escape_cell(applies)}<br>**{action_label}** {_escape_cell(action)}"
        source_checked = f"{_source_link(event, language)}<br>`{event['checked_at']}`"
        lines.append(
            "| "
            + " | ".join(
                [
                    _platform_label(event["platform"], language),
                    _category_label(event["category"], language),
                    f"**{_escape_cell(title)}**",
                    scope_action,
                    source_checked,
                    _topic_links(event, docs_root, language),
                ]
            )
            + " |"
        )
    return lines


def _render_window_table(events: list[dict[str, Any]], docs_root: Path, language: str) -> list[str]:
    if language == "zh-CN":
        lines = [
            "| 待定窗口 / 触发条件 | 平台 | 分类 | 独立观察事项 | 适用对象与动作 | 官源与核验日 | 政策专题与实战手册 |",
            "| --- | --- | --- | --- | --- | --- | --- |",
        ]
    else:
        lines = [
            "| Seasonal / trigger window | Platform | Category | Independent watchlist card | Scope & action | Official source & checked | Policy topic & field playbook |",
            "| --- | --- | --- | --- | --- | --- | --- |",
        ]
    for event in events:
        label = event["window_label_zh" if language == "zh-CN" else "window_label_en"]
        title = event["title_zh" if language == "zh-CN" else "title_en"]
        applies = event["applies_to_zh" if language == "zh-CN" else "applies_to_en"]
        action = event["action_zh" if language == "zh-CN" else "action_en"]
        action_label = "动作：" if language == "zh-CN" else "Action:"
        scope_action = f"{_escape_cell(applies)}<br>**{action_label}** {_escape_cell(action)}"
        source_checked = f"{_source_link(event, language)}<br>`{event['checked_at']}`"
        lines.append(
            "| "
            + " | ".join(
                [
                    f"**{_escape_cell(label)}**",
                    _platform_label(event["platform"], language),
                    _category_label(event["category"], language),
                    f"**{_escape_cell(title)}**",
                    scope_action,
                    source_checked,
                    _topic_links(event, docs_root, language),
                ]
            )
            + " |"
        )
    return lines


def _render_recent_table(events: list[dict[str, Any]], docs_root: Path, language: str) -> list[str]:
    if language == "zh-CN":
        lines = [
            "| 日期 | 平台 | 复盘节点 | 适用对象与收尾动作 | 政策专题与实战手册 |",
            "| --- | --- | --- | --- | --- |",
        ]
    else:
        lines = [
            "| Date | Platform | Checkpoint | Scope & close-out action | Policy topic & field playbook |",
            "| --- | --- | --- | --- | --- |",
        ]
    for event in events:
        title = event["title_zh" if language == "zh-CN" else "title_en"]
        applies = event["applies_to_zh" if language == "zh-CN" else "applies_to_en"]
        action = event["action_zh" if language == "zh-CN" else "action_en"]
        lines.append(
            "| "
            + " | ".join(
                [
                    f"`{event['date']}`",
                    _platform_label(event["platform"], language),
                    f"**{_escape_cell(title)}**",
                    f"{_escape_cell(applies)}<br>**{'收尾：' if language == 'zh-CN' else 'Close-out:'}** {_escape_cell(action)}",
                    _topic_links(event, docs_root, language),
                ]
            )
            + " |"
        )
    return lines


def find_missing_playbook_descriptors(docs_root: Path) -> list[str]:
    """Return missing bilingual targets for the five public playbook descriptors."""
    missing: list[str] = []
    for descriptor in FIELD_PLAYBOOKS:
        for language in ("zh-CN", "en-US"):
            path = _stem_target(docs_root, descriptor["stem"], language)
            if not path.is_file():
                missing.append(f"{descriptor['stem']}.{language}.md")
    return missing


HTML_TEMPLATE = r'''<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="Bilingual store compliance calendar with exact dates, month windows, filters, and Asia/Shanghai countdowns.">
  <title>商店合规日历 · Store Compliance Calendar</title>
  <style>
    :root {
      --paper: #f8f7f2;
      --paper-deep: #efede3;
      --ink: #183d38;
      --ink-soft: #4f6962;
      --line: #b7c6bc;
      --line-strong: #77958a;
      --accent: #cc761e;
      --accent-soft: #fae7cb;
      --green-soft: #dfebe5;
      --rose-soft: #f5dedb;
      --shadow: 0 8px 24px rgba(24, 61, 56, .08);
      --radius: 12px;
      --serif: Georgia, "Songti SC", "Noto Serif CJK SC", serif;
      --sans: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Hiragino Sans GB", sans-serif;
    }

    * { box-sizing: border-box; }
    html { scroll-behavior: smooth; }
    body {
      margin: 0;
      color: var(--ink);
      background: var(--paper);
      font-family: var(--sans);
      line-height: 1.55;
    }
    a { color: var(--ink); text-decoration-thickness: .08em; text-underline-offset: .18em; }
    a:hover { color: var(--accent); }
    button, select { font: inherit; color: inherit; }
    button, select, a { -webkit-tap-highlight-color: transparent; }
    :focus-visible { outline: 3px solid var(--accent); outline-offset: 3px; }

    .skip-link { position: absolute; left: 12px; top: -120px; z-index: 10; background: var(--paper); padding: 10px; }
    .skip-link:focus { top: 12px; }
    .site-header, main, .urgent-ribbon { width: min(1440px, calc(100% - 32px)); margin-inline: auto; }
    .site-header {
      display: flex; align-items: end; justify-content: space-between; gap: 24px;
      padding: 28px 0 18px; border-bottom: 1px solid var(--line);
    }
    .brand { min-width: 0; }
    .brand a { color: var(--ink); text-decoration: none; }
    .brand h1 { margin: 0; font: 700 clamp(1.65rem, 3vw, 2.55rem)/1.05 var(--serif); letter-spacing: -.035em; }
    .brand p { margin: 7px 0 0; color: var(--ink-soft); font: 500 .92rem/1.35 var(--serif); }
    .site-nav { display: flex; align-items: center; justify-content: end; flex-wrap: wrap; gap: 8px 18px; font-size: .82rem; }
    .site-nav a, .lang-toggle { padding: 6px 0; }
    .lang-toggle { border: 0; border-bottom: 2px solid var(--ink); background: transparent; cursor: pointer; font-weight: 700; }

    .urgent-ribbon {
      display: flex; align-items: stretch; gap: 12px; overflow-x: auto;
      margin-top: 16px; padding: 10px 12px; border: 1px solid var(--line-strong); border-radius: var(--radius);
      background: var(--green-soft); box-shadow: var(--shadow);
    }
    .ribbon-label { display: grid; align-content: center; min-width: 152px; padding-right: 12px; border-right: 1px solid var(--line); font: 700 .83rem/1.3 var(--serif); }
    .countdown-chip { min-width: 190px; padding: 8px 12px; border: 1px solid var(--line-strong); border-radius: 9px; background: var(--paper); text-align: left; cursor: pointer; }
    .countdown-chip strong { display: block; color: var(--accent); font: 700 1rem/1.2 var(--serif); }
    .countdown-chip span { display: block; margin-top: 2px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; font-size: .76rem; }
    .ribbon-empty { align-self: center; color: var(--ink-soft); font-size: .84rem; }

    main { padding: 18px 0 56px; }
    .controls { display: grid; grid-template-columns: auto minmax(170px, 1.1fr) repeat(3, minmax(150px, 1fr)) auto; align-items: end; gap: 10px; margin-bottom: 16px; }
    .control-label { display: grid; gap: 5px; color: var(--ink-soft); font-size: .72rem; font-weight: 800; letter-spacing: .04em; text-transform: uppercase; }
    select, .nav-button, .reset-button, .quick-month { min-height: 40px; border: 1px solid var(--line-strong); border-radius: 8px; background: var(--paper); cursor: pointer; }
    select { width: 100%; padding: 0 10px; }
    .nav-button, .reset-button { padding: 0 13px; }
    .nav-button { font-size: 1.25rem; }
    .reset-button { color: var(--accent); border-color: var(--accent); font-weight: 700; }
    .quick-months { display: flex; flex-wrap: wrap; gap: 7px; margin: 0 0 18px; }
    .quick-month { padding: 6px 11px; min-height: 34px; font-size: .78rem; }
    .quick-month[aria-current="true"] { color: var(--paper); background: var(--ink); border-color: var(--ink); }

    .calendar-layout { display: grid; grid-template-columns: minmax(0, 2fr) minmax(0, 1fr); gap: 16px; align-items: start; }
    .calendar-shell, .pending-panel, .section-band, .directory, .star-isles { border: 1px solid var(--line-strong); border-radius: var(--radius); background: rgba(255,255,255,.28); box-shadow: var(--shadow); }
    .calendar-shell { overflow: hidden; }
    .calendar-heading, .panel-heading, .section-heading { display: flex; align-items: baseline; justify-content: space-between; gap: 12px; padding: 14px 16px; }
    .calendar-heading h2, .panel-heading h2, .section-heading h2, .directory h2 { margin: 0; font: 700 1.12rem/1.25 var(--serif); }
    .calendar-heading small, .panel-heading small { color: var(--ink-soft); font-size: .78rem; }
    .weekday-row, .calendar-grid { display: grid; grid-template-columns: repeat(7, minmax(0, 1fr)); }
    .weekday { padding: 8px 6px; border-top: 1px solid var(--line); border-right: 1px solid var(--line); background: var(--paper-deep); text-align: center; font: 700 .78rem/1.2 var(--serif); }
    .weekday:last-child { border-right: 0; }
    .day-cell { min-height: 106px; padding: 8px; border-top: 1px solid var(--line); border-right: 1px solid var(--line); background: rgba(248,247,242,.48); }
    .day-cell:nth-child(7n) { border-right: 0; }
    .day-cell.adjacent { color: #8fa099; background: rgba(239,237,227,.45); }
    .day-cell.today { background: var(--accent-soft); box-shadow: inset 0 0 0 2px var(--accent); }
    .day-number { display: block; margin-bottom: 5px; font: 700 .82rem/1 var(--serif); }
    .today-note { color: var(--accent); font-size: .66rem; }
    .calendar-event { display: block; margin-top: 6px; padding: 5px 6px; border-left: 3px solid var(--accent); border-radius: 4px; background: rgba(255,255,255,.7); font-size: .72rem; line-height: 1.25; text-decoration: none; }
    .calendar-event strong { display: block; font-family: var(--serif); }
    .calendar-event small { display: block; margin-top: 3px; color: var(--ink-soft); }
    .pending-panel { overflow: hidden; }
    .pending-list { padding: 0 16px 14px; }
    .pending-empty, .empty-state { padding: 12px 0; color: var(--ink-soft); font-size: .86rem; }
    .pending-card { margin-top: 10px; }

    .section-band { margin-top: 18px; padding-bottom: 16px; }
    .event-card-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px; padding: 0 16px; }
    .event-card { min-width: 0; overflow-wrap: anywhere; scroll-margin-top: 18px; padding: 14px; border: 1px solid var(--line); border-radius: 10px; background: rgba(255,255,255,.52); }
    .event-card.is-target { border-color: var(--accent); box-shadow: 0 0 0 3px var(--accent-soft), var(--shadow); }
    .card-top { display: flex; align-items: start; justify-content: space-between; gap: 8px; }
    .badges { display: flex; flex-wrap: wrap; gap: 5px; }
    .badge { display: inline-block; padding: 3px 7px; border: 1px solid var(--line-strong); border-radius: 999px; font-size: .67rem; line-height: 1.1; font-weight: 800; }
    .badge.apple { background: #e5edf0; }
    .badge.google-play { background: #e1eee5; }
    .badge.tier { background: var(--accent-soft); border-color: #df9f59; }
    .card-title { margin: 11px 0 7px; font: 700 1.05rem/1.25 var(--serif); }
    .card-date { display: flex; flex-wrap: wrap; align-items: center; gap: 7px; color: var(--ink-soft); font-size: .8rem; font-weight: 700; }
    .live-badge { color: var(--accent); }
    .card-field { margin: 10px 0 0; font-size: .82rem; }
    .card-field strong { display: block; margin-bottom: 2px; color: var(--ink-soft); font-size: .68rem; letter-spacing: .04em; text-transform: uppercase; }
    .card-links { display: flex; flex-wrap: wrap; gap: 6px 12px; margin-top: 13px; padding-top: 10px; border-top: 1px solid var(--line); font-size: .75rem; font-weight: 700; }
    .card-links a::after { content: " ↗"; color: var(--accent); }
    .source-links { display: grid; gap: 3px; margin-top: 4px; font-size: .76rem; font-weight: 600; }
    .source-links a::after { content: " ↗"; color: var(--accent); }

    .matching { margin-top: 18px; }
    .matching details { border: 1px solid var(--line-strong); border-radius: var(--radius); background: rgba(255,255,255,.3); }
    .matching summary, .star-isles summary { padding: 13px 16px; cursor: pointer; font: 700 1rem/1.25 var(--serif); }
    .timeline-list { padding: 0 16px 16px; }
    .timeline-row { display: grid; grid-template-columns: 86px 1fr auto; gap: 10px; align-items: center; padding: 9px 0; border-top: 1px solid var(--line); font-size: .82rem; }
    .timeline-row button { border: 0; background: transparent; color: var(--ink); cursor: pointer; text-align: left; font: inherit; }
    .timeline-row button:hover { color: var(--accent); }
    .timeline-date { color: var(--ink-soft); font-family: var(--serif); font-weight: 700; }

    .directory { margin-top: 18px; padding: 16px; }
    .directory h2 { margin-bottom: 12px; }
    .playbook-list { display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 9px; }
    .playbook-item { padding: 11px; border: 1px solid var(--line); border-radius: 9px; background: rgba(255,255,255,.46); }
    .playbook-item h3 { margin: 0; font: 700 .92rem/1.25 var(--serif); }
    .playbook-item p { min-height: 72px; margin: 8px 0; color: var(--ink-soft); font-size: .75rem; line-height: 1.45; }
    .playbook-links { display: flex; flex-wrap: wrap; gap: 5px 10px; font-size: .72rem; font-weight: 800; }
    .star-isles { margin-top: 12px; }
    .star-content { padding: 0 16px 16px; color: var(--ink-soft); font-size: .84rem; }
    .star-content strong { color: var(--ink); }
    .star-content ul { margin: 8px 0 0; padding-left: 20px; }
    .footer-note { margin: 16px 0 0; color: var(--ink-soft); font-size: .75rem; }

    @media (max-width: 1050px) {
      .controls { grid-template-columns: repeat(3, minmax(0, 1fr)); }
      .controls .month-control { grid-column: span 3; }
      .event-card-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
      .playbook-list { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    }
    @media (max-width: 780px) {
      .site-header, main, .urgent-ribbon { width: min(100% - 20px, 680px); }
      .site-header { align-items: start; flex-direction: column; gap: 12px; padding-top: 18px; }
      .site-nav { justify-content: start; }
      .urgent-ribbon { margin-top: 10px; }
      .calendar-layout { grid-template-columns: 1fr; }
      .day-cell { min-height: 86px; padding: 5px; }
      .calendar-event { padding: 4px; font-size: .66rem; }
      .event-card-grid { grid-template-columns: 1fr; }
      .playbook-list { grid-template-columns: 1fr; }
      .playbook-item p { min-height: 0; }
      .timeline-row { grid-template-columns: 74px 1fr; }
      .timeline-row .timeline-count { grid-column: 2; }
    }
    @media print {
      body { background: #fff; color: #000; }
      .site-nav, .urgent-ribbon, .controls, .quick-months, .no-print, .footer-note { display: none !important; }
      .site-header, main, .calendar-layout { width: 100%; }
      .site-header { padding: 0 0 10px; }
      .calendar-layout { grid-template-columns: 2fr 1fr; }
      .calendar-shell, .pending-panel, .section-band, .directory, .star-isles { box-shadow: none; break-inside: avoid; }
      .event-card-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
      details { display: block; }
      details > summary { list-style: none; }
    }
  </style>
</head>
<body>
  <a class="skip-link" id="skip-link" href="#main-content">跳至日历 / Skip to calendar</a>
  <header class="site-header">
    <div class="brand">
      <a id="brand-link" href="https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub" target="_blank" rel="noreferrer">
        <h1>Global App Marketplace Compliance Hub</h1>
        <p id="brand-subtitle">全球应用商店合规日历　|　Store compliance calendar</p>
      </a>
    </div>
    <nav class="site-nav" aria-label="Primary navigation">
      <a id="markdown-calendar-link" href="#">日历文档 / Markdown Calendar</a>
      <a id="field-playbooks-link" href="#">实战手册 / Field Playbooks</a>
      <button id="language-toggle" class="lang-toggle" type="button">English</button>
    </nav>
  </header>

  <section id="urgent-ribbon" class="urgent-ribbon" aria-label="Urgent countdowns" aria-live="polite"></section>

  <main id="main-content" tabindex="-1">
    <section class="controls" aria-label="Calendar controls">
      <button id="previous-month" class="nav-button month-control" type="button" aria-label="Previous month">←</button>
      <label class="control-label month-control">月份 / Month<select id="month-select"></select></label>
      <button id="next-month" class="nav-button month-control" type="button" aria-label="Next month">→</button>
      <label class="control-label">平台 / Platform<select id="platform-filter"><option value="all">全部 / All</option><option value="apple">Apple</option><option value="google-play">Google Play</option></select></label>
      <label class="control-label">类型 / Category<select id="category-filter"><option value="all">全部 / All</option><option value="technical-sdk">技术 / SDK</option><option value="questionnaire-declaration">问卷 / 声明</option><option value="screenshots-assets">截图 / 资产</option><option value="tax-billing">税务 / 计费</option></select></label>
      <label class="control-label">时间精度 / Precision<select id="precision-filter"><option value="all">全部 / All</option><option value="day">已定具体日 / Confirmed Date</option><option value="month">仅公布月份 / Month Window</option><option value="window">待定与触发观察 / Seasonal &amp; Trigger Watchlist</option></select></label>
      <button id="reset-filters" class="reset-button" type="button">清除筛选 / Reset</button>
    </section>
    <div id="quick-months" class="quick-months" aria-label="Active month quick jumps"></div>

    <section class="calendar-layout">
      <section class="calendar-shell" aria-labelledby="month-heading">
        <div class="calendar-heading"><h2 id="month-heading">月份</h2><small id="month-status" aria-live="polite"></small></div>
        <div id="weekday-row" class="weekday-row" aria-hidden="true"></div>
        <div id="calendar-grid" class="calendar-grid" role="group" aria-labelledby="month-heading"></div>
      </section>
      <aside class="pending-panel" aria-labelledby="pending-heading">
        <div class="panel-heading"><h2 id="pending-heading">本月已公告 · 日期待定<br><span>Announced This Month · Exact Date TBD</span></h2></div>
        <div id="pending-list" class="pending-list"></div>
      </aside>
    </section>

    <section class="section-band" aria-labelledby="confirmed-heading">
      <div class="section-heading"><h2 id="confirmed-heading">本月已定具体日节点 / Confirmed-Date Milestones</h2><small id="confirmed-status"></small></div>
      <div id="confirmed-cards" class="event-card-grid"></div>
    </section>

    <section class="section-band" aria-labelledby="window-heading">
      <div class="section-heading"><h2 id="window-heading">待定窗口与触发型观察清单 / Seasonal, TBD &amp; Trigger-Based Watchlist</h2><small id="window-status"></small></div>
      <div id="window-watchlist" class="event-card-grid"></div>
    </section>

    <section class="matching" aria-label="All matching milestones">
      <details id="matching-details">
        <summary>跨月全量匹配清单 / All Matching Milestones Across Months</summary>
        <div id="all-matching" class="timeline-list"></div>
      </details>
    </section>

    <footer class="directory" aria-labelledby="directory-heading">
      <h2 id="directory-heading">实战手册目录 / Field Playbooks Directory</h2>
      <div id="playbook-list" class="playbook-list"></div>
      <details id="star-isles" class="star-isles">
        <summary>星屿图鉴 / Star Isles · fictional preview</summary>
        <div class="star-content">
          <strong>星屿图鉴 / Star Isles</strong> 是一个纯虚构的合规演练对象：团队用它演示如何把平台政策、产品事实、负责人和最小证据串成可复核的发布决定。
          <span> / A fictional practice app for showing how policy, product facts, owners, and minimum evidence become a reviewable release decision.</span>
          <ul>
            <li>适用性分流 / Applicability triage</li>
            <li>政策专题与实战手册对照 / Policy-topic and playbook cross-check</li>
            <li>关单证据包 / Minimum close-out evidence bundle</li>
          </ul>
        </div>
      </details>
      <p class="footer-note">数据快照 / Snapshot: <span id="snapshot-date"></span> · 时区 / Timezone: Asia/Shanghai · generated from <code>data/calendar/events.json</code></p>
      <p class="footer-note">LonelyCloud Labs · <a href="https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub/blob/main/LICENSE">License / 许可</a> · <a href="https://news.lonelycloudlabs.com/">LonelyCloud Dispatch / 流云观察</a></p>
    </footer>
  </main>

  <script id="calendar-data" type="application/json">__CALENDAR_DATA__</script>
  <script>
    (() => {
      "use strict";
      const DATA = JSON.parse(document.getElementById("calendar-data").textContent);
      const TZ = DATA.timezone;
      const MONTHS = [...new Set(DATA.events.filter((event) => event.month).map((event) => event.month))].sort();
      const ACTIVE_MONTHS = [...new Set(DATA.events.filter((event) => event.status === "upcoming" && event.month).map((event) => event.month))].sort();
      const PLATFORM_LABELS = {
        "apple": { zh: "Apple", en: "Apple" },
        "google-play": { zh: "Google Play", en: "Google Play" }
      };
      const CATEGORY_LABELS = {
        "tax-billing": { zh: "税务 / 计费", en: "Tax & billing" },
        "questionnaire-declaration": { zh: "问卷 / 声明", en: "Questionnaire / declaration" },
        "technical-sdk": { zh: "技术 / SDK", en: "Technical / SDK" },
        "screenshots-assets": { zh: "截图 / 资产", en: "Screenshots / assets" }
      };
      const TIER_LABELS = {
        "public-official": { zh: "公开官源", en: "Public official" },
        "official-blog-preview": { zh: "官方博客预告", en: "Official blog preview" }
      };

      function safeStorage() {
        try { return window.localStorage; } catch (_error) { return null; }
      }
      function initialLanguage() {
        const queryLanguage = new URLSearchParams(window.location.search).get("lang");
        if (queryLanguage === "en" || queryLanguage === "en-US") return "en-US";
        if (queryLanguage === "zh" || queryLanguage === "zh-CN") return "zh-CN";
        const storage = safeStorage();
        try { return storage && storage.getItem("calendar-language") === "en-US" ? "en-US" : "zh-CN"; } catch (_error) { return "zh-CN"; }
      }
      function shanghaiDate() {
        return new Intl.DateTimeFormat("sv-SE", { timeZone: TZ }).format(new Date());
      }
      function daysUntil(target) {
        const start = Date.parse(`${shanghaiDate()}T00:00:00Z`);
        const end = Date.parse(`${target}T00:00:00Z`);
        return Math.round((end - start) / 86400000);
      }
      function escapeHTML(value) {
        return String(value ?? "").replace(/[&<>"']/g, (character) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[character]));
      }
      function langKey() { return state.lang === "en-US" ? "en" : "zh"; }
      function textFor(event, key) { return event[`${key}_${state.lang === "en-US" ? "en" : "zh"}`]; }
      function labelFor(mapping, value) { return mapping[value] ? mapping[value][langKey()] : value; }
      function monthLabel(month) {
        const [year, monthNumber] = month.split("-").map(Number);
        const name = new Intl.DateTimeFormat(state.lang, { month: "long", year: "numeric", timeZone: TZ }).format(new Date(Date.UTC(year, monthNumber - 1, 1)));
        return state.lang === "en-US" ? name : `${year}年${monthNumber}月`;
      }
      function dateLabel(event) {
        if (event.precision === "month") return `${event.month} · ${state.lang === "en-US" ? "exact day TBD" : "具体日期待定"}`;
        if (event.precision === "window") return event[state.lang === "en-US" ? "window_label_en" : "window_label_zh"];
        return event.date;
      }
      function countdownLabel(event) {
        if (event.precision !== "day") return "";
        const days = daysUntil(event.date);
        if (days > 0) return state.lang === "en-US" ? `${days}d left` : `还有 ${days} 天`;
        if (days === 0) return state.lang === "en-US" ? "Today" : "今天";
        return state.lang === "en-US" ? "Date passed" : "日期已过";
      }
      function eventMatches(event) {
        return (state.platform === "all" || event.platform === state.platform)
          && (state.category === "all" || event.category === state.category)
          && (state.precision === "all" || event.precision === state.precision);
      }
      function visibleEvents() { return DATA.events.filter(eventMatches); }
      function eventTitle(event) { return state.lang === "en-US" ? event.title_en : event.title_zh; }
      function sourceLabel(source) { return state.lang === "en-US" ? (source.label_en || source.url) : (source.label_zh || source.url); }
      function policyHref(stem) { return `${DATA.repo_blob_base}/${stem}.${state.lang}.md`; }
      function playbookHref(stem) { return policyHref(stem); }
      function readHash() {
        try { return decodeURIComponent(window.location.hash.replace(/^#/, "")); } catch (_error) { return ""; }
      }
      function initialMonth() {
        const hash = readHash();
        const hashEvent = DATA.events.find((event) => event.event_id === hash);
        if (hashEvent && hashEvent.month) return hashEvent.month;
        if (MONTHS.includes(hash)) return hash;
        const today = shanghaiDate();
        const earliest = DATA.events.filter((event) => event.status === "upcoming" && event.month && (event.precision === "month" ? event.month >= today.slice(0, 7) : event.date >= today)).sort((a, b) => `${a.month}-${a.date || ""}`.localeCompare(`${b.month}-${b.date || ""}`))[0];
        return earliest ? earliest.month : MONTHS[0];
      }
      const state = { lang: initialLanguage(), month: initialMonth(), platform: "all", category: "all", precision: "all" };

      function officialLinks(event) {
        return event.official_sources.map((source) => `<a href="${escapeHTML(source.url)}" target="_blank" rel="noreferrer">${escapeHTML(sourceLabel(source))}</a>`).join("");
      }
      function dispatchLinks(event) {
        const rows = (DATA.dispatch_links || {})[event.event_id] || [];
        return rows.map((row) => {
          const href = `https://news.lonelycloudlabs.com/${langKey()}/e/${encodeURIComponent(row.dispatch_event_id)}/`;
          return `<a class="dispatch-link" href="${escapeHTML(href)}" target="_blank" rel="noopener noreferrer">${state.lang === "en-US" ? "Related news · LonelyCloud Dispatch" : "相关资讯 · 流云观察"}</a>`;
        }).join("");
      }
      function eventCard(event, compact = false) {
        const precisionLabel = event.precision === "day"
          ? (state.lang === "en-US" ? "Confirmed date" : "已定具体日")
          : event.precision === "month"
            ? (state.lang === "en-US" ? "Month window" : "仅公布月份")
            : (state.lang === "en-US" ? "Seasonal / trigger watchlist" : "待定 / 触发观察");
        const live = event.precision === "day" ? `<span class="live-badge" data-live-event="${escapeHTML(event.event_id)}">${escapeHTML(countdownLabel(event))}</span>` : "";
        return `<article id="${escapeHTML(event.event_id)}" class="event-card ${compact ? "pending-card" : ""}" data-event-id="${escapeHTML(event.event_id)}" tabindex="-1">
          <div class="card-top"><div class="badges"><span class="badge ${escapeHTML(event.platform)}">${escapeHTML(labelFor(PLATFORM_LABELS, event.platform))}</span><span class="badge">${escapeHTML(labelFor(CATEGORY_LABELS, event.category))}</span><span class="badge">${escapeHTML(precisionLabel)}</span></div><span class="badge tier">${escapeHTML(labelFor(TIER_LABELS, event.source_tier))}</span></div>
          <h3 class="card-title">${escapeHTML(eventTitle(event))}</h3>
          <div class="card-date"><span>${escapeHTML(dateLabel(event))}</span>${live}</div>
          <p class="card-field"><strong>${state.lang === "en-US" ? "Applies to" : "适用对象"}</strong>${escapeHTML(textFor(event, "applies_to"))}</p>
          <p class="card-field"><strong>${state.lang === "en-US" ? "Required action" : "核心动作"}</strong>${escapeHTML(textFor(event, "action"))}</p>
          <p class="card-field"><strong>${state.lang === "en-US" ? "Checked date" : "最近核验"}</strong>${escapeHTML(event.checked_at)}</p>
          <div class="source-links"><strong>${state.lang === "en-US" ? "Official sources" : "官方来源"}</strong>${officialLinks(event)}</div>
          <div class="card-links"><a href="${escapeHTML(policyHref(event.kb_topic_stem))}" target="_blank" rel="noreferrer">${state.lang === "en-US" ? "Hub Policy Topic" : "政策专题"}</a>${event.playbook_stem ? `<a href="${escapeHTML(playbookHref(event.playbook_stem))}" target="_blank" rel="noreferrer">${state.lang === "en-US" ? "Field Playbook Sample" : "实战手册样章"}</a>` : ""}${dispatchLinks(event)}<a class="event-permalink" href="?lang=${langKey()}#${escapeHTML(event.event_id)}">${state.lang === "en-US" ? "Stable link" : "固定链接"}</a></div>
        </article>`;
      }
      function renderRibbon() {
        const targets = DATA.events.filter((event) => event.precision === "day" && event.status === "upcoming" && event.date >= shanghaiDate()).sort((a, b) => a.date.localeCompare(b.date));
        const label = state.lang === "en-US" ? "Next key dates" : "近期重要节点";
        const chips = targets.map((event) => `<button class="countdown-chip" type="button" data-jump-event="${escapeHTML(event.event_id)}"><strong>${escapeHTML(countdownLabel(event))}</strong><span>${escapeHTML(event.date)} · ${escapeHTML(eventTitle(event))}</span></button>`).join("");
        document.getElementById("urgent-ribbon").innerHTML = `<div class="ribbon-label">${label}<br><small>Asia/Shanghai · ${escapeHTML(shanghaiDate())}</small></div>${chips || `<div class="ribbon-empty">${state.lang === "en-US" ? "No future exact-date milestone in the current dataset." : "当前数据集中暂无未来的具体日期节点。"}</div>`}`;
        document.querySelectorAll("#urgent-ribbon [data-jump-event]").forEach((button) => button.addEventListener("click", () => jumpToEvent(button.dataset.jumpEvent)));
      }
      function renderMonthControls() {
        const select = document.getElementById("month-select");
        select.innerHTML = MONTHS.map((month) => `<option value="${month}">${escapeHTML(monthLabel(month))}</option>`).join("");
        select.value = state.month;
        document.getElementById("month-heading").textContent = `${monthLabel(state.month)} / ${state.month}`;
        document.getElementById("month-status").textContent = state.lang === "en-US" ? `${visibleEvents().filter((event) => event.month === state.month).length} matching cards` : `${visibleEvents().filter((event) => event.month === state.month).length} 张匹配卡`;
        document.getElementById("confirmed-status").textContent = `${visibleEvents().filter((event) => event.month === state.month && event.precision === "day").length}`;
        const quickMonths = ACTIVE_MONTHS.map((month) => {
          const count = visibleEvents().filter((event) => event.month === month).length;
          return `<button class="quick-month" type="button" data-month="${month}" aria-current="${month === state.month ? "true" : "false"}">${escapeHTML(month)} (${count})</button>`;
        }).join("");
        document.getElementById("quick-months").innerHTML = quickMonths || `<span class="ribbon-empty">${state.lang === "en-US" ? "No active months" : "暂无活跃月份"}</span>`;
        document.querySelectorAll("[data-month]").forEach((button) => button.addEventListener("click", () => setMonth(button.dataset.month)));
      }
      function renderGrid() {
        const [year, monthNumber] = state.month.split("-").map(Number);
        const first = new Date(Date.UTC(year, monthNumber - 1, 1));
        const firstMondayIndex = (first.getUTCDay() + 6) % 7;
        const daysInMonth = new Date(Date.UTC(year, monthNumber, 0)).getUTCDate();
        const previousDays = new Date(Date.UTC(year, monthNumber - 1, 0)).getUTCDate();
        const weekdayNames = state.lang === "en-US" ? ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"] : ["一", "二", "三", "四", "五", "六", "日"];
        document.getElementById("weekday-row").innerHTML = weekdayNames.map((day) => `<div class="weekday">${day}</div>`).join("");
        const dayEvents = visibleEvents().filter((event) => event.month === state.month && event.precision === "day");
        const today = shanghaiDate();
        const cells = [];
        for (let index = 0; index < 42; index += 1) {
          const offset = index - firstMondayIndex + 1;
          let day = offset;
          let cellMonth = state.month;
          let adjacent = false;
          if (offset < 1) { day = previousDays + offset; adjacent = true; const previous = new Date(Date.UTC(year, monthNumber - 2, 1)); cellMonth = `${previous.getUTCFullYear()}-${String(previous.getUTCMonth() + 1).padStart(2, "0")}`; }
          if (offset > daysInMonth) { day = offset - daysInMonth; adjacent = true; const next = new Date(Date.UTC(year, monthNumber, 1)); cellMonth = `${next.getUTCFullYear()}-${String(next.getUTCMonth() + 1).padStart(2, "0")}`; }
          const date = `${cellMonth}-${String(day).padStart(2, "0")}`;
          const matching = adjacent ? [] : dayEvents.filter((event) => event.date === date);
          const isToday = !adjacent && date === today;
          const todayClass = isToday ? " today" : "";
          const eventMarkup = matching.map((event) => `<a class="calendar-event" href="#${escapeHTML(event.event_id)}" data-jump-event="${escapeHTML(event.event_id)}"><strong>${escapeHTML(eventTitle(event))}</strong><small>${escapeHTML(countdownLabel(event))}</small></a>`).join("");
          cells.push(`<div class="day-cell${adjacent ? " adjacent" : ""}${todayClass}" role="group" aria-label="${escapeHTML(date)}"><span class="day-number">${day}${isToday ? `<span class="today-note"> · ${state.lang === "en-US" ? "Today" : "今天"}</span>` : ""}</span>${eventMarkup}</div>`);
        }
        document.getElementById("calendar-grid").innerHTML = cells.join("");
        document.querySelectorAll("#calendar-grid [data-jump-event]").forEach((button) => button.addEventListener("click", (event) => { event.preventDefault(); jumpToEvent(button.dataset.jumpEvent); }));
      }
      function renderPending() {
        const pending = visibleEvents().filter((event) => event.month === state.month && event.precision === "month");
        document.getElementById("pending-list").innerHTML = pending.length ? pending.map((event) => eventCard(event, true)).join("") : `<p class="pending-empty">${state.lang === "en-US" ? "No month-only milestone matches the current filters." : "当前筛选没有仅公布月份的节点。"}</p>`;
      }
      function renderConfirmed() {
        const confirmed = visibleEvents().filter((event) => event.month === state.month && event.precision === "day");
        document.getElementById("confirmed-cards").innerHTML = confirmed.length ? confirmed.map((event) => eventCard(event)).join("") : `<p class="empty-state">${state.lang === "en-US" ? "No confirmed-date milestone matches this month and filter." : "本月与当前筛选没有已定具体日节点。"}</p>`;
      }
      function renderWindowWatchlist() {
        const windows = visibleEvents().filter((event) => event.precision === "window");
        document.getElementById("window-status").textContent = `${windows.length}`;
        document.getElementById("window-watchlist").innerHTML = windows.length ? windows.map((event) => eventCard(event)).join("") : `<p class="empty-state">${state.lang === "en-US" ? "No seasonal, TBD, or trigger-based watchlist card matches the current filters." : "当前筛选没有匹配的待定窗口或触发型观察节点。"}</p>`;
      }
      function renderMatching() {
        const matching = visibleEvents().sort((a, b) => `${a.month || "9999-99"}-${a.date || a.window_label_en || ""}`.localeCompare(`${b.month || "9999-99"}-${b.date || b.window_label_en || ""}`));
        const timelineLabel = (event) => event.precision === "window" ? (state.lang === "en-US" ? event.window_label_en : event.window_label_zh) : (event.date || event.month);
        const precisionLabel = (event) => event.precision === "day" ? (state.lang === "en-US" ? "date" : "具体日") : event.precision === "month" ? (state.lang === "en-US" ? "month" : "月份") : (state.lang === "en-US" ? "window" : "窗口");
        document.getElementById("all-matching").innerHTML = matching.length ? matching.map((event) => `<div class="timeline-row"><span class="timeline-date">${escapeHTML(timelineLabel(event))}</span><button type="button" data-jump-event="${escapeHTML(event.event_id)}">${escapeHTML(eventTitle(event))}</button><span class="timeline-count badge">${escapeHTML(labelFor(PLATFORM_LABELS, event.platform))} · ${escapeHTML(precisionLabel(event))}</span></div>`).join("") : `<p class="empty-state">${state.lang === "en-US" ? "No milestones match the current filters." : "当前筛选没有匹配节点。"}</p>`;
        document.querySelectorAll("#all-matching [data-jump-event]").forEach((button) => button.addEventListener("click", () => jumpToEvent(button.dataset.jumpEvent)));
      }
      function renderDirectory() {
        const title = state.lang === "en-US" ? "Field Playbooks Directory" : "实战手册目录 / Field Playbooks Directory";
        document.getElementById("directory-heading").textContent = title;
        document.getElementById("playbook-list").innerHTML = DATA.field_playbooks.map((playbook) => `<article class="playbook-item"><h3>${escapeHTML(state.lang === "en-US" ? playbook.title_en : playbook.title_zh)}</h3><p>${escapeHTML(state.lang === "en-US" ? playbook.summary_en : playbook.summary_zh)}</p><div class="playbook-links"><a href="${escapeHTML(`${DATA.repo_blob_base}/${playbook.stem}.zh-CN.md`)}" target="_blank" rel="noreferrer">中文</a><a href="${escapeHTML(`${DATA.repo_blob_base}/${playbook.stem}.en-US.md`)}" target="_blank" rel="noreferrer">English</a></div></article>`).join("");
      }
      function setMonth(month) {
        if (!MONTHS.includes(month)) return;
        state.month = month;
        window.history.replaceState(null, "", `${window.location.pathname}${window.location.search}#${month}`);
        render();
      }
      function jumpToEvent(eventId) {
        const event = DATA.events.find((item) => item.event_id === eventId);
        if (!event) return;
        if (!eventMatches(event)) {
          state.platform = "all";
          state.category = "all";
          state.precision = "all";
          document.getElementById("platform-filter").value = "all";
          document.getElementById("category-filter").value = "all";
          document.getElementById("precision-filter").value = "all";
        }
        if (event.month) state.month = event.month;
        render();
        window.history.replaceState(null, "", `${window.location.pathname}${window.location.search}#${encodeURIComponent(eventId)}`);
        window.setTimeout(() => {
          const target = document.getElementById(eventId);
          if (!target) return;
          target.focus({ preventScroll: true });
          target.scrollIntoView({ behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "center" });
          target.classList.add("is-target");
          window.setTimeout(() => target.classList.remove("is-target"), 2200);
        }, 0);
      }
      function render() {
        document.documentElement.lang = state.lang;
        const english = state.lang === "en-US";
        document.title = english ? "Store Compliance Calendar · Global App Marketplace Compliance Hub" : "商店合规日历 · Global App Marketplace Compliance Hub";
        document.getElementById("skip-link").textContent = english ? "Skip to calendar" : "跳至日历";
        document.getElementById("previous-month").setAttribute("aria-label", english ? "Previous month" : "上一个月份");
        document.getElementById("next-month").setAttribute("aria-label", english ? "Next month" : "下一个月份");
        document.getElementById("language-toggle").setAttribute("lang", english ? "zh-CN" : "en");
        document.getElementById("pending-heading").textContent = english ? "Announced Month · Exact Date TBD" : "本月已公告 · 日期待定";
        document.getElementById("confirmed-heading").textContent = english ? "Confirmed-Date Milestones" : "本月已定具体日节点";
        document.getElementById("window-heading").textContent = english ? "Seasonal, TBD & Trigger-Based Watchlist" : "待定窗口与触发型观察清单";
        document.querySelector("#matching-details > summary").textContent = english ? "All matching milestones across months (" + visibleEvents().length + ")" : "跨月全量匹配清单（" + visibleEvents().length + "）";
        document.getElementById("snapshot-date").textContent = DATA.snapshot_date;
        document.getElementById("markdown-calendar-link").href = `${DATA.repo_blob_base}/docs/operations/deadlines/README.${state.lang}.md`;
        document.getElementById("markdown-calendar-link").textContent = state.lang === "en-US" ? "Markdown Calendar" : "日历文档 / Markdown Calendar";
        document.getElementById("field-playbooks-link").href = `${DATA.repo_blob_base}/docs/operations/field-playbooks/README.${state.lang}.md`;
        document.getElementById("field-playbooks-link").textContent = state.lang === "en-US" ? "Field Playbooks" : "实战手册 / Field Playbooks";
        document.getElementById("language-toggle").textContent = state.lang === "en-US" ? "简体中文" : "English";
        document.getElementById("brand-subtitle").textContent = state.lang === "en-US" ? "Store compliance calendar · official sources, operational action" : "全球应用商店合规日历　|　公开官源与执行动作";
        document.getElementById("previous-month").disabled = MONTHS.indexOf(state.month) <= 0;
        document.getElementById("next-month").disabled = MONTHS.indexOf(state.month) >= MONTHS.length - 1;
        renderRibbon();
        renderMonthControls();
        renderGrid();
        renderPending();
        renderConfirmed();
        renderWindowWatchlist();
        renderMatching();
        renderDirectory();
      }

      document.getElementById("month-select").addEventListener("change", (event) => setMonth(event.target.value));
      document.getElementById("previous-month").addEventListener("click", () => setMonth(MONTHS[Math.max(0, MONTHS.indexOf(state.month) - 1)]));
      document.getElementById("next-month").addEventListener("click", () => setMonth(MONTHS[Math.min(MONTHS.length - 1, MONTHS.indexOf(state.month) + 1)]));
      document.getElementById("platform-filter").addEventListener("change", (event) => { state.platform = event.target.value; render(); });
      document.getElementById("category-filter").addEventListener("change", (event) => { state.category = event.target.value; render(); });
      document.getElementById("precision-filter").addEventListener("change", (event) => { state.precision = event.target.value; render(); });
      document.getElementById("reset-filters").addEventListener("click", () => { state.platform = "all"; state.category = "all"; state.precision = "all"; document.getElementById("platform-filter").value = "all"; document.getElementById("category-filter").value = "all"; document.getElementById("precision-filter").value = "all"; render(); });
      document.getElementById("language-toggle").addEventListener("click", () => {
        state.lang = state.lang === "en-US" ? "zh-CN" : "en-US";
        const storage = safeStorage();
        try { if (storage) storage.setItem("calendar-language", state.lang); } catch (_error) { /* localStorage can be unavailable in file:// mode */ }
        const url = new URL(window.location.href);
        url.searchParams.set("lang", state.lang === "en-US" ? "en" : "zh");
        window.history.replaceState(null, "", `${url.pathname}${url.search}${window.location.hash}`);
        render();
      });
      window.addEventListener("hashchange", () => {
        const hash = readHash();
        const event = DATA.events.find((item) => item.event_id === hash);
        if (event) jumpToEvent(event.event_id);
        else if (MONTHS.includes(hash)) setMonth(hash);
      });
      let lastCalendarDay = shanghaiDate();
      window.setInterval(() => { const day = shanghaiDate(); if (day !== lastCalendarDay) { lastCalendarDay = day; render(); } }, 60000);
      render();
      const initialTarget = DATA.events.find((item) => item.event_id === readHash());
      if (initialTarget) jumpToEvent(initialTarget.event_id);
    })();
  </script>
</body>
</html>
'''


def _safe_json_for_script(payload: dict[str, Any]) -> str:
    """Serialize JSON for a script tag without allowing a value to close it."""
    serialized = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    return re.sub(r"</script", r"<\\/script", serialized, flags=re.IGNORECASE)


def load_dispatch_crosswalk(events, path):
    """Export only reviewed stable hyperlinks; fail closed on identity/date/source drift."""
    if not path.exists():
        return {}
    doc = json.loads(path.read_text(encoding="utf-8"))
    if set(doc) != {"schema_version", "dispatch_revision", "hub_revision", "reviewed_at", "links"} or doc["schema_version"] != "lonelycloud-dispatch-hub-crosswalk/v1":
        raise ValueError("invalid crosswalk envelope")
    by_id = {item["event_id"]: item for item in events}
    out = {}
    seen = set()
    for row in doc["links"]:
        if set(row) != {"dispatch_event_id", "hub_event_id", "relation", "official_url", "date", "month", "precision"}:
            raise ValueError("invalid crosswalk fields")
        d, h = row["dispatch_event_id"], row["hub_event_id"]
        if not isinstance(d, str) or not re.fullmatch(r"[a-z0-9][a-z0-9-]{2,160}", d) or h not in by_id or (d, h) in seen:
            raise ValueError("invalid or duplicate crosswalk identity")
        event = by_id[h]
        if any(row[key] != event[key] for key in ("date", "month", "precision")) or row["official_url"] not in {source["url"] for source in event["official_sources"]}:
            raise ValueError("crosswalk date or official-source drift")
        if row["relation"] not in {"deadline", "implementation", "obligation", "month_preview", "window_watch"}:
            raise ValueError("invalid crosswalk relation")
        if (row["precision"] == "window") != (row["relation"] == "window_watch") or (row["precision"] == "month") != (row["relation"] == "month_preview"):
            raise ValueError("crosswalk relation/precision mismatch")
        seen.add((d, h))
        out.setdefault(h, []).append({"dispatch_event_id": d, "relation": row["relation"]})
    return out


def render_html(payload: dict[str, Any], docs_root: Path) -> str:
    """Render the self-contained interactive calendar from the validated payload."""
    validate_events(payload)
    missing = find_missing_stems(payload["events"], docs_root) + find_missing_playbook_descriptors(docs_root)
    if missing:
        raise ValueError("missing bilingual document stems:\n" + "\n".join(sorted(set(missing))))
    embedded = {
        "schema_version": payload.get("schema_version", 1),
        "snapshot_date": payload["snapshot_date"],
        "timezone": payload["timezone"],
        "repo_blob_base": REPO_BLOB_BASE,
        "repo_home": REPO_HOME,
        "events": payload["events"],
        "field_playbooks": FIELD_PLAYBOOKS,
        "dispatch_links": load_dispatch_crosswalk(payload["events"], docs_root.parent / "data/calendar/dispatch-crosswalk.json"),
    }
    return HTML_TEMPLATE.replace("__CALENDAR_DATA__", _safe_json_for_script(embedded))


def render_calendar(payload: dict[str, Any], docs_root: Path, language: str) -> str:
    """Render one locale deterministically, then pass it through GitHub UX normalization."""
    validate_events(payload)
    snapshot = payload["snapshot_date"]
    upcoming, month_only, windows, recently_passed = partition_events(payload["events"], snapshot)
    lines = [_front_matter(language), ""]
    if language == "zh-CN":
        lines += [
            f"## 1. 精确日期倒计时（`precision: day`，基准日：`{snapshot}` 北京时间 UTC+8）",
            "",
            "仅对明确公布具体日期且尚未过去的节点计算倒计时；月份窗口不会被填入虚构日期。基准日是计算日，不代表全部来源重新核验；每张卡保留自身核查日期。",
            "",
        ]
    else:
        lines += [
            f"## 1. Confirmed Date Countdowns (`precision: day`, Baseline: `{snapshot}` Asia/Shanghai)",
            "",
            "Only published exact dates that have not passed receive a countdown; month windows are never assigned synthetic days. The baseline is the calculation date, not a full source refresh; each card retains its own checked date.",
            "",
        ]
    lines += _render_date_table(upcoming, snapshot, docs_root, language)
    lines += ["", ""]

    if language == "zh-CN":
        lines += [
            "## 2. 按月已公告 · 具体日期待定（不占具体日期格，不生成假倒计时）",
            "",
            "每张卡保持独立排期与独立来源；只有官方公开具体日后才按原 `event_id` 原地升级。",
            "",
        ]
    else:
        lines += [
            "## 2. Month-Announced · Exact Date TBD (No Synthetic Day or Fake Countdown)",
            "",
            "Each card keeps its own milestone and source; promote the original `event_id` only when an official exact day is published.",
            "",
        ]
    month_groups: dict[str, list[dict[str, Any]]] = {}
    for event in month_only:
        month_groups.setdefault(event["month"], []).append(event)
    for month, events in sorted(month_groups.items()):
        lines += [f"### 📅 {month}", "", *_render_month_table(events, docs_root, language), ""]
    lines += [""]

    if language == "zh-CN":
        lines += [
            "## 3. 待定窗口与触发型观察清单（`precision: window`，不占月历格、不设倒计时）",
            "",
            "以下事项只有季节窗口、待公布时间或外部通知/交易触发条件；它们不填入任何月份或日期，也不生成倒计时。",
            "",
        ]
    else:
        lines += [
            "## 3. Seasonal, TBD & Trigger-Based Watchlist (`precision: window`, no month cell or countdown)",
            "",
            "These cards have only a seasonal window, an unpublished timing, or an external notice/transaction trigger; they never receive a synthetic month, day, or countdown.",
            "",
        ]
    lines += _render_window_table(windows, docs_root, language)
    lines += ["", ""]

    if language == "zh-CN":
        lines += [
            "## 4. 近期已过日期节点复盘",
            "",
            "以下节点不再计入 upcoming 倒计时；若日精度卡的日期早于新的 `snapshot_date`，渲染器会自动将其移动到本节。",
            "",
            "<details>",
            "<summary>展开查看近期已过日期节点</summary>",
            "",
        ]
    else:
        lines += [
            "## 4. Recently Passed Checkpoints",
            "",
            "These checkpoints are not counted as upcoming; any day-precision card earlier than a new `snapshot_date` moves here automatically.",
            "",
            "<details>",
            "<summary>Expand recently passed checkpoints</summary>",
            "",
        ]
    lines += _render_recent_table(recently_passed, docs_root, language)
    lines += ["", "</details>", ""]

    if language == "zh-CN":
        lines += [
            "## 5. 日历治理红线与官方总表直达",
            "",
            "- `month` → `day` 必须原地升级：保留唯一 `event_id`，填入官方日期，并在 `history` 追加变更；严禁复制卡片或生成假倒计时。",
            "- `public-official` 表示公开官方页面说明准确日期、月份或待定条件；`official-blog-preview` 表示官方博客预告，仍需与正式截止日期总表分开；`window` 表示季节、待定或触发型观察节点。",
            "- Google Play：[官方截止日期总表](https://support.google.com/googleplay/android-developer/table/12921780?hl=en) · [Android Developers Blog](https://developer.android.com/blog)",
            "- Apple：[提交 App Store](https://developer.apple.com/app-store/submitting/) · [Upcoming Requirements](https://developer.apple.com/support/upcoming-requirements/) · [Developer News](https://developer.apple.com/news/)",
            "",
        ]
    else:
        lines += [
            "## 5. Calendar Governance Rules & Official Portals",
            "",
            "- Promote `month` → `day` in place: keep the unique `event_id`, populate the official date, and append to `history`; never duplicate a card or create a fake countdown.",
            "- `public-official` means a public official page states the date, month, or unresolved condition; `official-blog-preview` means an official blog preview that remains separate from the formal deadline table; `window` marks a seasonal, TBD, or trigger-based watchlist card.",
            "- Google Play: [Official deadlines table](https://support.google.com/googleplay/android-developer/table/12921780?hl=en) · [Android Developers Blog](https://developer.android.com/blog)",
            "- Apple: [Submitting](https://developer.apple.com/app-store/submitting/) · [Upcoming Requirements](https://developer.apple.com/support/upcoming-requirements/) · [Developer News](https://developer.apple.com/news/)",
            "",
        ]
    raw = "\n".join(lines).rstrip() + "\n"
    path = docs_root / CALENDAR_DIR / OUTPUT_NAMES[language]
    return normalize_github_ux.normalize_page_text(
        raw,
        path,
        docs_root=docs_root,
        repo_root=docs_root.parent,
    )


def _load_payload(events_path: Path) -> dict[str, Any]:
    try:
        return json.loads(events_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"invalid JSON in {events_path}: {exc}") from exc


def _write_json(events_path: Path, payload: dict[str, Any]) -> None:
    events_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def run(
    events_path: Path,
    docs_root: Path,
    *,
    html_out: Path = DEFAULT_HTML,
    as_of: Optional[str] = None,
    check_only: bool = False,
) -> int:
    payload = _load_payload(events_path)
    if as_of:
        _iso_date(as_of, "--as-of")
        payload["snapshot_date"] = as_of
    validate_events(payload)
    counts = calendar_counts(payload)
    missing = find_missing_stems(payload["events"], docs_root)
    if missing:
        raise ValueError("missing bilingual document stems:\n" + "\n".join(missing))

    if as_of and not check_only:
        _write_json(events_path, payload)

    expected = {
        language: render_calendar(payload, docs_root, language)
        for language in OUTPUT_NAMES
    }
    expected_html = render_html(payload, docs_root)
    repo_root = docs_root.parent
    readme_specs = (
        (repo_root / CALENDAR_README, _render_calendar_readme),
        (repo_root / DATA_CALENDAR_README, _render_data_calendar_readme),
    )
    expected_readmes: dict[Path, str] = {}
    stale: list[str] = []
    for readme_path, renderer in readme_specs:
        if not readme_path.is_file():
            stale.append(str(readme_path))
            continue
        expected_readmes[readme_path] = renderer(
            readme_path.read_text(encoding="utf-8"), counts, readme_path
        )
    for language, filename in OUTPUT_NAMES.items():
        output_path = docs_root / CALENDAR_DIR / filename
        if check_only:
            if not output_path.is_file() or output_path.read_text(encoding="utf-8") != expected[language]:
                stale.append(str(output_path))
        else:
            output_path.parent.mkdir(parents=True, exist_ok=True)
            output_path.write_text(expected[language], encoding="utf-8")
    if check_only:
        if not html_out.is_file() or html_out.read_text(encoding="utf-8") != expected_html:
            stale.append(str(html_out))
    else:
        html_out.parent.mkdir(parents=True, exist_ok=True)
        html_out.write_text(expected_html, encoding="utf-8")
    for readme_path, expected_readme in expected_readmes.items():
        if check_only:
            if readme_path.read_text(encoding="utf-8") != expected_readme:
                stale.append(str(readme_path))
        else:
            readme_path.parent.mkdir(parents=True, exist_ok=True)
            readme_path.write_text(expected_readme, encoding="utf-8")
    if stale:
        raise ValueError("rendered calendar is out of date:\n" + "\n".join(stale))
    print(
        f"Calendar {'check' if check_only else 'sync'} passed: {counts['total']} events "
        f"({counts['day']} day, {counts['month']} month, {counts['window']} window), "
        f"{len(expected)} locales + HTML, snapshot {payload['snapshot_date']}."
    )
    return 0


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--events", type=Path, default=DEFAULT_EVENTS)
    parser.add_argument("--docs", type=Path, default=DEFAULT_DOCS)
    parser.add_argument("--html-out", type=Path, default=DEFAULT_HTML)
    parser.add_argument("--as-of")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args(argv)
    try:
        return run(args.events, args.docs, html_out=args.html_out, as_of=args.as_of, check_only=args.check_only)
    except (OSError, ValueError) as exc:
        print(f"Calendar sync failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
