---
id: apple.pre-submission.sdk-and-os-requirements
platform: apple
language: zh-CN
authority: normative
status: future-dated
kb_checked_at: 2026-12-09
review_due: 2027-03-09
effective_date: 2027-04-01
regions: [global]
topics: [submitting, sdk, xcode, minimum-os, ios-15, app-store-connect]
source_url: https://developer.apple.com/app-store/submitting/
source_url_zh: https://developer.apple.com/cn/app-store/submitting/
coverage_status: detailed-summary
risk: high
owner: platform-apple
---

# App Store 提交构建的 SDK 与最低目标系统要求（2027 年 4 月新门槛）

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](sdk-and-os-requirements.en-US.md) · 📍 **导航：** [Apple 平台地图](../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!WARNING]
> **证据等级：** `normative`（官方强制规则） · **状态：** `future-dated` · **核查日：** `2026-12-09` · **下次复核：** `2027-03-09` · **生效日：** `2027-04-01` · **官方入口：** [主来源](https://developer.apple.com/app-store/submitting/) · [中文官方页](https://developer.apple.com/cn/app-store/submitting/)
> 本页包含**尚未全面生效的政策预告/迁移期限**，请勿直接混同为当前已生效强制要求；发版前请核对实时官方原文。
<!-- kb-alert-end -->

本页汇总上传构建至 **App Store Connect** 时的现行有效门槛与 **2027 年 4 月起即将生效的新门槛**（含 **iOS 和 iPadOS 27 SDK** 及 **最低目标系统 iOS 15**）。该要求全球店面统一适用（含中国大陆及海外各区）。

## 1. 现行门槛 vs 2027 年 4 月新门槛对比

| 平台与维度 | 当前正在生效的要求（截至 2026-12-06） | 2027 年 4 月起生效的要求（预告） | 影响边界 |
| --- | --- | --- | --- |
| **iOS 与 iPadOS 构建 SDK** | Xcode 26 或更高版本 + **iOS / iPadOS 26 SDK**（自 2026-04-28 起） | 必须使用 **iOS 和 iPadOS 27 SDK 或更高版本**（配合 Xcode 27+）构建 | 影响所有**新上传到 App Store Connect** 的新 App 与版本更新 |
| **iOS 与 iPadOS 最低目标系统（Deployment Target）** | **iOS 13 或更高版本**（自 2026-09-09 起） | 必须将最低目标版本提高至 **iOS 15 或更高版本** | 仍支持 iOS 13 / iOS 14 老设备的项目须评估存量用户占比与发版排期 |
| **tvOS / visionOS / watchOS 构建 SDK** | 对应平台的 **26 SDK**（自 2026-04-28 起） | 必须分别使用 **tvOS 27 SDK / visionOS 27 SDK / watchOS 27 SDK 或更高版本**构建 | 提交页未宣布同步上调 tvOS / visionOS / watchOS 的最低目标系统版本 |
| **已上架且不发新版的老 App** | 维持线上分发 | 官方表述限定为 **“上传到 App Store Connect 的 App 和游戏”**，未要求不提交更新的已上架版本立即下架或强改 | 一旦需要紧急修复线上 Bug 或合规整改上传新包，即刻受新门槛硬拦截 |

### iPhone Duo 截图（2027 年 4 月，具体日待定）

Apple 的[截图规格](https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications/)进一步说明：使用 **iOS 27.1 SDK 或更高版本**提交的 App，自 **2027 年 4 月**起必须提供 iPhone Duo 截图。外屏尺寸为 **1398×2034**（横向为 2034×1398），内屏尺寸为 **2007×2853**（横向为 2853×2007）。[2026-10-05 开发者公告](https://developer.apple.com/news/?id=kkphp5qo)则以更广义的口径写明：自 2027 年 4 月起，提交的任何 App 或游戏都须包含 iPhone Duo 截图。排期按更严格的准备口径执行；**iOS 27.0 的实际 App Store Connect Console 校验尚未由本库独立证实，不能当作豁免**，应准备素材并在真实账号中实测。两个官方入口都只公布月份，不能在排期中虚构具体日。

## 2. 官方页面间的信息差与证据边界（重要）

截至 **2026-12-06** 线上核验，Apple 不同官方入口存在更新时差，排查时须以 **[Submitting（英文页）](https://developer.apple.com/app-store/submitting/)** 为准：

1. **[Submitting 页面](https://developer.apple.com/app-store/submitting/)**（及中文便利页[提交](https://developer.apple.com/cn/app-store/submitting/)）已明确写出：自 **2027 年 4 月**起，上传到 App Store Connect 的 iOS 和 iPadOS App 须使用 **iOS & iPadOS 27 SDK 或更高版本**构建，且 **target iOS 15 or later**。
2. **[Upcoming Requirements（即将生效的要求）](https://developer.apple.com/support/upcoming-requirements/)** 页面截至 2026-12-06 仍只停留在已生效的 `Since September 9, 2026: target iOS 13 or later` 与 `Since April 28, 2026: SDK 26`，**尚未同步写入 iOS 15 与 27 SDK**。
3. **[2026-09-09 新闻公告（k1mtkt1k）](https://developer.apple.com/news/?id=k1mtkt1k)** 当时仅提及 2027 年 4 月起须使用 27 SDK，未提及最低目标系统提高至 iOS 15。
4. 同期还需注意另一项 2027 年 4 月提交要求：[2026-10-05 公告（kkphp5qo）](https://developer.apple.com/news/?id=kkphp5qo) 指出自 2027 年 4 月起提交的 App 和游戏须包含 iPhone Duo 截图；[截图规格页](https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications)列出 27.1 SDK+ 与具体尺寸，但没有为 iOS 27.0 提供可据以豁免的 Console 结论。

## 3. 产研与发版排期清单

- [ ] **统计 iOS 13 / iOS 14 活跃与付费用户占比**：若仍有关键业务依赖 iOS 13/14，规划在 2027 年 4 月前完成最后一个兼容版本迭代与用户升级提示文案。
- [ ] **升级 CI 构建镜像与第三方二进制 SDK**：提前在 Xcode 27 环境下验证所有闭源 `.xcframework`、CocoaPods / Swift Package 依赖在 `IPHONEOS_DEPLOYMENT_TARGET = 15.0` 与 27 SDK 下无编译/签名/链接报错，并重新核验 [Privacy Manifest](../privacy/privacy-manifest.zh-CN.md)。
- [ ] **规范内部术语**：在研发排期单中统一表述为“上传至 App Store Connect 的构建须使用 **iOS 和 iPadOS 27 SDK 或更高版本**，且最低目标系统为 **iOS 15 或更高版本**”，避免使用含糊的“27 代 SDK”或误传为“线上老包 4 月自动下架”。

## 4. 官方来源与关联专题

- [Submitting to the App Store (English)](https://developer.apple.com/app-store/submitting/) · [提交（简体中文）](https://developer.apple.com/cn/app-store/submitting/)
- [准备并提交 iPhone Duo 应用（2026-10-05）](https://developer.apple.com/news/?id=kkphp5qo) · [截图规格](https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications)
- [Upcoming Requirements](https://developer.apple.com/support/upcoming-requirements/)
- [上架前检查清单](submission-checklist.zh-CN.md) · [政策截止日期与预告管理](../../operations/deadlines/README.zh-CN.md)
