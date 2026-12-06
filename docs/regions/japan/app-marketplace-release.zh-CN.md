---
id: regions.jp.app-marketplace-release
platform: regional
language: zh-CN
authority: regulatory
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [JP]
topics: [regional, japan, msca, alternative-billing, tokushoho, prepaid-coins, gacha]
source_url: https://developer.apple.com/app-store/review/guidelines/
source_url_google: https://support.google.com/googleplay/android-developer/answer/12564438?hl=en
coverage_status: detailed-summary
risk: high
owner: regional
---

# 日本应用商店发布地图

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](app-marketplace-release.en-US.md) · 📍 **导航：** [地区合规地图](../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `regulatory`（法规与监管来源） · **状态：** `current` · **核查日：** `2026-12-06` · **下次复核：** `2027-03-06` · **官方入口：** [主来源](https://developer.apple.com/app-store/review/guidelines/)
> 本页为原创合规摘要与执行核对清单，英文官方页面与当前开发者协议是效力基准；发布决策前请重新核对实时原文。
<!-- kb-alert-end -->

## 1. 司法辖区范围与监管边界

本页覆盖向日本用户提供数字内容、游戏、虚拟币、订阅和替代支付路径的 App。日本《智能手机软件竞争促进法》（MSCA，スマホソフトウェア競争促進法）带来的平台计划、Apple entitlement 与 Google Play User Choice Billing，不等于所有产品都自动获得外部收款资格。

把下面三类事实分开留档：日本成文法与行政要求；Apple / Google 的日本店面计划和合同资格；App 自身的商品、用户年龄、付款人和交付方式。不要把日本配置复制到全球二进制或其他店面。

| 发布问题 | Apple App Store | Google Play | Go / No-Go 证据 |
| --- | --- | --- | --- |
| 店面与付款 | 仅在日本资格、条款和 entitlement 范围内评估替代支付/外链；继续保留 IAP 设计 | 核对日本 User Choice Billing、替代支付计划与报告要求 | App Store Connect / Play Console 截图、资格确认、版本门控 |
| 商业主体 | 日文卖家、客服和退款责任主体一致 | 开发者、付款资料、商家信息和日本消费者页面一致 | 主体登记、客服与结算责任矩阵 |
| 年龄 | Kids、未成年人和成人内容要与外链、商品和评级隔离 | 内容分级、目标受众和年龄限制按日本店面配置 | 年龄路径测试、商店元数据、年龄分支日志 |

## 2. Apple App Store ↔ Google Play 本地计划与计费矩阵

| 控制点 | Apple App Store | Google Play | 工程实现 |
| --- | --- | --- | --- |
| 替代支付 | 只有明确的日本计划、批准条款和 API / entitlement 才能展示；同一购买流程仍要显示真实付款责任 | User Choice Billing 或日本替代计费计划需在 Play Console 选择并按当前规则报告 | `JP` 店面开关、资格服务端判断、不可由客户端参数伪造 |
| IAP / Play Billing | 数字内容、coins、会员和功能解锁默认走 IAP | 数字商品和订阅默认走 Play Billing | 商品目录按店面、国家和支付路径隔离 |
| 外部网页 | 外链、按钮、价格文案必须落在当前计划范围内，并说明跳转与退款边界 | 仅在已注册计划和允许的用户流程中提供外部支付 | 记录链接目标、地区、用户年龄和展示版本 |
| 交易报告 | 按 Apple 当前日本条款、销售与税务责任留存报告 | 按 User Choice Billing 的交易报告、费用和退款接口留档 | 可重放的订单 ID、报告导出和对账哈希 |

Google 的 [User Choice Billing 说明](../../google-play/country-specific-distribution/country-specific-distribution.zh-CN.md)与 Apple 的[外部购买专题](../../apple-app-store/payments/external-purchase.zh-CN.md)只提供平台入口；它们不替代日本法定商家披露。

## 3. 日本法定阻断项：支付、消费者、游戏与隐私

### 3.1 《特定商取引法》（Tokushoho）商家页面

在日文可达页面准备“特定商取引法に基づく表記”。至少包含合成占位符替换后的真实法律主体、代表者、地址、电话或可用客服、商品/服务价格、税费、交付时间、取消、退款、瑕疵处理和自动续费条件。审核包只能使用 `<Legal Entity>`、`<Support URL>` 等合成占位符，不能提交真实个人信息到知识库。

### 3.2 《资金决済法》（PSA）与有偿 / 无偿 coins

- 将有偿 coins（有償コイン）与免费 bonus coins（無償コイン）在账本、余额、过期和退款逻辑中分列。
- 以 3 月 31 日、9 月 30 日等适用记录日运行余额、公告和供托/报告判断；不要把一次性促销标记当成法律结论。
- 停止日本虚拟币或 App 时，准备余额公告、法定申出期、退款验证、客服和未兑付余额对账。
- 商品页、购买确认、退款和客服中说明 coins 的适用范围；不要用远程开关改变已承诺的余额规则。

### 3.3 抽卡、隐私与儿童

禁止通过“コンプガチャ”式集齐特定卡片换奖励的组合诱导规避消费者保护要求；付费、混合付费和变量概率抽取要在购买前披露单项概率，并让线上公告、客户端配置和审核包一致。游戏年龄分级使用 CERO / IARC 对应的实际内容，不以日本分级替代 Apple 或 Google 的商店问卷。APPI 数据流、跨境传输、广告追踪和儿童数据要分别记录。

## 4. 年龄保障、内容分级与未成年人保护

- 把 `<13`、青少年和成人路径拆成独立状态机；未成年人不能通过深链、网页支付或客服改走成人购买路径。
- Kids 或可能由儿童使用的体验默认关闭不必要的外链、个性化广告、精准画像和虚拟币促销；外链必须按当前 Apple / Google 日本条款评估。
- 成人内容、赌博样式机制和付费概率项须同时满足年龄分级、地区可用性、成人确认和内容审核；“非现金”不等于无风险。
- 年龄信号只用于年龄适配和法定门控，不用于广告、营销、分析或用户画像；原始验证载荷按最小必要原则短期处理并删除。

## 5. 店面隔离与技术架构陷阱

1. 使用服务端店面判定决定 `JP` 版本的 entitlement、PSP、外链和报告，不接受客户端传入的国家参数作为唯一凭据。
2. IAP 与替代支付不能共享一套会把数字权益重复发放的回调；订单、退款、税费和客服来源要带支付路径标签。
3. 日文法定披露、价格、含税说明、退款入口和自动续费文案必须与 App Store / Play listing 版本一致。
4. 为 Kids / under-13 用户做外链和商品隐藏时，不能只隐藏按钮；还要阻断深链、推送、客服链接和远程配置。
5. 交易报告失败、PSP 超时或资格撤回时，默认回退到合规的店内支付或阻断购买，不静默切换到未审核的网页收银台。

## 6. 发布前 Go / No-Go 证据清单与官方入口

- [ ] 完成 MSCA 计划资格、Apple entitlement、Google Play User Choice Billing 与交易报告核对。
- [ ] 日文“特定商取引法に基づく表記”可达，卖家、价格、交付、取消和退款内容与线上事实一致。
- [ ] 有偿 / 无偿 coins 台账、记录日计算、供托/报告判断和停服退款演练完成。
- [ ] 游戏 CERO / IARC、概率公告、抽卡配置、未成年人路径和赌博样式机制审核通过。
- [ ] Japanese storefront 新装、存量升级、支付失败、退款、客服和外链深链测试完成。
- [ ] 审核备注使用 [审核备注与演示包模板](../../operations/templates/review-notes-and-demo-pack.zh-CN.md)，只填 `<App Name>`、`<Bundle ID>` 等合成占位符后再进入真实系统。

### 6.1 审核证据包字段

| 证据包 | 最小字段 | 复核人 |
| --- | --- | --- |
| 支付资格 | 店面、entitlement、PSP、付款流程截图、订单与退款回调 | payments + release |
| 消费者披露 | 日文表记 URL、主体、价格、交付、取消、退款、更新日期 | Japan legal |
| coins 台账 | 有偿/无偿余额、记录日快照、供托/报告判断、停服退款演练 | finance + operations |
| 年龄与抽卡 | CERO/IARC、年龄状态、概率配置、公告版本、客服升级 | trust-safety |

### 6.2 故障与回退演练

支付资格撤回、PSP 不可用、报告接口超时、概率公告与服务器不一致、未成年人深链绕过时，系统应进入只读或阻断购买状态。演练要包含新装、升级、存量 coins、退款、客服和区域停售，不得只验证成功支付。

发布记录至少保存 `<Release Version>`、`<Storefront>`、`<Policy Snapshot Date>`、`<Owner>` 和 `<Rollback Ticket>`。这些是合成字段示例，真实编号只在受控系统中保存。

### 6.3 关键场景回归表

| 场景 | 预期结果 | 必须留档 |
| --- | --- | --- |
| 日本店面 + 有偿 coins | 使用已批准路径，显示日文商家披露和退款入口 | 商品、订单、表记截图 |
| 非日本店面 + 日本配置 | 不展示日本 entitlement、PSP 或外链 | 服务端判定与阻断日志 |
| 未成年人 + 外链 | 隐藏并阻断按钮、深链、推送和客服引导 | 年龄分支录像与测试账号 |
| 概率配置变更 | 公告、客户端和服务器同版本，否则阻断购买 | 配置哈希和发布审批 |
| 停止虚拟币 | 进入停售、余额公告和退款流程 | 余额快照、通知和退款对账 |

法务或平台页面变化时，先更新来源日期和影响的店面，再改动服务端开关。不要把尚未确认的日本行政口径写成确定的法律义务。

官方入口： [Apple App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) · [Google Play 日本分发与计费入口](https://support.google.com/googleplay/android-developer/answer/12564438?hl=zh-CN) · [日本消费者事务厅](https://www.caa.go.jp/) · [日本金融厅支付服务法信息](https://www.fsa.go.jp/)。这些链接用于复核入口，不构成法律意见。

<!-- kb-audit-start -->
<details>
<summary>📋 查看来源快照、批次说明与附加元数据（点击展开）</summary>

**附加快照与子链接元数据：**

- `source_url_apple`: [Apple Guidelines](https://developer.apple.com/app-store/review/guidelines/)
- `source_url_google`: [Google Play User Choice Billing](https://support.google.com/googleplay/android-developer/answer/12564438?hl=zh-CN)

</details>
<!-- kb-audit-end -->
