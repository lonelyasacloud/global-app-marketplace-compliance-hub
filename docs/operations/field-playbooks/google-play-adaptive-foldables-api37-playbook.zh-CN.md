---
id: operations.playbooks.google-play-adaptive-api37
platform: operations
language: zh-CN
authority: operational
status: current
kb_checked_at: 2026-12-09
review_due: 2027-03-09
regions: [global]
topics: [field-playbooks, google-play, foldables, adaptive-quality, target-api-37]
source_url: https://developer.android.com/blog/posts/google-play-adaptive-quality-standards
coverage_status: detailed-summary
risk: high
owner: platform-google
---

# Google Play 普通应用与游戏折叠屏/API 37 实战手册

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](google-play-adaptive-foldables-api37-playbook.en-US.md) · 📍 **导航：** [文档目录](../../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `operational`（官方操作指南） · **状态：** `current` · **核查日：** `2026-12-09` · **下次复核：** `2027-03-09` · **官方入口：** [主来源](https://developer.android.com/blog/posts/google-play-adaptive-quality-standards)
> 本页为原创合规摘要与执行核对清单，英文官方页面与当前开发者协议是效力基准；发布决策前请重新核对实时原文。
<!-- kb-alert-end -->

> [!IMPORTANT]
> **LonelyCloud Labs Field Playbook — Public Methodology Sample (CC BY 4.0)**：本公开简报示范如何叠加证据、分流适用性、指定决策负责人并定义关单证明。`FitLedger` 是纯虚构案例；完整企业决策矩阵和交互式 HTML 评估工作台保留在私有发布治理中。

## 1. 证据分层：官方已确认事实 vs 外部报道/待账户核验边界

**官方已确认事实**：

- [Google Play 普通应用自适应质量标准](https://developer.android.com/blog/posts/google-play-adaptive-quality-standards)是 2026-11-18 的 Android Developers 官方博客预告：普通应用自 **2027 年 4 月**起至少达到折叠屏自适应质量 **Tier 3**，新应用与更新还需提供 **2 张标准手机 + 3 张折叠屏截图**；自 **2027 年 8 月**起新应用与更新需 target **API 37（Android 17）**。
- 普通应用 Tier 3 关注填满可用屏幕、在折叠/展开/旋转/调整大小时保留状态并支持多窗口；Tier 2 与 Tier 1 是更高等级，不应混写成 2027-04 的最低门槛。
- [Google Play 游戏质量标准](https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play)是独立轨道：2027 年 4 月为主要方向 **1 张手机 + 至少 3 张折叠屏截图**，2027 年 8 月为游戏大屏/折叠屏 **Tier 3 (Ready)**。
- 两个博客节点目前都属于官方预告，尚未列入 [Google Play 政策截止日期总表](https://support.google.com/googleplay/android-developer/table/12921780?hl=en)；仅公布月份的节点不生成具体日倒计时。

**外部报道或账号状态仍需核验**：

- Play Console 是否接受某组截图、某版本 target API 或某种设备配置，需在当前账号与测试轨道中确认；博客预告不是账号豁免或最终错误码。
- 普通应用与游戏的 Tier 3、截图数量、主要方向和 API 37 适用范围不能用一条“折叠屏合规”标签代替。
- Android 17 的方向/可调整大小行为、Activity 重建、后端恢复和实际商店详情状态都要用版本级证据核验。

## 2. 三步适用性与归属分流：怎么判断、谁来拍板

1. **先分应用轨道（Product + Release）**：确认包是普通应用还是游戏；普通应用走 2027-04 Tier 3 + `2+3` 截图 + 2027-08 API 37，游戏走 `1+3` 截图 + 2027-08 游戏 Tier 3。
2. **再拆工程与素材证据（Engineering + UI/Art）**：工程验证折叠/展开连续性、状态保留、方向、可调整大小和多窗口；UI/Art 验证截图数量、设备形态、主要方向与商店详情上传记录。
3. **最后形成发布决定（Release owner）**：Platform Google owner 对政策解释签字，Engineering 对 target API 与设备矩阵签字，UI/Art 对素材签字，Release 将月份窗口与 Play Console 记录绑定。

不要把 2027-04 与 2027-08 当成同一天，也不要用游戏证据替代普通应用证据；日历卡保留各自的 `event_id`。

### 2.1 边界测试与升级条件

- 先记录包类型、商店详情范围和目标用户，再决定走普通应用还是游戏轨道。
- 普通应用单独验证 Tier 3、2 张标准手机 + 3 张折叠屏截图和 API 37；游戏单独验证 1 张手机 + 至少 3 张折叠屏截图与游戏 Tier 3。
- 设备矩阵要覆盖折叠、展开、外屏、内屏、旋转、可调整大小和多窗口，并标注状态恢复结果。
- 截图证据必须对应同一核心体验、主要方向和实际 Play Console 上传记录。
- Android 17 方向/可调整大小限制、Activity 重建和回到首页的问题，要与截图资产问题分开记录。
- 博客预告没有正式政策表的具体日时，保持月份精度，不把工程预测写成官方截止日。
- 如果 Play Console 实际校验与博客预告不同，Platform Google owner 保存账号证据并升级解释，不自行扩大适用范围。
- 版本、设备形态或商店详情发生变化时，Release owner 重新开对应 `event_id` 的证据记录。

### 2.2 最小决定记录

- `track`：General Apps 或 Games，以及排除另一轨道的理由。
- `milestones`：2027-04 与 2027-08 的独立月份卡和官方来源。
- `device_matrix`：形态、方向、窗口大小、状态连续性和回归结果。
- `assets`：截图数量、主要方向、构建版本与 Play Console 记录。
- `api37`：targetSdk、Android 17 配置、方向/可调整大小策略和异常处理。
- `owners`：Engineering、UI/Art、Platform Google、Release 的决定与日期。

## 3. 虚构演练：`<Example App>` / FitLedger

`FitLedger` 是一个非游戏健身记录工具，旧版本锁定竖屏，在折叠屏展开后会把训练视图压缩并回到首页。

1. Product 将它归入普通应用轨道：2027-04 需要 Tier 3 和 2 张标准手机 + 3 张折叠屏截图，2027-08 需要 API 37；不能套用游戏的 1+3 素材规则。
2. Engineering 在 1:1 内屏、4:3 内屏、折叠外屏、旋转和多窗口中验证训练计时、滚动位置与当前组数不丢失，并移除阻止合理调整大小的旧方向锁定。
3. UI/Art 录制同一训练视图在 2 张标准手机和 3 张折叠屏截图中的连续体验；Release owner 把截图资产、targetSdk、测试构建和 Play Console 草稿关联起来。
4. 如果 FitLedger 同时发布一个游戏化小游戏，Release 另建游戏轨道证据，不把普通应用卡片的结果复制过去。

### 演练暂停点

- 如果 FitLedger 的包被改成游戏，必须重建截图数量、质量等级和负责人记录。
- 如果展开后训练计时或当前组数丢失，普通应用 Tier 3 证据退回工程修复，不用截图遮盖问题。
- 如果截图来自不同构建或不同核心流程，UI/Art 重新采集并绑定 Play Console 草稿。
- 如果 Android 17 方向策略仍依赖强制竖屏，Engineering 先记录可调整大小限制与用户影响，再由 Release 决定。
- 如果正式政策表后来出现具体日，按原 `event_id` 原地升级日历卡，不复制月份卡。

## 4. 最小关单证据与关联入口

关单至少保留以下材料：

- 轨道判断记录，明确是 General Apps 还是 Games，并列出对应 2027-04/08 日历卡。
- 设备矩阵与录像：折叠、展开、1:1、4:3、旋转、多窗口、状态恢复和方向策略。
- `targetSdk`/Android 17 构建信息、方向/可调整大小配置、回归结果及异常回滚记录。
- Play Console 商店详情截图上传记录：普通应用 2+3，游戏主要方向 1+至少 3；由 Engineering、UI/Art、Platform Google、Release 签字。

### 关单字段

- 轨道结论：普通应用或游戏，以及适用范围。
- 月份节点：2027-04/08 的独立卡、精度和来源核验日。
- 体验证据：设备形态、方向、窗口变化、状态连续性和录屏位置。
- 素材证据：截图数量、构建版本、主要方向与 Play Console 上传状态。
- 工程证据：targetSdk、Android 17 方向/可调整大小策略和回滚结果。
- 重新触发条件：包类型、设备体验、截图、Target API 或正式政策日期变化。

回到[游戏与大屏折叠屏专题](../../google-play/games-foldables-and-large-screens/games-foldables-and-large-screens.zh-CN.md)和 [Target API 专题](../../google-play/target-api/target-api-level.zh-CN.md)核对政策，再在[商店合规日历](../deadlines/README.zh-CN.md)分别追踪 2027-04 与 2027-08 月份窗口。
