---
id: apple.payments.subscriptions
platform: apple
language: zh-CN
authority: normative
status: current
kb_checked_at: 2026-12-05
review_due: 2027-03-05
snapshot_package: 2026-11-10
regions: [global]
topics: [payments, subscriptions, storekit, renewal]
source_url: https://developer.apple.com/cn/app-store/subscriptions/
source_url_en: https://developer.apple.com/app-store/subscriptions/
source_ids: [apple.subscriptions]
coverage_status: detailed-summary
risk: high
owner: payments
---

# 自动续期订阅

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
