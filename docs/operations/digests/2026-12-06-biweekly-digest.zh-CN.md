---
id: operations.digests.2026-12-06
platform: operations
language: zh-CN
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-01-20
regions: [global, US, EEA, EU, UK]
topics: [digests, apple, google-play, trader-status, ios-15, tax, foldables]
source_url: https://developer.apple.com/app-store/submitting/
source_url_google: https://support.google.com/googleplay/android-developer/answer/17594752?hl=en
coverage_status: detailed-summary
risk: high
owner: operations
---

# 双周合规动态简报（2026-12-06 期：11 月下旬～12 月初四大双端新规）

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](2026-12-06-biweekly-digest.en-US.md) · 📍 **导航：** [文档目录](../../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `operational`（官方操作指南） · **状态：** `current` · **核查日：** `2026-12-06` · **下次复核：** `2027-01-20` · **官方入口：** [主来源](https://developer.apple.com/app-store/submitting/)
> 本页为原创合规摘要与执行核对清单，英文官方页面与当前开发者协议是效力基准；发布决策前请重新核对实时原文。
<!-- kb-alert-end -->

本期汇总近两周 Apple App Store 与 Google Play 官方渠道出现的 **4 项关键合规与提交门槛变化**，包含角色影响矩阵与可直接复制转发给产研/财务/发行团队的群通知模板。

## 1. 受影响角色与排期速查表

| 事项 | 平台 | 关键时间点 | 受影响团队 | 紧急度与核心动作 |
| --- | --- | --- | --- | --- |
| **[税务、SaaS 属性与店面价格更新](../../apple-app-store/payments/tax-and-price-updates.zh-CN.md)** | Apple | `2026-12-03`（价格已生效）<br>`2027-01-01`（加州征税） | 财务、商业化、ASC 管理员 | **近期必办**：复盘 12-03 后五国实际价格；元旦前核对是否勾选新增 `SaaS` 税务属性；检查商务协议状态。 |
| **[Trader 交易者身份声明与联系信息公开](../../google-play/trader-status-declaration/trader-status-declaration.zh-CN.md)** | Google Play | `2027-02-01`（必填截止）<br>`2027-03-01`（全球公开展示） | Play Console 管理员、法务、产品 | **高优红线**：全球所有活跃账号必填（不在欧英分发可报 Non-trader）；**个人 Trader 账号自 3 月 1 日起将向全球公开电话与地址**，需提前排查隐私与账号主体风险。 |
| **[27 SDK 与最低目标系统 iOS 15 新门槛](../../apple-app-store/pre-submission/sdk-and-os-requirements.zh-CN.md)** | Apple | `2027-04` 起 | iOS/tvOS/visionOS/watchOS 研发、QA | **研发排期**：上传至 App Store Connect 的 iOS/iPadOS 构建须使用 **27 SDK+** 且 **target iOS 15+**（国内与海外统一适用）。 |
| **[游戏大屏与折叠屏上架质量预告](../../google-play/games-foldables-and-large-screens/games-foldables-and-large-screens.zh-CN.md)** | Google Play | `2027-04`（折叠屏截图）<br>`2027-08`（Tier 3 质量） | 游戏客户端/引擎、发行美术 | **中长期排期（官方博客预告）**：4 月起新游或改商店页须传折叠屏截图；8 月起新游或发更新须达 Tier 3（折叠切换不重开、触控不偏移）。 |

---

## 2. 一键复制：产研群合规同步通知卡（飞书 / 企微 / 钉钉）

> 点击代码块右上角复制按钮即可直接转发团队群：

```text
【双端应用商店合规预警｜2026-12-06 更新】
近期 Apple 与 Google Play 官方更新了 4 项影响账号、税务与客户端发版排期的要求，请相关同学提前核对排期：

1️⃣ Google Play Trader 身份声明（2027-02-01 截止 / 2027-03-01 全球公开联系信息）
- 范围：全球所有活跃 Google Play 开发者账号必填（若应用不在欧洲经济区 EEA 或英国分发，可按规则声明为 Non-trader）。
- 风险预警：声明为 Trader 需同步完成账号级设置 + 逐个 App 确认与服务条款链接。自 2027-03-01 起，Trader 联系信息将面向全球用户公开——其中【个人开发者账号】的电话号码和地址也将公开显示！逾期未填可能阻断更新甚至全球下架，虚假申报存在封号风险。
- 官方帮助：https://support.google.com/googleplay/android-developer/answer/17594752?hl=en
- 内部实操清单：https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub/blob/main/docs/google-play/trader-status-declaration/trader-status-declaration.zh-CN.md

2️⃣ Apple 最低目标系统升至 iOS 15 + 27 SDK（2027 年 4 月起）
- 要求：自 2027 年 4 月起，上传到 App Store Connect 的 iOS/iPadOS App 与游戏须使用 iOS & iPadOS 27 SDK 或更高版本构建，且最低目标系统须为 iOS 15 或更高版本（tvOS/visionOS/watchOS 须 27 SDK+）。全球店面（含国区与海外）统一适用；不上传更新的存量老包不受直接下架影响。
- 官方依据：https://developer.apple.com/app-store/submitting/
- 内部排期清单：https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub/blob/main/docs/apple-app-store/pre-submission/sdk-and-os-requirements.zh-CN.md

3️⃣ Apple 税务、SaaS 属性与店面价格核对（2027-01-01 加州税改）
- 要点：11-17/11-18 更新了四国税率与付费应用协议附录；12-03 起五国非基准店面一次性价格已完成均衡更新（自动续期订阅不受影响）；App Store Connect 新增 SaaS 税务属性，2027-01-01 起加州将对 SaaS / Software / Training / Dating / Boosting 征收销售和使用税（开发者收益不变），请财务与运营元旦前在 Pricing and Availability 核对。
- 官方公告：https://developer.apple.com/news/?id=4o5ie73a
- 内部核对指南：https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub/blob/main/docs/apple-app-store/payments/tax-and-price-updates.zh-CN.md

4️⃣ Google Play 游戏折叠屏截图与 Tier 3 质量预告（仅限游戏，官方博客预告）
- 排期：2027 年 4 月起新游上架或更新商店页须提交专用折叠屏截图；2027 年 8 月起游戏须至少达到 Tier 3 (Ready) 大屏/折叠屏质量标准（折叠展开不断档、无未保存进度丢失、触控对齐）方可发新游或更新（目前仅载于官方博客，尚未列入正式截止日期表）。
- 官方博客：https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play
- 内部技术拆解：https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub/blob/main/docs/google-play/games-foldables-and-large-screens/games-foldables-and-large-screens.zh-CN.md
```

## 3. 官方来源与延伸阅读

- [政策截止日期与近期里程碑总表](../deadlines/README.zh-CN.md)
- [提交前快速检查门禁](../pre-submission/quick-check.zh-CN.md)
