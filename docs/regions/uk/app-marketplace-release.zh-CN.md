---
id: regions.uk.app-marketplace-release
platform: regional
language: zh-CN
authority: regulatory
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [UK]
topics: [regional, uk, online-safety-act, dmcca, childrens-code, trader-status, subscriptions]
source_url: https://support.google.com/googleplay/android-developer/answer/17594752?hl=en
source_url_en: https://developer.apple.com/app-store/review/guidelines/
coverage_status: detailed-summary
risk: high
owner: regional
---

# 英国应用商店发布地图

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](app-marketplace-release.en-US.md) · 📍 **导航：** [地区合规地图](../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `regulatory`（法规与监管来源） · **状态：** `current` · **核查日：** `2026-12-06` · **下次复核：** `2027-03-06` · **官方入口：** [主来源](https://support.google.com/googleplay/android-developer/answer/17594752?hl=en) · [英文原文](https://developer.apple.com/app-store/review/guidelines/)
> 本页为原创合规摘要与执行核对清单，英文官方页面与当前开发者协议是效力基准；发布决策前请重新核对实时原文。
<!-- kb-alert-end -->

## 1. 司法辖区范围与监管边界

本页覆盖向英国用户提供 UGC、社交、聊天、多人游戏、互动 AI、成人/成熟内容和自动续费订阅的 App。英国 Online Safety Act（OSA）、Digital Markets, Competition and Consumers Act（DMCCA）、UK GDPR / ICO Children's Code 与 Apple / Google 的店面计划是不同控制层，不能用一个“年龄限制已完成”结论代替全部义务。

把法定范围、Ofcom / ICO 风险评估、商店目标受众/Trader 声明和产品实际数据流分开。英国与 EEA 的 Trader 概念有重叠但不完全相同；不要因 App 只在英国上架就套用“未在 EEA/UK 分发”的快捷选项。

| 发布问题 | Apple App Store | Google Play | Go / No-Go 证据 |
| --- | --- | --- | --- |
| 服务类型 | UGC、社交、成人内容、AI 和购买流程需与审核指南、年龄分级一致 | 目标受众、年龄限制内容、Child Safety / Trader 声明按英国事实填写 | 服务分类、风险评估、商店问卷 |
| 商业主体 | 商家、订阅、退款和隐私责任主体可验证 | Trader 状态、地址/电话/DUNS、付款资料和客服一致 | Trader 记录、主体、客服和退款材料 |
| 年龄与儿童 | 年龄分级与儿童可访问性不能靠一个 UI 开关解决 | HEAA、年龄限制和 Play 目标受众路径要可审计 | 年龄保障测试、误差/申诉/删除记录 |

## 2. Apple App Store ↔ Google Play 本地规则与计费矩阵

| 控制点 | Apple App Store | Google Play | 工程实现 |
| --- | --- | --- | --- |
| 数字商品 | 数字订阅、虚拟商品和功能解锁按适用 IAP 与商店规则 | Play Billing、订阅优惠和取消路径按英国消费者要求呈现 | 商品目录、价格和订阅状态按店面隔离 |
| 订阅信息 | 付费周期、试用转换、退款和取消在购买前清晰可见 | 预购摘要、续费提醒、取消入口和价格变化通知可验证 | 记录展示版本、提醒时间、取消成功时间 |
| Trader 状态 | 核对 Apple 开发者/商家披露、客服和隐私信息 | 2027-02-01 前完成适用声明；2027-03-01 起关注公开电话、地址和 DUNS 显示 | UK/EEA 配置不能由单个国家变量决定 |
| 儿童安全 | 评级、UGC、隐私和购买体验不能诱导儿童 | `Age-Restricted Content`、Child Safety 与年龄保障按实际服务申报 | 年龄状态机、审核队列、举报与申诉记录 |

英国用户的商店资格、法律义务和订阅消费者权利要分别测试。相关起点：[Google Trader Status](https://support.google.com/googleplay/android-developer/answer/17594752?hl=zh-CN) · [Apple App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) · [订阅计费矩阵](../../shared/payments-and-links/billing-and-external-links-matrix.zh-CN.md)。

## 3. 英国法定阻断项：OSA、DMCCA 与隐私

### 3.1 Online Safety Act 与 Ofcom

若服务允许用户向用户、群组、多人游戏或互动 AI 分享内容，先做服务类型和英国用户可访问性判断。准备 Illegal Harms Risk Assessment、Children's Access Assessment 和 Children's Risk Assessment；记录内容政策、举报、屏蔽、升级、执法响应、审计日志和供应商责任。

对 primary priority content harmful to children 等适用风险，简单自我声明或可轻易绕过的生日选择器不能作为 Highly Effective Age Assurance（HEAA）。年龄方法、失败回退、误判申诉、家长/用户支持和高风险功能分级要有可复核证据。

### 3.2 DMCCA 订阅与消费者规则

在用户付款前给出预合同摘要、价格、周期、试用转付费、续费和取消条件；在适用场景发送续费/价格变化提醒；取消应与注册一样容易，不能用客服隐藏入口、连续挽留页面或预选同意拖延。虚假、付费或激励评价不得出现在商店、App、广告或社交邀请中。

### 3.3 UK GDPR 与 ICO Children's Code

把儿童可能访问、默认公开、位置、推送、画像、广告、推荐、保留和删除逐项决策。对 under-18 likely-to-be-accessed 服务按 Children's Code 的 15 项标准建立高隐私默认：地理位置和画像默认关闭，不能用 nudge/dark pattern 弱化隐私选择，必要时提供年龄/家长控制和数据主体支持。

## 4. 年龄保障、内容分级与未成年人保护

1. 年龄保障不只服务成人内容，也要覆盖 UGC、私聊、直播、AI 角色、推荐、广告、购买和外链。
2. 设计 `child`、`teen`、`adult`、`unknown` 和 `revoked` 状态；`unknown` 不应自动获得成人能力，`revoked` 应回收家长批准关联的高风险功能。
3. 年龄信号只用于适龄内容/功能、法律合规和安全控制，不得用于广告、营销、分析或用户画像；只保留执行门槛所需的最小派生结果。
4. 成人内容和购买前要有清晰年龄路径、阻断原因、申诉和客服，不用“点击我已年满”代替 HEAA。
5. UK Trader、客服、退款、隐私和年龄记录的存取权限分离；审核、营销、广告供应商不得读取原始年龄验证载荷。

## 5. 店面隔离与技术架构陷阱

- 不要把 UK 的 OSA/HEAA、Trader 或订阅提醒开关当成全球规则；英国用户、地区、服务类型和年龄状态要由服务端计算。
- 年龄验证供应商、平台信号和自有账号年龄不得拼成可逆的个人画像；日志只保留门控结果、版本、时间和必要的申诉引用。
- 订阅取消、退款、试用转付费和续费提醒要在 Apple、Google 和自有网页入口分别走通，不以一个平台成功取消代表另一平台已取消。
- UGC/AI 变化、重大功能、广告 SDK 或儿童数据实践变化时，触发风险评估和平台 Significant Change / Console 更新流程。
- Trader 公开地址/电话、客服和隐私联系信息必须经过安全审查；知识库和审核模板继续使用 `<Legal Entity>`、`<Support Contact>` 占位符。

## 6. 发布前 Go / No-Go 证据清单与官方入口

- [ ] 已完成服务分类、Illegal Harms Risk Assessment、Children's Access/Risk Assessment 和 HEAA 证据。
- [ ] 目标受众、年龄分级、成人内容、UGC/AI 举报、屏蔽、升级 SLA 和儿童安全联系人在两端一致。
- [ ] DMCCA 预合同摘要、试用/续费提醒、取消、退款和消费者评价控制完成。
- [ ] UK GDPR / Children's Code 15 项默认设置、位置/画像关闭、数据最小化与删除演练完成。
- [ ] Google Trader 申报和 2027-02-01 / 2027-03-01 节点责任人明确；Apple 商家披露同步核对。
- [ ] 用[审核备注与演示包模板](../../operations/templates/review-notes-and-demo-pack.zh-CN.md)准备年龄分支、举报、取消和支持演示，使用合成占位符后再填真实资料。

### 6.1 审核证据包字段

| 证据包 | 最小字段 | 复核人 |
| --- | --- | --- |
| OSA 风险评估 | 服务分类、英国可访问性、Illegal Harms、Children's Risk、HEAA 方法 | UK legal + trust-safety |
| 订阅消费者 | 预合同摘要、试用/续费提醒、取消、退款、评价审核 | payments + support |
| Children's Code | 15 项默认设置、位置/画像开关、保留/删除、家长支持 | privacy |
| Trader | 声明状态、公开字段、主体、客服和版本日期 | release + regional |

### 6.2 故障与回退演练

年龄供应商不可用、HEAA 失败、家长撤回、举报队列超时、续费提醒失败或取消接口错误时，成人/高风险功能应降级或阻断，订阅不得继续静默续费。演练新装、升级、存量订阅、退款、家长申诉、删除和区域停售。

发布记录至少保存 `<Release Version>`、`<UK Policy Snapshot>`、`<Age Vendor Version>`、`<Trader Status Date>`、`<Support Owner>` 和 `<Rollback Ticket>`；真实地址、电话和联系人不写入知识库。

### 6.3 关键场景回归表

| 场景 | 预期结果 | 必须留档 |
| --- | --- | --- |
| UK + 高风险 UGC | HEAA、举报、屏蔽和升级链路先于成人功能 | 风险评估、年龄测试、SLA |
| 订阅试用结束 | 显示提醒、明确续费价、可在原渠道取消 | 通知、取消和退款记录 |
| 家长撤回 | 立即降级高风险功能并通知必要责任人 | 撤回事件和状态版本 |
| Children’s Code 变更 | 位置/画像仍默认关闭，重新评估 nudge | 默认设置快照 |
| Trader 状态改变 | UK/EEA 公开字段和支持页面同步更新 | 声明、日期、页面版本 |

OSA、ICO 或平台指南变化时，先记录来源、适用服务和发布日期，再调整年龄供应商或订阅策略。不要把新闻报道、旧风险评估或单次审核通过写成长期合规保证。

官方入口：[Ofcom Online Safety](https://www.ofcom.org.uk/online-safety) · [ICO Children's Code](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/childrens-code/) · [Google Trader Status](https://support.google.com/googleplay/android-developer/answer/17594752?hl=zh-CN) · [Apple App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)。本页不构成英国法律意见。

<!-- kb-audit-start -->
<details>
<summary>📋 查看来源快照、批次说明与附加元数据（点击展开）</summary>

- `source_url_google`: [Google Play Trader Status](https://support.google.com/googleplay/android-developer/answer/17594752?hl=zh-CN)
- `source_url_apple`: [Apple App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)

</details>
<!-- kb-audit-end -->
