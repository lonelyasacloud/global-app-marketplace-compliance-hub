---
id: navigation.operations-deadlines
platform: operations
language: zh-CN
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-01-06
regions: [global]
topics: [deadlines, effective-date, release, maintenance]
source_url: https://support.google.com/googleplay/android-developer/table/12921780?hl=en
coverage_status: editorial-index
risk: high
owner: release
---

# 政策截止日期与近期里程碑总表

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](README.en-US.md) · 📍 **导航：** [文档目录](../../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `operational`（官方操作指南） · **状态：** `current` · **核查日：** `2026-12-06` · **下次复核：** `2027-01-06` · **官方入口：** [主来源](https://support.google.com/googleplay/android-developer/table/12921780?hl=en)
> 本页为原创合规摘要与执行核对清单，英文官方页面与当前开发者协议是效力基准；发布决策前请重新核对实时原文。
<!-- kb-alert-end -->

每条合规时间点都必须严格区分 **法规/政策生效日（`effective_date`）**、**强制申报截止日**、**官方博客预告（尚未进入正式截止日期表）**、**已过期的近期变更复盘点** 与 **知识库下次复核日（`review_due`）**。

## 1. 近期跨平台关键时间轴（2026-12 ～ 2027-08，核验于 2026-12-06）

| 日期节点 | 平台 | 事项与影响范围 | 当前渠道状态 | 对应本地专题 |
| --- | --- | --- | --- | --- |
| **2026-12-03**（刚生效） | Apple | 博茨瓦纳、哥伦比亚、埃及、卢旺达、土耳其未设为基准店面的一次性 App/IAP 自动均衡价格更新（自动续期订阅与手动定价不变） | 已过生效日，需在 Pricing and Availability 复盘线上实际价格 | [税务、SaaS 属性与价格更新](../../apple-app-store/payments/tax-and-price-updates.zh-CN.md) |
| **2027-01-01** | Apple | 新增 `SaaS` 税务属性及相关 4 个税务类别（Software / Training / Dating / Boosting）在美国**加利福尼亚州**开始征收销售和使用税 | 正式公告（`4o5ie73a`），建议元旦前核对税务类别 | [税务、SaaS 属性与价格更新](../../apple-app-store/payments/tax-and-price-updates.zh-CN.md) |
| **2027-01-01** | 美国监管 / 双端平台 | 加州 **AB 1043（Digital Age Assurance Act）**进入法定生效节点；涉及年龄保障与平台 Age Signal API 的产品应分别核对法条、诉讼/禁令状态和 Apple/Google 当前开发者要求 | `regulatory`：法规节点与平台实施口径可能不同，发布前须复核实时来源 | [美国州级年龄验证与 Age Signal API](../../regions/us/state-age-assurance-and-apis.zh-CN.md) |
| **2027-01-12** | Apple | 所有 App 须在 App Store Connect 年龄分级问卷补填“共享位置”与“约会与恋爱关系”新描述符 | 正式公告（`yxkh08us`） | [年龄分级值与定义](../../apple-app-store/age-ratings/age-ratings.zh-CN.md) |
| **2027-01-27** | Google Play | 联系人与精确位置最小范围预览、SMS/通话记录电话验证及地理围栏前台服务变更生效 | 正式政策预览 | [联系人与前台位置](../../google-play/contacts-location-permissions/contacts-location-permissions.zh-CN.md) · [前台服务与地理围栏](../../google-play/foreground-services-and-geofencing/foreground-services-and-geofencing.zh-CN.md) |
| **2027-02-01** | Google Play | **全球所有活跃开发者账号必须完成 Trader / Non-trader 身份声明**（不在 EEA/UK 分发可报 Non-trader；逾期将阻断更新甚至全球下架） | Play Console 正式帮助页（`answer/17594752`） | [交易者身份声明（Trader Status）](../../google-play/trader-status-declaration/trader-status-declaration.zh-CN.md) |
| **2027-03-01** | Google Play | **声明为 Trader 的账号面向全球用户公开联系信息**（含个人开发者账号的电话号码与地址、D-U-N-S 及服务条款链接） | Play Console 正式帮助页（`answer/17594752`） | [交易者身份声明（Trader Status）](../../google-play/trader-status-declaration/trader-status-declaration.zh-CN.md) |
| **2027-04** | Apple | 上传至 App Store Connect 的 iOS/iPadOS 构建须使用 **27 SDK+** 且**最低目标系统提高至 iOS 15+**（tvOS/visionOS/watchOS 须 27 SDK+）；提交需含 iPhone Duo 截图 | 载于官方 **Submitting 页**（尚未同步写入 Upcoming Requirements） | [SDK 与最低系统要求](../../apple-app-store/pre-submission/sdk-and-os-requirements.zh-CN.md) · [新闻索引](../../apple-app-store/news/news-rss-index.zh-CN.md) |
| **2027-04** | Google Play | 发布新游戏或更新现有游戏的商店详情时，须提交**专用折叠屏截图** | **官方博客预告**（尚未进入 `table/12921780` 截止日期表） | [游戏大屏与折叠屏新规预告](../../google-play/games-foldables-and-large-screens/games-foldables-and-large-screens.zh-CN.md) |
| **2027-08** | Google Play | 游戏须至少达到 **Tier 3 (Ready)** 大屏与折叠屏质量指南，方可发布新游戏或提交应用更新 | **官方博客预告**（尚未进入 `table/12921780` 截止日期表） | [游戏大屏与折叠屏新规预告](../../google-play/games-foldables-and-large-screens/games-foldables-and-large-screens.zh-CN.md) |

## 2. 官方时间线核对总入口

- **Google Play：** [政策执行控制总表](../../google-play/google-play-policy-operations/google-play-policy-operations.zh-CN.md) · [官方 Deadlines 表](https://support.google.com/googleplay/android-developer/table/12921780?hl=en) · [Play Policies 时间线](https://developer.android.com/distribute/play-policies) · [Android 开发者博客](https://developer.android.com/blog)
- **Apple：** [Submitting 提交页](https://developer.apple.com/app-store/submitting/) · [Upcoming Requirements](https://developer.apple.com/support/upcoming-requirements/) · [Apple Developer News 索引](../../apple-app-store/news/news-rss-index.zh-CN.md)

## 3. 日期治理红线

- **注意官方多页面更新不同步**：Apple 的 `Submitting` 页往往早于 `Upcoming Requirements` 更新最低系统要求；Google 的 Android 开发者博客或专项 Help 页也常早于 `Policy Deadlines` 总表公布排期。
- **严禁混写当前义务与未来预告**：博客或预览中的未来日期必须明确标注来源属性，不得写成今天已执行的审核拒绝条款。
- **自动化巡检配合**：`scripts/watch_upstream.py` 同时监控上述全部 27 个官方源与 RSS/Atom 流，一旦总表追平或日期调整会自动告警。
