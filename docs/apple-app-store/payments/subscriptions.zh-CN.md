---
id: apple.payments.subscriptions
platform: apple
language: zh-CN
authority: normative
status: current
kb_checked_at: 2026-12-05
snapshot_checked_at: 2026-11-10
review_due: 2027-03-05
regions: [global]
topics: [payments, subscriptions, storekit, renewal]
source_url: https://developer.apple.com/app-store/subscriptions/
source_url_zh: https://developer.apple.com/cn/app-store/subscriptions/
source_ids: [apple.subscriptions]
coverage_status: detailed-summary
risk: high
owner: payments
---

# 自动续期订阅

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](subscriptions.en-US.md) · 📍 **导航：** [Apple 平台地图](../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `normative`（官方强制规则） · **状态：** `current` · **仓库更新 / Hub updated：** `2026-12-05` · **快照核对 / Snapshot checked：** `2026-11-10` · **下次复核：** `2027-03-05` · **官方入口：** [主来源](https://developer.apple.com/app-store/subscriptions/) · [中文官方页](https://developer.apple.com/cn/app-store/subscriptions/)
> 本页基于历史快照导入；**仓库更新 / Hub updated** 不等于整页实时官方页面重核。 发布决策前请重新核对实时官方原文。
<!-- kb-alert-end -->

> [!TIP]
> **实战分流：** 需要设计挽回消息、700ms 实时响应与取消路径时，参阅[订阅留存消息实战手册样章](../../operations/field-playbooks/apple-retention-messaging-playbook.zh-CN.md)，并用[商店合规日历](../../operations/deadlines/README.zh-CN.md)记录相关复核节点。

## 核心模型

自动续期订阅持续提供内容、服务或高级功能，直到用户取消。订阅在 App Store Connect 中配置，并通过 StoreKit 实现；需要时配合 App Store Server API/Notifications。

Apple 订阅页面于 2026-12-05 核查。价格、收益、优惠、店面和系统版本细节会变化，发布决策应以实时页面和当前协议为准。

## 设计与发布控制

- 将不同权益级别的商品放入清晰的订阅组，定义升级、降级和同级切换行为。
- 清楚说明时长、续期价格、试用或优惠结束后的变化、取消方式，以及持续收费对应的价值。
- 提供查看和管理订阅状态的清晰入口，并将权益状态与服务端通知和交易验证对账。
- 测试新购、恢复、续期、计费重试、宽限期、取消、退款、撤销、涨价、优惠资格、家庭或多席位行为和网络失败。
- 核对店面可用性、税费/价格配置、组织购买以及地区协议或 entitlement。

## 证据与边界

保留商品配置、付费墙文案、截图、优惠资格规则、服务端状态日志、测试结果和客服说明。订阅页面不等于替代支付许可；有范围限定的例外应查看[外部购买](external-purchase.zh-CN.md)和[地区条款](../regional/terms-and-storefronts.zh-CN.md)。

## 官方来源

- [自动续期订阅](https://developer.apple.com/cn/app-store/subscriptions/)
- [App Store Connect：订阅信息](https://developer.apple.com/cn/help/app-store-connect/reference/in-app-purchases-and-subscriptions/auto-renewable-subscription-information)
- [处理订阅计费](https://developer.apple.com/cn/documentation/storekit/handling-subscriptions-billing)
- [App 内购买项目](in-app-purchase.zh-CN.md)

<!-- kb-audit-start -->
<details>
<summary>📋 查看来源快照、批次说明与附加元数据（点击展开）</summary>

**附加快照与子链接元数据：**

- `snapshot_package`: 2026-11-10

> **日期轨道说明。** `snapshot_checked_at` 为导入快照核对日 `2026-11-10`；`kb_checked_at` 为仓库更新 / Hub updated 日期，不表示本次完成整页线上重核；本页未记录 `live_checked_at`，因为本次导入没有重新打开线上官方页面。

</details>
<!-- kb-audit-end -->
