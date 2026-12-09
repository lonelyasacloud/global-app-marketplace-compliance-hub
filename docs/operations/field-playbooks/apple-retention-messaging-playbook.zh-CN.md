---
id: operations.playbooks.apple-retention-messaging
platform: operations
language: zh-CN
authority: operational
status: current
kb_checked_at: 2026-12-09
review_due: 2027-03-09
regions: [global]
topics: [field-playbooks, apple, subscriptions, retention-messaging, storekit]
source_url: https://developer.apple.com/news/?id=fk9ps3gv
coverage_status: detailed-summary
risk: high
owner: payments
---

# Apple 订阅留存消息实战手册

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](apple-retention-messaging-playbook.en-US.md) · 📍 **导航：** [文档目录](../../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `operational`（官方操作指南） · **状态：** `current` · **核查日：** `2026-12-09` · **下次复核：** `2027-03-09` · **官方入口：** [主来源](https://developer.apple.com/news/?id=fk9ps3gv)
> 本页为原创合规摘要与执行核对清单，英文官方页面与当前开发者协议是效力基准；发布决策前请重新核对实时原文。
<!-- kb-alert-end -->

> [!IMPORTANT]
> **LonelyCloud Labs Field Playbook — Public Methodology Sample (CC BY 4.0)**：本公开简报示范如何叠加证据、分流适用性、指定决策负责人并定义关单证明。`LingoFlow` 是纯虚构案例；完整企业决策矩阵和交互式 HTML 评估工作台保留在私有发布治理中。

## 1. 证据分层：官方已确认事实 vs 外部报道/待账户核验边界

**官方已确认事实**：

- [Apple 官方公告](https://developer.apple.com/news/?id=fk9ps3gv)说明，留存消息出现在订阅取消流程中，可以包含文字、图片或特别优惠。
- 团队可以在 App Store Connect 为自动续期订阅配置留存消息、订阅者资格和优惠之间的等待时间；也可以申请使用 Retention Messaging API，按订阅详情实时选择消息。
- [实时请求文档](https://developer.apple.com/documentation/retentionmessaging/responding-to-realtime-retention-messaging-requests)要求服务端处理 `Get Retention Message` 请求并返回选择的消息；生产环境要在 **700 ms** 内响应。服务端失败时，系统回退到 App Store Connect 配置的消息/优惠或预先设置的默认消息。
- API 只决定向用户展示哪条已配置消息，不应被当成隐藏取消入口或改变订阅合同的接口。

**外部报道或账号状态仍需核验**：

- API 访问需要申请，是否开通、请求字段、实际延迟和失败率都必须在项目账号与生产观测中确认。
- 具体优惠资格、续订价格和本地化文本取决于 App Store Connect 配置及当前订阅状态；测试环境的价格不能替代生产截图。
- “提高留存”是业务目标，不是平台豁免；取消路径、续订价格和优惠后的价格说明仍应由 Payments 与 Legal 复核。

## 2. 三步适用性与归属分流：怎么判断、谁来拍板

1. **确定消息选择复杂度（Payments + Product）**：若资格、等待时间和文案相对稳定，先评估 App Store Connect 静态配置；若必须按订阅详情实时选择，再进入 API 方案。
2. **核对可靠性与用户透明度（Engineering + Legal）**：API 方案把端到端响应预算设为约 700 ms，并必须有静态默认消息；同时检查取消、优惠、优惠后续订价格和本地化说明是否清楚。
3. **形成发布决定（Release owner）**：Payments owner 对消息与优惠矩阵签字，Engineering 对延迟/回退证据签字，Legal 或 Trust owner 对价格透明和取消不受阻签字，Release 再批准开关。

优先选择能够稳定回退、易于复核、不会让用户无法取消的方案；实时 API 不是为了让取消流程变得更难。

### 2.1 边界测试与升级条件

- 先列出静态配置能覆盖的资格、等待时间和本地化文案，再标出必须实时判断的订阅字段。
- API 选择只返回已配置消息；不得在服务端临时拼接会改变合同或隐藏取消动作的文案。
- 将 700ms 预算拆成网络、签名验证、资格判断、消息选择和响应序列化五段。
- 对超时、签名错误、空响应、未知订阅状态和服务不可用分别验证静态回退。
- 每个店面记录试用、优惠期、优惠后续订价格和取消入口的展示状态。
- 若任何实验变体遮挡取消、遗漏续订价格或没有默认消息，Payments 退回方案，不交给 Release 放行。
- 延迟、优惠资格或 StoreKit 行为变化时，Engineering 重新打开可靠性证据。
- 由 Payments、Engineering、Legal/Trust 和 Release 分别保留自己的决定依据。

### 2.2 最小决定记录

- `selection_mode`：静态 App Store Connect 配置或实时 API，以及选择原因。
- `latency`：端到端预算、P95/P99 观测、超时阈值与回退结果。
- `price_copy`：优惠期、优惠后续订价格、资格条件和本地化文本。
- `cancel_path`：用户从留存消息返回取消流程的最短路径与录像。
- `owners`：Payments、Engineering、Legal/Trust、Release 的签字与日期。
- `reopen`：延迟、价格、资格、消息素材或取消流程改变时重新审核。

## 3. 虚构演练：`<Example App>` / LingoFlow

`LingoFlow` 是按月订阅的语言学习 App，想针对即将取消的用户测试一条“继续学习”提醒和一项折扣优惠。

1. Payments 先在 App Store Connect 配置默认提醒、资格条件和优惠等待时间，并把续订价、优惠结束后的价格与取消入口写入本地化检查表。
2. Product 发现“按学习进度选择文案”需要实时判断，于是 Engineering 申请 API，但保留静态消息作为所有超时、签名错误或服务不可用场景的回退。
3. Engineering 用生产等价负载证明 `Get Retention Message` 在 700 ms 内响应；任何超时都展示静态默认消息，不阻塞用户点击取消。
4. Payments、Legal 和 Release 对两个实验分组的文案、价格与取消录像签字；实验结束后保留最终配置和 API 日志摘要，而不是只保留转化率。

### 演练暂停点

- 如果 LingoFlow 的折扣只在部分店面可用，先把店面资格从文案实验中拆出并记录。
- 如果 API 只在成功路径测到 700ms 内响应，必须补齐超时、签名错误和服务不可用样本。
- 如果优惠结束后的续订价格没有在用户可见路径出现，暂停实验并修正文案与截图。
- 如果用户点击取消后仍被留存消息拦截，Legal/Trust 将状态退回“不可放行”。
- 实验结束后，以最终配置和回退日志关单，不以转化率单独证明合规。

## 4. 最小关单证据与关联入口

关单至少保留以下材料：

- App Store Connect 静态消息、订阅者资格、等待时间、优惠和默认回退消息的配置快照。
- API 方案的请求/响应 schema、签名验证记录、P95/P99 延迟与 700 ms 超时回退样本；不保存不必要的订阅者个人数据。
- 每种本地化下的取消路径、优惠期价格、优惠后续订价格和默认消息截图，证明信息清晰且取消没有被遮挡。
- Payments、Engineering、Legal/Trust 和 Release 的最终决定与实验开关状态。

### 关单字段

- 模式结论：静态配置、实时 API，或暂缓上线。
- 可靠性结论：700ms 预算、失败场景、默认回退和生产观测。
- 用户透明度：优惠、续订价格、资格和取消路径的本地化证据。
- 数据边界：请求日志只保留完成核验所需的最小订阅状态。
- 重新触发条件：消息、价格、优惠、API 延迟或取消流程变化。
- 日历关联：发布窗口、复核日期和对应订阅政策页。

回到 [Apple 订阅专题](../../apple-app-store/payments/subscriptions.zh-CN.md)核对支付规则，并在[商店合规日历](../deadlines/README.zh-CN.md)登记需要跟踪的发布窗口。若 API 延迟、优惠或取消流程发生变化，重新走三步分流。
