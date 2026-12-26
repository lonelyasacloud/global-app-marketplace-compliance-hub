---
id: apple.privacy.app-tracking-transparency
platform: apple
language: zh-CN
authority: normative
status: current
kb_checked_at: 2026-12-05
snapshot_checked_at: 2026-11-10
review_due: 2027-03-05
regions: [global, EU]
topics: [privacy, att, tracking, advertising]
source_url: https://developer.apple.com/app-store/user-privacy-and-data-use/
source_url_zh: https://developer.apple.com/cn/app-store/user-privacy-and-data-use/
source_ids: [apple.app-tracking-transparency]
coverage_status: detailed-summary
risk: high
owner: privacy
---

# App Tracking Transparency（ATT）

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](app-tracking-transparency.en-US.md) · 📍 **导航：** [Apple 平台地图](../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `normative`（官方强制规则） · **状态：** `current` · **仓库更新 / Hub updated：** `2026-12-05` · **快照核对 / Snapshot checked：** `2026-11-10` · **下次复核：** `2027-03-05` · **官方入口：** [主来源](https://developer.apple.com/app-store/user-privacy-and-data-use/) · [中文官方页](https://developer.apple.com/cn/app-store/user-privacy-and-data-use/)
> 本页基于历史快照导入；**仓库更新 / Hub updated** 不等于整页实时官方页面重核。 发布决策前请重新核对实时官方原文。
<!-- kb-alert-end -->

## 范围与证据

App Tracking Transparency（ATT）管理跨 App 和网站跟踪用户，或为此访问广告标识符的权限。本页总结控制模型，并记录 Apple 当前用户隐私文档中的欧盟实现边界。

本页于 2026-12-05 对照 Apple 实时页面核查。具体 framework 行为、系统版本可用性和地区提示选项，发布前必须按支持的系统矩阵实测。

## 必须控制的事项

- 为每条数据流定义它是跟踪、分析、第一方衡量、反欺诈还是其他目的；不能只依据 SDK 的营销描述分类。
- 在相关跟踪行为或访问广告标识符前请求 ATT 授权。
- 不能通过限制核心功能、奖励、操纵或强迫来换取用户同意跟踪。
- 尊重拒绝、设备级限制、撤回和设置变更。当地法律的额外同意流程不能替代 Apple 要求的 ATT 权限。
- 让用途文案、App Privacy Details、隐私政策、SDK 配置和审核备注保持一致。

## 欧盟边界

Apple 当前页面说明，欧盟从 iOS/iPadOS 27.2 起可使用替代 ATT 系统提示，并说明部分店面必须使用该提示以及 Additional Information 和再次提示行为。它是按系统版本和地区限定的实现要求，不能推广到所有店面或系统。

## 测试矩阵

- [ ] 首次安装并允许权限
- [ ] 首次安装并拒绝权限
- [ ] 在系统设置中改变权限
- [ ] 关闭“允许 App 请求跟踪”
- [ ] 支持和不支持的系统版本
- [ ] 适用时覆盖欧盟店面和提示变体
- [ ] web view、广告 SDK、归因和撤回行为

## 官方来源

- [用户隐私与数据使用](https://developer.apple.com/cn/app-store/user-privacy-and-data-use/)
- [App Tracking Transparency framework](https://developer.apple.com/cn/documentation/apptrackingtransparency)
- [App Privacy Details](app-privacy-details.zh-CN.md)
- [Apple App Review Guidelines 5.1.2](https://developer.apple.com/cn/app-store/review/guidelines/)

<!-- kb-audit-start -->
<details>
<summary>📋 查看来源快照、批次说明与附加元数据（点击展开）</summary>

**附加快照与子链接元数据：**

- `snapshot_package`: 2026-11-10

> **日期轨道说明。** `snapshot_checked_at` 为导入快照核对日 `2026-11-10`；`kb_checked_at` 为仓库更新 / Hub updated 日期，不表示本次完成整页线上重核；本页未记录 `live_checked_at`，因为本次导入没有重新打开线上官方页面。

</details>
<!-- kb-audit-end -->
