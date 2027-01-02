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

> 🗓️ [在线交互式合规月历（支持月历网格、多维筛选与实时倒计时）](https://lonelyasacloud.github.io/global-app-marketplace-compliance-hub/?lang=zh)

## 1. 精确日期倒计时（`precision: day`，基准日：`2026-12-26` 北京时间 UTC+8）

仅对明确公布具体日期且尚未过去的节点计算倒计时；月份窗口不会被填入虚构日期。基准日是计算日，不代表全部来源重新核验；每张卡保留自身核查日期。

| 日期 | 剩余天数 | 平台 | 分类 | 事项、适用对象与核心动作 | 渠道可信度 | 政策专题与实战手册 |
| --- | ---: | --- | --- | --- | --- | --- |
| `2026-12-31` | **5 天** | Google Play | 税务 / 计费 | **Google Play 韩国、土耳其与南非扩展计费选择上线**<br>在韩国、土耳其或南非分发且符合资格的应用<br>**动作：** 核对资格、外部链接/替代计费 API、报告和支付数据流；自愿参加不等于免除披露。 | `public-official`<br>Google Play 国家/地区分发与计费帮助页 | [政策专题](../../google-play/country-specific-distribution/country-specific-distribution.zh-CN.md) |
| `2026-12-31` | **5 天** | Google Play | 税务 / 计费 | **Google Play 韩国、土耳其与南非 Apps Experience / Games Level Up 开放**<br>评估韩国、土耳其或南非市场项目资格的应用与游戏<br>**动作：** 按自愿项目核对报名资格、工程接入、结算与客服影响。 | `public-official`<br>Google Play 国家/地区分发与计费帮助页 | [政策专题](../../google-play/apps-experience-and-level-up/apps-experience-and-level-up.zh-CN.md) |
| `2026-12-31` | **5 天** | Google Play | 税务 / 计费 | **Google Play 韩国、土耳其与南非新服务费模型上线**<br>在韩国、土耳其或南非销售数字商品的开发者<br>**动作：** 区分新安装与现有安装的费率层级，复核 SKU 映射、结算与税务对账。 | `public-official`<br>Google Play 国家/地区分发与计费帮助页 | [政策专题](../../google-play/payments/payments-and-subscriptions.zh-CN.md) |
| `2027-01-01` | **6 天** | Apple | 技术 / SDK | **Apple 加州新账户年龄确认与年龄类别共享节点**<br>加州新 Apple Accounts（2027-01-01 起）；未满 18 岁的新账户由家长或监护人确认年龄。年龄类别自动共享适用于新账户，须开发者请求 API，iOS/iPadOS/macOS 27.3+。<br>**动作：** 按年龄类别、API/OS 和账户创建日期做适用性与沙盒测试；不要推断所有存量账户会自动共享、不收集生日，按适用法和功能判断年龄门控。 | `public-official`<br>12/23 新闻；Apple 支持页明确平台账户节点，非所有 App 强制提交截止。 | [政策专题](../../regions/us/state-age-assurance-and-apis.zh-CN.md) |
| `2027-01-01` | **6 天** | Apple | 税务 / 计费 | **Apple 加州 SaaS 与四类软件税务属性开始适用**<br>在美国加利福尼亚州销售的 App 与 App 内购买项目，尤其是 SaaS、软件、培训、约会和提升服务类别<br>**动作：** 在 App Store Connect 核对税务属性、商品类别与加州销售税配置，保留价格和税务复核记录。 | `public-official`<br>Apple Developer News（4o5ie73a） | [政策专题](../../apple-app-store/payments/tax-and-price-updates.zh-CN.md) |
| `2027-01-12` | **17 天** | Apple | 问卷 / 声明 | **Apple 年龄分级新问卷补填截止（共享位置、约会与恋爱关系）**<br>App Store 全部 App，包括没有近期版本更新的现有 App；按真实功能填写新增两项声明。<br>**动作：** 在 App Store Connect 完成新增年龄问卷项；按产品真实功能判断共享位置与约会关系，涉及约会与恋爱关系时核对 18+ 下限及巴西 A16/A18 影响。 | `public-official`<br>11月2日预告（原计划11月16日）；11月19日发布说明确认更新，1月12日截止不变。 | [政策专题](../../apple-app-store/age-ratings/age-ratings.zh-CN.md) · [实战手册](../field-playbooks/apple-age-rating-2027-playbook.zh-CN.md) |
| `2027-01-27` | **32 天** | Google Play | 技术 / SDK | **Google Play READ_CALL_LOG 账号验证限制生效**<br>使用 READ_CALL_LOG 且以电话号码验证账号的应用<br>**动作：** 迁移至 Digital Credentials 或 SMS Retriever，并复核权限声明、验证失败回退和 Play Console 证据。 | `public-official`<br>Google Play 权限要求表 | [政策专题](../../google-play/sms-call-log/sms-call-log.zh-CN.md) |
| `2027-01-27` | **32 天** | Google Play | 税务 / 计费 | **Google Play 订阅优惠资格政策生效**<br>提供按资格发放订阅优惠或差异化价格的应用<br>**动作：** 披露优惠资格标准、验证流程和失去资格后的价格，并保留服务端与 Play Console 对账证据。 | `public-official`<br>Google Play 权限要求表 | [政策专题](../../google-play/payments/payments-and-subscriptions.zh-CN.md) |
| `2027-01-27` | **32 天** | Google Play | 技术 / SDK | **Google Play ACCESS_FINE_LOCATION 声明与基线合规生效**<br>申请精确位置权限的适用应用；API 37+ 的 Location Button 义务另行核对<br>**动作：** 1 月 27 日为基准执行日。适用 Console 提供 60 天自助延期选项；是否可用及实际新日期以该应用时间线为准。核技术必要性，后台位置另审。 | `public-official`<br>Google Play 联系人与位置权限帮助页 | [政策专题](../../google-play/contacts-location-permissions/contacts-location-permissions.zh-CN.md) |
| `2027-01-27` | **32 天** | Google Play | 技术 / SDK | **Google Play 地理围栏前台服务政策生效**<br>使用地理围栏与前台服务组合的应用<br>**动作：** 迁移至 Geofencing API，逐项核对前台服务类型、运行时权限和声明证据。 | `public-official`<br>Google Play 权限要求表 | [政策专题](../../google-play/foreground-services-and-geofencing/foreground-services-and-geofencing.zh-CN.md) |
| `2027-01-27` | **32 天** | Google Play | 技术 / SDK | **Google Play READ_CONTACTS 基线合规要求生效**<br>targetSdk 37+ 且确需广泛读取联系人的应用<br>**动作：** 优先评估 Contact Picker，完成 Console 声明并记录 30 天自助延期与企业/私有应用例外判断。 | `public-official`<br>Google Play 联系人权限帮助页 | [政策专题](../../google-play/contacts-location-permissions/contacts-location-permissions.zh-CN.md) |
| `2027-01-31` | **36 天** | Apple | 问卷 / 声明 | **Apple 中国大陆现有 App 合规信息完成并验证截止**<br>在中国大陆 App Store 上架的现有 App；新 App 自 2026-11-16 起已按新流程即时适用<br>**动作：** 所有中国大陆现有 App 必须在 1 月 31 日前提交并完成两项合规声明验证，即使没有新版本或两项均为 No。验证失败后按 Apple 说明更正并在下一次版本审核时复审；不得将下一版本当作延期。 | `public-official`<br>Apple App Store Connect 官方帮助页 | [政策专题](../../regions/china/apple-app-store-release.zh-CN.md) · [实战手册](../field-playbooks/apple-cn-aigc-compliance-playbook.zh-CN.md) |
| `2027-02-01` | **37 天** | Apple | 技术 / SDK | **Apple 旧版 Sub-CA Developer ID 证书到期**<br>在 App Store 之外为 macOS 应用签名并公证的团队<br>**动作：** 迁移 macOS 外部分发签名证书，验证更新链、签名与公证流程。 | `public-official`<br>Apple Developer 证书帮助页 | [政策专题](../../apple-app-store/developer-program/license-agreement.zh-CN.md) |
| `2027-02-01` | **37 天** | Google Play | 技术 / SDK | **Google Play 16 KB 内存页兼容性发布拦截**<br>在 64 位设备上发布、target API 35+ 且包含原生库的应用更新<br>**动作：** 审计原生 .so 对齐，在 Android 15+ 16 KB 镜像上测试并保留 Bundle 证据。 | `public-official`<br>Android Developers 页大小指南 | [政策专题](../../google-play/target-api/target-api-level.zh-CN.md) |
| `2027-02-01` | **37 天** | Google Play | 问卷 / 声明 | **Google Play Trader / Non-trader 身份声明截止**<br>所有活跃 Google Play 开发者账号<br>**动作：** 在 Play Console 完成 Trader 或 Non-trader 身份声明，并保存账号状态与适用地区的复核记录。 | `public-official`<br>Google Play Developer 官方帮助页（answer/17594752） | [政策专题](../../google-play/trader-status-declaration/trader-status-declaration.zh-CN.md) |
| `2027-02-15` | **51 天** | Google Play | 技术 / SDK | **Google Play Bitmap 内存质量阈值**<br>手机和平板应用与游戏，Android 16+ 报告数据<br>**动作：** 在 Android vitals 查看滚动 7 天的每日 P90：用户可感知服务和后台各 200 MB，缓存 400 MB；前台不适用。 | `public-official`<br>Google Play 产品要求，2027-02-15 开始执行 | [政策专题](../../google-play/google-play-product-requirements/google-play-product-requirements.zh-CN.md) |
| `2027-02-15` | **51 天** | Google Play | 技术 / SDK | **Google Play DEX 代码优化、混淆与缩减质量阈值**<br>普通应用 DEX >10 MB、游戏 DEX >50 MB；所有设备形态<br>**动作：** 在 App Bundle Explorer 核对实际上传的 AAB；每项可用优化、缩减与混淆指标分别至少 25%。 | `public-official`<br>Google Play 产品要求，2027-02-15 开始执行 | [政策专题](../../google-play/google-play-product-requirements/google-play-product-requirements.zh-CN.md) |
| `2027-02-15` | **51 天** | Google Play | 技术 / SDK | **Google Play Anonymous RSS 与 Swap 内存质量阈值**<br>手机和平板应用与游戏，Android 16+ 报告数据<br>**动作：** 在 Android vitals 按应用或游戏、RAM 档及适用状态核对 RSS + Swap 合计值，采用滚动 7 天的每日 P90。 | `public-official`<br>Google Play 产品要求，2027-02-15 开始执行 | [政策专题](../../google-play/google-play-product-requirements/google-play-product-requirements.zh-CN.md) |
| `2027-03-01` | **65 天** | Google Play | 问卷 / 声明 | **Android Developer Verification 分发渠道准备节点**<br>参与 Android Developer Verification 的分发渠道与发布团队<br>**动作：** 准备包名与生产 APK 签名证书 SHA-256 的验证链；把它视为渠道准备目标，不当作所有设备统一截止。 | `public-official`<br>Android Developer Verification 分发者资源 | [政策专题](../../google-play/android-developer-verification/android-developer-verification.zh-CN.md) |
| `2027-03-01` | **65 天** | Google Play | 问卷 / 声明 | **Google Play EEA / UK 在线市场模式开始**<br>向 EEA 或英国用户分发的 Google Play Trader 应用<br>**动作：** 核对法律实体、联系信息、服务条款与用户通知，并记录地区分发范围。 | `public-official`<br>Google Play Trader 身份声明帮助页 | [政策专题](../../google-play/trader-status-declaration/trader-status-declaration.zh-CN.md) |
| `2027-03-01` | **65 天** | Google Play | 问卷 / 声明 | **Google Play Trader 公开联系信息展示节点**<br>已声明为 Trader 且在 Google Play 分发的开发者账号<br>**动作：** 核对公开电话号码、地址、D-U-N-S 和服务条款链接的准确性与可持续访问性。 | `public-official`<br>Google Play Developer 官方帮助页（answer/17594752） | [政策专题](../../google-play/trader-status-declaration/trader-status-declaration.zh-CN.md) |
| `2027-03-31` | **95 天** | Google Play | 税务 / 计费 | **Google Play 日本外部支付迁移至 Billing Choice 截止**<br>在日本使用旧外部支付方案的 Google Play 应用<br>**动作：** 迁移至 Billing Choice，更新 API、报告、披露与结算对账；新应用旧方案已于 2026-09-30 关闭。 | `public-official`<br>Google Play 日本计费帮助页 | [政策专题](../../regions/japan/app-marketplace-release.zh-CN.md) |
| `2027-04-14` | **109 天** | Google Play | 技术 / SDK | **Google Play AppFunctions API 政策生效**<br>暴露 AppFunctions、供 AI agent 调用的 Android 应用<br>**动作：** 审计跨应用动作、权限提升、欺骗性行为与安全边界，保留 API 使用与审查证据。 | `public-official`<br>Google Play 官方要求表 | [政策专题](../../google-play/ai-generated-content/ai-generated-content.zh-CN.md) |
| `2027-08-25` | **242 天** | Google Play | 技术 / SDK | **Google Play Local Network 权限政策生效**<br>targetSdk 37+ 且请求 ACCESS_LOCAL_NETWORK 的应用<br>**动作：** 确认核心必要性、评估系统设备选择器替代方案，提交 Console 声明并记录 30 天延期判断。 | `public-official`<br>Google Play 联系人与位置权限帮助页 | [政策专题](../../google-play/sensitive-permissions/sensitive-permissions.zh-CN.md) |
| `2027-08-25` | **242 天** | Google Play | 技术 / SDK | **Google Play MANAGE_CONTACTS 权限政策生效**<br>需联系人管理权限的应用；Android 18/API 38+ 使用该权限时须核对申报，其他场景使用窄范围 Intent。<br>**动作：** 按正式截止表核对 2027-08-25，评估核心功能、ACTION_INSERT/EDIT 替代和适用 Console 声明。帮助页仍以 August 表述并提供 30 天自动延期；仅按实际 Console 状态使用延期，不将其视为统一新截止。 | `public-official`<br>Google Play 正式截止表与敏感权限预览明确 2027-08-25；帮助页月份和条件延期分开。 | [政策专题](../../google-play/contacts-location-permissions/contacts-location-permissions.zh-CN.md) |
| `2027-09-30` | **278 天** | Google Play | 税务 / 计费 | **Google Play 其余市场扩展计费选择上线**<br>在尚未覆盖市场分发且符合资格的应用<br>**动作：** 按市场核对资格、API、报告、披露与支付数据流。 | `public-official`<br>Google Play 国家/地区分发与计费帮助页 | [政策专题](../../google-play/country-specific-distribution/country-specific-distribution.zh-CN.md) |
| `2027-09-30` | **278 天** | Google Play | 税务 / 计费 | **Google Play 其余市场 Apps Experience / Games Level Up 上线**<br>评估其余市场项目资格的应用与游戏<br>**动作：** 核对可选项目报名资格、工程接入、结算与支持影响。 | `public-official`<br>Google Play 国家/地区分发与计费帮助页 | [政策专题](../../google-play/apps-experience-and-level-up/apps-experience-and-level-up.zh-CN.md) |
| `2027-09-30` | **278 天** | Google Play | 税务 / 计费 | **Google Play 其余市场新服务费模型上线**<br>在其余市场销售数字商品的开发者<br>**动作：** 复核新安装与现有安装费率、SKU 映射、结算和税务对账。 | `public-official`<br>Google Play 国家/地区分发与计费帮助页 | [政策专题](../../google-play/payments/payments-and-subscriptions.zh-CN.md) |


## 2. 按月已公告 · 具体日期待定（不占具体日期格，不生成假倒计时）

每张卡保持独立排期与独立来源；只有官方公开具体日后才按原 `event_id` 原地升级。

### 📅 2026-12

| 平台 | 分类 | 独立排期事项 | 适用对象与动作 | 官源与核验日 | 政策专题与实战手册 |
| --- | --- | --- | --- | --- | --- |
| Google Play | 问卷 / 声明 | **Google Play 精确位置声明开放（2026 年 12 月窗口）** | 申请精确位置权限且受新声明流程影响的应用<br>**动作：** 官方 Help 列为 2026 年 12 月窗口，未注明首次开放日；在各 App Console 核实表单和申报状态。 | [位置权限要求](https://support.google.com/googleplay/android-developer/answer/17033915?hl=en)<br>`2027-01-02` | [政策专题](../../google-play/contacts-location-permissions/contacts-location-permissions.zh-CN.md) |

### 📅 2027-01

| 平台 | 分类 | 独立排期事项 | 适用对象与动作 | 官源与核验日 | 政策专题与实战手册 |
| --- | --- | --- | --- | --- | --- |
| Google Play | 问卷 / 声明 | **Android Developer Verification 分阶段全球推广开始** | 需要在认证 Android 设备与初始分发渠道保持包名/签名一致的团队<br>**动作：** 核对包名与生产 APK 签名证书 SHA-256，并把博客预告与正式验证节奏分开记录。 | [Android Developer Verification 2027](https://developer.android.com/blog/posts/android-developer-verification-2027)<br>`2026-12-09` | [政策专题](../../google-play/android-developer-verification/android-developer-verification.zh-CN.md) |

### 📅 2027-04

| 平台 | 分类 | 独立排期事项 | 适用对象与动作 | 官源与核验日 | 政策专题与实战手册 |
| --- | --- | --- | --- | --- | --- |
| Apple | 截图 / 资产 | **Apple iPhone Duo 截图要求（2027 年 4 月提交）** | 2027 年 4 月起向 App Store Connect 提交的 App 与游戏；截图规格页当前明确 iOS 27.1 SDK 或更高版本触发要求<br>**动作：** 按 2026-10-05 公告准备所有 2027 年 4 月提交的 App/游戏；为外屏 1398×2034 与内屏 2007×2853 准备并实测成对截图。iOS 27.0 的实际 Console 校验尚未独立证实，不得当作豁免；官方只公布月份，不能生成具体日倒计时。 | [截图规格](https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications) · [准备并提交 iPhone Duo 应用](https://developer.apple.com/news/?id=kkphp5qo)<br>`2026-12-09` | [政策专题](../../apple-app-store/pre-submission/sdk-and-os-requirements.zh-CN.md) |
| Apple | 技术 / SDK | **Apple 最低部署目标提升至 iOS 15+** | 计划在 2027 年 4 月起提交更新的 iOS/iPadOS App<br>**动作：** 分别核验工程最低部署目标、第三方 SDK、设备覆盖与回归矩阵；不要把月份节点写成具体日期。 | [提交 App Store](https://developer.apple.com/app-store/submitting/)<br>`2026-12-09` | [政策专题](../../apple-app-store/pre-submission/sdk-and-os-requirements.zh-CN.md) |
| Apple | 技术 / SDK | **Apple iOS/iPadOS 27 SDK+（及其他平台 27 SDK+）提交要求** | 向 App Store Connect 提交 iOS、iPadOS、tvOS、visionOS 或 watchOS 构建的团队<br>**动作：** 将构建流水线、Xcode 版本、最低系统目标和截图资产纳入 2027 年 4 月窗口的发布排期；具体日尚未公开。 | [提交 App Store](https://developer.apple.com/app-store/submitting/)<br>`2026-12-09` | [政策专题](../../apple-app-store/pre-submission/sdk-and-os-requirements.zh-CN.md) |
| Google Play | 截图 / 资产 | **Google Play 游戏需提交 1 张手机 + 至少 3 张折叠屏截图** | 新游戏或更新游戏商店详情、且需要展示主要方向体验的游戏团队<br>**动作：** 按主要方向准备 1 张手机与至少 3 张折叠屏截图，并把截图资产复核纳入游戏商店详情发布门禁。 | [大屏与折叠屏游戏质量](https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play)<br>`2026-12-09` | [政策专题](../../google-play/games-foldables-and-large-screens/games-foldables-and-large-screens.zh-CN.md) · [实战手册](../field-playbooks/google-play-adaptive-foldables-api37-playbook.zh-CN.md) |
| Google Play | 截图 / 资产 | **Google Play 普通应用提交 2 张标准手机 + 3 张折叠屏截图** | 普通 Android 应用的新应用与更新的商店详情资产<br>**动作：** 建立至少 2 张标准手机与 3 张折叠屏截图的资产清单，并验证截图展示的是同一核心体验；月份已公告但具体日待定。 | [Google Play 自适应质量标准](https://developer.android.com/blog/posts/google-play-adaptive-quality-standards)<br>`2026-12-09` | [政策专题](../../google-play/games-foldables-and-large-screens/games-foldables-and-large-screens.zh-CN.md) · [实战手册](../field-playbooks/google-play-adaptive-foldables-api37-playbook.zh-CN.md) |
| Google Play | 技术 / SDK | **Google Play 普通应用折叠屏自适应质量 Tier 3** | 普通 Android 应用的新应用与更新提交，尤其是分发到折叠屏设备的应用<br>**动作：** 按普通应用质量轨道做折叠/展开、连续性、可调整大小和大屏体验验证；这是官方博客预告，具体日待定且尚未进入正式截止日期总表。 | [Google Play 自适应质量标准](https://developer.android.com/blog/posts/google-play-adaptive-quality-standards)<br>`2026-12-09` | [政策专题](../../google-play/games-foldables-and-large-screens/games-foldables-and-large-screens.zh-CN.md) · [实战手册](../field-playbooks/google-play-adaptive-foldables-api37-playbook.zh-CN.md) |
| Google Play | 技术 / SDK | **Google Play Zero-Tap Sign-In（Restore Credentials）设备迁移** | 符合资格的登录类应用；游戏、永久私有应用和企业设备管理应用例外<br>**动作：** 评估 Restore Credentials 与 Block Store 迁移，记录例外与受监管应用提前豁免申请。 | [应用质量与外形规格](https://support.google.com/googleplay/android-developer/answer/17492799?hl=en)<br>`2026-12-09` | [政策专题](../../google-play/app-quality-and-form-factor-guidelines/app-quality-and-form-factor-guidelines.zh-CN.md) |

### 📅 2027-06

| 平台 | 分类 | 独立排期事项 | 适用对象与动作 | 官源与核验日 | 政策专题与实战手册 |
| --- | --- | --- | --- | --- | --- |
| Google Play | 问卷 / 声明 | **Google Play ACCESS_LOCAL_NETWORK 声明提示窗口** | 预计进入 Local Network 声明流程、但尚未到 2027-08-25 执行日的应用<br>**动作：** 准备必要性说明、系统设备选择器替代方案与 Console 证据，保持月份精度不虚构具体日。 | [权限要求](https://support.google.com/googleplay/android-developer/answer/16935362?hl=en)<br>`2026-12-09` | [政策专题](../../google-play/sensitive-permissions/sensitive-permissions.zh-CN.md) |

### 📅 2027-08

| 平台 | 分类 | 独立排期事项 | 适用对象与动作 | 官源与核验日 | 政策专题与实战手册 |
| --- | --- | --- | --- | --- | --- |
| Google Play | 技术 / SDK | **Google Play 游戏大屏与折叠屏 Tier 3（Ready）基线** | 新游戏与更新游戏，尤其是需要达到大屏和折叠屏 Ready 质量基线的团队<br>**动作：** 分离游戏质量等级、商店截图和技术兼容性证据，提前安排 Tier 3 预检；该节点只公布月份。 | [大屏与折叠屏游戏质量](https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play)<br>`2026-12-09` | [政策专题](../../google-play/games-foldables-and-large-screens/games-foldables-and-large-screens.zh-CN.md) · [实战手册](../field-playbooks/google-play-adaptive-foldables-api37-playbook.zh-CN.md) |
| Google Play | 技术 / SDK | **Google Play 普通应用 Target API 37（Android 17）** | 普通 Android 应用的新应用与更新提交，尤其是受 Android 17 可调整大小与方向限制影响的应用<br>**动作：** 把 targetSdk、方向策略、折叠/展开连续性和大屏回归纳入工程与发布评审；官方只公布 2027 年 8 月窗口。 | [Google Play 自适应质量标准](https://developer.android.com/blog/posts/google-play-adaptive-quality-standards)<br>`2026-12-09` | [政策专题](../../google-play/target-api/target-api-level.zh-CN.md) · [实战手册](../field-playbooks/google-play-adaptive-foldables-api37-playbook.zh-CN.md) |


## 3. 待定窗口与触发型观察清单（`precision: window`，不占月历格、不设倒计时）

以下事项只有季节窗口、待公布时间或外部通知/交易触发条件；它们不填入任何月份或日期，也不生成倒计时。

| 待定窗口 / 触发条件 | 平台 | 分类 | 独立观察事项 | 适用对象与动作 | 官源与核验日 | 政策专题与实战手册 |
| --- | --- | --- | --- | --- | --- | --- |
| **即将推出 · 日期待官方公布** | Apple | 技术 / SDK | **Apple 印度尼西亚与阿联酋账户年龄保障观察** | 印度尼西亚和阿联酋 Apple Accounts；账户设置和儿童、青少年、成人相关功能因地区不同。<br>**动作：** 追踪两个地区的正式支持页、账号范围及可用 API；收到实际日期、范围或条件后再升级相应节点，不先造日期。 | [Apple 新闻（2026-12-23）](https://developer.apple.com/news/age-assurance-frameworks-and-updates) · [Apple 年龄保障支持页](https://developer.apple.com/support/age-assurance/)<br>`2026-12-26` | [政策专题](../../regions/us/state-age-assurance-and-apis.zh-CN.md) |
| **2027 年初** | Apple | 技术 / SDK | **Apple On-Demand Resources 新应用上传限制观察** | 新应用或不再使用 ODR 的现有应用，需评估 Background Assets 迁移<br>**动作：** 核对 App Store Connect Release Notes，评估迁移到 Background Assets；官方只给出年初窗口。 | [App Store Connect 发布说明](https://developer.apple.com/help/app-store-connect/release-notes/)<br>`2026-12-09` | [政策专题](../../apple-app-store/pre-submission/sdk-and-os-requirements.zh-CN.md) |
| **暂缓 · 待规则制定及 Apple 新通知** | Apple | 技术 / SDK | **Apple 阿拉巴马州年龄保障方案暂缓观察** | 阿拉巴马州分发 App；Apple 说明州法 HB161 日期与平台方案暂缓为两件事。<br>**动作：** 跟进州规则制定及 Apple 方案新通知；由法务独立核实法定义务，不将法律日期填作 Apple 方案上线日期。 | [Apple 新闻（2026-12-23）](https://developer.apple.com/news/age-assurance-frameworks-and-updates) · [Apple 年龄保障支持页](https://developer.apple.com/support/age-assurance/)<br>`2026-12-26` | [政策专题](../../regions/us/state-age-assurance-and-apis.zh-CN.md) |
| **2027 年夏季** | Google Play | 问卷 / 声明 | **Google Play MANAGE_CONTACTS 声明提示窗口** | 使用联系人写入能力、需准备窄意图与核心必要性说明的应用<br>**动作：** 准备声明提示、核心功能证明与替代 API 评估；季节窗口不占月历格。 | [联系人权限要求](https://support.google.com/googleplay/android-developer/answer/16935362?hl=en)<br>`2026-12-26` | [政策专题](../../google-play/contacts-location-permissions/contacts-location-permissions.zh-CN.md) |
| **待公布** | Google Play | 技术 / SDK | **Google Play 自适应质量 Tier 2 / Tier 1 分阶段 rollout** | 希望提前准备更高自适应质量等级的普通应用与游戏团队<br>**动作：** 按官方博客持续监控 Tier 2 / Tier 1 口径；未公布强制日期，不设置人为倒计时。 | [Google Play 自适应质量标准](https://developer.android.com/blog/posts/google-play-adaptive-quality-standards)<br>`2026-12-09` | [政策专题](../../google-play/games-foldables-and-large-screens/games-foldables-and-large-screens.zh-CN.md) |
| **按通知 / 首笔日本交易触发** | Google Play | 税务 / 计费 | **Google Payments Center 日本分期销售法补充实体与法律史声明** | 收到账号通知或产生首笔日本收入的新卖家<br>**动作：** 按通知或首笔日本交易触发核对实体信息与法律历史；与 PSA 预付币规则分开记录。 | [日本分期销售法信息](https://support.google.com/paymentscenter/answer/17595997?hl=en)<br>`2026-12-09` | [政策专题](../../regions/japan/app-marketplace-release.zh-CN.md) |


## 4. 近期已过日期节点复盘

以下节点不再计入 upcoming 倒计时；若日精度卡的日期早于新的 `snapshot_date`，渲染器会自动将其移动到本节。

<details>
<summary>展开查看近期已过日期节点</summary>

| 日期 | 平台 | 复盘节点 | 适用对象与收尾动作 | 政策专题与实战手册 |
| --- | --- | --- | --- | --- |
| `2026-12-03` | Apple | **Apple 五个店面的一次性 App 与 IAP 价格自动均衡复盘** | 在博茨瓦纳、哥伦比亚、埃及、卢旺达或土耳其等店面销售一次性 App 或 IAP 的团队<br>**收尾：** 复核 Pricing and Availability 中的实际价格、基准店面和例外设置；自动续期订阅与手动定价不纳入本卡。 | [政策专题](../../apple-app-store/payments/tax-and-price-updates.zh-CN.md) |

</details>

## 5. 日历治理红线与官方总表直达

- `month` → `day` 必须原地升级：保留唯一 `event_id`，填入官方日期，并在 `history` 追加变更；严禁复制卡片或生成假倒计时。
- `public-official` 表示公开官方页面说明准确日期、月份或待定条件；`official-blog-preview` 表示官方博客预告，仍需与正式截止日期总表分开；`window` 表示季节、待定或触发型观察节点。
- Google Play：[官方截止日期总表](https://support.google.com/googleplay/android-developer/table/12921780?hl=en) · [Android Developers Blog](https://developer.android.com/blog)
- Apple：[提交 App Store](https://developer.apple.com/app-store/submitting/) · [Upcoming Requirements](https://developer.apple.com/support/upcoming-requirements/) · [Developer News](https://developer.apple.com/news/)
