---
id: operations.playbooks.apple-ab-hidden-feature-audit
platform: operations
language: zh-CN
authority: operational
status: current
kb_checked_at: 2026-12-09
review_due: 2027-03-09
regions: [global]
topics: [field-playbooks, apple, guideline-2-5-19, ab-testing, remote-config]
source_url: https://developer.apple.com/news/?id=92th7e5i
coverage_status: detailed-summary
risk: high
owner: release
---

# Apple 动态功能与审核一致性 A/B 治理实战手册

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](apple-oct-2026-ab-governance-playbook.en-US.md) · 📍 **导航：** [文档目录](../../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `operational`（官方操作指南） · **状态：** `current` · **核查日：** `2026-12-09` · **下次复核：** `2027-03-09` · **官方入口：** [主来源](https://developer.apple.com/news/?id=92th7e5i)
> 本页为原创合规摘要与执行核对清单，英文官方页面与当前开发者协议是效力基准；发布决策前请重新核对实时原文。
<!-- kb-alert-end -->

> [!IMPORTANT]
> **LonelyCloud Labs Field Playbook — Public Methodology Sample (CC BY 4.0)**：本公开简报示范如何叠加证据、分流适用性、指定决策负责人并定义关单证明。`PhotoCraft` 是纯虚构案例；完整企业决策矩阵和交互式 HTML 评估工作台保留在私有发布治理中。

## 1. 证据分层：官方已确认事实 vs 外部报道/待账户核验边界

**官方已确认事实**：

- [Apple 2026-10-16 更新指南公告](https://developer.apple.com/news/?id=92th7e5i)说明，`2.3.14` 新增创意素材规则，`2.5.19` 明确长期禁止审核时隐藏、休眠或未文档化的功能；`1.2` 强调内容安全，`3.1.1(a)` 澄清允许目的地链接，Section 5 强调涉及人口贩运或儿童剥削内容的处理。
- [另一则 Apple 公告](https://developer.apple.com/news/?id=vvzx6cul)说明，审核时展示一个用途、获批后再改变或启用有害能力的 bait-and-switch 属于风险；隐藏功能、远程配置和广告入口都应纳入一致性检查。
- 规则关注的是审核时所提交版本与用户实际获得体验之间的差异，而不只是某个开关是否叫 A/B。

**外部报道或账号状态仍需核验**：

- Apple 是否对某个版本、账号或素材提出了具体问题，必须以当前 App Review 沟通和版本证据为准；博客公告不是某次审核结果。
- 远程配置、实验分群、广告深链和后端策略的实际命中需要从发布快照、日志和测试账号核对，不能只看代码默认值。
- 任何“审核账号看不到”的理由都必须解释为安全、地区或资格差异，并证明不存在隐藏或审核后变更能力。

## 2. 三步适用性与归属分流：怎么判断、谁来拍板

1. **列出所有动态表面（Engineering + Product + Marketing）**：盘点 feature flag、远程配置、实验分群、广告深链、Web 后端响应、推送和后台下发素材，并标注它们能否改变核心功能、付费墙或内容安全行为。
2. **做审核者—用户差异检查（Trust & Safety + App Review owner）**：用审核账号、生产用户和不同地区/资格组合执行同一流程；将创意素材、2.5.19 隐藏功能、1.2 内容安全与 3.1.1(a) 外链风险分别记录。
3. **建立发布拍板（Release owner）**：Release owner 决定开关与回滚，Engineering 对配置不可变快照和日志负责，Product/Marketing 对广告与素材负责，Trust & Safety 对高风险能力是否公开负责。

治理采用三个时域：**24–72 小时快速扫面**、**中期发布门禁差分**、**持续雷达与责任人**。每个时域都要有输入、观察结果和关单证据。

### 2.1 边界测试与升级条件

- 为每个 flag、远程配置、广告深链和 Web 响应记录发布者、版本、hash 与生效范围。
- 以审核账号、普通生产账号和地区/资格边界执行同一条入口路径，不只比较首页截图。
- 单独验证创意素材与功能行为：素材符合 `2.3.14` 不代表远程功能符合 `2.5.19`。
- 对 AI 输出、UGC、付费墙和外链分别记录 `1.2`、`3.1.1(a)` 与 Section 5 的观察结果。
- 如果审核账号看不到的原因无法由安全、地区或资格规则解释，状态必须升级而不是继续实验。
- 广告素材、Web 后端规则或推送策略变化时，重新执行 parity check。
- Release owner 保留冻结、回滚和重新放量的决定记录；不要把商业指标当作风险豁免。
- 任一时间域缺少输入或观察结果，不能进入“已关单”。

### 2.2 最小决定记录

- `surfaces`：动态入口、flag、后端响应、广告素材和推送范围。
- `parity`：审核、生产、地区/资格组合的同路径结果与差异解释。
- `guidelines`：`1.2`、`2.3.14`、`2.5.19`、`3.1.1(a)` 与 Section 5 的逐项判断。
- `rollback`：冻结条件、回滚构建、执行人和恢复验证。
- `owners`：Release、Engineering、Product/Marketing、Trust & Safety 的签字。
- `next_radar`：下次远程配置、广告或 Web 规则变化时的自动复核触发点。

## 3. 虚构演练：`<Example App>` / PhotoCraft

`PhotoCraft` 是图片编辑 App，正在用远程开关测试 AI 重绘标签页与一个订阅付费墙。

1. 24–72 小时快速扫面：Marketing 导出广告深链和截图，Engineering 导出远程配置，App Review owner 用审核账号打开每条入口；发现审核账号默认关闭但公开广告可深链打开 AI 重绘，于是先冻结实验。
2. 中期发布门禁：Release 生成提交构建的 flag allow-list 与后端配置 hash，Trust & Safety 复核 AI 输出举报/阻断流程，Product 证明用户与审核者看到的能力一致；付费墙文案和素材也绑定同一版本。
3. 持续雷达：每次远程配置发布、广告素材更新、Web 后端规则变化都触发 parity check；若开启新能力，必须重新评估 `2.5.19` 与 `2.3.14`，而不是沿用旧审核录像。
4. 最终决定是：在证据齐全前不向生产用户开启该 AI 标签页；即使 A/B 实验有商业收益，也不能把审核可见性作为分组变量。

### 演练暂停点

- 如果公开广告仍能打开审核 cohort 看不到的 AI 标签页，实验继续保持冻结。
- 如果配置 hash 与提交构建不一致，Release 重新生成 allow-list 并补齐回滚录像。
- 如果 Product 修改付费墙或创意素材，重新分别检查 `2.3.14` 与 `3.1.1(a)`，不沿用功能测试结果。
- 如果 AI 输出安全处置或 UGC 举报路径没有版本级记录，Trust & Safety 不签字。
- 只要 reviewer 与 production 的差异不能解释为正当边界，就必须关闭远程能力并重新分流。

## 4. 最小关单证据与关联入口

关单至少保留以下材料：

- 72 小时内的 feature flag、远程配置、广告深链和 Web 响应快照，含 hash、时间和发布人。
- 审核账号、生产 cohort、地区/资格边界的同路径录像或截图，并标记每个差异的正当原因。
- AI 功能、付费墙、创意素材、外链和内容安全的版本级检查记录，含回滚演练。
- Release、Engineering、Product/Marketing 与 Trust & Safety 的决定、观察窗口和持续责任人。

### 关单字段

- 动态范围：所有入口、flag、后端策略、广告和推送的快照时间。
- 一致性结论：审核、生产、地区/资格 cohort 的差异及理由。
- 规则映射：每条相关指南的结论、证据链接和未决事项。
- 回滚状态：已执行或演练的构建、负责人和恢复结果。
- 重新触发条件：任何配置、素材、外链、AI/UGC 或付费墙变化。
- 日历关联：发布门禁、观察窗口和下一次雷达复核日期。

回到 [Guideline 2.1 与 2.5.19 完整性专题](../../apple-app-store/rejections/guideline-2-1-and-2-5-19-completeness.zh-CN.md)核对规则，并在[商店合规日历](../deadlines/README.zh-CN.md)登记相关发布节点。任何远程能力变更都应重新生成差分证据。
