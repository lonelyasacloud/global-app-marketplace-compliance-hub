---
id: navigation.operations-deadlines
platform: operations
language: zh-CN
authority: operational
status: current
kb_checked_at: 2026-12-09
review_due: 2027-01-09
regions: [global]
topics: [deadlines, store-compliance-calendar, effective-date, release, maintenance]
source_url: https://support.google.com/googleplay/android-developer/table/12921780?hl=en
coverage_status: editorial-index
risk: high
owner: release
---

# 商店合规日历与关键节点倒计时

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](README.en-US.md) · 📍 **导航：** [文档目录](../../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `operational`（官方操作指南） · **状态：** `current` · **核查日：** `2026-12-09` · **下次复核：** `2027-01-09` · **官方入口：** [主来源](https://support.google.com/googleplay/android-developer/table/12921780?hl=en)
> 本页为原创合规摘要与执行核对清单，英文官方页面与当前开发者协议是效力基准；发布决策前请重新核对实时原文。
<!-- kb-alert-end -->

> 🗓️ [在线交互式合规月历（支持月历网格、多维筛选与实时倒计时）](https://lonelyasacloud.github.io/global-app-marketplace-compliance-hub/)

## 1. 精确日期倒计时（`precision: day`，基准日：`2026-12-09` 北京时间 UTC+8）

仅对明确公布具体日期且尚未过去的节点计算倒计时；月份窗口不会被填入虚构日期。

| 日期 | 剩余天数 | 平台 | 分类 | 事项、适用对象与核心动作 | 渠道可信度 | 政策专题与实战手册 |
| --- | ---: | --- | --- | --- | --- | --- |
| `2027-01-01` | **23 天** | Apple | 税务 / 计费 | **Apple 加州 SaaS 与四类软件税务属性开始适用**<br>在美国加利福尼亚州销售的 App 与 App 内购买项目，尤其是 SaaS、软件、培训、约会和提升服务类别<br>**动作：** 在 App Store Connect 核对税务属性、商品类别与加州销售税配置，保留价格和税务复核记录。 | `public-official`<br>Apple Developer News（4o5ie73a） | [政策专题](../../apple-app-store/payments/tax-and-price-updates.zh-CN.md) |
| `2027-01-01` | **23 天** | 共性 / 美国监管 | 法规监管 | **加州 AB 1043 数字年龄保障法定生效节点**<br>面向加州用户、处理年龄保障或使用平台 Age Signal API 的应用与服务<br>**动作：** 将法定节点与 Apple、Google 的当前实施口径分开核验；记录诉讼、禁令、年龄信号 API 和产品数据流的判断。 | `regulatory-statute`<br>法规节点与平台 Age Signal 官方资料 | [政策专题](../../regions/us/state-age-assurance-and-apis.zh-CN.md) |
| `2027-01-12` | **34 天** | Apple | 问卷 / 声明 | **Apple 年龄分级新问卷补填截止（共享位置、约会与恋爱关系）**<br>App Store 全部在架与待更新 App，尤其是社交、位置共享、约会和浪漫 AI 伴侣产品<br>**动作：** 在 App Store Connect 完成新增年龄问卷项；按产品真实功能判断共享位置与约会关系，涉及约会与恋爱关系时核对 18+ 下限及巴西 A16/A18 影响。 | `public-official`<br>Apple Developer News（yxkh08us） | [政策专题](../../apple-app-store/age-ratings/age-ratings.zh-CN.md) · [实战手册](../field-playbooks/apple-age-rating-2027-playbook.zh-CN.md) |
| `2027-01-27` | **49 天** | Google Play | 技术 / SDK | **Google Play 联系人、位置、短信与地理围栏前台服务要求生效**<br>申请联系人、精确位置、短信/通话记录权限，或使用地理围栏前台服务的应用<br>**动作：** 按最小权限范围复核权限声明、电话验证和前台服务类型；把产品功能、运行时权限和 Play Console 申报逐项对齐。 | `public-official`<br>Google Play Developer 官方公告 | [政策专题](../../google-play/contacts-location-permissions/contacts-location-permissions.zh-CN.md) |
| `2027-01-31` | **53 天** | Apple | 问卷 / 声明 | **Apple 中国大陆现有 App 合规信息完成并验证截止**<br>在中国大陆 App Store 上架的现有 App；新 App 自 2026-11-16 起已按新流程即时适用<br>**动作：** 在 App Store Connect 的 App Compliance 区域完成 AIGC 服务声明与安全评估声明，并在下一版本提交前确认状态已通过验证。 | `public-official`<br>Apple App Store Connect 官方帮助页 | [政策专题](../../regions/china/apple-app-store-release.zh-CN.md) · [实战手册](../field-playbooks/apple-cn-aigc-compliance-playbook.zh-CN.md) |
| `2027-02-01` | **54 天** | Google Play | 问卷 / 声明 | **Google Play Trader / Non-trader 身份声明截止**<br>所有活跃 Google Play 开发者账号<br>**动作：** 在 Play Console 完成 Trader 或 Non-trader 身份声明，并保存账号状态与适用地区的复核记录。 | `public-official`<br>Google Play Developer 官方帮助页（answer/17594752） | [政策专题](../../google-play/trader-status-declaration/trader-status-declaration.zh-CN.md) |
| `2027-03-01` | **82 天** | Google Play | 问卷 / 声明 | **Google Play Trader 公开联系信息展示节点**<br>已声明为 Trader 且在 Google Play 分发的开发者账号<br>**动作：** 核对公开电话号码、地址、D-U-N-S 和服务条款链接的准确性与可持续访问性。 | `public-official`<br>Google Play Developer 官方帮助页（answer/17594752） | [政策专题](../../google-play/trader-status-declaration/trader-status-declaration.zh-CN.md) |


## 2. 按月已公告 · 具体日期待定（不占具体日期格，不生成假倒计时）

每张卡保持独立排期与独立来源；只有官方公开具体日后才按原 `event_id` 原地升级。

### 📅 2027-04

| 平台 | 分类 | 独立排期事项 | 适用对象与动作 | 官源与核验日 | 政策专题与实战手册 |
| --- | --- | --- | --- | --- | --- |
| Apple | 截图 / 资产 | **Apple iPhone Duo 截图要求（2027 年 4 月提交）** | 2027 年 4 月起向 App Store Connect 提交的 App 与游戏；截图规格页当前明确 iOS 27.1 SDK 或更高版本触发要求<br>**动作：** 按 2026-10-05 公告准备所有 2027 年 4 月提交的 App/游戏；为外屏 1398×2034 与内屏 2007×2853 准备并实测成对截图。iOS 27.0 的实际 Console 校验尚未独立证实，不得当作豁免；官方只公布月份，不能生成具体日倒计时。 | [截图规格](https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications) · [准备并提交 iPhone Duo 应用](https://developer.apple.com/news/?id=kkphp5qo)<br>`2026-12-09` | [政策专题](../../apple-app-store/pre-submission/sdk-and-os-requirements.zh-CN.md) |
| Apple | 技术 / SDK | **Apple 最低部署目标提升至 iOS 15+** | 计划在 2027 年 4 月起提交更新的 iOS/iPadOS App<br>**动作：** 分别核验工程最低部署目标、第三方 SDK、设备覆盖与回归矩阵；不要把月份节点写成具体日期。 | [提交 App Store](https://developer.apple.com/app-store/submitting/)<br>`2026-12-09` | [政策专题](../../apple-app-store/pre-submission/sdk-and-os-requirements.zh-CN.md) |
| Apple | 技术 / SDK | **Apple iOS/iPadOS 27 SDK+（及其他平台 27 SDK+）提交要求** | 向 App Store Connect 提交 iOS、iPadOS、tvOS、visionOS 或 watchOS 构建的团队<br>**动作：** 将构建流水线、Xcode 版本、最低系统目标和截图资产纳入 2027 年 4 月窗口的发布排期；具体日尚未公开。 | [提交 App Store](https://developer.apple.com/app-store/submitting/)<br>`2026-12-09` | [政策专题](../../apple-app-store/pre-submission/sdk-and-os-requirements.zh-CN.md) |
| Google Play | 截图 / 资产 | **Google Play 游戏需提交 1 张手机 + 至少 3 张折叠屏截图** | 新游戏或更新游戏商店详情、且需要展示主要方向体验的游戏团队<br>**动作：** 按主要方向准备 1 张手机与至少 3 张折叠屏截图，并把截图资产复核纳入游戏商店详情发布门禁。 | [大屏与折叠屏游戏质量](https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play)<br>`2026-12-09` | [政策专题](../../google-play/games-foldables-and-large-screens/games-foldables-and-large-screens.zh-CN.md) · [实战手册](../field-playbooks/google-play-adaptive-foldables-api37-playbook.zh-CN.md) |
| Google Play | 截图 / 资产 | **Google Play 普通应用提交 2 张标准手机 + 3 张折叠屏截图** | 普通 Android 应用的新应用与更新的商店详情资产<br>**动作：** 建立至少 2 张标准手机与 3 张折叠屏截图的资产清单，并验证截图展示的是同一核心体验；月份已公告但具体日待定。 | [Google Play 自适应质量标准](https://developer.android.com/blog/posts/google-play-adaptive-quality-standards)<br>`2026-12-09` | [政策专题](../../google-play/games-foldables-and-large-screens/games-foldables-and-large-screens.zh-CN.md) · [实战手册](../field-playbooks/google-play-adaptive-foldables-api37-playbook.zh-CN.md) |
| Google Play | 技术 / SDK | **Google Play 普通应用折叠屏自适应质量 Tier 3** | 普通 Android 应用的新应用与更新提交，尤其是分发到折叠屏设备的应用<br>**动作：** 按普通应用质量轨道做折叠/展开、连续性、可调整大小和大屏体验验证；这是官方博客预告，具体日待定且尚未进入正式截止日期总表。 | [Google Play 自适应质量标准](https://developer.android.com/blog/posts/google-play-adaptive-quality-standards)<br>`2026-12-09` | [政策专题](../../google-play/games-foldables-and-large-screens/games-foldables-and-large-screens.zh-CN.md) · [实战手册](../field-playbooks/google-play-adaptive-foldables-api37-playbook.zh-CN.md) |

### 📅 2027-08

| 平台 | 分类 | 独立排期事项 | 适用对象与动作 | 官源与核验日 | 政策专题与实战手册 |
| --- | --- | --- | --- | --- | --- |
| Google Play | 技术 / SDK | **Google Play 游戏大屏与折叠屏 Tier 3（Ready）基线** | 新游戏与更新游戏，尤其是需要达到大屏和折叠屏 Ready 质量基线的团队<br>**动作：** 分离游戏质量等级、商店截图和技术兼容性证据，提前安排 Tier 3 预检；该节点只公布月份。 | [大屏与折叠屏游戏质量](https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play)<br>`2026-12-09` | [政策专题](../../google-play/games-foldables-and-large-screens/games-foldables-and-large-screens.zh-CN.md) · [实战手册](../field-playbooks/google-play-adaptive-foldables-api37-playbook.zh-CN.md) |
| Google Play | 技术 / SDK | **Google Play 普通应用 Target API 37（Android 17）** | 普通 Android 应用的新应用与更新提交，尤其是受 Android 17 可调整大小与方向限制影响的应用<br>**动作：** 把 targetSdk、方向策略、折叠/展开连续性和大屏回归纳入工程与发布评审；官方只公布 2027 年 8 月窗口。 | [Google Play 自适应质量标准](https://developer.android.com/blog/posts/google-play-adaptive-quality-standards)<br>`2026-12-09` | [政策专题](../../google-play/target-api/target-api-level.zh-CN.md) · [实战手册](../field-playbooks/google-play-adaptive-foldables-api37-playbook.zh-CN.md) |


## 3. 近期已生效节点复盘

以下节点不再计入 upcoming 倒计时；若日精度卡的日期早于新的 `snapshot_date`，渲染器会自动将其移动到本节。

<details>
<summary>展开查看近期已生效节点</summary>

| 日期 | 平台 | 复盘节点 | 适用对象与收尾动作 | 政策专题与实战手册 |
| --- | --- | --- | --- | --- |
| `2026-12-03` | Apple | **Apple 五个店面的一次性 App 与 IAP 价格自动均衡复盘** | 在博茨瓦纳、哥伦比亚、埃及、卢旺达或土耳其等店面销售一次性 App 或 IAP 的团队<br>**收尾：** 复核 Pricing and Availability 中的实际价格、基准店面和例外设置；自动续期订阅与手动定价不纳入本卡。 | [政策专题](../../apple-app-store/payments/tax-and-price-updates.zh-CN.md) |

</details>

## 4. 日历治理红线与官方总表直达

- `month` → `day` 必须原地升级：保留唯一 `event_id`，填入官方日期，并在 `history` 追加变更；严禁复制卡片或生成假倒计时。
- `public-official` 表示公开官方页面已经写明日期或月份；`official-blog-preview` 表示官方博客预告，仍需与正式截止日期总表分开；`regulatory-statute` 表示法规法定节点。
- Google Play：[官方截止日期总表](https://support.google.com/googleplay/android-developer/table/12921780?hl=en) · [Android Developers Blog](https://developer.android.com/blog)
- Apple：[提交 App Store](https://developer.apple.com/app-store/submitting/) · [Upcoming Requirements](https://developer.apple.com/support/upcoming-requirements/) · [Developer News](https://developer.apple.com/news/)
