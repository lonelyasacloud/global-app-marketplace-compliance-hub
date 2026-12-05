---
id: google-play.games-foldables-large-screens
platform: google-play
language: zh-CN
authority: operational
status: future-dated
kb_checked_at: 2026-12-06
review_due: 2027-02-06
effective_date: 2027-04-01
regions: [global]
topics: [games, foldables, large-screens, store-listing, screenshots, app-quality]
source_url: https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play
source_url_zh: https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play?hl=zh-cn
coverage_status: detailed-summary
risk: high
owner: platform-google
---

# Google Play 游戏大屏与折叠屏上架质量新规预告（2027 年 4 月 / 8 月）

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](games-foldables-and-large-screens.en-US.md) · 📍 **导航：** [Google Play 专题地图](../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!WARNING]
> **证据等级：** `operational`（官方操作指南） · **状态：** `future-dated` · **核查日：** `2026-12-06` · **下次复核：** `2027-02-06` · **生效日：** `2027-04-01` · **官方入口：** [主来源](https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play) · [中文官方页](https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play?hl=zh-cn)
> 本页包含**尚未全面生效的政策预告/迁移期限**，请勿直接混同为当前已生效强制要求；发版前请核对实时官方原文。
<!-- kb-alert-end -->

Google 于 **2026-11-18** 在 Android 开发者官方博客发布了[《提升游戏在大屏和折叠屏上的质量标准》](https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play)（[中文页](https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play?hl=zh-cn)），宣布面向 **Google Play 游戏品类**分阶段引入折叠屏商店截图与 **Tier 3 (Ready)** 大屏质量上架门槛。

## 1. 证据等级与官方渠道同步状态（重要边界）

- **当前仅载于官方博客，尚未并入正式政策时间表**：截至 **2026-12-06** 线上核查，本项预告仅发布在 Android Developers 官方博客与技术质量文档中，**[Google Play 政策截止日期总表](https://support.google.com/googleplay/android-developer/table/12921780?hl=en)** 与 **[Play Policies 时间线](https://developer.android.com/distribute/play-policies)** 均尚未列入上述日期；[Google Play 政策公告栏](https://support.google.com/googleplay/android-developer/announcements/13412212?hl=en)中最近的正式政策公告仍停留在 `2026-10-29`。
- 因此，在团队内部应将其作为**官方已明确时间表的研发与美术排期预告（`future-dated`）**提前准备，但**不应写成今天已经生效的拒审条款**；同时区别于面向非游戏普通应用的 [Adaptive app quality 指南](../app-quality-and-form-factor-guidelines/app-quality-and-form-factor-guidelines.zh-CN.md)。

## 2. 游戏折叠屏与大屏三阶段时间线

| 时间节点 | 阶段动作 | 触发与阻断范围 |
| --- | --- | --- |
| **2026 年 11 月起（已开放）** | Play Console 已支持上传专用折叠屏（Foldable）商店截图 | 自愿提前配置，不影响当前发版。 |
| **2027 年 4 月起（素材门槛）** | **发布新游戏或更新现有游戏的商店详情（Store Listing）时，必须提交专用折叠屏截图** | 未提交合规折叠屏截图将阻塞新游戏发布或商店详情更新。 |
| **2027 年 8 月起（技术质量门槛）** | **必须至少达到 [Tier 3 (Ready)](https://developer.android.com/games/large-screen/tier-3) 大屏和折叠屏游戏质量基线** | 未达到 Tier 3 基线的游戏将无法在 Google Play 发布新游戏或提交版本更新。 |

## 3. Tier 3 (Ready) 游戏大屏基线核心技术要求

与通用 App 布局不同，游戏质量指南专门围绕游戏引擎（Unity / Unreal / 自研引擎）、视口渲染与触控映射制定：

1. **全屏视口与安全区（HUD Safe Areas）**：在游戏支持的方向上全屏渲染，关键 UI / HUD 不被挖孔、圆角或系统栏遮挡。
2. **不支持方向的引擎内黑边处理**：旋转至游戏不支持的屏幕方向时，在引擎内干净地进行 letterbox / pillarbox 居中适配，不出现拉伸变形或裁切崩溃。
3. **折叠/展开与窗口尺寸切换不断档（Continuity）**：在折叠、展开、屏幕旋转及多窗口大小调整过程中，**保持当前关卡/会话状态不重启、不丢失未保存进度，且触控点击坐标与画面元素始终精准对齐**（无触控偏移错位）。

> Tier 2（Optimized）与 Tier 1（Differentiated）属于更高阶体验优化建议；博客宣布的 **2027 年 8 月上架硬门槛为最低满足 Tier 3 (Ready)**。

## 4. 游戏研发与发行准备清单

- [ ] **美术与商店运营（2027-04 前）**：制定折叠屏展开态实机截图规范，先在 Play Console 测试上传并纳入新游/商店页改版 SOP。
- [ ] **客户端与引擎工程（2027-08 前）**：在 Pixel Fold 及平板模拟器/真机上专项测试游戏运行中折叠↔展开切换，排查 Activity 重建导致的黑屏重启、进度丢失与触控坐标系错位问题。
- [ ] **持续跟进正式政策表同步**：关注后续 Google Play 是否将 2027-04 与 2027-08 节点正式写入 `table/12921780` 政策截止日期表及豁免细则。

## 5. 官方来源与关联专题

- [Elevating games: New large screens and foldables quality standards on Google Play (2026-11-18)](https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play) · [简体中文博客](https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play?hl=zh-cn)
- [Large screen & foldables game quality: Tier 3 (Ready)](https://developer.android.com/games/large-screen/tier-3)
- [Google Play 应用质量与设备形态指南](../app-quality-and-form-factor-guidelines/app-quality-and-form-factor-guidelines.zh-CN.md) · [商店详情与素材最佳实践](../store-listing-best-practices/store-listing-best-practices.zh-CN.md) · [政策截止日期管理](../../operations/deadlines/README.zh-CN.md)
