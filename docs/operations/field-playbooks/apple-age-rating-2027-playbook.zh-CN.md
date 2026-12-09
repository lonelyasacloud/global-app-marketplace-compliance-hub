---
id: operations.playbooks.apple-age-rating-2027
platform: operations
language: zh-CN
authority: operational
status: current
kb_checked_at: 2026-12-09
review_due: 2027-03-09
regions: [global, BR]
topics: [field-playbooks, apple, age-ratings, shared-location, dating]
source_url: https://developer.apple.com/news/?id=yxkh08us
coverage_status: detailed-summary
risk: high
owner: trust-safety
---

# Apple 年龄分级新问卷：共享位置与约会关系实战手册

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](apple-age-rating-2027-playbook.en-US.md) · 📍 **导航：** [文档目录](../../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `operational`（官方操作指南） · **状态：** `current` · **核查日：** `2026-12-09` · **下次复核：** `2027-03-09` · **官方入口：** [主来源](https://developer.apple.com/news/?id=yxkh08us)
> 本页为原创合规摘要与执行核对清单，英文官方页面与当前开发者协议是效力基准；发布决策前请重新核对实时原文。
<!-- kb-alert-end -->

> [!IMPORTANT]
> **LonelyCloud Labs Field Playbook — Public Methodology Sample (CC BY 4.0)**：本公开简报示范如何叠加证据、分流适用性、指定决策负责人并定义关单证明。`TrailBuddy` 是纯虚构案例；完整企业决策矩阵和交互式 HTML 评估工作台保留在私有发布治理中。

## 1. 证据分层：官方已确认事实 vs 外部报道/待账户核验边界

**官方已确认事实**（以 [Apple Developer News](https://developer.apple.com/news/?id=yxkh08us) 为准）：

- App Store Connect 的年龄分级问卷新增 `Shared Location` 与 `Dating and Relationships` 两个描述符。
- `Shared Location` 的定义是把真实世界位置分享给另一个人或群组；不应只因为使用地图或设备定位就自动勾选。
- `Dating and Relationships` 覆盖真人约会/关系连接，也覆盖会与用户进行性或浪漫内容互动的虚拟伴侣；命中时最低年龄分级为 18+。
- 所有 App 必须在 **2027-01-12** 前完成声明；更新 App 或修改年龄分级问卷时也必须提供声明。巴西地区的共享位置与约会关系分别有 A16/A18 影响。

**外部报道或账号状态仍需核验**：

- 官方公告不替团队判断某个按钮、地图图层或群组功能的真实产品含义；判断必须回到当前版本的可见行为。
- App Store Connect 中的保存、验证和地区评分状态是账号内事实；截图、视频和版本号应由项目成员在账号中核验。
- 不要用旧版本问卷、商店文案或测试环境的功能开关代替待提交版本的证据。

## 2. 三步适用性与归属分流：怎么判断、谁来拍板

1. **画出用户行为边界（产品 + Trust & Safety）**：把定位、位置分享、陌生人匹配、好友群组、虚拟角色对话拆成独立功能，记录谁能看到什么、何时能看到、是否存在关系撮合。
2. **套用地区与分级后果（Trust & Safety + Regional）**：先判断是否命中 `Shared Location` 或 `Dating and Relationships`，再单独检查巴西 A16/A18 与其他地区的展示差异；不要用一个全球最低分级覆盖全部店面。
3. **形成提交决定（Release owner）**：由 Trust & Safety 对问卷答案签字，Regional owner 对巴西/地区例外签字，Release owner 将最终答案、版本和 App Store Connect 状态绑定到提交门禁。

分流输出应只有三类：**命中并申报**、**未命中且有证据**、**边界不清需补证据**。第三类不得用“暂不勾选”代替决策。

### 2.1 边界测试与升级条件

- 记录每个入口的可见对象：本人、同一群组、任意用户，还是只有设备本地。
- 把“设备取得定位”与“把现实世界位置分享给人或群组”拆成两个测试断言。
- 检查分享是否实时、是否持续、是否能被另一个用户回看；这些事实决定证据范围。
- 单独测试邀请、搜索、推荐和陌生人发现路径，不用“没有约会按钮”作为结论。
- 对虚拟角色记录是否存在性或恋爱互动；普通问答不能自动等同于 `Dating and Relationships`。
- 由 Trust & Safety 复核产品文案、问卷答案与录像是否描述同一行为。
- 如果巴西或其他店面的本地评级影响尚未确认，状态保持为“边界不清需补证据”。
- 若功能在版本冻结后改变，Release owner 必须暂停提交并重新开一条适用性记录。

### 2.2 最小决定记录

- `build`：待提交版本号、构建号和功能开关快照。
- `surface`：入口、分享对象、持续时间、关闭动作和地区范围。
- `answers`：两项问卷答案、全球结果及巴西 A16/A18 判断。
- `owners`：Trust & Safety、Regional、Release 的决定人与日期。
- `evidence`：测试账号、录像、截图和对应官方来源链接。
- `next_review`：产品变更、问卷变更或日历节点中最早触发的复核时间。

## 3. 虚构演练：`<Example App>` / TrailBuddy

`TrailBuddy` 是一个户外徒步 App。领队可以在徒步进行时把临时信标位置共享给已加入同一徒步小组的成员；产品没有陌生人匹配、约会推荐或浪漫虚拟伴侣。

1. 产品把“地图上显示自己的位置”与“把实时位置分享给小组成员”拆开。后者是对人/群组的真实世界位置分享，因此按 `Shared Location` 处理。
2. Trust & Safety 记录没有真人约会、关系撮合或浪漫/性内容虚拟伴侣，并用测试账号证明成员只能看到同一徒步小组的临时信标。
3. Regional owner 单独评估巴西：共享位置按 A16 影响纳入说明；任何未来增加社交匹配的版本都要重新评估 Dating and Relationships 的 18+/A18 后果。
4. Release owner 将问卷截图、测试账号录像、版本号和 2027-01-12 日历卡绑定；没有把“地图定位”误当作唯一判断依据。

### 演练暂停点

- 如果领队可以把信标分享给徒步组以外的陌生用户，重新评估可见范围和 `Shared Location` 证据。
- 如果产品加入配对、私聊或浪漫角色，立即开启 `Dating and Relationships` 分支，不沿用旧问卷答案。
- 如果巴西商店出现不同的评级展示，Regional owner 先保存当前店面证据，再决定是否需要监管评级材料。
- 如果成员无法关闭分享或测试录像缺少非成员视角，关单状态退回“补证据”。
- 只有完成版本、地区和问卷三方绑定后，Release owner 才能放行提交。

## 4. 最小关单证据与关联入口

关单至少保留以下可复核材料：

- 当前待提交版本的功能清单、位置可见范围与开关配置快照。
- `Shared Location` 与 `Dating and Relationships` 两项问卷答案的 App Store Connect 截图，含版本或操作日期。
- 一个成员视角和一个非成员视角的测试记录，证明真实位置分享边界与关闭路径。
- 巴西 A16/A18 影响的地区判断及 Trust & Safety、Regional、Release 三方签字。

### 关单字段

- 决策结论：命中、未命中，或边界不清。
- 适用版本：构建号、发布日期和店面范围。
- 核验时间：App Store Connect 截图与测试录像的捕获时间。
- 证据责任人：功能、信任安全、地区和发版负责人。
- 重新触发条件：新增分享对象、关系功能、虚拟伴侣互动或地区评级变化。
- 日历关联：2027-01-12 节点与下一次复核日期。

下一步请回到[年龄分级值与定义](../../apple-app-store/age-ratings/age-ratings.zh-CN.md)核对平台规则，并在[商店合规日历](../deadlines/README.zh-CN.md)追踪 **2027-01-12**；若产品行为变化，保留一次新的适用性分流记录。
