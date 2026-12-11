---
id: apple.privacy.privacy-manifest
platform: apple
language: zh-CN
authority: normative
status: current
kb_checked_at: 2026-12-05
snapshot_checked_at: 2026-11-10
review_due: 2027-03-05
regions: [global]
topics: [privacy, sdk, privacy-manifest, supply-chain]
source_url: https://developer.apple.com/documentation/bundleresources/adding-a-privacy-manifest-to-your-app-or-third-party-sdk
source_url_zh: https://developer.apple.com/cn/documentation/bundleresources/adding-a-privacy-manifest-to-your-app-or-third-party-sdk
source_ids: [apple.privacy-manifest]
coverage_status: detailed-summary
risk: high
owner: privacy
---

# Privacy Manifest（隐私清单）

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](privacy-manifest.en-US.md) · 📍 **导航：** [Apple 平台地图](../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `normative`（官方强制规则） · **状态：** `current` · **仓库更新 / Hub updated：** `2026-12-05` · **快照核对 / Snapshot checked：** `2026-11-10` · **下次复核：** `2027-03-05` · **官方入口：** [主来源](https://developer.apple.com/documentation/bundleresources/adding-a-privacy-manifest-to-your-app-or-third-party-sdk) · [中文官方页](https://developer.apple.com/cn/documentation/bundleresources/adding-a-privacy-manifest-to-your-app-or-third-party-sdk)
> 本页基于历史快照导入；**仓库更新 / Hub updated** 不等于整页实时官方页面重核。 发布决策前请重新核对实时官方原文。
<!-- kb-alert-end -->

## 范围与证据

本页是对 Apple 隐私清单文档及第三方 SDK 要求的中文摘要，用于实现和上架准备，不是 Apple 属性列表 schema 的复制品。实时官方文档和最终归档的 App 才是依据。

本页于 2026-12-05 对照 Apple 实时文档核查。仓库中的 Apple 快照包日期为 2026-11-10，仍作为历史证据保留，但不能替代实时核查。

## 隐私清单覆盖什么

- App 或第三方 SDK 可以通过 `PrivacyInfo.xcprivacy` 描述收集的数据和使用受管控 API 的理由。
- 清单只能使用 Apple 支持的键和值；无效键和值可能导致 App Store Connect 校验问题。
- 清单属于最终 App 或 SDK 包的一部分。要按平台和打包形式核对位置，包括 framework 和 Swift package。
- 集成 SDK 后，App 团队仍要理解其实际行为。供应商清单是证据，不代替对最终归档包的检查。

## 发布控制

1. 先盘点自研代码、二进制 framework、Swift package、静态库替代方案、分析、广告、认证、支付和崩溃 SDK。
2. 收集供应商清单、SDK 版本、签名/来源证据，以及供应商声明的数据和 API 理由。
3. 将声明与运行时行为、App 数据流、App Privacy Details 和最终隐私政策逐项对照。
4. 保存最终 `.xcarchive`，检查 App、扩展、framework 和 package bundle 是否包含预期清单。
5. SDK 升级、构建系统变化、打包变化或新增数据流后重新校验。

## 边界

- 隐私清单不授予收集数据、跟踪用户或以未批准理由使用 API 的权限。
- 隐私清单不替代 App Privacy Details、ATT 授权、系统权限、同意、删除能力或适用法律。
- 第三方清单无效或缺失时，应联系供应商并记录例外与发布决定；不能默认为 SDK 合规。

## 官方来源

- [为 App 或第三方 SDK 添加隐私清单](https://developer.apple.com/cn/documentation/bundleresources/adding-a-privacy-manifest-to-your-app-or-third-party-sdk)
- [在隐私清单中描述数据使用](https://developer.apple.com/cn/documentation/bundleresources/describing-data-use-in-privacy-manifests)
- [第三方 SDK 要求](https://developer.apple.com/cn/support/third-party-SDK-requirements/)
- [App Privacy Details](app-privacy-details.zh-CN.md)
- [Required Reason API](required-reason-api.zh-CN.md)

## 证据清单

- [ ] SDK 清单包含版本、供应商、包路径和负责人。
- [ ] 最终归档中每个相关清单都存在，并且只使用支持的值。
- [ ] 供应商声明与运行时测试、App Privacy Details 相互一致。
- [ ] 发布证据包含构建产物、校验输出和任何例外审批记录。

<!-- kb-audit-start -->
<details>
<summary>📋 查看来源快照、批次说明与附加元数据（点击展开）</summary>

**附加快照与子链接元数据：**

- `snapshot_package`: 2026-11-10

> **日期轨道说明。** `snapshot_checked_at` 为导入快照核对日 `2026-11-10`；`kb_checked_at` 为仓库更新 / Hub updated 日期，不表示本次完成整页线上重核；本页未记录 `live_checked_at`，因为本次导入没有重新打开线上官方页面。

</details>
<!-- kb-audit-end -->
