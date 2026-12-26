---
id: apple.payments.external-purchase
platform: apple
language: zh-CN
authority: normative
status: partial
kb_checked_at: 2026-12-05
snapshot_checked_at: 2026-11-10
review_due: 2027-02-05
regions: [EU, US, KR, global]
topics: [payments, external-purchase, entitlements, regional]
source_url: https://developer.apple.com/documentation/storekit/external-purchase
source_url_zh: https://developer.apple.com/cn/documentation/storekit/external-purchase
source_ids: [apple.external-purchase]
coverage_status: detailed-summary
risk: high
owner: payments
---

# 外部购买与替代支付路径

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](external-purchase.en-US.md) · 📍 **导航：** [Apple 平台地图](../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `normative`（官方强制规则） · **状态：** `partial` · **仓库更新 / Hub updated：** `2026-12-05` · **快照核对 / Snapshot checked：** `2026-11-10` · **下次复核：** `2027-02-05` · **官方入口：** [主来源](https://developer.apple.com/documentation/storekit/external-purchase) · [中文官方页](https://developer.apple.com/cn/documentation/storekit/external-purchase)
> 本页基于历史快照导入；**仓库更新 / Hub updated** 不等于整页实时官方页面重核。 发布决策前请重新核对实时官方原文。
<!-- kb-alert-end -->

## 证据边界

Apple 的外部购买 API、entitlement、协议和店面条款都具有范围条件。本页记录控制边界并链接当前技术文档；状态明确为 `partial`，因为具体资格必须按 App、平台、店面和 entitlement 核对。

技术页面和欧盟支持页面于 2026-12-05 核查。实际实现仍以当前《Apple Developer Program License Agreement》和所需附录为准。

## 决策门

启用外部购买前，记录：

- 店面、平台、App 类别、用户所在地和分发渠道；
- 使用的确切 entitlement 或获准计划；
- 该路径是 App 内替代支付、App 外优惠、外部购买链接、阅读器 App 路径还是替代分发；
- 所需注册、协议接受、API/entitlement 配置、披露、报告和客服义务；
- 当前地区条款是否规定 12 个月或其他持续性要求；
- 用户或店面不具备资格时的回退行为。

## 技术控制

- 只使用 Apple 当前文档允许的 entitlement、API、链接配置和地区。
- 保持商品、价格、目的地、披露和支持文案准确且不误导。
- 不向没有资格的店面或用户展示外部路径。
- 测试地区判断、链接展示、购买完成、取消/退款支持、分析和错误回退。
- 保存发布所接受的协议/附录副本及对应配置。

## 官方来源

- [External Purchase](https://developer.apple.com/cn/documentation/storekit/external-purchase)
- [欧盟 App 的变化](https://developer.apple.com/cn/support/apps-in-the-eu)
- [阅读器 App](https://developer.apple.com/cn/support/reader-apps/)
- [App Review Guidelines 3.1.1](https://developer.apple.com/cn/app-store/review/guidelines/)
- [地区条款与店面](../regional/terms-and-storefronts.zh-CN.md)

本页不构成资格批准。具体店面和协议路径必须由支付或法务负责人确认。

<!-- kb-audit-start -->
<details>
<summary>📋 查看来源快照、批次说明与附加元数据（点击展开）</summary>

**附加快照与子链接元数据：**

- `snapshot_package`: 2026-11-10

> **日期轨道说明。** `snapshot_checked_at` 为导入快照核对日 `2026-11-10`；`kb_checked_at` 为仓库更新 / Hub updated 日期，不表示本次完成整页线上重核；本页未记录 `live_checked_at`，因为本次导入没有重新打开线上官方页面。

</details>
<!-- kb-audit-end -->
