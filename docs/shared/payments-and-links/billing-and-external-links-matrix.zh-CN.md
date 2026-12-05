---
id: shared.payments.billing-matrix
platform: shared
language: zh-CN
authority: operational
status: current
kb_checked_at: 2026-12-05
review_due: 2027-03-05
regions: [global, EU, EEA, US]
topics: [payments, iap, play-billing, subscriptions, external-purchase]
source_url: https://developer.apple.com/app-store/review/guidelines/#business
source_url_google: https://support.google.com/googleplay/android-developer/answer/9858738?hl=en
coverage_status: comparison-matrix
risk: high
owner: payments
---

# 双端内购、订阅与外部支付链接对照矩阵（Apple IAP ↔ Google Play Billing）

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](billing-and-external-links-matrix.en-US.md) · 📍 **导航：** [共性合规控制](../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `operational`（官方操作指南） · **状态：** `current` · **核查日：** `2026-12-05` · **下次复核：** `2027-03-05` · **官方入口：** [主来源](https://developer.apple.com/app-store/review/guidelines/#business)
> 本页为原创合规摘要与执行核对清单，英文官方页面与当前开发者协议是效力基准；发布决策前请重新核对实时原文。
<!-- kb-alert-end -->

商业化与外链规则同时受**全球基础条款**与**特定司法辖区专项计划（如欧盟 DMA/EEA、美国店面规定等）**双重约束。切勿把某一地区获批的外链或替代结算能力直接编译进全球通用包！

## 1. 全球基础规则与地区专项路径对比

| 商业化维度 | Apple App Store（StoreKit / Guideline 3.1） | Google Play（Play Billing / Payments 政策） | 架构与合规红线 |
| --- | --- | --- | --- |
| **App 内数字商品与会员权益** | 默认必须使用 **Apple In-App Purchase（IAP）**（如解锁功能、去广告、虚拟货币、云存储扩容、数字订阅）。 | 默认必须使用 **Google Play Billing**（涵盖游戏道具、去广告、会员订阅、应用内解锁的数字内容或AI算力额度）。 | 数字内容/AI Token/会员切勿在未获地区专项资格的情况下私接第三方收银台（Stripe/支付宝/微信等）或暗藏 H5 充值页。 |
| **实体商品与线下履约服务** | 在 App 外消费的实体商品或线下面对面服务（如打车、外卖、实物电商）必须使用 IAP 以外的支付方式。 | 纯实体商品、线下服务或特定代缴账单不强制使用 Play Billing。 | 若一笔订单混合了“线上数字特权 + 线下服务”，须按平台规则拆分或审慎评估数字权益占比。 |
| **跨端消费（多平台互通已购权益）** | 允许用户在网页或其他端购买后登录 App 直接使用已购权益（3.1.3(b) 多平台服务），但**在未获特定店面授权前，不得在 App 内放置外跳购买链接或引导文案**。 | 允许用户消费在 Web/iOS 已购的跨端账户权益，但在非豁免/非专项计划地区，同样限制在 App 内直接引流至外部网页付款。 | 严格管控客服话术、弹窗文案与 H5 帮助中心——帮助页深层若藏有充值跳转同样会被判定违规引流（Anti-steering）。 |
| **自动续期订阅披露与恢复** | 购买按钮前必须清晰披露：订阅名称、周期、每期价格、免费试用转付费规则及取消方式；客户端须提供无需重付的**恢复购买（Restore Purchases）**机制。 | 必须清晰显著展示试用期时长、到期自动扣费金额、计费周期及随时在 Play 取消的说明；不得用字号悬殊的“首月低价”掩盖续费原价。 | 订阅页 UI 文案由服务端下发时，必须确保审核期间全球各测试店面的本地化货币价格正常渲染、不出现空白或硬编码美元符号。 |
| **欧盟（EU / EEA）替代支付与外链** | 须申请对应 **Apple EU 商业条款 / StoreKit External Purchase Entitlement**，遵守指定披露弹窗、链接规则、报告与核心技术费/佣金规定。 | 须加入 **Google Play EEA 外部优惠或替代计费计划**，满足用户选择界面、外部交易 API 上报与服务费要求。 | 必须按店面（Storefront / Country）与账号获批状态严格做配置隔离，严禁非欧盟店面用户触发欧盟外链分支。 |
| **美国（US）外部购买链接路径** | 受美国店面特定指南与授权条款约束，启用前必须逐字核对当前 Apple 美国店面最新条款与资格条件。 | 提供 **美国 External Content Links（ECL）计划**：须先申请获批、仅限美国用户、接入外链 API 并在规定窗口内完成外部交易/下载上报与缴费。 | 美国路径的 API 接入、交易上报时限（如 24 小时窗口）与费率结构均独立于欧盟计划，须作为独立发布配置管理。 |

## 2. 商业化发版前必查清单

- [ ] App Store Connect（IAP 商品/订阅组已关联本次提审版本并填妥截图）与 Play Console（商品已激活、测试轨道可拉起沙盒收银台）状态均已就绪。
- [ ] 检查所有 WebView、FAQ、客服自动回复与错误提示页，确认不存在未授权的“去官网充值更便宜”等外跳引流链接。
- [ ] 若启用欧盟或美国专项外链能力，已在真机模拟非目标地区店面/IP，验证回退（Fallback）逻辑严密且不会向非合格地区暴露外链。

## 3. 关联专题与官方来源

- **Apple 专题：** [In-App Purchase](../../apple-app-store/payments/in-app-purchase.zh-CN.md) · [自动续期订阅](../../apple-app-store/payments/subscriptions.zh-CN.md) · [外部购买路径](../../apple-app-store/payments/external-purchase.zh-CN.md) · [地区条款与店面](../../apple-app-store/regional/terms-and-storefronts.zh-CN.md)
- **Google Play 专题：** [付款、计费与订阅政策](../../google-play/payments/payments-and-subscriptions.zh-CN.md) · [EEA 通用访问条件](../../google-play/eea-general-conditions/eea-general-conditions.zh-CN.md) · [美国外部内容链接（ECL）](../../google-play/us-external-content-links/us-external-content-links.zh-CN.md)
- **地区地图：** [欧盟发布地图](../../regions/eu/app-marketplace-release.zh-CN.md) · [美国发布地图](../../regions/us/app-marketplace-release.zh-CN.md)
- **官方原文：** [Apple App Review Guidelines §3 Business](https://developer.apple.com/app-store/review/guidelines/#business) · [Google Play Payments Policy](https://support.google.com/googleplay/android-developer/answer/9858738?hl=en)
