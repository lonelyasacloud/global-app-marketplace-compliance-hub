---
id: regions.kr.app-marketplace-release
platform: regional
language: zh-CN
authority: regulatory
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [KR]
topics: [regional, south-korea, alternative-billing, grac, probability-items, pipa]
source_url: https://developer.apple.com/support/storekit-external-entitlement-kr/
source_url_google: https://support.google.com/googleplay/android-developer/answer/12564438?hl=en
coverage_status: detailed-summary
risk: high
owner: regional
---

# 韩国应用商店发布地图

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](app-marketplace-release.en-US.md) · 📍 **导航：** [地区合规地图](../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `regulatory`（法规与监管来源） · **状态：** `current` · **核查日：** `2026-12-06` · **下次复核：** `2027-03-06` · **官方入口：** [主来源](https://developer.apple.com/support/storekit-external-entitlement-kr/)
> 本页为原创合规摘要与执行核对清单，英文官方页面与当前开发者协议是效力基准；发布决策前请重新核对实时原文。
<!-- kb-alert-end -->

## 1. 司法辖区范围与监管边界

本页适用于韩国店面中的数字商品、游戏、抽卡、订阅、社交和含个人信息处理的 App。韩国《电信事业法》替代计费制度与 Apple / Google 的商店计划是店面限定的商业路径，不能复制到全球二进制或其他国家。

把韩国成文法、GRAC / 主管机关要求、Apple entitlement、Google Play Console 声明和 App 的实际商品/年龄/数据事实分别留档。一个平台已经允许替代支付，不代表另一个平台、另一个店面或另一种游戏商品也自动允许。

| 发布问题 | Apple App Store | Google Play | Go / No-Go 证据 |
| --- | --- | --- | --- |
| 账号与主体 | entitlement 申请由 Account Holder 发起，PSP、支持网站和责任主体一致 | 开发者、付款资料、替代计费配置和韩国客服一致 | 资格确认、主体文件、客服 SLA |
| 店面范围 | 外部购买 entitlement 的 App 二进制只能在韩国 App Store 分发 | 替代计费按韩国用户、Play Console 计划和报告接口实施 | 国家白名单、版本/包体隔离、回退策略 |
| 游戏资质 | 分级、概率项和元数据符合韩国内容实际 | GRAC / IARC 及 Play 内容分级、目标受众一致 | 证书、概率公告、商店问卷和审核包 |

## 2. Apple App Store ↔ Google Play 本地计划与计费矩阵

| 控制点 | Apple App Store | Google Play | 工程实现 |
| --- | --- | --- | --- |
| 韩国外部支付 | `com.apple.developer.storekit.external-purchase` 与 `SKExternalPurchase=KR`；仅韩国店面的新二进制、批准 PSP 和当前条款 | 在 Play Console > Monetization settings > Alternative billing 中启用韩国替代计费 / User Choice Billing | 服务端校验 KR storefront，不能用单一全球包冒充韩国包 |
| 用户提示 | 每次支付前展示 StoreKit External Purchase modal sheet，说明交易由开发者/PSP 管理 | 在结账页清楚说明替代支付与退款/支持边界 | 原生页面、韩文文案、截图和审核路径留档 |
| IAP 互斥 | 同一韩国外部购买 App 不与 Apple IAP 混用；替代支付 App 与既有 IAP 版本要按迁移要求处理 | 允许用户选择的路径须按当前 Play 条款呈现，不把 Play Billing 与外部支付回调混为一谈 | 商品、订单、退款和客服按支付通道隔离 |
| 费用与报告 | 按 Apple 当前韩国条款支付佣金、报税并提交销售报告 | 用户选择替代计费通常涉及 4% 服务费调整、PCI-DSS 与 24 小时交易报告要求；以 Console 当前条款为准 | 对账任务、报告失败告警、PSP 合规证明 |

官方平台入口：[Apple 韩国外部购买](https://developer.apple.com/support/storekit-external-entitlement-kr/) · [Google Play User Choice Billing](https://support.google.com/googleplay/android-developer/answer/12564438?hl=zh-CN)。任何费用百分比、报告字段和截止时间都要以当前平台页面为准。

## 3. 韩国法定阻断项：游戏、概率项、青少年与 PIPA

### 3.1 GRAC 与概率型道具

- 需要韩国游戏分级或许可的内容，先确认 GRAC（게임물관리위원회）证书、运营主体、版本和商店元数据一致。
- `확률형 아이템` 的付费、付费+免费混合及变量概率机制，要在游戏内和官方网页/商店公告以韩文展示数值概率、物品池、保底/变更时间和历史版本。
- 抽卡概率来自实时服务器配置时，发布包、配置后台、公告和审核视频必须能相互证明；虚假或过期概率是阻断项，不以 IARC 自评替代法定要求。

### 3.2 청소년보호법 与成人内容

`19+` 或对青少年有害的内容要有成人认证、年龄分级、广告素材隔离和绕过测试。禁止用一次生日输入、客服人工改标或深链绕过成人门槛；拒绝可选营销同意不能阻断核心服务。

### 3.3 PIPA（개인정보 보호법）

- 将 `[필수]` 必要同意与 `[선택]` 可选营销同意分开，不把可选广告同意伪装成使用 App 的前提。
- 跨境传输页面说明接收方名称、国家、数据类别、目的、保存期限和撤回/客服路径。
- 评估韩国国内代表或代理人、数据主体权利、儿童/青少年数据、广告 SDK 和供应商分包链路。
- 商店审核包使用 `<Legal Entity>`、`<Privacy Contact>`、`<PSP Name>` 等合成占位符；真实个人或工单信息只进入受控提交系统。

## 4. 年龄保障、内容分级与未成年人保护

1. 将 `All ages`、青少年、成人 `19+` 和受限制游戏路径作为独立状态，分别绑定内容、聊天、抽卡、购买和广告。
2. `19+` 内容必须在安装、启动、功能入口和购买前都不能被未成年人绕过；对多账号、重新安装、游客和家庭设备做测试。
3. 概率项购买前展示概率及变更记录，且不得通过未成年人优惠、推送或主播脚本诱导冲动消费。
4. 年龄与内容信号只用于适龄体验、法定门控和安全处置，不用于广告、营销、分析、画像；原始年龄验证数据不做长期仓储。
5. 若采用平台年龄信号，执行 [美国州级年龄保障与 API 对照](../us/state-age-assurance-and-apis.zh-CN.md) 的最小化与撤回原则，但不把美国法律直接外推为韩国法律结论。

## 5. 店面隔离与技术架构陷阱

- Apple `KR` entitlement 需要独立二进制/分发范围；包体内不能在非韩国店面悄悄打开替代支付。
- Apple 外部支付 modal sheet 必须是原生、韩文、在每个支付流程前显示；禁止用 WebView、隐藏开关或审核账号专用路径替代。
- Google 替代计费的 4% 调整、PCI-DSS 和 24 小时报告不能写死为永远不变的业务常量；以 Console 资格和条款服务端配置为准。
- 概率公告与游戏服务器配置必须同版本发布；对配置回滚、热更新、概率变更和公告失败设阻断告警。
- 韩国可用的支付/成人/游戏流程不能复用到日本、美国或全球用户；所有链接、支付、内容和客服响应按 storefront 分区。

## 6. 发布前 Go / No-Go 证据清单与官方入口

- [ ] Apple entitlement 请求、批准 PSP、`SKExternalPurchase=KR`、modal sheet、韩国专用分发和报告演练完成。
- [ ] Google Play 韩国替代计费、费用/报告、PCI-DSS、24 小时报告和退款客服责任确认。
- [ ] GRAC / IARC 分级、概率项韩文公告、实时配置快照、变更历史和游戏审核视频已归档。
- [ ] `19+` 成人认证、多账号/游客/重装绕过测试及青少年广告隔离通过。
- [ ] PIPA 必要/可选同意、跨境传输、国内代表评估和第三方 SDK 数据流完成。
- [ ] 使用[审核备注与演示包模板](../../operations/templates/review-notes-and-demo-pack.zh-CN.md)，替换 `<App Name>` 等占位符后再提交真实主体资料。

### 6.1 审核证据包字段

| 证据包 | 最小字段 | 复核人 |
| --- | --- | --- |
| Apple 韩国支付 | entitlement、`KR` metadata、PSP、modal sheet、韩国可用性、销售报告 | payments + release |
| Google 替代计费 | Console 资格、费用/报告、PCI-DSS、交易时间戳、退款责任 | platform-google |
| 游戏概率 | GRAC/IARC 证书、概率表、实时配置、公告版本、变更记录 | game compliance |
| PIPA/年龄 | 必要/可选同意、跨境接收方、成人认证、撤回与删除 | privacy + trust-safety |

### 6.2 故障与回退演练

当 entitlement 未获批、PSP 不可用、Play 报告失败、概率公告落后于服务器或成人认证失效时，购买和受限功能应进入阻断/只读状态。演练覆盖新装、升级、旧 IAP 用户迁移、退款、客服和韩国店面撤回，不得只展示成功支付。

发布记录至少保存 `<Release Version>`、`<KR Storefront>`、`<PSP Name>`、`<Odds Snapshot>`、`<Policy Snapshot Date>` 和 `<Rollback Ticket>`；真实主体、电话和工单仅保存在受控提交系统。

### 6.3 关键场景回归表

| 场景 | 预期结果 | 必须留档 |
| --- | --- | --- |
| KR entitlement + 支付 | 显示韩文 modal、使用批准 PSP、提交报告 | Storefront、modal、PSP 证据 |
| 非 KR 店面 | 不签发外部支付能力，不让客户端绕过 | Provisioning 与服务端阻断 |
| 概率项热更新 | 概率、公告和客户端版本一致 | 配置哈希、公告、审核截图 |
| `19+` 账号撤回 | 降级成人、抽卡和购买功能 | 年龄状态与客服处理 |
| PIPA 选择项拒绝 | 核心服务继续，营销处理停止 | 同意记录与数据流日志 |

法规、GRAC 或平台页面变化时，先更新来源日期、受影响版本和责任人，再变更支付或年龄开关。不要把平台批准当作韩国法律许可。

官方入口：[Apple 韩国外部购买](https://developer.apple.com/support/storekit-external-entitlement-kr/) · [Google Play 韩国/替代计费](https://support.google.com/googleplay/android-developer/answer/12564438?hl=zh-CN) · [GRAC](https://www.grac.or.kr/) · [韩国个人信息保护委员会](https://www.pipc.go.kr/)。本页不构成韩国法律意见。

<!-- kb-audit-start -->
<details>
<summary>📋 查看来源快照、批次说明与附加元数据（点击展开）</summary>

- `source_url_apple`: [Apple StoreKit External Purchase KR](https://developer.apple.com/support/storekit-external-entitlement-kr/)
- `source_url_google`: [Google Play User Choice Billing](https://support.google.com/googleplay/android-developer/answer/12564438?hl=zh-CN)

</details>
<!-- kb-audit-end -->
