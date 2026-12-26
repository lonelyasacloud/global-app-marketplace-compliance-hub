---
id: apple.privacy.app-privacy-details
platform: apple
language: zh-CN
authority: normative
status: current
kb_checked_at: 2026-12-05
snapshot_checked_at: 2026-11-10
review_due: 2027-03-05
regions: [global]
topics: [privacy, app-store-connect, data-disclosure, sdk]
source_url: https://developer.apple.com/app-store/app-privacy-details/
source_url_zh: https://developer.apple.com/cn/app-store/app-privacy-details/
source_ids: [apple.app-privacy-details]
coverage_status: detailed-summary
risk: high
owner: privacy
---

# App Privacy Details（App 隐私详情）

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](app-privacy-details.en-US.md) · 📍 **导航：** [Apple 平台地图](../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `normative`（官方强制规则） · **状态：** `current` · **仓库更新 / Hub updated：** `2026-12-05` · **快照核对 / Snapshot checked：** `2026-11-10` · **下次复核：** `2027-03-05` · **官方入口：** [主来源](https://developer.apple.com/app-store/app-privacy-details/) · [中文官方页](https://developer.apple.com/cn/app-store/app-privacy-details/)
> 本页基于历史快照导入；**仓库更新 / Hub updated** 不等于整页实时官方页面重核。 发布决策前请重新核对实时官方原文。
<!-- kb-alert-end -->

## 目的

App Privacy Details 是 App Store 中帮助用户了解 App 及其集成合作方收集哪些数据、是否与用户关联、是否用于跟踪的隐私披露。Apple 要求新 App 和更新提供这些答案，并要求信息保持准确。

本页于 2026-12-05 对照 Apple 实时 App Privacy Details 页面核查。本页是结构化披露摘要，不替代 App Store Connect 问卷和 Apple 当前定义。

## 用证据构建答案

1. 盘点 App、后端、分析、广告、认证、支付、客服、崩溃和 SDK 的数据流。
2. 对每种数据记录收集时机、目的、关联性、共享、保留、删除、地区，以及用户是否能选择退出。
3. 将盘点结果与 SDK 隐私清单、Required Reason API 声明、隐私政策、同意流程和运行时测试相互核对。
4. 保守填写 App Store Connect 问题。只有在所有列明条件都满足时，才可以使用可选披露例外。
5. 数据实践变化时更新答案；仅更新答案不一定要求重新提交二进制，但发布证据必须记录新状态。

## 重要边界

- 如果支付服务在 App 外处理支付信息且开发者从未获得该信息，披露结果可能不同；应记录实际数据路径，不能直接假设豁免。
- 只在设备上处理的数据与发送到设备外的数据可能有不同结果，但派生数据或传输数据要单独评估。
- 第三方 SDK 行为属于披露范围。未知 SDK 行为是证据缺口，不是“没有收集”。
- App Privacy Details 不替代隐私政策、同意、ATT、删除能力或当地法律分析。

## 证据清单

- [ ] 数据流和 SDK 清单有负责人和日期。
- [ ] 每个已披露数据类型都能映射到代码、后端日志、SDK 文档或运行时测试。
- [ ] 跟踪和关联选择与 ATT、同意行为一致。
- [ ] 已将提交答案、隐私政策版本和最终构建标识一起归档。

## 官方来源

- [App 隐私详情](https://developer.apple.com/cn/app-store/app-privacy-details/)
- [Privacy Manifest](privacy-manifest.zh-CN.md)
- [Required Reason API](required-reason-api.zh-CN.md)
- [共享隐私基线](../../shared/privacy-data-protection/privacy-baseline.zh-CN.md)

<!-- kb-audit-start -->
<details>
<summary>📋 查看来源快照、批次说明与附加元数据（点击展开）</summary>

**附加快照与子链接元数据：**

- `snapshot_package`: 2026-11-10

> **日期轨道说明。** `snapshot_checked_at` 为导入快照核对日 `2026-11-10`；`kb_checked_at` 为仓库更新 / Hub updated 日期，不表示本次完成整页线上重核；本页未记录 `live_checked_at`，因为本次导入没有重新打开线上官方页面。

</details>
<!-- kb-audit-end -->
