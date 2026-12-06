---
id: navigation.shared-controls
platform: shared
language: zh-CN
authority: editorial
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [shared, privacy, account, ugc, sdk, payments]
coverage_status: entry-map
risk: high
owner: privacy
---

# 跨平台共性控制与双端横向对照

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](README.en-US.md) · 📍 **导航：** [文档目录](../README.zh-CN.md) · [知识库总导航](../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../README.zh-CN.md)
<!-- kb-nav-end -->

对于同时上架 iOS 与 Android 的团队，本目录提供统一的合规控制基线以及 **Apple App Store ↔ Google Play 横向映射对照矩阵**。

> [!NOTE]
> 一个平台审核通过并不代表自动满足另一平台的要求；横向矩阵用于统一研发与隐私盘点口径，提交前仍须逐平台核对对应专题。

## 1. 通用控制基线与双端横向对照矩阵（6 对）

| 专题 | 权威等级 | 状态 | 风险 | 核查日 | 英文对照 |
| --- | --- | --- | --- | --- | --- |
| [双端账号与关联数据删除对照矩阵（Apple 5.1.1(v) ↔ Google Play）](account-lifecycle/account-deletion-matrix.zh-CN.md) | `operational` | `current` | `high` | `2026-12-05` | [English](account-lifecycle/account-deletion-matrix.en-US.md) |
| [AIGC 与 UGC 双端审核风控矩阵](ai-and-ugc/aigc-and-ugc-moderation-matrix.zh-CN.md) | `operational` | `current` | `high` | `2026-12-06` | [English](ai-and-ugc/aigc-and-ugc-moderation-matrix.en-US.md) |
| [双端内购、订阅与外部支付链接对照矩阵（Apple IAP ↔ Google Play Billing）](payments-and-links/billing-and-external-links-matrix.zh-CN.md) | `operational` | `current` | `high` | `2026-12-05` | [English](payments-and-links/billing-and-external-links-matrix.en-US.md) |
| [隐私与数据保护基线](privacy-data-protection/privacy-baseline.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](privacy-data-protection/privacy-baseline.en-US.md) |
| [Apple App 隐私详情 ↔ Google Play Data Safety 横向对照矩阵](privacy-data-protection/privacy-labels-vs-data-safety.zh-CN.md) | `operational` | `current` | `high` | `2026-12-05` | [English](privacy-data-protection/privacy-labels-vs-data-safety.en-US.md) |
| [第三方 SDK 双端合规治理矩阵](sdk-governance/third-party-sdk-compliance-matrix.zh-CN.md) | `operational` | `current` | `high` | `2026-12-06` | [English](sdk-governance/third-party-sdk-compliance-matrix.en-US.md) |

## 2. 高风险出海垂直赛道双端一页通（5 对）

| 专题 | 权威等级 | 状态 | 风险 | 核查日 | 英文对照 |
| --- | --- | --- | --- | --- | --- |
| [AI 伴侣与生成式应用双端出海一页通](verticals/ai-companion-and-generative-apps.zh-CN.md) | `operational` | `current` | `high` | `2026-12-06` | [English](verticals/ai-companion-and-generative-apps.en-US.md) |
| [金融借贷、钱包与 Crypto/NFT 应用双端出海一页通](verticals/fintech-lending-and-crypto.zh-CN.md) | `operational` | `current` | `high` | `2026-12-06` | [English](verticals/fintech-lending-and-crypto.en-US.md) |
| [短剧、网文与内容订阅双端出海一页通](verticals/short-drama-and-content-subscriptions.zh-CN.md) | `operational` | `current` | `high` | `2026-12-06` | [English](verticals/short-drama-and-content-subscriptions.en-US.md) |
| [语聊直播、社交打赏与约会应用双端出海一页通](verticals/voice-chat-live-and-social-tipping.zh-CN.md) | `operational` | `current` | `high` | `2026-12-06` | [English](verticals/voice-chat-live-and-social-tipping.en-US.md) |
| [VPN、网络工具与健康硬件应用双端出海一页通](verticals/vpn-utility-and-health-hardware.zh-CN.md) | `operational` | `current` | `high` | `2026-12-06` | [English](verticals/vpn-utility-and-health-hardware.en-US.md) |

## 双端对应单平台深度专题速查

- **隐私申报与清单：** [Apple App Privacy Details](../apple-app-store/privacy/app-privacy-details.zh-CN.md) · [Apple Privacy Manifest](../apple-app-store/privacy/privacy-manifest.zh-CN.md) ↔ [Google Play User Data](../google-play/user-data/user-data.zh-CN.md) · [Google Play Data Safety](../google-play/data-safety/data-safety.zh-CN.md)
- **账号与数据删除：** [Apple 账户删除](../apple-app-store/privacy/account-deletion.zh-CN.md) ↔ [Google Play 账号删除](../google-play/account-deletion/account-deletion.zh-CN.md)
- **内购、订阅与外链：** [Apple IAP](../apple-app-store/payments/in-app-purchase.zh-CN.md) · [订阅](../apple-app-store/payments/subscriptions.zh-CN.md) · [外部购买](../apple-app-store/payments/external-purchase.zh-CN.md) ↔ [Google Play 付款与订阅](../google-play/payments/payments-and-subscriptions.zh-CN.md) · [EEA 条件](../google-play/eea-general-conditions/eea-general-conditions.zh-CN.md) · [美国 ECL](../google-play/us-external-content-links/us-external-content-links.zh-CN.md)
- **儿童与 UGC 治理：** [Apple 儿童与 UGC](../apple-app-store/safety/children-and-ugc.zh-CN.md) ↔ [Google Play UGC](../google-play/user-generated-content/user-generated-content.zh-CN.md) · [儿童安全](../google-play/age-restricted-child-safety/age-restricted-child-safety.zh-CN.md)
- **第三方 SDK 供应链治理：** [双端 SDK 合规矩阵](sdk-governance/third-party-sdk-compliance-matrix.zh-CN.md) ↔ [Apple SDK 要求](../apple-app-store/pre-submission/sdk-and-os-requirements.zh-CN.md) · [Google Play SDK 要求](../google-play/sdk-requirements/sdk-requirements.zh-CN.md)
- **AIGC 与 UGC 审核治理：** [双端 AIGC/UGC 矩阵](ai-and-ugc/aigc-and-ugc-moderation-matrix.zh-CN.md) ↔ [Apple 儿童与 UGC](../apple-app-store/safety/children-and-ugc.zh-CN.md) · [Google Play AI 生成内容](../google-play/ai-generated-content/ai-generated-content.zh-CN.md)
