---
id: shared.privacy.labels-vs-data-safety
platform: shared
language: zh-CN
authority: operational
status: current
kb_checked_at: 2026-12-05
review_due: 2027-03-05
regions: [global]
topics: [privacy, app-privacy-details, data-safety, sdk, att]
source_url: https://developer.apple.com/app-store/app-privacy-details/
source_url_google: https://support.google.com/googleplay/android-developer/answer/10787469?hl=en
coverage_status: comparison-matrix
risk: high
owner: privacy
---

# Apple App 隐私详情 ↔ Google Play Data Safety 横向对照矩阵

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](privacy-labels-vs-data-safety.en-US.md) · 📍 **导航：** [共性合规控制](../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `operational`（官方操作指南） · **状态：** `current` · **核查日：** `2026-12-05` · **下次复核：** `2027-03-05` · **官方入口：** [主来源](https://developer.apple.com/app-store/app-privacy-details/)
> 本页为原创合规摘要与执行核对清单，英文官方页面与当前开发者协议是效力基准；发布决策前请重新核对实时原文。
<!-- kb-alert-end -->

同时在 iOS 与 Android 发版的团队常因**两个平台对“收集、分享、跟踪、短暂处理与第三方 SDK”的定义差异**而在商店申报中出现前后矛盾。本矩阵用于将一份统一的工程数据流台账准确映射到两个商店表单。

## 1. 核心概念与判定口径对比

| 判定维度 | Apple App Privacy Details（iOS / App Store Connect） | Google Play Data Safety（Android / Play Console） | 双端联调易错点 |
| --- | --- | --- | --- |
| **“收集（Collection）”的触发线** | 数据从设备传出，且以可识别或较长时间方式存储（包含第一方服务器与集成的第三方 SDK 采集）。 | 只要数据**离开用户设备**（包括 SDK 直接发往第三方服务器），原则上即构成“收集”。 | 切勿以为“数据只发给第三方统计 SDK、没进我们自己数据库”就可以在双端填“未收集”。 |
| **纯端侧处理（On-device only）** | 数据仅在设备本地处理、未传出设备，通常无需作为“收集”申报。 | 数据仅保留在设备本地、未向设备外传输，不计入“收集”。 | 须核实崩溃日志、诊断埋点是否会把端侧处理结果夹带上传。 |
| **短暂处理（Ephemeral processing）例外** | 可选披露豁免条件极严：仅用于实时响应请求、不关联用户身份、不在服务完成后留存。 | 若数据仅在内存中短暂处理、仅用于实时响应当前请求且不超期存储，可在部分场景下免于作为常规留存收集展示（但仍受 [User Data](../../google-play/user-data/user-data.zh-CN.md) 约束）。 | 两端对“短暂处理”的措辞与例外边界不完全等同，切勿盲目套用豁免。 |
| **“跟踪（Tracking）” vs “分享（Sharing）”** | 重点关注 **Tracking**：将本 App 收集的用户/设备数据与第三方数据关联用于定向广告、广告归因或与数据经纪商共享，须声明 Tracking 并接入 [ATT](../../apple-app-store/privacy/app-tracking-transparency.zh-CN.md)。 | 重点关注 **Sharing**：向第三方转移用户数据。若接收方仅按开发者指示作为**服务提供方（Service Provider）**处理，可排除在“分享”外，但**仍属于“收集”**！ | 跨客户建立广告画像的广告 SDK 在 Google 端不属于服务提供方豁免（必须报“分享”），在 Apple 端通常同时触发 Tracking 与 ATT。 |
| **包内工程级清单要求** | 强制要求包内附带合规的 [`PrivacyInfo.xcprivacy`（隐私清单）](../../apple-app-store/privacy/privacy-manifest.zh-CN.md) 与 [Required Reason API](../../apple-app-store/privacy/required-reason-api.zh-CN.md) 声明。 | Play Console 表单申报 + 运行时权限与[应用内醒目披露](../../google-play/user-data/user-data.zh-CN.md)；若默认收集敏感数据的 SDK 被抽查，通常须在两周内提交合规证据。 | SDK 升级小版本可能新增采集字段，每次发版前应比对 `.xcarchive` 清单与 Android 合并后 Manifest/依赖树。 |
| **传输加密与删除入口披露** | 商店标签重点展示数据类型、用途（第三方广告/分析/产品个性化/App 功能）及是否关联用户身份（Linked to User）。 | 额外在商店卡片显式展示：**传输中是否加密**，以及**是否提供用户请求删除数据的方式**。 | 若 App 支持建号但未在 Data Safety 勾选数据删除入口，会与 [Google 账号删除政策](../../google-play/account-deletion/account-deletion.zh-CN.md) 直接冲突。 |

## 2. 一套数据流台账同时满足双端申报的实操步骤

1. **按“数据项 × 来源（自研/SDK） × 传出端点 × 接收方角色 × 用途”建表**：不要分别让 iOS 和 Android 开发凭感觉各自填表。
2. **先做 SDK 供应链盘点**：核对广告、归因、统计、崩溃、支付、推送、登录及 AI SDK 的官方文档，收集 iOS `PrivacyInfo.xcprivacy` 与 Android SDK Data Safety 披露指南。
3. **三方一致性交叉核验**：
   - 公开隐私政策正文（URL 公开可访问、非 PDF、包含主体名称与联系方式）
   - App Store Connect「App 隐私」问卷 + 包内 `PrivacyInfo.xcprivacy`
   - Google Play Console「数据安全」表单 + 应用内醒目披露弹窗（针对超出合理预期或后台采集）

## 3. 关联专题与官方来源

- **Apple 专题：** [App Privacy Details](../../apple-app-store/privacy/app-privacy-details.zh-CN.md) · [Privacy Manifest](../../apple-app-store/privacy/privacy-manifest.zh-CN.md) · [Required Reason API](../../apple-app-store/privacy/required-reason-api.zh-CN.md) · [ATT 跟踪授权](../../apple-app-store/privacy/app-tracking-transparency.zh-CN.md)
- **Google Play 专题：** [Data Safety 基线](../../google-play/data-safety/data-safety-baseline.zh-CN.md) · [Data Safety 表单详解](../../google-play/data-safety/data-safety.zh-CN.md) · [用户数据（User Data）](../../google-play/user-data/user-data.zh-CN.md) · [第三方 SDK 要求](../../google-play/sdk-requirements/sdk-requirements.zh-CN.md)
- **官方原文：** [Apple App Privacy Details](https://developer.apple.com/app-store/app-privacy-details/) · [Google Play Data Safety Help](https://support.google.com/googleplay/android-developer/answer/10787469?hl=en)
