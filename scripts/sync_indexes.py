#!/usr/bin/env python3
"""Deterministically generate categorized platform maps and GitHub directory READMEs."""

from __future__ import annotations

import argparse
import os
from pathlib import Path
import re
import sys
from typing import Any, Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kb_core  # noqa: E402
import normalize_github_ux  # noqa: E402


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
CHECKED_DATE = "2026-12-09"
REVIEW_DUE = "2027-03-09"
SOURCE_LEDGER_SNAPSHOT_DATE = "2026-12-05"
SOURCE_LEDGER_BASELINE_PAIRS = 85

APPLE_GROUPS = [
    (
        "app-review",
        "1. 审核指南总纲与规则模型",
        "1. App Review Guidelines & Rule Models",
        {"app-review-guidelines"},
    ),
    (
        "privacy",
        "2. 隐私披露、权限与账户生命周期",
        "2. Privacy, Permissions & Account Lifecycle",
        {"privacy"},
    ),
    (
        "payments",
        "3. 内购（IAP）、订阅与外部购买路径",
        "3. In-App Purchase, Subscriptions & External Purchase",
        {"payments"},
    ),
    (
        "safety-regional",
        "4. 内容安全、年龄分级与地区店面条款",
        "4. Content Safety, Age Ratings & Regional Storefronts",
        {"safety", "age-ratings", "regional"},
    ),
    (
        "rejections",
        "6. 高频拒审条款拆解与排障手册",
        "6. High-Frequency Rejection Playbooks",
        {"rejections"},
    ),
    (
        "workflow-news",
        "5. 提审准备、审核流程、协议与动态证据",
        "5. Pre-Submission, Review Workflow, Agreements & Evidence",
        set(),  # explicit catch-all for workflow, agreement, news, and other topics
    ),
]

GOOGLE_GROUPS = [
    (
        "core",
        "1. 核心协议、合并版政策与政策中心",
        "1. Core Agreements, Consolidated Policy & Policy Center",
        {
            "developer-distribution-agreement",
            "developer-program-policy",
            "google-play-developer-policy-center",
            "play-console-terms",
            "trader-status-declaration",
            "app-policy-scope-intake",
            "google-play-policy-operations",
        },
    ),
    (
        "privacy-sdk",
        "2. 用户数据、Data Safety、账户删除与 SDK 供应链",
        "2. User Data, Data Safety, Account Deletion & SDK Supply Chain",
        {
            "user-data",
            "data-safety",
            "account-deletion",
            "advertising-id",
            "android-privacy-checklist",
            "sdk-requirements",
            "user-data-policy-references",
            "spyware-and-data-exfiltration",
        },
    ),
    (
        "permissions-api",
        "3. 敏感权限、设备能力与目标 API 级别",
        "3. Sensitive Permissions, Device Capabilities & Target API",
        {
            "sensitive-permissions",
            "permissions-declaration",
            "background-location",
            "contacts-location-permissions",
            "photo-video-permissions",
            "sms-call-log",
            "foreground-services-and-geofencing",
            "target-api",
            "vpnservice-policy-and-implementation",
            "health-apps-and-health-connect",
            "device-and-network-abuse",
            "play-integrity-api",
        },
    ),
    (
        "billing-regional",
        "4. 支付计费、订阅与地区外部链接计划",
        "4. Billing, Subscriptions & Regional External Link Programs",
        {
            "payments",
            "eea-general-conditions",
            "us-external-content-links",
            "country-specific-distribution",
        },
    ),
    (
        "safety-families",
        "5. 内容安全、UGC、AI 生成内容与未成年人保护",
        "5. Content Safety, UGC, AI Content & Child Safety",
        {
            "user-generated-content",
            "ai-generated-content",
            "inappropriate-content",
            "content-ratings",
            "age-restricted-child-safety",
            "families-self-certified-ads-program",
            "child-safety-dsa-transparency",
            "child-safety-regional-reporting",
            "deceptive-behavior",
            "misrepresentation",
            "impersonation",
            "intellectual-property",
            "illegal-activities",
            "malware",
            "mobile-unwanted-software",
            "spam-and-functionality",
        },
    ),
    (
        "verticals",
        "6. 广告商业化与受监管垂直行业",
        "6. Advertising & Regulated Vertical Categories",
        {
            "ads-and-advertising",
            "financial-services-and-loans",
            "real-money-gambling",
            "prediction-market-pilot",
            "crypto-assets-and-nfts",
            "news-and-magazines",
            "google-play-books-content-policies",
        },
    ),
    (
        "console-ops-archive",
        "7. Play Console 运营、提审发布、申诉与生态档案",
        "7. Play Console, Release Workflow, Appeals & Policy Archives",
        set(),  # catch-all for remaining Console, publishing, XR, verification, archive & ledger topics
    ),
]


def _extract_h1(markdown_text: str) -> str:
    _, body = kb_core.split_front_matter(markdown_text)
    match = re.search(r"(?m)^#\s+(.+?)\s*$", body)
    return match.group(1).strip() if match else "Untitled"


def _clean_zh_title(raw_title: str) -> str:
    parenthesis_depth = 0
    for index, char in enumerate(raw_title):
        if char in "（(":
            parenthesis_depth += 1
            continue
        if char in "）)":
            parenthesis_depth = max(0, parenthesis_depth - 1)
            continue
        if parenthesis_depth or raw_title[index : index + 3] != " / ":
            continue

        suffix = raw_title[index + 3 :].strip()
        letters = [character for character in suffix if character.isalpha()]
        latin_letters = [character for character in letters if character.isascii()]
        if latin_letters and len(latin_letters) > len(letters) - len(latin_letters):
            return raw_title[:index].strip()
    return raw_title


def _collect_section_topics(section_dir: Path) -> list[dict[str, Any]]:
    topics: list[dict[str, Any]] = []
    for zh_path in sorted(section_dir.rglob("*.zh-CN.md")):
        if zh_path == section_dir / "README.zh-CN.md":
            continue
        en_path = zh_path.with_name(zh_path.name[:-9] + ".en-US.md")
        if not en_path.exists():
            continue
        zh_text = zh_path.read_text(encoding="utf-8")
        en_text = en_path.read_text(encoding="utf-8")
        fm = kb_core.parse_front_matter_structured(zh_text)
        rel_zh = zh_path.relative_to(section_dir).as_posix()
        rel_en = en_path.relative_to(section_dir).as_posix()
        top_folder = rel_zh.split("/", 1)[0] if "/" in rel_zh else ""
        topics.append(
            {
                "stem": rel_zh[:-9],
                "top_folder": top_folder,
                "rel_zh": rel_zh,
                "rel_en": rel_en,
                "zh_path": zh_path,
                "en_path": en_path,
                "title_zh": _clean_zh_title(_extract_h1(zh_text)),
                "title_en": _extract_h1(en_text),
                "id": str(fm.get("id", "")),
                "authority": str(fm.get("authority", "")),
                "status": str(fm.get("status", "")),
                "risk": str(fm.get("risk", "")),
                "checked": str(fm.get("kb_checked_at", "")),
            }
        )
    return topics


def _count_bilingual_pairs(section_dir: Path) -> int:
    """Count paired localized pages while excluding README landing pages."""
    zh = {
        path.relative_to(section_dir).as_posix()[:-9]
        for path in section_dir.rglob("*.zh-CN.md")
        if path.name != "README.zh-CN.md"
    }
    en = {
        path.relative_to(section_dir).as_posix()[:-9]
        for path in section_dir.rglob("*.en-US.md")
        if path.name != "README.en-US.md"
    }
    return len(zh & en)


def sync_source_ledger_counts(docs_root: Path = DOCS) -> int:
    """Synchronize the Google Play source-ledger historical/current pair counts."""
    google_dir = docs_root / "google-play"
    current_pairs = _count_bilingual_pairs(google_dir)
    ledger_files = {
        "zh-CN": google_dir / "source-ledger" / "source-ledger.zh-CN.md",
        "en-US": google_dir / "source-ledger" / "source-ledger.en-US.md",
    }
    replacements = {
        "zh-CN": (
            rf"^对照于 {re.escape(SOURCE_LEDGER_SNAPSHOT_DATE)}.*?$",
            f"对照于 {SOURCE_LEDGER_SNAPSHOT_DATE} 完成时，历史对照基线为 {SOURCE_LEDGER_BASELINE_PAIRS} 对双语专题；当前 `docs/google-play/` 目录（不含分区 README）动态实测为 {current_pairs} 对双语专题。",
        ),
        "en-US": (
            rf"^(?:The comparison was completed on {re.escape(SOURCE_LEDGER_SNAPSHOT_DATE)}\.|At the {re.escape(SOURCE_LEDGER_SNAPSHOT_DATE)} comparison snapshot,).*?$",
            f"At the {SOURCE_LEDGER_SNAPSHOT_DATE} comparison snapshot, the historical comparison baseline was {SOURCE_LEDGER_BASELINE_PAIRS} bilingual topic pairs; the current `docs/google-play` directory (excluding section READMEs) dynamically measures {current_pairs} bilingual topic pairs.",
        ),
    }
    for language, path in ledger_files.items():
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        pattern, replacement = replacements[language]
        updated, count = re.subn(pattern, replacement, text, count=1, flags=re.MULTILINE)
        if count != 1:
            raise ValueError(f"{path}: source-ledger count sentence is missing or ambiguous")
        path.write_text(updated, encoding="utf-8")
    return current_pairs


def _partition_topics(
    topics: list[dict[str, Any]],
    group_defs: list[tuple[str, str, str, set[str]]],
) -> list[tuple[str, str, str, list[dict[str, Any]]]]:
    assigned: set[str] = set()
    grouped: list[tuple[str, str, str, list[dict[str, Any]]]] = []
    for slug, zh_heading, en_heading, folders in group_defs[:-1]:
        bucket = [t for t in topics if t["top_folder"] in folders]
        for item in bucket:
            assigned.add(item["stem"])
        grouped.append((slug, zh_heading, en_heading, bucket))
    last_slug, last_zh, last_en, last_folders = group_defs[-1]
    remaining = [t for t in topics if t["stem"] not in assigned and (not last_folders or t["top_folder"] in last_folders)]
    grouped.append((last_slug, last_zh, last_en, remaining))
    return grouped


def _render_topic_table(items: list[dict[str, Any]], lang: str) -> str:
    if lang == "zh-CN":
        lines = [
            "| 专题 | 权威等级 | 状态 | 风险 | 核查日 | 英文对照 |",
            "| --- | --- | --- | --- | --- | --- |",
        ]
        for t in items:
            lines.append(
                f"| [{t['title_zh']}]({t['rel_zh']}) | `{t['authority']}` | `{t['status']}` | `{t['risk']}` | `{t['checked']}` | [English]({t['rel_en']}) |"
            )
    else:
        lines = [
            "| Topic | Authority | Status | Risk | Checked | 中文对照 |",
            "| --- | --- | --- | --- | --- | --- |",
        ]
        for t in items:
            lines.append(
                f"| [{t['title_en']}]({t['rel_en']}) | `{t['authority']}` | `{t['status']}` | `{t['risk']}` | `{t['checked']}` | [简体中文]({t['rel_zh']}) |"
            )
    return "\n".join(lines)


def _write_normalized(path: Path, raw_markdown: str, docs_root: Path, repo_root: Path) -> None:
    if kb_core.page_language(path) is not None:
        final_text = normalize_github_ux.normalize_page_text(
            raw_markdown, path, docs_root=docs_root, repo_root=repo_root
        )
    else:
        final_text = raw_markdown.rstrip() + "\n"
    path.write_text(final_text, encoding="utf-8")


def _sync_apple_maps(docs_root: Path, repo_root: Path) -> int:
    sec_dir = docs_root / "apple-app-store"
    topics = _collect_section_topics(sec_dir)
    grouped = _partition_topics(topics, APPLE_GROUPS)
    grouped.sort(key=lambda item: int(item[1].split(".", 1)[0]))

    zh_sections = "\n\n".join(
        f"## {zh_h}\n\n{_render_topic_table(items, 'zh-CN')}"
        for _, zh_h, _, items in grouped
        if items
    )
    en_sections = "\n\n".join(
        f"## {en_h}\n\n{_render_topic_table(items, 'en-US')}"
        for _, _, en_h, items in grouped
        if items
    )

    zh_doc = f"""---
id: navigation.apple-app-store
platform: apple
language: zh-CN
authority: editorial
status: current
kb_checked_at: {CHECKED_DATE}
review_due: {REVIEW_DUE}
regions: [global]
topics: [apple, app-review, privacy, payments, regional]
coverage_status: entry-map
risk: high
owner: platform-apple
---

# Apple App Store 专题地图

本目录按 **6 大合规领域** 收录 Apple App Review、App Store Connect、隐私清单、内购订阅、儿童/UGC、拒审排障及地区店面条款的全部 **{len(topics)} 对双语专题**。

> [!IMPORTANT]
> 英文官方页面与当前《Apple Developer Program 许可协议》是效力基准；中国大陆上架的 ICP 备案要求与社区个案记录另见 [Apple 中国大陆上架专题](../regions/china/apple-app-store-release.zh-CN.md)。

{zh_sections}

## 官方直达入口

- [Apple App Review Guidelines (English)](https://developer.apple.com/app-store/review/guidelines/) · [App 审核指南（简体中文）](https://developer.apple.com/cn/app-store/review/guidelines/)
- [App Store Connect Help](https://developer.apple.com/help/app-store-connect/)
- [Apple Developer News](https://developer.apple.com/news/)
"""

    en_doc = f"""---
id: navigation.apple-app-store
platform: apple
language: en-US
authority: editorial
status: current
kb_checked_at: {CHECKED_DATE}
review_due: {REVIEW_DUE}
regions: [global]
topics: [apple, app-review, privacy, payments, regional]
coverage_status: entry-map
risk: high
owner: platform-apple
---

# Apple App Store Topic Map

This directory organizes all **{len(topics)} paired bilingual Apple topics** across **6 compliance domains** covering App Review Guidelines, privacy manifests, StoreKit/billing, child safety, rejection playbooks, and submission workflows.

> [!IMPORTANT]
> Live English Apple documentation and the current Apple Developer Program License Agreement control. For China mainland ICP filing rules and community-recorded support boundaries, see [Apple China Mainland Distribution](../regions/china/apple-app-store-release.en-US.md).

{en_sections}

## Official Portals

- [Apple App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)
- [App Store Connect Help](https://developer.apple.com/help/app-store-connect/)
- [Apple Developer News](https://developer.apple.com/news/)
"""

    compat_md = f"""# Apple App Store / Apple 应用商店合规专题

🌐 **选择语言版本 / Choose Language:** **[简体中文完整分组地图](README.zh-CN.md)** · **[English Categorized Map](README.en-US.md)** · 🏠 [返回上级 / Docs Root](../README.md)

本目录共收录 **{len(topics)} 对中英双语专题**，涵盖 6 大领域：

| 领域 / Domain | 简体中文入口 | English Entry |
| --- | --- | --- |
| 1. 审核指南与规则拆解 / App Review Guidelines | [查看分组](README.zh-CN.md) | [View Domain](README.en-US.md) |
| 2. 隐私清单、ATT 与账户删除 / Privacy & Account Deletion | [隐私子目录](privacy/README.md) | [Privacy Folder](privacy/README.md) |
| 3. 内购、订阅与外部购买 / Payments & External Purchase | [支付子目录](payments/README.md) | [Payments Folder](payments/README.md) |
| 4. 内容安全、年龄分级与店面 / Safety, Age Ratings & Regional | [安全子目录](safety/README.md) · [中国大陆 ICP](../regions/china/apple-app-store-release.zh-CN.md) | [Safety Folder](safety/README.md) · [China ICP](../regions/china/apple-app-store-release.en-US.md) |
| 5. 提审清单、流程与动态证据 / Submission, Workflow & News | [提审清单](pre-submission/submission-checklist.zh-CN.md) | [Submission Checklist](pre-submission/submission-checklist.en-US.md) |
| 6. 高频拒审条款拆解与排障 / High-Frequency Rejection Playbooks | [拒审专题](rejections/README.md) | [Rejection Playbooks](rejections/README.md) |
"""

    _write_normalized(sec_dir / "README.zh-CN.md", zh_doc, docs_root, repo_root)
    _write_normalized(sec_dir / "README.en-US.md", en_doc, docs_root, repo_root)
    _write_normalized(sec_dir / "README.md", compat_md, docs_root, repo_root)
    return len(topics)


def _sync_google_maps(docs_root: Path, repo_root: Path) -> int:
    sec_dir = docs_root / "google-play"
    topics = _collect_section_topics(sec_dir)
    grouped = _partition_topics(topics, GOOGLE_GROUPS)

    zh_sections = "\n\n".join(
        f"## {zh_h}（{len(items)} 篇）\n\n{_render_topic_table(items, 'zh-CN')}"
        for _, zh_h, _, items in grouped
        if items
    )
    en_sections = "\n\n".join(
        f"## {en_h} ({len(items)} topics)\n\n{_render_topic_table(items, 'en-US')}"
        for _, _, en_h, items in grouped
        if items
    )

    zh_doc = f"""---
id: navigation.google-play
platform: google-play
language: zh-CN
authority: editorial
status: current
kb_checked_at: {CHECKED_DATE}
review_due: {REVIEW_DUE}
regions: [global]
topics: [google-play, policy, data-safety, payments, release]
coverage_status: entry-map
risk: high
owner: platform-google
---

# Google Play 专题地图（7 大业务域全集）

本目录按研发与合规决策路径，将全部 **{len(topics)} 对 Google Play 双语专题**划分为 **7 大业务域**，涵盖强制政策、控制台申报、Android API 实现边界、地区专项计划及历史政策档案。

> [!IMPORTANT]
> 英文官方政策页、Play Console Help 与当前《开发者分发协议》是效力基准；**2027-01-27** 等未来生效预告已在对应专题内与现行规则严格隔离。

{zh_sections}

## 官方直达入口

- [Google Play Developer Policy Center](https://play.google.com/about/developer-content-policy/)
- [Google Play Policy Deadlines](https://support.google.com/googleplay/android-developer/table/12921780?hl=en)
- [Google Play Console Help](https://support.google.com/googleplay/android-developer/)
"""

    en_doc = f"""---
id: navigation.google-play
platform: google-play
language: en-US
authority: editorial
status: current
kb_checked_at: {CHECKED_DATE}
review_due: {REVIEW_DUE}
regions: [global]
topics: [google-play, policy, data-safety, payments, release]
coverage_status: entry-map
risk: high
owner: platform-google
---

# Google Play Categorized Topic Map (All 7 Domains)

This directory organizes all **{len(topics)} paired bilingual Google Play topics** into **7 engineering and compliance domains**, separating binding Developer Program Policies from operational Console workflows, Android SDK notes, future previews, and historical archives.

> [!IMPORTANT]
> Live English Google Play policies, Play Console Help, and the Developer Distribution Agreement control. Future-dated previews (such as **2027-01-27** permission changes) are kept strictly separate from current obligations.

{en_sections}

## Official Portals

- [Google Play Developer Policy Center](https://play.google.com/about/developer-content-policy/)
- [Google Play Policy Deadlines](https://support.google.com/googleplay/android-developer/table/12921780?hl=en)
- [Google Play Console Help](https://support.google.com/googleplay/android-developer/)
"""

    compat_rows = "\n".join(
        f"| {zh_h} / {en_h.split('. ', 1)[1]} | {len(items)} 对 | [中文列表](README.zh-CN.md) · [English List](README.en-US.md) |"
        for _, zh_h, en_h, items in grouped
        if items
    )
    compat_md = f"""# Google Play 应用商店合规专题全集

🌐 **选择语言版本 / Choose Language:** **[简体中文 7 大领域完整地图（{len(topics)} 篇）](README.zh-CN.md)** · **[English 7-Domain Categorized Map ({len(topics)} topics)](README.en-US.md)** · 🏠 [返回上级 / Docs Root](../README.md)

| 业务域分组 / Compliance Domain | 专题规模 | 快速跳转 |
| --- | ---: | --- |
{compat_rows}

## 高频必读直达 / Top Fast Paths
- [开发者分发协议 / DDA](developer-distribution-agreement/developer-distribution-agreement.zh-CN.md) · [English](developer-distribution-agreement/developer-distribution-agreement.en-US.md)
- [合并版开发者计划政策 / Consolidated Policy](developer-program-policy/developer-program-policy.zh-CN.md) · [English](developer-program-policy/developer-program-policy.en-US.md)
- [用户数据 / User Data](user-data/user-data.zh-CN.md) · [English](user-data/user-data.en-US.md)
- [数据安全表单与基线 / Data Safety](data-safety/data-safety.zh-CN.md) · [English](data-safety/data-safety.en-US.md)
- [付款、计费与订阅 / Payments & Subscriptions](payments/payments-and-subscriptions.zh-CN.md) · [English](payments/payments-and-subscriptions.en-US.md)
- [政策执行控制总表 / Policy Operations Register](google-play-policy-operations/google-play-policy-operations.zh-CN.md) · [English](google-play-policy-operations/google-play-policy-operations.en-US.md)
- [Action Required 邮件分流 / Action Required Email Triage](action-required-email-triage/action-required-email-triage.zh-CN.md) · [English](action-required-email-triage/action-required-email-triage.en-US.md)
- [高频拒审排障 / Common Rejection Playbooks](common-rejection-playbooks/common-rejection-playbooks.zh-CN.md) · [English](common-rejection-playbooks/common-rejection-playbooks.en-US.md)
"""

    _write_normalized(sec_dir / "README.zh-CN.md", zh_doc, docs_root, repo_root)
    _write_normalized(sec_dir / "README.en-US.md", en_doc, docs_root, repo_root)
    _write_normalized(sec_dir / "README.md", compat_md, docs_root, repo_root)
    return len(topics)


def _sync_regions_and_shared(docs_root: Path, repo_root: Path) -> tuple[int, int, int, int]:
    # Regions
    reg_dir = docs_root / "regions"
    reg_topics = _collect_section_topics(reg_dir)
    reg_zh_table = _render_topic_table(reg_topics, "zh-CN")
    reg_en_table = _render_topic_table(reg_topics, "en-US")

    reg_zh = f"""---
id: navigation.regions
platform: regional
language: zh-CN
authority: editorial
status: current
kb_checked_at: {CHECKED_DATE}
review_due: {REVIEW_DUE}
regions: [EU, US, CN, BR, JP, KR, UK, SEA, global]
topics: [regions, storefront, legal, payments, distribution]
coverage_status: entry-map
risk: high
owner: regional
---

# 重点国家与地区合规地图

本目录按司法辖区整理当地监管框架、应用商店店面特定条款、外部支付/分发计划与发布前证据边界。**切勿将单一地区的豁免或强监管要求外推为全球通用规则。**

## 已收录司法辖区专题（{len(reg_topics)} 对）

{reg_zh_table}

## 平台侧关联地区规则

- **Apple 店面与地区购买计划：** [地区条款与店面差异](../apple-app-store/regional/terms-and-storefronts.zh-CN.md) · [日本应用商店发布地图](japan/app-marketplace-release.zh-CN.md) · [韩国应用商店发布地图](south-korea/app-marketplace-release.zh-CN.md) · [外部购买](../apple-app-store/payments/external-purchase.zh-CN.md)
- **Apple 年龄与内容分级：** [年龄分级与问卷](../apple-app-store/age-ratings/age-ratings.zh-CN.md) · [DeclaredAgeRange 年龄信号与美国州级 API](us/state-age-assurance-and-apis.zh-CN.md)
- **Google Play 地区计划：** [EEA 通用访问条件](../google-play/eea-general-conditions/eea-general-conditions.zh-CN.md) · [美国外部内容链接（ECL）](../google-play/us-external-content-links/us-external-content-links.zh-CN.md) · [特定国家/地区分发要求](../google-play/country-specific-distribution/country-specific-distribution.zh-CN.md)
"""

    reg_en = f"""---
id: navigation.regions
platform: regional
language: en-US
authority: editorial
status: current
kb_checked_at: {CHECKED_DATE}
review_due: {REVIEW_DUE}
regions: [EU, US, CN, BR, JP, KR, UK, SEA, global]
topics: [regions, storefront, legal, payments, distribution]
coverage_status: entry-map
risk: high
owner: regional
---

# Regional Compliance Maps

This directory maps jurisdiction-specific regulatory frameworks, storefront terms, alternative billing/distribution rules, and release evidence boundaries. **Never generalize a regional exception or local mandate into a global rule.**

## Jurisdictional Maps ({len(reg_topics)} pairs)

{reg_en_table}

## Related Platform Regional Rules

- **Apple Storefronts & regional purchase programs:** [Regional Terms & Storefronts](../apple-app-store/regional/terms-and-storefronts.en-US.md) · [Japan App Marketplace Release Map](japan/app-marketplace-release.en-US.md) · [South Korea App Marketplace Release Map](south-korea/app-marketplace-release.en-US.md) · [External Purchase](../apple-app-store/payments/external-purchase.en-US.md)
- **Apple age and content ratings:** [Age Ratings & Questionnaire](../apple-app-store/age-ratings/age-ratings.en-US.md) · [DeclaredAgeRange & US State Age Signal APIs](us/state-age-assurance-and-apis.en-US.md)
- **Google Play regional programs:** [EEA General Conditions](../google-play/eea-general-conditions/eea-general-conditions.en-US.md) · [US External Content Links (ECL)](../google-play/us-external-content-links/us-external-content-links.en-US.md) · [Country & Region Distribution](../google-play/country-specific-distribution/country-specific-distribution.en-US.md)
"""

    reg_compat = f"""# Regions / 重点国家与地区合规地图

🌐 **选择语言 / Language:** **[简体中文地区地图](README.zh-CN.md)** · **[English Regional Map](README.en-US.md)** · 🏠 [返回上级 / Docs Root](../README.md)

{_render_topic_table(reg_topics, 'zh-CN')}
"""
    _write_normalized(reg_dir / "README.zh-CN.md", reg_zh, docs_root, repo_root)
    _write_normalized(reg_dir / "README.en-US.md", reg_en, docs_root, repo_root)
    _write_normalized(reg_dir / "README.md", reg_compat, docs_root, repo_root)

    # Shared
    sh_dir = docs_root / "shared"
    sh_topics = _collect_section_topics(sh_dir)
    matrix_topics = [t for t in sh_topics if t["top_folder"] != "verticals"]
    vertical_topics = [t for t in sh_topics if t["top_folder"] == "verticals"]
    sh_matrix_zh_table = _render_topic_table(matrix_topics, "zh-CN")
    sh_matrix_en_table = _render_topic_table(matrix_topics, "en-US")
    sh_vertical_zh_table = _render_topic_table(vertical_topics, "zh-CN")
    sh_vertical_en_table = _render_topic_table(vertical_topics, "en-US")

    sh_zh = f"""---
id: navigation.shared-controls
platform: shared
language: zh-CN
authority: editorial
status: current
kb_checked_at: {CHECKED_DATE}
review_due: {REVIEW_DUE}
regions: [global]
topics: [shared, privacy, account, ugc, sdk, payments]
coverage_status: entry-map
risk: high
owner: privacy
---

# 跨平台共性控制与双端横向对照

对于同时上架 iOS 与 Android 的团队，本目录提供统一的合规控制基线以及 **Apple App Store ↔ Google Play 横向映射对照矩阵**。

> [!NOTE]
> 一个平台审核通过并不代表自动满足另一平台的要求；横向矩阵用于统一研发与隐私盘点口径，提交前仍须逐平台核对对应专题。

## 1. 通用控制基线与双端横向对照矩阵（{len(matrix_topics)} 对）

{sh_matrix_zh_table}

## 2. 高风险出海垂直赛道双端一页通（{len(vertical_topics)} 对）

{sh_vertical_zh_table}

## 双端对应单平台深度专题速查

- **隐私申报与清单：** [Apple App Privacy Details](../apple-app-store/privacy/app-privacy-details.zh-CN.md) · [Apple Privacy Manifest](../apple-app-store/privacy/privacy-manifest.zh-CN.md) ↔ [Google Play User Data](../google-play/user-data/user-data.zh-CN.md) · [Google Play Data Safety](../google-play/data-safety/data-safety.zh-CN.md)
- **账号与数据删除：** [Apple 账户删除](../apple-app-store/privacy/account-deletion.zh-CN.md) ↔ [Google Play 账号删除](../google-play/account-deletion/account-deletion.zh-CN.md)
- **内购、订阅与外链：** [Apple IAP](../apple-app-store/payments/in-app-purchase.zh-CN.md) · [订阅](../apple-app-store/payments/subscriptions.zh-CN.md) · [外部购买](../apple-app-store/payments/external-purchase.zh-CN.md) ↔ [Google Play 付款与订阅](../google-play/payments/payments-and-subscriptions.zh-CN.md) · [EEA 条件](../google-play/eea-general-conditions/eea-general-conditions.zh-CN.md) · [美国 ECL](../google-play/us-external-content-links/us-external-content-links.zh-CN.md)
- **儿童与 UGC 治理：** [Apple 儿童与 UGC](../apple-app-store/safety/children-and-ugc.zh-CN.md) ↔ [Google Play UGC](../google-play/user-generated-content/user-generated-content.zh-CN.md) · [儿童安全](../google-play/age-restricted-child-safety/age-restricted-child-safety.zh-CN.md)
- **第三方 SDK 供应链治理：** [双端 SDK 合规矩阵](sdk-governance/third-party-sdk-compliance-matrix.zh-CN.md) ↔ [Apple SDK 要求](../apple-app-store/pre-submission/sdk-and-os-requirements.zh-CN.md) · [Google Play SDK 要求](../google-play/sdk-requirements/sdk-requirements.zh-CN.md)
- **AIGC 与 UGC 审核治理：** [双端 AIGC/UGC 矩阵](ai-and-ugc/aigc-and-ugc-moderation-matrix.zh-CN.md) ↔ [Apple 儿童与 UGC](../apple-app-store/safety/children-and-ugc.zh-CN.md) · [Google Play AI 生成内容](../google-play/ai-generated-content/ai-generated-content.zh-CN.md)
"""

    sh_en = f"""---
id: navigation.shared-controls
platform: shared
language: en-US
authority: editorial
status: current
kb_checked_at: {CHECKED_DATE}
review_due: {REVIEW_DUE}
regions: [global]
topics: [shared, privacy, account, ugc, sdk, payments]
coverage_status: entry-map
risk: high
owner: privacy
---

# Shared Controls & Cross-Platform Comparison Matrices

For teams shipping on both iOS and Android, this directory provides unified control baselines and **side-by-side Apple App Store ↔ Google Play crosswalk matrices**.

> [!NOTE]
> Passing review on one store never automatically satisfies the other. Use these crosswalks to unify engineering and privacy data-flow intake, then verify store-specific rules in each platform topic.

## 1. Functional Baselines & Crosswalk Matrices ({len(matrix_topics)} pairs)

{sh_matrix_en_table}

## 2. High-Risk Outbound Vertical Playbooks ({len(vertical_topics)} pairs)

{sh_vertical_en_table}

## Platform-Specific Deep Dives

- **Privacy disclosures & manifests:** [Apple App Privacy Details](../apple-app-store/privacy/app-privacy-details.en-US.md) · [Apple Privacy Manifest](../apple-app-store/privacy/privacy-manifest.en-US.md) ↔ [Google Play User Data](../google-play/user-data/user-data.en-US.md) · [Google Play Data Safety](../google-play/data-safety/data-safety.en-US.md)
- **Account & data deletion:** [Apple Account Deletion](../apple-app-store/privacy/account-deletion.en-US.md) ↔ [Google Play Account Deletion](../google-play/account-deletion/account-deletion.en-US.md)
- **Billing, subscriptions & external links:** [Apple IAP](../apple-app-store/payments/in-app-purchase.en-US.md) · [Subscriptions](../apple-app-store/payments/subscriptions.en-US.md) · [External Purchase](../apple-app-store/payments/external-purchase.en-US.md) ↔ [Google Play Payments & Subscriptions](../google-play/payments/payments-and-subscriptions.en-US.md) · [EEA Conditions](../google-play/eea-general-conditions/eea-general-conditions.en-US.md) · [US ECL](../google-play/us-external-content-links/us-external-content-links.en-US.md)
- **Children & UGC moderation:** [Apple Children & UGC](../apple-app-store/safety/children-and-ugc.en-US.md) ↔ [Google Play UGC](../google-play/user-generated-content/user-generated-content.en-US.md) · [Child Safety](../google-play/age-restricted-child-safety/age-restricted-child-safety.en-US.md)
- **Third-party SDK supply chain:** [SDK Compliance Matrix](sdk-governance/third-party-sdk-compliance-matrix.en-US.md) ↔ [Apple SDK Requirements](../apple-app-store/pre-submission/sdk-and-os-requirements.en-US.md) · [Google Play SDK Requirements](../google-play/sdk-requirements/sdk-requirements.en-US.md)
- **AIGC and UGC moderation:** [AIGC/UGC Moderation Matrix](ai-and-ugc/aigc-and-ugc-moderation-matrix.en-US.md) ↔ [Apple Children & UGC](../apple-app-store/safety/children-and-ugc.en-US.md) · [Google Play AI-Generated Content](../google-play/ai-generated-content/ai-generated-content.en-US.md)
"""

    sh_compat = f"""# Shared Controls / 跨平台共性控制与对照矩阵

🌐 **选择语言 / Language:** **[简体中文对照索引](README.zh-CN.md)** · **[English Shared Controls](README.en-US.md)** · 🏠 [返回上级 / Docs Root](../README.md)

## 1. 通用控制基线与双端横向对照矩阵（{len(matrix_topics)} 对）

{_render_topic_table(matrix_topics, 'zh-CN')}

## 2. 高风险出海垂直赛道双端一页通（{len(vertical_topics)} 对）

{_render_topic_table(vertical_topics, 'zh-CN')}
"""
    _write_normalized(sh_dir / "README.zh-CN.md", sh_zh, docs_root, repo_root)
    _write_normalized(sh_dir / "README.en-US.md", sh_en, docs_root, repo_root)
    _write_normalized(sh_dir / "README.md", sh_compat, docs_root, repo_root)
    return len(reg_topics), len(sh_topics), len(matrix_topics), len(vertical_topics)


def _sync_root_navigation(
    docs_root: Path,
    repo_root: Path,
    *,
    apple_count: int,
    google_count: int,
    reg_count: int,
    shared_count: int,
    shared_matrix_count: int,
    vertical_count: int,
) -> None:
    map_dir = docs_root / "navigation"
    kb_map_zh = f"""---
id: navigation.knowledge-base-map
platform: shared
language: zh-CN
authority: editorial
status: current
kb_checked_at: {CHECKED_DATE}
review_due: {REVIEW_DUE}
regions: [global]
topics: [navigation, apple, google-play, operations, regions]
coverage_status: editorial-index
risk: medium
owner: docs-ops
---

# 双语知识库全景导航

本页提供全站各业务域的精选直达路径；查看单平台完整清单请进入对应分组地图。

## 1. 提审实操与跨平台横向对照

- **🗓️ 商店合规日历 ↔ 🧭 实战手册（署名样章）：** [商店合规日历与关键节点倒计时](../operations/deadlines/README.zh-CN.md) · [实战手册（方法论署名样章）](../operations/field-playbooks/README.zh-CN.md)
- **发版前必查：** [提交前快速检查门禁](../operations/pre-submission/quick-check.zh-CN.md) · [Apple 上架前检查清单](../apple-app-store/pre-submission/submission-checklist.zh-CN.md) · [Google Play 上架准备](../google-play/app-publishing-readiness/app-publishing-readiness.zh-CN.md)
- **双端横向对照矩阵（{shared_matrix_count} 对）：** [跨平台共性控制总入口](../shared/README.zh-CN.md) · [隐私与数据保护基线](../shared/privacy-data-protection/privacy-baseline.zh-CN.md)
- **高风险出海垂直赛道（{vertical_count} 对）：** [AI 伴侣](../shared/verticals/ai-companion-and-generative-apps.zh-CN.md) · [短剧订阅](../shared/verticals/short-drama-and-content-subscriptions.zh-CN.md) · [语聊直播](../shared/verticals/voice-chat-live-and-social-tipping.zh-CN.md) · [金融与 Web3](../shared/verticals/fintech-lending-and-crypto.zh-CN.md) · [VPN 与健康硬件](../shared/verticals/vpn-utility-and-health-hardware.zh-CN.md)
- **异常处理、简报与研发工具：** [拒审响应与申诉手册](../operations/rejection-and-appeals/README.zh-CN.md) · [商店合规日历](../operations/deadlines/README.zh-CN.md) · [双周合规动态简报](../operations/digests/README.zh-CN.md) · [代码仓提审预检 Skill](../operations/preflight-skill/preflight-skill.zh-CN.md) · [提审与弹窗模板库](../operations/templates/README.zh-CN.md) · [自动化巡检与群推送](../operations/automation/automation-and-webhooks.zh-CN.md)

## 2. Apple App Store 核心导航（共 {apple_count} 对专题）

👉 **[进入 Apple App Store 6 大领域完整地图](../apple-app-store/README.zh-CN.md)**

- **指南与流程：** [App 审核指南摘要](../apple-app-store/app-review-guidelines/guidelines-summary.zh-CN.md) · [审核准备](../apple-app-store/app-review-guidelines/review-readiness.zh-CN.md) · [审核流程与时间](../apple-app-store/review-workflow/review-workflow.zh-CN.md)
- **隐私与权限：** [Privacy Manifest](../apple-app-store/privacy/privacy-manifest.zh-CN.md) · [Required Reason API](../apple-app-store/privacy/required-reason-api.zh-CN.md) · [App Privacy Details](../apple-app-store/privacy/app-privacy-details.zh-CN.md) · [ATT 跟踪授权](../apple-app-store/privacy/app-tracking-transparency.zh-CN.md) · [账户删除](../apple-app-store/privacy/account-deletion.zh-CN.md)
- **商业化与安全：** [App 内购买（IAP）](../apple-app-store/payments/in-app-purchase.zh-CN.md) · [自动续期订阅](../apple-app-store/payments/subscriptions.zh-CN.md) · [外部购买路径](../apple-app-store/payments/external-purchase.zh-CN.md) · [儿童与 UGC](../apple-app-store/safety/children-and-ugc.zh-CN.md) · [年龄分级](../apple-app-store/age-ratings/age-ratings.zh-CN.md) · [地区店面条款](../apple-app-store/regional/terms-and-storefronts.zh-CN.md)
- **高频拒审与申诉：** [2.1/2.5.19 完整性](../apple-app-store/rejections/guideline-2-1-and-2-5-19-completeness.zh-CN.md) · [3.1.x 商业化拒审](../apple-app-store/rejections/guideline-3-1-x-monetization-and-steering.zh-CN.md) · [4.2/4.3 功能与设计垃圾](../apple-app-store/rejections/guideline-4-2-and-4-3-functionality-spam.zh-CN.md) · [4.8 登录](../apple-app-store/rejections/guideline-4-8-sign-in-with-apple.zh-CN.md)

## 3. Google Play 核心导航（共 {google_count} 对专题）

👉 **[进入 Google Play 7 大业务域完整地图](../google-play/README.zh-CN.md)**

- **协议与总纲：** [开发者分发协议（DDA）](../google-play/developer-distribution-agreement/developer-distribution-agreement.zh-CN.md) · [合并版开发者计划政策](../google-play/developer-program-policy/developer-program-policy.zh-CN.md) · [政策执行控制总表](../google-play/google-play-policy-operations/google-play-policy-operations.zh-CN.md)
- **数据与权限：** [用户数据（User Data）](../google-play/user-data/user-data.zh-CN.md) · [Data Safety 基线](../google-play/data-safety/data-safety-baseline.zh-CN.md) · [数据安全表单详解](../google-play/data-safety/data-safety.zh-CN.md) · [敏感权限与 API](../google-play/sensitive-permissions/sensitive-permissions.zh-CN.md) · [账号删除](../google-play/account-deletion/account-deletion.zh-CN.md) · [第三方 SDK 要求](../google-play/sdk-requirements/sdk-requirements.zh-CN.md)
- **商业化、发布与申诉：** [付款、计费与订阅](../google-play/payments/payments-and-subscriptions.zh-CN.md) · [目标 API 级别](../google-play/target-api/target-api-level.zh-CN.md) · [测试、审核与发布流程](../google-play/publishing/play-release-workflow.zh-CN.md) · [执行处置与申诉](../google-play/enforcement-and-appeals/enforcement-and-appeals.zh-CN.md)
- **Action Required 与拒审排障：** [邮件分流](../google-play/action-required-email-triage/action-required-email-triage.zh-CN.md) · [高频拒审排障](../google-play/common-rejection-playbooks/common-rejection-playbooks.zh-CN.md)

## 4. 重点国家与地区合规（共 {reg_count} 对专题）

👉 **[进入地区合规总地图](../regions/README.zh-CN.md)**

- [中国大陆 Apple 上架：ICP 备案与社区个案边界](../regions/china/apple-app-store-release.zh-CN.md)
- [欧盟（EU / EEA）应用商店发布地图](../regions/eu/app-marketplace-release.zh-CN.md)
- [美国应用商店发布地图](../regions/us/app-marketplace-release.zh-CN.md) · [美国州级年龄验证与 Age Signal API](../regions/us/state-age-assurance-and-apis.zh-CN.md)
- [日本应用商店发布地图](../regions/japan/app-marketplace-release.zh-CN.md)
- [韩国应用商店发布地图](../regions/south-korea/app-marketplace-release.zh-CN.md)
- [英国应用商店发布地图](../regions/uk/app-marketplace-release.zh-CN.md)
- [东南亚应用商店发布地图（印尼 / 越南 / 新加坡）](../regions/southeast-asia/app-marketplace-release.zh-CN.md)
- [巴西应用商店发布地图](../regions/brazil/app-marketplace-release.zh-CN.md)

## 5. 知识库治理与质量规范

- [来源与编辑政策](../governance/source-and-editorial-policy.zh-CN.md) · [内容覆盖与缺口矩阵](../governance/content-coverage-and-gap-matrix.zh-CN.md) · [质量门禁与自动化](../governance/quality-gates-and-automation.zh-CN.md) · [发布就绪检查清单](../governance/release-readiness.zh-CN.md)
"""

    kb_map_en = f"""---
id: navigation.knowledge-base-map
platform: shared
language: en-US
authority: editorial
status: current
kb_checked_at: {CHECKED_DATE}
review_due: {REVIEW_DUE}
regions: [global]
topics: [navigation, apple, google-play, operations, regions]
coverage_status: editorial-index
risk: medium
owner: docs-ops
---

# Bilingual Knowledge-Base Panorama Map

Curated fast paths across every compliance domain in the hub. Open each platform map for the full categorized topic tables.

## 1. Release Operations & Cross-Platform Matrices

- **🗓️ Store Compliance Calendar ↔ 🧭 Field Playbooks (Methodology Samples):** [Store Compliance Calendar & Countdowns](../operations/deadlines/README.en-US.md) · [Field Playbooks (Methodology Samples)](../operations/field-playbooks/README.en-US.md)
- **Pre-submission gates:** [Pre-Submission Quick Check](../operations/pre-submission/quick-check.en-US.md) · [Apple Submission Checklist](../apple-app-store/pre-submission/submission-checklist.en-US.md) · [Google Play Publishing Readiness](../google-play/app-publishing-readiness/app-publishing-readiness.en-US.md)
- **Cross-platform matrices ({shared_matrix_count} pairs):** [Shared Controls & Matrices](../shared/README.en-US.md) · [Privacy & Data Protection Baseline](../shared/privacy-data-protection/privacy-baseline.en-US.md)
- **High-risk outbound vertical playbooks ({vertical_count} pairs):** [AI companions](../shared/verticals/ai-companion-and-generative-apps.en-US.md) · [Short-drama subscriptions](../shared/verticals/short-drama-and-content-subscriptions.en-US.md) · [Voice chat/live social](../shared/verticals/voice-chat-live-and-social-tipping.en-US.md) · [Fintech & Web3](../shared/verticals/fintech-lending-and-crypto.en-US.md) · [VPN & health hardware](../shared/verticals/vpn-utility-and-health-hardware.en-US.md)
- **Incident response, digests & repo scanner:** [Rejection & Appeals Playbook](../operations/rejection-and-appeals/README.en-US.md) · [Store Compliance Calendar](../operations/deadlines/README.en-US.md) · [Bi-Weekly Compliance Digests](../operations/digests/README.en-US.md) · [Repo Compliance Preflight Skill](../operations/preflight-skill/preflight-skill.en-US.md) · [Submission & UI Templates](../operations/templates/README.en-US.md) · [Automated Radar, Digest PRs & Webhooks](../operations/automation/automation-and-webhooks.en-US.md)

## 2. Apple App Store Highlights ({apple_count} topic pairs)

👉 **[Open Full 6-Domain Apple App Store Map](../apple-app-store/README.en-US.md)**

- **Guidelines & workflow:** [App Review Guidelines Summary](../apple-app-store/app-review-guidelines/guidelines-summary.en-US.md) · [Review Readiness](../apple-app-store/app-review-guidelines/review-readiness.en-US.md) · [Review Workflow & Timing](../apple-app-store/review-workflow/review-workflow.en-US.md)
- **Privacy & permissions:** [Privacy Manifest](../apple-app-store/privacy/privacy-manifest.en-US.md) · [Required Reason API](../apple-app-store/privacy/required-reason-api.en-US.md) · [App Privacy Details](../apple-app-store/privacy/app-privacy-details.en-US.md) · [App Tracking Transparency](../apple-app-store/privacy/app-tracking-transparency.en-US.md) · [Account Deletion](../apple-app-store/privacy/account-deletion.en-US.md)
- **Monetization & safety:** [In-App Purchase](../apple-app-store/payments/in-app-purchase.en-US.md) · [Auto-Renewable Subscriptions](../apple-app-store/payments/subscriptions.en-US.md) · [External Purchase](../apple-app-store/payments/external-purchase.en-US.md) · [Children & UGC](../apple-app-store/safety/children-and-ugc.en-US.md) · [Age Ratings](../apple-app-store/age-ratings/age-ratings.en-US.md) · [Regional Storefront Terms](../apple-app-store/regional/terms-and-storefronts.en-US.md)
- **High-frequency rejection & appeals:** [2.1/2.5.19 completeness](../apple-app-store/rejections/guideline-2-1-and-2-5-19-completeness.en-US.md) · [3.1.x monetization rejections](../apple-app-store/rejections/guideline-3-1-x-monetization-and-steering.en-US.md) · [4.2/4.3 functionality and spam](../apple-app-store/rejections/guideline-4-2-and-4-3-functionality-spam.en-US.md) · [4.8 login](../apple-app-store/rejections/guideline-4-8-sign-in-with-apple.en-US.md)

## 3. Google Play Highlights ({google_count} topic pairs)

👉 **[Open Full 7-Domain Google Play Map](../google-play/README.en-US.md)**

- **Agreements & core policy:** [Developer Distribution Agreement](../google-play/developer-distribution-agreement/developer-distribution-agreement.en-US.md) · [Consolidated Developer Program Policy](../google-play/developer-program-policy/developer-program-policy.en-US.md) · [Policy Operations Control Register](../google-play/google-play-policy-operations/google-play-policy-operations.en-US.md)
- **Data & permissions:** [User Data](../google-play/user-data/user-data.en-US.md) · [Data Safety Baseline](../google-play/data-safety/data-safety-baseline.en-US.md) · [Data Safety Form](../google-play/data-safety/data-safety.en-US.md) · [Sensitive Permissions & APIs](../google-play/sensitive-permissions/sensitive-permissions.en-US.md) · [Account Deletion](../google-play/account-deletion/account-deletion.en-US.md) · [Third-Party SDK Requirements](../google-play/sdk-requirements/sdk-requirements.en-US.md)
- **Billing, release & appeals:** [Payments, Billing & Subscriptions](../google-play/payments/payments-and-subscriptions.en-US.md) · [Target API Level](../google-play/target-api/target-api-level.en-US.md) · [Testing, Review & Release Workflow](../google-play/publishing/play-release-workflow.en-US.md) · [Enforcement & Appeals](../google-play/enforcement-and-appeals/enforcement-and-appeals.en-US.md)
- **Action Required & rejection triage:** [Email Triage](../google-play/action-required-email-triage/action-required-email-triage.en-US.md) · [Common Rejection Playbooks](../google-play/common-rejection-playbooks/common-rejection-playbooks.en-US.md)

## 4. Regional Compliance Maps ({reg_count} topic pairs)

👉 **[Open Regional Compliance Map](../regions/README.en-US.md)**

- [Apple China Mainland Distribution: ICP Filing & Community Case Boundary](../regions/china/apple-app-store-release.en-US.md)
- [European Union (EU / EEA) App Marketplace Release Map](../regions/eu/app-marketplace-release.en-US.md)
- [United States App Marketplace Release Map](../regions/us/app-marketplace-release.en-US.md) · [US State Age Assurance & Age Signal APIs](../regions/us/state-age-assurance-and-apis.en-US.md)
- [Japan App Marketplace Release Map](../regions/japan/app-marketplace-release.en-US.md)
- [South Korea App Marketplace Release Map](../regions/south-korea/app-marketplace-release.en-US.md)
- [UK App Marketplace Release Map](../regions/uk/app-marketplace-release.en-US.md)
- [Southeast Asia App Marketplace Release Map (Indonesia / Vietnam / Singapore)](../regions/southeast-asia/app-marketplace-release.en-US.md)
- [Brazil App Marketplace Release Map](../regions/brazil/app-marketplace-release.en-US.md)

## 5. Governance & Editorial Standards

- [Source & Editorial Policy](../governance/source-and-editorial-policy.en-US.md) · [Content Coverage & Gap Matrix](../governance/content-coverage-and-gap-matrix.en-US.md) · [Quality Gates & Automation](../governance/quality-gates-and-automation.en-US.md) · [Release Readiness Checklist](../governance/release-readiness.en-US.md)
"""
    _write_normalized(map_dir / "knowledge-base-map.zh-CN.md", kb_map_zh, docs_root, repo_root)
    _write_normalized(map_dir / "knowledge-base-map.en-US.md", kb_map_en, docs_root, repo_root)

    docs_zh = f"""---
id: navigation.root
platform: shared
language: zh-CN
authority: editorial
status: current
kb_checked_at: {CHECKED_DATE}
review_due: {REVIEW_DUE}
regions: [global]
topics: [navigation, bilingual, coverage, operations]
coverage_status: editorial-index
risk: medium
owner: docs-ops
---

# 文档目录总览（Docs Index）

欢迎进入合规知识库文档目录。所有业务专题均按双语配对维护，支持在 GitHub 页面内一键切换中英文。

## 核心目录入口

| 目录模块 | 内容说明 | 专题规模 |
| --- | --- | ---: |
| [navigation/](navigation/knowledge-base-map.zh-CN.md) | 双语知识库全景导航地图 | 全景入口 |
| [apple-app-store/](apple-app-store/README.zh-CN.md) | Apple App Store 6 大合规域专题全集 | {apple_count} 对 |
| [google-play/](google-play/README.zh-CN.md) | Google Play 7 大业务域专题全集 | {google_count} 对 |
| [shared/](shared/README.zh-CN.md) | 跨平台共性控制与双端横向对照矩阵 | {shared_count} 对 |
| [regions/](regions/README.zh-CN.md) | 中国大陆、欧盟、美国（含州级年龄 API）、日本、韩国、英国、东南亚与巴西上架合规地图 | {reg_count} 对 |
| [operations/](operations/README.md) | [提交前检查](operations/pre-submission/quick-check.zh-CN.md) · [商店合规日历](operations/deadlines/README.zh-CN.md) · [实战手册](operations/field-playbooks/README.zh-CN.md) · [双周简报](operations/digests/README.zh-CN.md) · [提审预检 Skill](operations/preflight-skill/preflight-skill.zh-CN.md) · [拒审与申诉](operations/rejection-and-appeals/README.zh-CN.md) · [可复制模板库](operations/templates/README.zh-CN.md) · [自动化巡检与群推送](operations/automation/automation-and-webhooks.zh-CN.md) | 8 组 |
| [governance/](governance/README.md) | [来源与编辑政策](governance/source-and-editorial-policy.zh-CN.md) · [覆盖矩阵](governance/content-coverage-and-gap-matrix.zh-CN.md) · [质量门禁](governance/quality-gates-and-automation.zh-CN.md) · [发布就绪](governance/release-readiness.zh-CN.md) | 4 组 |
"""

    docs_en = f"""---
id: navigation.root
platform: shared
language: en-US
authority: editorial
status: current
kb_checked_at: {CHECKED_DATE}
review_due: {REVIEW_DUE}
regions: [global]
topics: [navigation, bilingual, coverage, operations]
coverage_status: editorial-index
risk: medium
owner: docs-ops
---

# Documentation Directory Index

Welcome to the compliance knowledge-base documentation root. Every topic is maintained as a paired `.zh-CN.md` / `.en-US.md` set for native GitHub reading.

## Directory Modules

| Module | Scope | Size |
| --- | --- | ---: |
| [navigation/](navigation/knowledge-base-map.en-US.md) | Curated panorama map across all domains | Panorama |
| [apple-app-store/](apple-app-store/README.en-US.md) | Apple App Store 6-domain topic inventory | {apple_count} pairs |
| [google-play/](google-play/README.en-US.md) | Google Play 7-domain topic inventory | {google_count} pairs |
| [shared/](shared/README.en-US.md) | Cross-platform baselines & side-by-side matrices | {shared_count} pairs |
| [regions/](regions/README.en-US.md) | China, EU, US (including state age APIs), Japan, South Korea, UK, Southeast Asia, and Brazil release maps | {reg_count} pairs |
| [operations/](operations/README.md) | [Quick Check](operations/pre-submission/quick-check.en-US.md) · [Store Compliance Calendar](operations/deadlines/README.en-US.md) · [Field Playbooks](operations/field-playbooks/README.en-US.md) · [Digests](operations/digests/README.en-US.md) · [Preflight Skill](operations/preflight-skill/preflight-skill.en-US.md) · [Rejection & Appeals](operations/rejection-and-appeals/README.en-US.md) · [Templates](operations/templates/README.en-US.md) · [Automated Radar, Digest PRs & Webhooks](operations/automation/automation-and-webhooks.en-US.md) | 8 sets |
| [governance/](governance/README.md) | [Editorial Policy](governance/source-and-editorial-policy.en-US.md) · [Coverage Matrix](governance/content-coverage-and-gap-matrix.en-US.md) · [Quality Gates](governance/quality-gates-and-automation.en-US.md) · [Release Readiness](governance/release-readiness.en-US.md) | 4 sets |
"""

    docs_compat = f"""# Documentation Hub / 合规知识库文档总目录

🌐 **选择语言版本 / Choose Language:** **[简体中文文档总览](README.zh-CN.md)** · **[English Docs Index](README.en-US.md)** · 🏠 [返回仓库主页 / Repo Home](../README.md)

| 模块 / Module | 中文入口 | English Entry |
| --- | --- | --- |
| 全景导航 / Panorama Map | [knowledge-base-map.zh-CN.md](navigation/knowledge-base-map.zh-CN.md) | [knowledge-base-map.en-US.md](navigation/knowledge-base-map.en-US.md) |
| Apple App Store ({apple_count} pairs) | [Apple 分组地图](apple-app-store/README.zh-CN.md) | [Apple Categorized Map](apple-app-store/README.en-US.md) |
| Google Play ({google_count} pairs) | [Google Play 7 大领域地图](google-play/README.zh-CN.md) | [Google Play 7-Domain Map](google-play/README.en-US.md) |
| 跨平台对照 / Shared ({shared_count} pairs) | [共性控制与双端矩阵](shared/README.zh-CN.md) | [Shared Controls & Matrices](shared/README.en-US.md) |
| 重点地区 / Regions ({reg_count} pairs) | [地区合规地图](regions/README.zh-CN.md) | [Regional Compliance Maps](regions/README.en-US.md) |
| 发布运营 / Operations | [提交前检查](operations/pre-submission/quick-check.zh-CN.md) · [商店合规日历](operations/deadlines/README.zh-CN.md) · [实战手册](operations/field-playbooks/README.zh-CN.md) · [拒审申诉](operations/rejection-and-appeals/README.zh-CN.md) · [可复制模板库](operations/templates/README.zh-CN.md) · [自动化巡检与群推送](operations/automation/automation-and-webhooks.zh-CN.md) | [Quick Check](operations/pre-submission/quick-check.en-US.md) · [Store Compliance Calendar](operations/deadlines/README.en-US.md) · [Field Playbooks](operations/field-playbooks/README.en-US.md) · [Appeals](operations/rejection-and-appeals/README.en-US.md) · [Templates](operations/templates/README.en-US.md) · [Automated Radar, Digest PRs & Webhooks](operations/automation/automation-and-webhooks.en-US.md) |
| 治理规范 / Governance | [治理文档目录](governance/README.md) | [Governance Directory](governance/README.md) |
"""

    _write_normalized(docs_root / "README.zh-CN.md", docs_zh, docs_root, repo_root)
    _write_normalized(docs_root / "README.en-US.md", docs_en, docs_root, repo_root)
    _write_normalized(docs_root / "README.md", docs_compat, docs_root, repo_root)


def _sync_subdirectory_readmes(docs_root: Path) -> int:
    """Ensure every directory under docs/ has a clean GitHub README.md landing card."""
    curated_dirs = {
        docs_root.resolve(),
        (docs_root / "apple-app-store").resolve(),
        (docs_root / "google-play").resolve(),
        (docs_root / "regions").resolve(),
        (docs_root / "shared").resolve(),
    }
    # Also update simple compatibility README.md for selected operations sections.
    for op_sub, title_zh, title_en in [
        ("operations/deadlines", "商店合规日历与关键节点倒计时", "Store Compliance Calendar & Countdowns"),
        ("operations/field-playbooks", "实战手册（方法论署名样章）", "Field Playbooks (Methodology Samples)"),
        ("operations/rejection-and-appeals", "拒审响应与申诉手册", "Rejection & Appeals Playbook"),
        ("operations/templates", "提审备注、申诉与合规弹窗模板库", "Submission, Appeal & UI Copy Templates"),
    ]:
        op_dir = (docs_root / op_sub).resolve()
        if not op_dir.is_dir():
            continue
        curated_dirs.add(op_dir)
        card = (
            f"# {title_zh} / {title_en}\n\n"
            f"🌐 **选择语言 / Language:** **[简体中文](README.zh-CN.md)** · **[English](README.en-US.md)** · "
            f"📍 [返回上级 / Parent](../README.md)\n"
        )
        (op_dir / "README.md").write_text(card, encoding="utf-8")

    generated_count = 0
    for directory in sorted(p for p in docs_root.rglob("*") if p.is_dir()):
        if directory.resolve() in curated_dirs:
            continue
        topics = _collect_section_topics(directory)
        parent_readme = os.path.relpath(directory.parent / "README.md", start=directory).replace(os.sep, "/")
        docs_home_zh = os.path.relpath(docs_root / "README.zh-CN.md", start=directory).replace(os.sep, "/")
        docs_home_en = os.path.relpath(docs_root / "README.en-US.md", start=directory).replace(os.sep, "/")

        lines = [
            f"# 📂 `{directory.relative_to(docs_root).as_posix()}`",
            "",
            f"📍 **导航 / Navigation:** [返回上级目录 / Parent Directory]({parent_readme}) · [中文总览]({docs_home_zh}) · [English Index]({docs_home_en})",
            "",
        ]
        if topics:
            lines.extend(
                [
                    "| 简体中文专题 (zh-CN) | English Topic (en-US) | Authority | Status | Checked |",
                    "| --- | --- | --- | --- | --- |",
                ]
            )
            for t in topics:
                lines.append(
                    f"| [{t['title_zh']}]({t['rel_zh']}) | [{t['title_en']}]({t['rel_en']}) | `{t['authority']}` | `{t['status']}` | `{t['checked']}` |"
                )
        else:
            child_dirs = sorted(d for d in directory.iterdir() if d.is_dir())
            for child in child_dirs:
                lines.append(f"- [{child.name}/]({child.name}/README.md)")
        lines.append("")
        (directory / "README.md").write_text("\n".join(lines), encoding="utf-8")
        generated_count += 1
    return generated_count


def sync_all(docs_root: Path = DOCS, repo_root: Path = ROOT) -> dict[str, int]:
    apple_count = _sync_apple_maps(docs_root, repo_root)
    google_count = _sync_google_maps(docs_root, repo_root)
    google_source_ledger_count = sync_source_ledger_counts(docs_root)
    reg_count, shared_count, shared_matrix_count, vertical_count = _sync_regions_and_shared(
        docs_root, repo_root
    )
    _sync_root_navigation(
        docs_root,
        repo_root,
        apple_count=apple_count,
        google_count=google_count,
        reg_count=reg_count,
        shared_count=shared_count,
        shared_matrix_count=shared_matrix_count,
        vertical_count=vertical_count,
    )
    subdir_count = _sync_subdirectory_readmes(docs_root)
    return {
        "apple_pairs": apple_count,
        "google_pairs": google_count,
        "google_source_ledger_pairs": google_source_ledger_count,
        "regional_pairs": reg_count,
        "shared_pairs": shared_count,
        "subdir_readmes": subdir_count,
    }


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--docs", type=Path, default=DOCS)
    parser.add_argument("--repo-root", type=Path, default=ROOT)
    args = parser.parse_args(argv)
    stats = sync_all(args.docs, args.repo_root)
    print(
        f"Synced indexes: Apple={stats['apple_pairs']} pairs, "
        f"Google Play={stats['google_pairs']} pairs, "
        f"Regions={stats['regional_pairs']} pairs, "
        f"Shared={stats['shared_pairs']} pairs, "
        f"Subdirectory READMEs={stats['subdir_readmes']}."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
