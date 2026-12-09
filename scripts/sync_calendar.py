#!/usr/bin/env python3
"""Validate and render the structured bilingual Store Compliance Calendar."""

from __future__ import annotations

import argparse
from datetime import date
import json
from pathlib import Path
import os
import sys
from typing import Any, Iterable, Optional


SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = SCRIPT_DIR.parent
sys.path.insert(0, str(SCRIPT_DIR))
import normalize_github_ux  # noqa: E402


DEFAULT_EVENTS = Path("data/calendar/events.json")
DEFAULT_DOCS = Path("docs")
CALENDAR_DIR = Path("operations/deadlines")
OUTPUT_NAMES = {
    "zh-CN": "README.zh-CN.md",
    "en-US": "README.en-US.md",
}
DAY_STATUSES = {"upcoming", "recently-passed"}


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
        if precision not in {"day", "month"}:
            raise ValueError(f"{event_id}: precision must be day or month")
        event_month = _month(event.get("month"), f"{event_id}.month")
        event_date = event.get("date")
        if precision == "month":
            if event_date is not None:
                raise ValueError(f"{event_id}: month precision requires date: null")
        else:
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
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    """Return (upcoming day cards, month-only cards, recently passed cards)."""
    baseline = _iso_date(snapshot_date, "snapshot_date")
    upcoming: list[dict[str, Any]] = []
    month_only: list[dict[str, Any]] = []
    recently_passed: list[dict[str, Any]] = []
    for event in events:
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
    recently_passed.sort(key=lambda item: (item["date"], item["event_id"]))
    return upcoming, month_only, recently_passed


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
        return {"apple": "Apple", "google-play": "Google Play", "shared": "Shared / US regulatory"}.get(platform, platform)
    return {"apple": "Apple", "google-play": "Google Play", "shared": "共性 / 美国监管"}.get(platform, platform)


def _category_label(category: str, language: str) -> str:
    if language == "en-US":
        return {
            "tax-billing": "Tax & billing",
            "regulatory": "Regulatory",
            "questionnaire-declaration": "Questionnaire / declaration",
            "technical-sdk": "Technical / SDK",
            "screenshots-assets": "Screenshots / assets",
        }.get(category, category)
    return {
        "tax-billing": "税务 / 计费",
        "regulatory": "法规监管",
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


def render_calendar(payload: dict[str, Any], docs_root: Path, language: str) -> str:
    """Render one locale deterministically, then pass it through GitHub UX normalization."""
    validate_events(payload)
    snapshot = payload["snapshot_date"]
    upcoming, month_only, recently_passed = partition_events(payload["events"], snapshot)
    lines = [_front_matter(language), ""]
    if language == "zh-CN":
        lines += [
            "## 1. 精确日期倒计时（`precision: day`，基准日：`2026-12-09` 北京时间 UTC+8）",
            "",
            "仅对明确公布具体日期且尚未过去的节点计算倒计时；月份窗口不会被填入虚构日期。",
            "",
        ]
    else:
        lines += [
            "## 1. Confirmed Date Countdowns (`precision: day`, Baseline: `2026-12-09` Asia/Shanghai)",
            "",
            "Only published exact dates that have not passed receive a countdown; month windows are never assigned synthetic days.",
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
            "## 3. 近期已生效节点复盘",
            "",
            "以下节点不再计入 upcoming 倒计时；若日精度卡的日期早于新的 `snapshot_date`，渲染器会自动将其移动到本节。",
            "",
            "<details>",
            "<summary>展开查看近期已生效节点</summary>",
            "",
        ]
    else:
        lines += [
            "## 3. Recently Effective Checkpoints",
            "",
            "These checkpoints are not counted as upcoming; any day-precision card earlier than a new `snapshot_date` moves here automatically.",
            "",
            "<details>",
            "<summary>Expand recently effective checkpoints</summary>",
            "",
        ]
    lines += _render_recent_table(recently_passed, docs_root, language)
    lines += ["", "</details>", ""]

    if language == "zh-CN":
        lines += [
            "## 4. 日历治理红线与官方总表直达",
            "",
            "- `month` → `day` 必须原地升级：保留唯一 `event_id`，填入官方日期，并在 `history` 追加变更；严禁复制卡片或生成假倒计时。",
            "- `public-official` 表示公开官方页面已经写明日期或月份；`official-blog-preview` 表示官方博客预告，仍需与正式截止日期总表分开；`regulatory-statute` 表示法规法定节点。",
            "- Google Play：[官方截止日期总表](https://support.google.com/googleplay/android-developer/table/12921780?hl=en) · [Android Developers Blog](https://developer.android.com/blog)",
            "- Apple：[提交 App Store](https://developer.apple.com/app-store/submitting/) · [Upcoming Requirements](https://developer.apple.com/support/upcoming-requirements/) · [Developer News](https://developer.apple.com/news/)",
            "",
        ]
    else:
        lines += [
            "## 4. Calendar Governance Rules & Official Portals",
            "",
            "- Promote `month` → `day` in place: keep the unique `event_id`, populate the official date, and append to `history`; never duplicate a card or create a fake countdown.",
            "- `public-official` means a public official page states the date or month; `official-blog-preview` means an official blog preview that remains separate from the formal deadline table; `regulatory-statute` marks a statutory milestone.",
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


def run(events_path: Path, docs_root: Path, *, as_of: Optional[str] = None, check_only: bool = False) -> int:
    payload = _load_payload(events_path)
    if as_of:
        _iso_date(as_of, "--as-of")
        payload["snapshot_date"] = as_of
    validate_events(payload)
    if len(payload["events"]) != 16:
        raise ValueError(f"expected exactly 16 calendar events, found {len(payload['events'])}")
    missing = find_missing_stems(payload["events"], docs_root)
    if missing:
        raise ValueError("missing bilingual document stems:\n" + "\n".join(missing))

    if as_of and not check_only:
        _write_json(events_path, payload)

    expected = {
        language: render_calendar(payload, docs_root, language)
        for language in OUTPUT_NAMES
    }
    stale: list[str] = []
    for language, filename in OUTPUT_NAMES.items():
        output_path = docs_root / CALENDAR_DIR / filename
        if check_only:
            if not output_path.is_file() or output_path.read_text(encoding="utf-8") != expected[language]:
                stale.append(str(output_path))
        else:
            output_path.parent.mkdir(parents=True, exist_ok=True)
            output_path.write_text(expected[language], encoding="utf-8")
    if stale:
        raise ValueError("rendered calendar is out of date:\n" + "\n".join(stale))
    print(
        f"Calendar {'check' if check_only else 'sync'} passed: {len(payload['events'])} events, "
        f"{len(expected)} locales, snapshot {payload['snapshot_date']}."
    )
    return 0


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--events", type=Path, default=DEFAULT_EVENTS)
    parser.add_argument("--docs", type=Path, default=DEFAULT_DOCS)
    parser.add_argument("--as-of")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args(argv)
    try:
        return run(args.events, args.docs, as_of=args.as_of, check_only=args.check_only)
    except (OSError, ValueError) as exc:
        print(f"Calendar sync failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
