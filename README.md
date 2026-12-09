# Global App Marketplace Compliance Hub

🌐 **Language / 语言：** [简体中文完整版](README.zh-CN.md) · [English Full Edition](README.en-US.md)

[![Validate knowledge base](https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub/actions/workflows/validate-docs.yml/badge.svg)](https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub/actions/workflows/validate-docs.yml)
[![Policy radar & source health](https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub/actions/workflows/source-health.yml/badge.svg)](https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub/actions/workflows/source-health.yml)
[![License: CC BY 4.0 & MIT](https://img.shields.io/badge/License-CC%20BY%204.0%20%26%20MIT-blue.svg)](LICENSE)

A bilingual, source-backed compliance knowledge base for global mobile app releases across **Apple App Store** and **Google Play**, built natively for reading, searching, and collaborating on GitHub.

面向产品、研发、测试、隐私、法务与发版团队的 **Apple App Store + Google Play 双语合规知识库**，专为 GitHub 原生阅读、检索与持续监控协作设计。

> [!IMPORTANT]
> **Disclaimer / 免责与边界声明**
> This repository provides original operational summaries, cross-platform checklists, and source navigation. It does **not** replace live Apple, Google, regulatory, or legal texts, and it does **not** guarantee review approval.
> 本仓库提供原创合规运营摘要、发版核对清单与官方来源导航，**不替代** Apple、Google、监管机构实时原文或正式法律意见，也**不承诺**审核必过。

---

## 🚀 Start Here / 快速入口

| Scenario / 你的场景 | 简体中文入口 | English Entry |
| --- | --- | --- |
| **First-time overview / 首次浏览全景** | [双语知识库总导航](docs/navigation/knowledge-base-map.zh-CN.md) | [Knowledge-Base Map](docs/navigation/knowledge-base-map.en-US.md) |
| **🗓️ Store Compliance Calendar / 商店合规日历** | [商店合规日历与关键节点倒计时](docs/operations/deadlines/README.zh-CN.md) · [在线交互式月历](https://lonelyasacloud.github.io/global-app-marketplace-compliance-hub/) | [Store Compliance Calendar & Countdowns](docs/operations/deadlines/README.en-US.md) · [Interactive Monthly Calendar](https://lonelyasacloud.github.io/global-app-marketplace-compliance-hub/) |
| **🧭 Field Playbooks / 实战手册（署名样章）** | [实战手册方法论样章](docs/operations/field-playbooks/README.zh-CN.md) | [Field Playbooks (Methodology Samples)](docs/operations/field-playbooks/README.en-US.md) |
| **Preparing a release / 准备提交审核** | [提交前快速检查门禁](docs/operations/pre-submission/quick-check.zh-CN.md) | [Pre-Submission Quick Check](docs/operations/pre-submission/quick-check.en-US.md) |
| **Cross-platform comparison / 双端横向对照** | [跨平台共性控制与对照矩阵](docs/shared/README.zh-CN.md) | [Shared Controls & Matrices](docs/shared/README.en-US.md) |
| **Apple App Store rules / Apple 专题全集** | [Apple 平台分组地图](docs/apple-app-store/README.zh-CN.md) | [Apple App Store Map](docs/apple-app-store/README.en-US.md) |
| **Google Play rules / Google Play 专题全集** | [Google Play 7 大领域地图](docs/google-play/README.zh-CN.md) | [Google Play Categorized Map](docs/google-play/README.en-US.md) |
| **Regional compliance / 重点国家与地区上架** | [9 对全球地区与年龄保障地图](docs/regions/README.zh-CN.md) | [9-pair Global Regional & Age-Assurance Maps](docs/regions/README.en-US.md) |
| **Rejected or restricted / 拒审整改与申诉** | [拒审响应与申诉手册](docs/operations/rejection-and-appeals/README.zh-CN.md) | [Rejection & Appeals Playbook](docs/operations/rejection-and-appeals/README.en-US.md) |
| **Upcoming changes / 政策生效日与期限** | [政策截止日期与预告](docs/operations/deadlines/README.zh-CN.md) | [Policy Deadlines & Previews](docs/operations/deadlines/README.en-US.md) |
| **Bi-weekly digest / 双周动态与群通知卡** | [最新双周合规简报（含发群模板）](docs/operations/digests/2026-12-06-biweekly-digest.zh-CN.md) | [Latest Bi-Weekly Digest & Broadcast](docs/operations/digests/2026-12-06-biweekly-digest.en-US.md) |
| **Automated operations / 日常运维自动化** | [自动化巡检与群推送](docs/operations/automation/automation-and-webhooks.zh-CN.md) | [Automated Radar, Digest PRs & Webhooks](docs/operations/automation/automation-and-webhooks.en-US.md) |
| **Scan your app repo / 代码仓提审预检** | [提审合规预检 Skill 与扫描器](docs/operations/preflight-skill/preflight-skill.zh-CN.md) | [Repo Compliance Preflight Skill](docs/operations/preflight-skill/preflight-skill.en-US.md) |
| **Copy-paste submission & UI templates / 可复制提交与弹窗模板** | [模板库](docs/operations/templates/README.zh-CN.md) | [Template Library](docs/operations/templates/README.en-US.md) |

---

## ✨ Tier-1 Release Readiness / 第一梯队提审能力

- **🗓️ Calendar ↔ 🧭 Field playbooks / 日历 ↔ 实战手册：** use the [Store Compliance Calendar](docs/operations/deadlines/README.en-US.md) for *when*, then use the [Field Playbooks](docs/operations/field-playbooks/README.en-US.md) for *how to triage and close with evidence*; the [Interactive Monthly Calendar](https://lonelyasacloud.github.io/global-app-marketplace-compliance-hub/) adds month navigation, filters, and live countdowns / 用[商店合规日历](docs/operations/deadlines/README.zh-CN.md)查节点，再用[实战手册](docs/operations/field-playbooks/README.zh-CN.md)完成分流与证据闭环；[在线交互式月历](https://lonelyasacloud.github.io/global-app-marketplace-compliance-hub/)补充月份跳转、多维筛选与实时倒计时。
- **Apple App Store / Apple App Store：** [高频拒审拆解](docs/apple-app-store/rejections/README.md) covers integrity and hardware demos, WebView/template apps, Sign in with Apple, and UGC/privacy consent paths / 覆盖完整性与硬件演示、WebView/模板应用、Apple 登录及 UGC/隐私同意路径。
- **Google Play / Google Play：** [Action Required 邮件分流](docs/google-play/action-required-email-triage/action-required-email-triage.zh-CN.md) and [common rejection playbooks](docs/google-play/common-rejection-playbooks/common-rejection-playbooks.zh-CN.md) separate five notification tracks, phishing verification, and recurring remediation traps / 区分五类通知链路、钓鱼验真与高频排障陷阱。
- **Shared matrices / 跨平台矩阵：** [third-party SDK governance](docs/shared/sdk-governance/third-party-sdk-compliance-matrix.zh-CN.md) and [AIGC/UGC moderation](docs/shared/ai-and-ugc/aigc-and-ugc-moderation-matrix.zh-CN.md) align Apple declarations with Google Play SDK/Data Safety controls / 对齐 Apple 申报与 Google Play SDK、Data Safety 控制。
- **Reusable preflight / 可复用预检：** add the composite Action in one line: `uses: lonelyasacloud/global-app-marketplace-compliance-hub/.github/actions/compliance-preflight@main` (see [Action usage](.github/actions/compliance-preflight/action.yml)).

## 🚦High-Risk Verticals & Monetization / 高风险垂直赛道与商业化拒审

- **Apple `3.1.x`:** [Monetization, paywall, qualification, and anti-circumvention playbook](docs/apple-app-store/rejections/guideline-3-1-x-monetization-and-steering.en-US.md) / [商业化、付费墙与反规避拆解](docs/apple-app-store/rejections/guideline-3-1-x-monetization-and-steering.zh-CN.md)。
- **Five outbound vertical one-pagers / 五大出海垂直赛道：** [AI companions](docs/shared/verticals/ai-companion-and-generative-apps.en-US.md) · [Short drama subscriptions](docs/shared/verticals/short-drama-and-content-subscriptions.en-US.md) · [Voice chat/live social](docs/shared/verticals/voice-chat-live-and-social-tipping.en-US.md) · [Fintech & Crypto/NFT](docs/shared/verticals/fintech-lending-and-crypto.en-US.md) · [VPN & health hardware](docs/shared/verticals/vpn-utility-and-health-hardware.en-US.md) / [中文垂直赛道地图](docs/shared/README.zh-CN.md)。

## 🌏 Global Regional & Age-Assurance Maps / 全球地区与年龄保障地图（9 对）

- **China / 中国大陆:** [中文](docs/regions/china/apple-app-store-release.zh-CN.md) · [English](docs/regions/china/apple-app-store-release.en-US.md)
- **EU / 欧盟:** [中文](docs/regions/eu/app-marketplace-release.zh-CN.md) · [English](docs/regions/eu/app-marketplace-release.en-US.md)
- **US storefront / 美国店面:** [中文](docs/regions/us/app-marketplace-release.zh-CN.md) · [English](docs/regions/us/app-marketplace-release.en-US.md)
- **US state age assurance / 美国州级年龄保障 API:** [中文](docs/regions/us/state-age-assurance-and-apis.zh-CN.md) · [English](docs/regions/us/state-age-assurance-and-apis.en-US.md)
- **Japan / 日本:** [中文](docs/regions/japan/app-marketplace-release.zh-CN.md) · [English](docs/regions/japan/app-marketplace-release.en-US.md)
- **South Korea / 韩国:** [中文](docs/regions/south-korea/app-marketplace-release.zh-CN.md) · [English](docs/regions/south-korea/app-marketplace-release.en-US.md)
- **UK / 英国:** [中文](docs/regions/uk/app-marketplace-release.zh-CN.md) · [English](docs/regions/uk/app-marketplace-release.en-US.md)
- **Southeast Asia / 东南亚:** [中文](docs/regions/southeast-asia/app-marketplace-release.zh-CN.md) · [English](docs/regions/southeast-asia/app-marketplace-release.en-US.md)
- **Brazil / 巴西:** [中文](docs/regions/brazil/app-marketplace-release.zh-CN.md) · [English](docs/regions/brazil/app-marketplace-release.en-US.md)

## 🗂️ Repository Map / 仓库目录结构

- **[docs/apple-app-store/](docs/apple-app-store/)** — App Review Guidelines, Privacy Manifest, Required Reason API, App Privacy Details, ATT, IAP, subscriptions, external purchase, account deletion, children/UGC, age ratings, regional terms, and review workflows.
- **[docs/google-play/](docs/google-play/)** — Developer Distribution Agreement, Consolidated Policy, User Data, Data Safety, sensitive permissions, Play Billing, EEA/US external links, child safety, Play Console operations, appeals, and historical policy archives.
- **[docs/shared/](docs/shared/)** — Cross-platform privacy baseline, Privacy Details ↔ Data Safety crosswalk, dual-store account deletion matrix, and billing/external-link comparison.
- **[docs/regions/](docs/regions/)** — 9 paired regional maps for China mainland, EU, US (including state age APIs), Japan, South Korea, UK, Southeast Asia, and Brazil / 覆盖中国大陆、欧盟、美国（含州级年龄 API）、日本、韩国、英国、东南亚与巴西。
- **[docs/operations/](docs/operations/)** — Pre-submission release gate, policy deadline rules, rejection/appeal evidence playbooks, and automated digest/webhook operations.
- **[docs/governance/](docs/governance/)** — Editorial & source policy, coverage/gap matrix, quality gates, and release readiness checklist.
- **[data/](data/)** — Source registry ([source-registry.md](data/sources/source-registry.md)), upstream policy watch configuration (`data/watch/`), and historical snapshot inventories.
- **[scripts/](scripts/)** — Zero-dependency Python 3.12 tools for bilingual validation, GitHub link/anchor verification, UX normalization, index syncing, digest drafting, coverage reporting, and upstream policy monitoring.
- **[skills/](skills/README.md)** — Ready-to-use AI Agent Skill ([app-store-compliance-preflight](skills/app-store-compliance-preflight/README.md)) and read-only static iOS/Android project scanner.

---

## 🏷️ Evidence & Metadata Contract / 证据分级与元数据契约

Every topic is maintained as a strict `.zh-CN.md` / `.en-US.md` pair sharing a stable `id`, checked date (`kb_checked_at`), next review date (`review_due`), `risk`, `coverage_status`, and `authority`:

| `authority` | Meaning / 含义 |
| --- | --- |
| `normative` | Current binding official platform rule or developer agreement / 现行官方强制规则或开发者协议 |
| `operational` | Official Console help, submission, or workflow guidance / 官方控制台帮助、提审或操作指南 |
| `regulatory` | Legislation, regulator guidance, or statutory requirement / 法律法规或监管机构指引 |
| `implementation-note` | Technical SDK/API implementation guidance (not policy eligibility) / 官方工程实现参考（不等同于政策豁免资格） |
| `community` | Practitioner case record for test discovery only / 社区或从业者个案记录（非官方政策） |
| `historical` | Archived notices or retired programs / 历史公告或已停用项目归档 |
| `editorial` | Curated maps, comparison indexes, and governance docs / 导航地图与治理说明 |

---

## 🛡️ Quality Gates & Upstream Policy Watch / 质量门禁与政策监控雷达

Offline deterministic gates run on every push and pull request:

```bash
python3 -m unittest discover -s tests -v
python3 scripts/validate_kb.py
python3 scripts/check_links.py --root .
python3 scripts/build_coverage_report.py --docs docs --output-dir build/coverage
```

Upstream official feeds, policy announcement pages, guideline fingerprints, and overdue `review_due` queues are monitored via `scripts/watch_upstream.py` and `.github/workflows/source-health.yml`, surfacing actionable review alerts via GitHub Actions Job Summaries and deduplicated GitHub Issues without silently mutating policy text.

For the maintenance loop, see [Automated Radar, Digest PRs & Webhooks](docs/operations/automation/automation-and-webhooks.en-US.md): set the optional `COMPLIANCE_WEBHOOK_URL` Secret for team notifications, let `biweekly-digest.yml` open reviewable digest PRs, and use `local_radar_agent_sync.py` for a zero-idle-token local Agent gate.

## 🤝 Contributing & Security / 贡献与安全

Please read [CONTRIBUTING.md](CONTRIBUTING.md) ([简体中文](CONTRIBUTING.zh-CN.md) · [English](CONTRIBUTING.en-US.md)) and [SECURITY.md](SECURITY.md) before opening an issue or pull request.

---

## About LonelyCloud Labs

本项目由 **LonelyCloud Labs** 发起并维护。
LonelyCloud Labs is an independent software and research lab focused on privacy compliance, regulatory research, and practical developer tools. Licensed under [CC BY 4.0 & MIT](LICENSE).
