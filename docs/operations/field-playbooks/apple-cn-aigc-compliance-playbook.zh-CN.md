---
id: operations.playbooks.apple-cn-aigc
platform: operations
language: zh-CN
authority: operational
status: current
kb_checked_at: 2026-12-09
review_due: 2027-03-09
regions: [CN]
topics: [field-playbooks, apple, china-mainland, aigc, app-store-connect]
source_url: https://developer.apple.com/help/app-store-connect/manage-compliance-information/view-china-mainland-compliance-information/
coverage_status: detailed-summary
risk: high
owner: regional
---

# Apple 中国大陆 AIGC 与合规声明实战手册

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](apple-cn-aigc-compliance-playbook.en-US.md) · 📍 **导航：** [文档目录](../../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `operational`（官方操作指南） · **状态：** `current` · **核查日：** `2026-12-09` · **下次复核：** `2027-03-09` · **官方入口：** [主来源](https://developer.apple.com/help/app-store-connect/manage-compliance-information/view-china-mainland-compliance-information/)
> 本页为原创合规摘要与执行核对清单，英文官方页面与当前开发者协议是效力基准；发布决策前请重新核对实时原文。
<!-- kb-alert-end -->

> [!IMPORTANT]
> **LonelyCloud Labs Field Playbook — Public Methodology Sample (CC BY 4.0)**：本公开简报示范如何叠加证据、分流适用性、指定决策负责人并定义关单证明。`NoteSpark CN` 是纯虚构案例；完整企业决策矩阵和交互式 HTML 评估工作台保留在私有发布治理中。

## 1. 证据分层：官方已确认事实 vs 外部报道/待账户核验边界

**官方已确认事实**：

- [Apple 查看中国大陆合规信息](https://developer.apple.com/help/app-store-connect/manage-compliance-information/view-china-mainland-compliance-information/)把入口放在 App Store Connect 的 **App Compliance** 侧栏；在中国大陆提供服务的 App 必须声明是否提供受规制功能，并按回答提交材料。
- AIGC/合成内容服务需要声明，并在适用时提供获批的大语言模型或算法备案信息；若使用他方技术，还需提交技术所有者出具的授权或使用协议。
- 若在中国大陆分发 AI 生成/合成内容，或提供端到端加密即时通信（EIM）等需要安全评估的功能，需要安全评估通过证明和报告。声明未验证通过时，App 可能在其他地区发布，但不能在中国大陆店面提供。
- Apple 帮助页写明：现有中国大陆 App 须在 **2027-01-31** 前完成并通过合规声明验证；新 App 的新流程自 **2026-11-16** 起即时适用。[App Store Connect 发布说明](https://developer.apple.com/help/app-store-connect/release-notes/)记录了 App Compliance 入口迁移。
- [网信办 2026-11-09 通告](https://www.cac.gov.cn/2026-11/09/c_1795978604463007.htm)说明“互联网新技术新应用信息服务备案系统”上线，可一体化办理生成式人工智能、算法、深度合成和区块链等备案；它是外部监管核验入口，不等同于 Apple 账号验证结果。

**外部报道或账号状态仍需核验**：

- CAC 备案/登记状态、模型所有者授权关系、地方网信流程和 App Store Connect `Pending Verification`/`Active` 状态，都必须由 Regional 或 Legal 在当前账号与官方系统中核验。
- App 是否真正向中国大陆用户提供功能，取决于版本、地区开关、后端路由和内容分发，不应只看产品路线图或合同名称。
- 早期媒体报道可以触发排查，但在 Apple Help 页或账号状态确认前只能作为线索，不能代替提交材料。

## 2. 三步适用性与归属分流：怎么判断、谁来拍板

1. **画出功能与地区边界（Product + Engineering）**：列出模型、算法、第三方 API、用户入口、内容输出、地区开关和后端路由，确认中国大陆用户能否触达。
2. **拆成三条证据链（Regional + Legal）**：AIGC 服务声明与模型/算法备案信息；第三方技术授权协议；仅在命中公开舆论/社会动员、分发生成内容或 EIM 等条件时启用的安全评估证据。每条链单独给出 Yes/No 与缺口。
3. **形成账号提交决定（Release owner）**：Regional owner 决定 Apple 声明答案，Legal/Compliance 判断外部备案与安全评估，Release owner 确认新 App 即时门禁或现有 App 的 2027-01-31 截止，并保存验证状态。

遇到官方 Help 页、发布说明与早期报道不同步时，记录“来源日期—事实—待核验项—下一步”，不把媒体日期直接写入 App Store Connect 结论。

### 2.1 边界测试与升级条件

- 记录每个模型、算法和第三方 API 的所有者、调用区域、输出类型与版本。
- 把“在中国大陆可访问”与“向公众分发生成内容”拆成独立判断，不用供应商合同标题替代产品行为。
- 单独测试公开信息流、社会动员、EIM、私密会议摘要和普通文本生成路径。
- 对第三方提供商确认授权主体、备案信息和 App 使用主体可以互相对应。
- `Pending Verification` 是 Apple 账号状态，不等同于 CAC 备案成功，也不等同于安全评估通过。
- 若帮助页、发布说明和媒体报道日期不同，Regional owner 先保存来源快照，再决定是否升级 Legal。
- 任一证据链出现未知项，Release owner 不得把三条链合并为一个“已合规”结论。
- 版本、地区路由或模型供应商变化时，重新开立三链分流记录。

### 2.2 最小决定记录

- `service`：中国大陆用户是否可访问、输出如何到达用户、是否存在内容分发。
- `chain_a`：AIGC 服务声明、模型/算法备案信息及对应截图。
- `chain_b`：第三方技术所有者、授权主体和协议有效期。
- `chain_c`：安全评估是否命中、证明截图和报告保管位置。
- `account_state`：App Compliance 保存、Pending Verification 和最终状态时间线。
- `owners`：Regional、Legal/Compliance、Engineering 和 Release 的判断与日期。

## 3. 虚构演练：`<Example App>` / NoteSpark CN

`NoteSpark CN` 是一个会议纪要摘要工具，调用中国大陆持牌第三方 LLM API；它只向用户返回会议摘要，没有公开信息流、社会动员入口或 EIM。

1. Engineering 证明请求只在中国大陆后端路由到该第三方 API，产品没有自行训练模型，也没有向公众分发可被转发的生成内容流。
2. Regional 将 AIGC 声明链标为“是”，收集第三方模型/算法备案信息和授权协议；将安全评估链标为“待确认后可为否”，并由 Legal 证明没有 EIM、公开舆论或社会动员功能。
3. 因为它是现有 App，Release owner 将 `2027-01-31` 作为硬截止，先在 App Compliance 保存声明，再等待 `Pending Verification` 变为可用状态；如果版本或地区开关改变，三条证据链重新评估。
4. 项目把 CAC 系统查询记录作为外部核验材料，把 Apple 账号状态作为平台关单材料，两者不混成一张“备案即通过”截图。

### 演练暂停点

- 如果 NoteSpark CN 增加公开可搜索的摘要流，重新判断内容分发、算法备案和安全评估链。
- 如果第三方 LLM 更换所有者或路由到境外服务，暂停沿用原授权协议与地区判断。
- 如果 `Pending Verification` 在版本提交前仍未改变，Release owner 保留其他店面发布计划，但不宣称中国大陆已通过。
- 如果产品加入 EIM、舆论传播或社会动员入口，Legal/Compliance 必须重新判断安全评估是否命中。
- 只有三条链分别有证据、负责人和状态，项目才可进入提交门禁。

## 4. 最小关单证据与关联入口

关单至少保留以下材料：

- 中国大陆功能矩阵：模型/算法、第三方提供商、入口、地区开关、后端路由和版本号。
- AIGC 声明截图、备案/登记编号与名称、第三方授权协议；授权协议要能对应模型所有者、被授权主体和备案信息。
- 安全评估 Yes/No 判断；若命中，保存通过截图与完整报告，并遮盖不应公开的机密或专有信息。
- App Compliance 状态从保存到验证的时间线，及 Regional、Legal、Release 的签字。

### 关单字段

- 适用范围：版本、地区、模型/算法和第三方服务边界。
- 三链状态：声明/备案、授权协议、安全评估分别记录 Yes/No/待补证据。
- 平台状态：App Compliance 当前状态与最后一次验证时间。
- 外部核验：CAC 或其他监管系统查询的时间、编号和证据位置。
- 重新触发条件：公开分发、EIM、模型所有者、地区路由或版本变化。
- 日历关联：新 App 即时门禁、现有 App 的 2027-01-31 节点和下一次复核日期。

执行前回到 [Apple 中国大陆上架专题](../../regions/china/apple-app-store-release.zh-CN.md)，在[商店合规日历](../deadlines/README.zh-CN.md)追踪 **2027-01-31**，并以 [Apple 官方帮助页](https://developer.apple.com/help/app-store-connect/manage-compliance-information/view-china-mainland-compliance-information/)和 [CAC 备案系统通告](https://www.cac.gov.cn/2026-11/09/c_1795978604463007.htm)重新核验最新状态。
