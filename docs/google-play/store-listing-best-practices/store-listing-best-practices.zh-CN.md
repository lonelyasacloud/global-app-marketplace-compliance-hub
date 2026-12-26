---
id: google-play.store-listing-best-practices
platform: google-play
language: zh-CN
authority: operational
status: current
kb_checked_at: 2026-12-06
snapshot_checked_at: 2026-10-24
review_due: 2027-03-06
effective_date: current listing guidance; metadata policy is normative; no 2027-01-27
regions: [global]
topics: [store-listing, metadata, screenshots, preview-video, best-practices]
source_url: https://support.google.com/googleplay/android-developer/answer/13393723?hl=en
source_url_zh: https://support.google.com/googleplay/android-developer/answer/13393723?hl=zh-Hans
coverage_status: detailed-summary
risk: medium
owner: platform-google
---

# Google Play 商店详情与素材最佳实践

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](store-listing-best-practices.en-US.md) · 📍 **导航：** [Google Play 专题地图](../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `operational`（官方操作指南） · **状态：** `current` · **仓库更新 / Hub updated：** `2026-12-06` · **快照核对 / Snapshot checked：** `2026-10-24` · **下次复核：** `2027-03-06` · **生效日：** `current listing guidance; metadata policy is normative; no 2027-01-27` · **官方入口：** [主来源](https://support.google.com/googleplay/android-developer/answer/13393723?hl=en) · [中文官方页](https://support.google.com/googleplay/android-developer/answer/13393723?hl=zh-Hans)
> 本页基于历史快照导入；**仓库更新 / Hub updated** 不等于整页实时官方页面重核。 发布决策前请重新核对实时官方原文。
<!-- kb-alert-end -->

若想先完成从商店详情到审核访问、测试与拒审修复的整体上架核对，见[上架准备与发布最佳实践](../app-publishing-readiness/app-publishing-readiness.zh-CN.md)。本页详解商店文案、图片/视频素材和不同设备规格。

**核对日期：2026-10-24。** 本专题依据 Google Play 的商店详情最佳实践及“展示应用的预览素材”帮助页整理。前者给出内容与政策要求，但明确不是全部政策的穷尽清单；后者把图标、短说明、主宣传图、截图和视频分成强制要求与推荐做法。素材规格会随设备类型和 Play 界面变化，发布前应复查官方页面。

2026-10-24 重新打开[预览素材帮助页](https://support.google.com/googleplay/android-developer/answer/9866151?hl=en)：素材上传后也会显示在测试轨道中；开发者可在 Store settings 关闭 “External marketing” 以限制 Google 自有服务上的推广。强制要求不合规可能导致应用移除或暂停；“强烈建议”项主要影响素材展示/推荐机会，不会因此直接改变商店详情页本身。提交素材同时授予 Google 在《开发者分发协议》第 6 节约定范围内使用素材作推广的许可，上传前需确认具备授予该许可的权利。

## 详情页文案：真实、简洁、可验证

- **标题**最多 30 个字符，应独特、可识别并准确描述应用。标题、开发者名称和图标不能暗示不存在的授权、关联或官方身份。
- **简短说明**最多 80 个字符，概括核心用途与主要价值；完整说明最多 4,000 个字符。不要在完整说明重复简短说明，也不要用关键词清单、无关词块、过度重复、含糊格式或无法兑现的功能承诺。
- 描述应优先讲清应用实际功能和独特价值。引用评价或背书时要有明确来源；不得放匿名、无归属的用户证言，也不得比较或声称“最佳”“排名第一”等未经支持的结论。
- 标题、说明、图像和视频不得宣传价格、折扣、限时优惠、排名、奖项或下载量；不要用全大写、无意义表情符号和重复特殊字符操纵注意力。所有本地化版本也必须符合 Metadata 等政策，并准确反映当地用户实际获得的功能。
- 商店详情需面向一般受众保持适当。若图形或文案会吸引儿童，目标受众申报必须与素材相符；不能以低内容分级替代 Families、隐私或年龄门槛义务。

## 预览素材：必需项与推荐做法

官方素材页区分发布所需的**强制规格**和影响推荐/展示机会的**建议规范**。违反强制规格可能导致素材被移除或应用被暂停；不遵循建议项通常不会直接移除详情页，但可能影响素材展示或推荐资格。

| 素材 | 关键规格/强制项 | 推荐与政策边界 |
| --- | --- | --- |
| 应用图标 | 32 位 PNG、带 alpha；512 × 512 px；最大 1,024 KB。 | 不加排名、价格、Play 类别徽章或误导用户的符号；遵守 Android/Play 图标规范。 |
| 简短说明 | 必填；最多 80 个字符。 | 用日常语言准确表达核心用途；避免关键词堆砌、重复、价格/促销、奖项/排名、下载/安装 CTA、无关符号和时效性口号；按市场本地化。 |
| 主宣传图 | 必填；JPEG 或 24 位 PNG（无 alpha）；1,024 × 500 px。 | 核心视觉置中并避开裁切区域；不要堆小字、复制图标造成重复、使用未经许可的商标/角色、商店徽章或价格/排名内容；适配市场语言并提供简洁替代文本。 |
| 截图 | 通常至少 2 张；JPEG 或 24 位 PNG，边长 320–3,840 px，最长边不超过最短边的 2 倍；每类设备最多 8 张。 | 展示真实应用体验，不拼接成用户无法验证的画面；标语只在确有必要时使用，且不超过画面 20%；不得加“立即下载”等 CTA、奖项/排名/价格宣传；提供替代文本并为支持的语言准备本地化素材。大屏、Wear OS、Android TV、Automotive、XR 另有设备专属数量、比例和分辨率。 |
| 预览视频 | 非必需，但强烈推荐；游戏在部分 Play 展示位需要。使用 YouTube 视频链接。 | 公开视频或不公开视频均可，但不能设为私人、限制年龄或禁止嵌入；关闭广告；前 10 秒展示真实体验，建议至少 80% 画面代表实际使用；添加字幕并本地化。不要使用排名、折扣或行动号召。XR 视频另有格式与投放位置要求。 |

详情图片会出现在不同 Play 页面和设备外形中，素材可能被裁切或并排展示。应在手机、平板/Chromebook、TV、车载、Wear OS 及 XR 的实际支持范围内分别检查，而不是只看手机预览。Google 可能依据《开发者分发协议》中的宣传许可使用已提交素材；上传前应确保有权授予该许可。

## 关联政策和子页面

| 直接子页面/资源 | 与本页的关系 | 核对状态 |
| --- | --- | --- |
| [Manage your store listings 帮助主题目录](https://support.google.com/googleplay/android-developer/topic/3450987) | 商店详情/发现设置的父级目录，列出分类标签、内容分级、预览素材、自定义详情页、本最佳实践页、受众/应用内容设置和 Play Shorts 共 7 个目标。 | 目录页与 7 个目标均已打开或与已有正文审计交叉核对；各目标后代仍未全部闭合。 |
| [Metadata 政策](https://support.google.com/googleplay/android-developer/answer/9898842) | 标题、图标、说明、截图等元数据的正式政策；明确禁止误导、垃圾关键词、匿名证言和排名/价格暗示。 | 正文已打开并摘要；与本页最佳实践交叉核对。 |
| [展示应用的预览素材](https://support.google.com/googleplay/android-developer/answer/9866151) | 图标、简短说明、主宣传图、各设备截图和预览视频的规格、必需项与建议项。 | 正文已打开并按素材类型摘要；设备尺寸和推荐资格应以实时帮助页为准。 |
| [分类与标签](https://support.google.com/googleplay/android-developer/answer/9859673) | 类别应准确匹配主要用途；最多选 5 个标签，且应让不了解应用的人也能从详情页或首次体验看出其相关性。不要用相似类别/标签吸引并不匹配的受众；仅在内容或功能显著变化时重新评估。页面还提供无障碍标签和 Console 操作步骤。 | 正文已打开；关键相关性、5 标签上限、显著变更复核和无障碍标签已记入；不复制所有类别枚举/操作截图。 |
| [自定义商店详情页](https://support.google.com/googleplay/android-developer/answer/9867158) | 可针对地区、关键词、广告流量或用户分群创建最多 50 个不同详情页；自定义页不自动翻译，联系信息、隐私政策和应用类别在不同变体间共用。每个变体仍须准确并符合所有元数据政策。 | 2026-10-23 重开英文正文，10 个正文目标均已尝试；细节与下方的[自定义受众专题](../custom-audiences-and-grouping-api/custom-audiences-and-grouping-api.zh-CN.md)交叉链接。 |
| [受众群体与应用内容设置](https://support.google.com/googleplay/android-developer/answer/9867159) | 目标年龄、受众内容与详情页的视觉吸引力要一致；儿童受众触发 Families 等额外义务。 | 正文已打开；政策义务另见[年龄限制与儿童安全专题](../age-restricted-child-safety/age-restricted-child-safety.zh-CN.md)。 |
| [内容分级要求](https://support.google.com/googleplay/android-developer/answer/9859655)（[双语专题](../content-ratings/content-ratings.zh-CN.md)） | 分级问卷、应用内容和广告展示需要一致；分级不替代年龄门槛。 | 逐页要点见内容分级专题；目标受众、儿童广告和当地评级由各自来源补充。 |
| [应用推广](https://support.google.com/googleplay/android-developer/answer/9899004) 与[评分、评价和安装量](https://support.google.com/googleplay/android-developer/answer/9898684)（[双语专题](../user-ratings-reviews-installs/user-ratings-reviews-installs.zh-CN.md)） | 详情页之外的促销不得欺骗/胁迫用户；不得奖励好评或操纵安装、评价及排名。 | 应用推广见广告与推广专题；评分政策现有逐页双语整理，应以官方当前原文为准。 |
| [欺骗行为](https://support.google.com/googleplay/android-developer/answer/17006354) 与[冒充](https://support.google.com/googleplay/android-developer/answer/9888374) | 覆盖虚假功能、错误分类、冒称官方或暗示未授权关联等风险。 | 两项正文已打开并作入口级摘要；与本页的误导性素材规则对应。 |
| [知识产权 Help 目录](https://support.google.com/googleplay/android-developer/topic/9876963) → [知识产权政策正文](https://support.google.com/googleplay/android-developer/answer/9888072?hl=en) | 本页在图标、截图及品牌素材处引导开发者核对知识产权和冒充规则。正式政策覆盖版权、商标、专利、商业秘密及其他专有权利，并禁止鼓励/诱导侵权；第三方商店素材须有足够授权。 | 目录页与政策正文本轮均已打开；正文的版权、假冒商品、商标和预先通知路径见[知识产权双语专题](../intellectual-property/intellectual-property.zh-CN.md)。目录页的 YouTube 政策视频 `x_kJ8Ye107k` 本轮抓取失败。 |
| [Real-Money Gambling, Games, and Contests](https://play.google.com/about/restricted-content/gambling/)（现行帮助页：[answer/9877032](https://support.google.com/googleplay/android-developer/answer/9877032?hl=en)） | 本页把网络博彩列为受限内容示例；这不是一般商店文案条款，只有实际提供博彩相关产品/服务时才须判断该专门政策。 | 本页所链接的旧入口本轮经过重定向后被访问校验拦截；现行政策正文此前已完整打开，并逐项尝试 53 个直接目标，详见[真钱博彩专题](../real-money-gambling/real-money-gambling.zh-CN.md)。 |
| [Google Play 政策中心](https://play.google.com/developer-content-policy/) 与[开发者分发协议第 6 节](../developer-distribution-agreement/developer-distribution-agreement.zh-CN.md) | 前者是适用政策入口；后者规定品牌素材与 Google 宣传使用相关的合同权利。 | 两项已有独立专题/总览；本页不替代协议原文。 |
| [Store Listing and Promotion 政策主题](https://support.google.com/googleplay/android-developer/topic/9877064) 与其 [YouTube 视频](https://www.youtube.com/watch?v=DgZWhWBfsXc) | 政策主题页索引 App Promotion、Metadata、Ratings/Reviews/Installs、Content Ratings 和 News/Magazines；视频仅作培训。 | 主题页已打开；视频 URL 已提取但自动读取失败。各政策链接见政策链接图（快照：`google-play-policy-link-graph.md`，未导入本仓库）。 |
| [Play Academy：创建商店详情](https://playacademy.exceedlms.com/student/activity/7240)、[符合商店详情政策](https://playacademy.exceedlms.com/student/activity/7239)、[撰写应用说明](https://playacademy.exceedlms.com/student/path/4916/activity/718278)、[Store Listing Certificate](https://playacademy.withgoogle.com/certificate) | 培训素材讲解详情页要素、常见违规、文案、用户获取和实验；不是独立政策条款。 | 本轮重开：创建课程为 7 分钟初级课程；说明课程为 25 分钟初级课程，页面列出内容构思、常见政策错误与文案策略；Certificate 页面称培训/考试已更新以涵盖 Play Console 增长工具，考试为 5 小时且不能暂停或返回前题。课程学习正文需登录；“符合政策”课程本轮仍 Cache miss。 |
| 本页的[帮助社区](https://support.google.com/googleplay/android-developer/community?help_center_link=CLu-sQYSJUJlc3QgcHJhY3RpY2VzIGZvciB5b3VyIHN0b3JlIGxpc3Rpbmc&hl=en) 与[联系支持](https://support.google.com/googleplay/android-developer/gethelp) | 提供求助入口，不是政策正文，也不改变审核要求。 | 社区目标本轮 Cache miss；联系支持重定向到需登录的 Play Console 帮助与支持页，未提交请求。 |

### 预览素材子页的进一步链接

下面这些链接来自上表的“展示应用的预览素材”页面，是该页面下一层的实现资料。它们帮助落实图片授权、格式、设备预览及视频播放要求；其中 Play Console 操作和 YouTube 视频设置必须由账号所有者确认。

| 子页链接 | 内容及关系 | 核对状态 |
| --- | --- | --- |
| [开放/封闭/内部测试轨道](https://support.google.com/googleplay/android-developer/answer/9845334) | 预览素材会显示在测试轨道；介绍轨道作用和测试分发。 | 正文已打开；其测试组、国家分发和发布后代未全部展开。 |
| Play Console [Store settings](https://play.google.com/console/developers/app/store-settings) 与 [Main store listing](https://play.google.com/console/developers/app/main-store-listing) | 上传素材的位置、外部营销展示开关。 | 目标会跳转到账号登录，当前配置不可公开核实。 |
| [Google Play icon design specifications](https://developer.android.com/distribute/google-play/resources/icon-design-specifications) 与[自适应应用质量指南](https://developer.android.com/docs/quality-guidelines/adaptive-app-quality) | 图标品牌/技术规格；大屏设备布局与适配质量。 | 两个目标页已打开；完整技术指南不属于 Play 政策条款。 |
| [Android for Cars 概览](https://developer.android.com/training/cars) 与 [Automotive OS 模拟器](https://developer.android.com/training/cars/testing/emulator) | 车载外形适配和生成通用模拟器截图的方法。 | 页面已打开；只保留素材核对关系，车载技术文档更深的示例未归档。 |
| YouTube [180°/360° 视频](https://support.google.com/youtube/answer/6178631)、[3D 视频](https://support.google.com/youtube/answer/7278886) 与 [Unity Movie Recorder](https://docs.unity3d.com/Packages/com.unity.recorder@2.4/manual/RecorderMovie.html) | Android XR 空间视频可使用的格式与制作工具。 | 页面已打开；视频制作文档的下级链接未按 Play 政策继续递归。 |
| YouTube [关闭视频广告](https://support.google.com/youtube/answer/6332943)、[隐私设置](https://support.google.com/youtube/answer/157177) 和[允许嵌入](https://support.google.com/youtube/answer/6301625) | 预览视频需关闭广告、设为公开/不公开而非私人，并允许嵌入 Play。 | 三个帮助页正文已打开并与上传要求对应；YouTube 帮助中心的其他设置链接未穷尽。 |

## 发布前检查

1. 按标题、短说明、完整说明、开发者身份、图标、截图、宣传图和视频逐项对照已发布版本的实际功能。
2. 运行字符数与文件规格检查；检查语言版本一致、设备裁切安全区、内容授权和替代文本。
3. 搜索“免费、折扣、第一、最佳、官方、下载”等容易形成促销/误导的文案，并检查图像中的徽章、品牌标志和隐含背书。
4. 比对目标受众、内容分级、儿童吸引力、广告与素材风格；存在儿童受众时同时完成 Families 和数据保护义务。
5. 在大屏、Wear OS、TV、车载和 XR 等实际分发外形中预览素材；这些展示/规格规则可能因页面更新而变动。

本页是双语改写摘要，不是逐字全文。受众、内容分级、许可及账号专属上传项仍须按官方当前页面和 Play Console 核对。

<!-- kb-audit-start -->
<details>
<summary>📋 查看来源快照、批次说明与附加元数据（点击展开）</summary>

> **导入说明（Google batch 7）。** 正文来自已经分开的 2026-10-24 Google Play 知识库快照（`play.store-listing-best-practices`，核对日 2026-10-24）的改写摘要，不是官方页面的逐字副本。英文官方页面是效力来源。`snapshot_checked_at` 记录快照源文件的核对日；`kb_checked_at` 表示仓库更新 / Hub updated，不代表本次完成整页线上重核；本次导入没有重新打开线上官方页面。文中“本知识库”“本库”“本地专题”等说法描述的是该快照库的覆盖范围，不是本仓库已经导入的页面。指向本仓库没有收录的专题、链接图、台账或 CSV 的相对链接改为文字提及。指向 Google batch 1–6 或本批十二个专题的相对链接改为本仓库文件。核对日 2026-10-24。英文文件使用 `hl=en`。中文源文件把最佳实践文章、元数据、预览素材、类别、自定义详情、目标受众、商店详情主题、测试轨道和若干 YouTube 页面记为 `hl=zh-CN`。正文记录的是重新打开英文预览素材页。快照没有记录对这些 `hl=zh-CN` 路由的逐行核对，也没有记录主最佳实践页 `hl=zh-CN` 抓取失败。本仓库中文正文是编辑改写。自定义详情于 2026-10-23 以英文重新打开。知识产权目录上的一条 YouTube 政策视频抓取失败。本页没有记录 2027-01-27。元数据政策是 `normative`。强制素材规格是 operational 要求；缺少它们可能导致移除或暂停。“强烈建议”和设备格式说明是 implementation note，本身不会因此移除详情页。上传素材即授予开发者分发协议中的宣传许可。本页不是全部政策的穷尽清单。

**附加快照与子链接元数据：**

- `snapshot_id`: play.store-listing-best-practices
- `snapshot_package`: GooglePlay-KnowledgeBase-2026-10-24-review.zip
- `source_url_metadata`: [https://support.google.com/googleplay/android-developer/answer/9898842?hl=en](https://support.google.com/googleplay/android-developer/answer/9898842?hl=en)
- `source_url_preview_assets`: [https://support.google.com/googleplay/android-developer/answer/9866151?hl=en](https://support.google.com/googleplay/android-developer/answer/9866151?hl=en)
- `source_url_categories`: [https://support.google.com/googleplay/android-developer/answer/9859673?hl=en](https://support.google.com/googleplay/android-developer/answer/9859673?hl=en)
- `source_url_custom_listings`: [https://support.google.com/googleplay/android-developer/answer/9867158?hl=en](https://support.google.com/googleplay/android-developer/answer/9867158?hl=en)
- `source_url_custom_audiences`: [https://support.google.com/googleplay/android-developer/answer/15854918?hl=en](https://support.google.com/googleplay/android-developer/answer/15854918?hl=en)
- `source_url_grouping_api`: [https://support.google.com/googleplay/android-developer/answer/14840298?hl=en](https://support.google.com/googleplay/android-developer/answer/14840298?hl=en)
- `source_url_grouping_integration`: [https://support.google.com/googleplay/android-developer/answer/15239759?hl=en](https://support.google.com/googleplay/android-developer/answer/15239759?hl=en)
- `source_url_premium_growth_tools`: [https://google.play/business/guides/premium-growth-tools/](https://google.play/business/guides/premium-growth-tools/)
- `source_url_promotional_content`: [https://google.play/business/programs/promotionalcontent/](https://google.play/business/programs/promotionalcontent/)
- `source_url_target_audience`: [https://support.google.com/googleplay/android-developer/answer/9867159?hl=en](https://support.google.com/googleplay/android-developer/answer/9867159?hl=en)
- `source_url_store_listing_policy_topic`: [https://support.google.com/googleplay/android-developer/topic/9877064?hl=en](https://support.google.com/googleplay/android-developer/topic/9877064?hl=en)
- `source_url_test_tracks`: [https://support.google.com/googleplay/android-developer/answer/9845334?hl=en](https://support.google.com/googleplay/android-developer/answer/9845334?hl=en)
- `source_url_icon_specifications`: [https://developer.android.com/distribute/google-play/resources/icon-design-specifications?hl=en](https://developer.android.com/distribute/google-play/resources/icon-design-specifications?hl=en)
- `source_url_adaptive_quality`: [https://developer.android.com/docs/quality-guidelines/adaptive-app-quality?hl=en](https://developer.android.com/docs/quality-guidelines/adaptive-app-quality?hl=en)
- `source_url_automotive`: [https://developer.android.com/training/cars?hl=en](https://developer.android.com/training/cars?hl=en)
- `source_url_automotive_emulator`: [https://developer.android.com/training/cars/testing/emulator?hl=en](https://developer.android.com/training/cars/testing/emulator?hl=en)
- `source_url_youtube_spatial_360`: [https://support.google.com/youtube/answer/6178631?hl=en](https://support.google.com/youtube/answer/6178631?hl=en)
- `source_url_youtube_3d`: [https://support.google.com/youtube/answer/7278886?hl=en](https://support.google.com/youtube/answer/7278886?hl=en)
- `source_url_unity_movie_recorder`: [https://docs.unity3d.com/Packages/com.unity.recorder@2.4/manual/RecorderMovie.html](https://docs.unity3d.com/Packages/com.unity.recorder@2.4/manual/RecorderMovie.html)
- `source_url_youtube_disable_ads`: [https://support.google.com/youtube/answer/6332943?hl=en](https://support.google.com/youtube/answer/6332943?hl=en)
- `source_url_youtube_privacy`: [https://support.google.com/youtube/answer/157177?hl=en](https://support.google.com/youtube/answer/157177?hl=en)
- `source_url_youtube_embed`: [https://support.google.com/youtube/answer/6301625?hl=en](https://support.google.com/youtube/answer/6301625?hl=en)
- `source_url_metadata_zh`: [https://support.google.com/googleplay/android-developer/answer/9898842?hl=zh-CN](https://support.google.com/googleplay/android-developer/answer/9898842?hl=zh-CN)
- `source_url_preview_assets_zh`: [https://support.google.com/googleplay/android-developer/answer/9866151?hl=zh-CN](https://support.google.com/googleplay/android-developer/answer/9866151?hl=zh-CN)
- `source_url_categories_zh`: [https://support.google.com/googleplay/android-developer/answer/9859673?hl=zh-CN](https://support.google.com/googleplay/android-developer/answer/9859673?hl=zh-CN)
- `source_url_custom_listings_zh`: [https://support.google.com/googleplay/android-developer/answer/9867158?hl=zh-CN](https://support.google.com/googleplay/android-developer/answer/9867158?hl=zh-CN)
- `source_url_target_audience_zh`: [https://support.google.com/googleplay/android-developer/answer/9867159?hl=zh-CN](https://support.google.com/googleplay/android-developer/answer/9867159?hl=zh-CN)
- `source_url_store_listing_policy_topic_zh`: [https://support.google.com/googleplay/android-developer/topic/9877064?hl=zh-CN](https://support.google.com/googleplay/android-developer/topic/9877064?hl=zh-CN)
- `source_url_test_tracks_zh`: [https://support.google.com/googleplay/android-developer/answer/9845334?hl=zh-CN](https://support.google.com/googleplay/android-developer/answer/9845334?hl=zh-CN)
- `source_url_icon_specifications_zh`: [https://developer.android.com/distribute/google-play/resources/icon-design-specifications?hl=zh-cn](https://developer.android.com/distribute/google-play/resources/icon-design-specifications?hl=zh-cn)
- `source_url_adaptive_quality_zh`: [https://developer.android.com/docs/quality-guidelines/adaptive-app-quality?hl=zh-cn](https://developer.android.com/docs/quality-guidelines/adaptive-app-quality?hl=zh-cn)
- `source_url_automotive_zh`: [https://developer.android.com/training/cars?hl=zh-cn](https://developer.android.com/training/cars?hl=zh-cn)
- `source_url_automotive_emulator_zh`: [https://developer.android.com/training/cars/testing/emulator?hl=zh-cn](https://developer.android.com/training/cars/testing/emulator?hl=zh-cn)
- `source_url_youtube_spatial_360_zh`: [https://support.google.com/youtube/answer/6178631?hl=zh-CN](https://support.google.com/youtube/answer/6178631?hl=zh-CN)
- `source_url_youtube_3d_zh`: [https://support.google.com/youtube/answer/7278886?hl=zh-CN](https://support.google.com/youtube/answer/7278886?hl=zh-CN)
- `source_url_youtube_disable_ads_zh`: [https://support.google.com/youtube/answer/6332943?hl=zh-CN](https://support.google.com/youtube/answer/6332943?hl=zh-CN)
- `source_url_youtube_privacy_zh`: [https://support.google.com/youtube/answer/157177?hl=zh-CN](https://support.google.com/youtube/answer/157177?hl=zh-CN)
- `source_url_youtube_embed_zh`: [https://support.google.com/youtube/answer/6301625?hl=zh-CN](https://support.google.com/youtube/answer/6301625?hl=zh-CN)

> **日期轨道说明。** `snapshot_checked_at` 为导入快照核对日 `2026-10-24`；`kb_checked_at` 为仓库更新 / Hub updated 日期，不表示本次完成整页线上重核；本页未记录 `live_checked_at`，因为本次导入没有重新打开线上官方页面。

</details>
<!-- kb-audit-end -->
