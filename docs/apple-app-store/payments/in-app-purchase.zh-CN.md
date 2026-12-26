---
id: apple.payments.in-app-purchase
platform: apple
language: zh-CN
authority: normative
status: current
kb_checked_at: 2026-12-05
snapshot_checked_at: 2026-11-10
review_due: 2027-03-05
regions: [global]
topics: [payments, iap, storekit, review]
source_url: https://developer.apple.com/help/app-review/before-submitting-for-review/configure-in-app-purchases
source_url_zh: https://developer.apple.com/cn/help/app-review/before-submitting-for-review/configure-in-app-purchases
source_ids: [apple.in-app-purchase]
coverage_status: detailed-summary
risk: high
owner: payments
---

# In-App Purchase（App 内购买项目）

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](in-app-purchase.en-US.md) · 📍 **导航：** [Apple 平台地图](../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `normative`（官方强制规则） · **状态：** `current` · **仓库更新 / Hub updated：** `2026-12-05` · **快照核对 / Snapshot checked：** `2026-11-10` · **下次复核：** `2027-03-05` · **官方入口：** [主来源](https://developer.apple.com/help/app-review/before-submitting-for-review/configure-in-app-purchases) · [中文官方页](https://developer.apple.com/cn/help/app-review/before-submitting-for-review/configure-in-app-purchases)
> 本页基于历史快照导入；**仓库更新 / Hub updated** 不等于整页实时官方页面重核。 发布决策前请重新核对实时官方原文。
<!-- kb-alert-end -->

## 范围

当当前 App Review Guidelines 要求数字内容、功能、订阅或虚拟商品使用 App Store 支付系统时，通常应使用 Apple In-App Purchase。本页是发布控制摘要；实际 App 的资格、entitlement、店面例外和协议条款必须单独核对。

相关 Apple 购买和审核页面于 2026-12-05 核查。不能把某一地区的支付例外推广为全球资格。

## 发布控制

- 盘点所有付费数字功能、内容、消耗型/非消耗型商品、订阅、虚拟货币、试用和恢复路径。
- 在 App Store Connect 配置商品和审核信息，使用稳定商品 ID，并在需要时随提交对象提供商品。
- 实现 StoreKit 购买、交易验证、权益发放、恢复、退款/撤销处理和服务端状态模型。
- 在购买前清楚展示价格、时长、续期、试用、资格和额外购买要求。
- 覆盖 Sandbox 与接近生产的路径，测试店面、设备、账户状态、中断支付、退款和网络失败。

## 边界

- 自定义解锁或外部支付并不会自动成为数字功能的可接受方式。
- 外部购买、阅读器 App、替代支付和地区 entitlement 是不同专题，条件也不同；参见[外部购买](external-purchase.zh-CN.md)和[地区条款](../regional/terms-and-storefronts.zh-CN.md)。
- 在 App 外消费的实物或服务可能适用不同付款方式，但必须记录真实商业模式和元数据。

## 证据清单

- [ ] 已归档商品 ID、价格档位、税务/店面设置和审核备注。
- [ ] 购买、恢复、退款、撤销和订阅状态测试有结果。
- [ ] App 的文案、截图、付费墙、条款和隐私披露与商品配置一致。

## 官方来源

- [为审核配置 App 内购买项目](https://developer.apple.com/cn/help/app-review/before-submitting-for-review/configure-in-app-purchases)
- [配置 App 内购买项目概览](https://developer.apple.com/cn/help/app-store-connect/configure-in-app-purchase-settings/overview-for-configuring-in-app-purchases)
- [App Review Guidelines 3.1](https://developer.apple.com/cn/app-store/review/guidelines/)
- [订阅](subscriptions.zh-CN.md)

<!-- kb-audit-start -->
<details>
<summary>📋 查看来源快照、批次说明与附加元数据（点击展开）</summary>

**附加快照与子链接元数据：**

- `snapshot_package`: 2026-11-10

> **日期轨道说明。** `snapshot_checked_at` 为导入快照核对日 `2026-11-10`；`kb_checked_at` 为仓库更新 / Hub updated 日期，不表示本次完成整页线上重核；本页未记录 `live_checked_at`，因为本次导入没有重新打开线上官方页面。

</details>
<!-- kb-audit-end -->
