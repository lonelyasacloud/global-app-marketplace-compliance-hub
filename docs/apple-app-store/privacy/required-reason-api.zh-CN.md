---
id: apple.privacy.required-reason-api
platform: apple
language: zh-CN
authority: normative
status: current
kb_checked_at: 2026-12-05
snapshot_checked_at: 2026-11-10
review_due: 2027-03-05
regions: [global]
topics: [privacy, required-reason-api, sdk, fingerprinting]
source_url: https://developer.apple.com/documentation/bundleresources/describing-use-of-required-reason-api
source_url_zh: https://developer.apple.com/cn/documentation/bundleresources/describing-use-of-required-reason-api
source_ids: [apple.required-reason-api]
coverage_status: detailed-summary
risk: high
owner: platform-apple
---

# Required Reason API（必需理由 API）

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](required-reason-api.en-US.md) · 📍 **导航：** [Apple 平台地图](../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `normative`（官方强制规则） · **状态：** `current` · **仓库更新 / Hub updated：** `2026-12-05` · **快照核对 / Snapshot checked：** `2026-11-10` · **下次复核：** `2027-03-05` · **官方入口：** [主来源](https://developer.apple.com/documentation/bundleresources/describing-use-of-required-reason-api) · [中文官方页](https://developer.apple.com/cn/documentation/bundleresources/describing-use-of-required-reason-api)
> 本页基于历史快照导入；**仓库更新 / Hub updated** 不等于整页实时官方页面重核。 发布决策前请重新核对实时官方原文。
<!-- kb-alert-end -->

## 范围与证据

Apple 将部分 API 视为可能暴露设备信号、并可能被滥用于指纹识别的 API。本页总结 App 及其第三方 SDK 的声明流程，不复制会变化的 API 和理由清单。

本页于 2026-12-05 核对 Apple 实时文档。每次发布前都要重新检查 API 类别和批准的理由值；Apple 明确说明这些清单可能更新。

## 必须控制的事项

- 识别自研代码、链接库、二进制 SDK、扩展和传递依赖中的受管控 API 使用。
- 对每一类 API 在隐私清单中填写一个或多个批准理由，并确认理由确实描述真实用途。
- 确认 API 及其派生数据只用于声明的目的，不能用于跟踪或指纹识别。
- 让声明与 App 面向用户的功能、App Privacy Details、SDK 文档和审核备注保持一致。
- 检查最终归档包，而不只检查源码，因为依赖可能引入受管控 API。

## 证据包

保留依赖扫描、API 到理由的映射、清单差异、SDK 供应商确认、归档检查输出和负责人签字。如果业务用途没有对应的批准理由，应暂停发布并使用 Apple 的申请路径，不要自行编造理由值。

## 常见失败方式

- 为方便起见填写宽泛理由，但它并不描述真实功能。
- 只检查应用代码，遗漏二进制或传递依赖中的 API。
- 把声明误当成可以用派生数据跟踪用户的许可。
- 修改隐私清单，却没有同步核对 App Privacy Details 和运行时行为。

## 官方来源

- [描述 Required Reason API 的使用](https://developer.apple.com/cn/documentation/bundleresources/describing-use-of-required-reason-api)
- [Privacy Manifest](privacy-manifest.zh-CN.md)
- [App Privacy Details](app-privacy-details.zh-CN.md)
- [App Tracking Transparency](app-tracking-transparency.zh-CN.md)

本页是有来源支撑的操作摘要。受管控 API 和允许理由的清单以 Apple 当前文档为准。

<!-- kb-audit-start -->
<details>
<summary>📋 查看来源快照、批次说明与附加元数据（点击展开）</summary>

**附加快照与子链接元数据：**

- `snapshot_package`: 2026-11-10

> **日期轨道说明。** `snapshot_checked_at` 为导入快照核对日 `2026-11-10`；`kb_checked_at` 为仓库更新 / Hub updated 日期，不表示本次完成整页线上重核；本页未记录 `live_checked_at`，因为本次导入没有重新打开线上官方页面。

</details>
<!-- kb-audit-end -->
