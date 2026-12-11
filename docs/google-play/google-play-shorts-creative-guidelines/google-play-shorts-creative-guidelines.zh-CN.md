---
id: google-play.google-play-shorts-creative-guidelines
platform: google-play
language: zh-CN
authority: operational
status: current
kb_checked_at: 2026-12-06
snapshot_checked_at: 2026-10-24
review_due: 2027-03-06
effective_date: creative and review guidance; built-in captions planned for the end of 2026; manage-guide display was US-only on the review date; no 2027-01-27
regions: [global]
topics: [play-shorts, promotional-content, creative-assets, app-discovery]
source_url: https://support.google.com/googleplay/android-developer/answer/18611720?hl=en
coverage_status: detailed-summary
risk: medium
owner: platform-google
---

# Google Play Shorts 创意素材、内容审核与技术指南

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](google-play-shorts-creative-guidelines.en-US.md) · 📍 **导航：** [Google Play 专题地图](../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `operational`（官方操作指南） · **状态：** `current` · **仓库更新 / Hub updated：** `2026-12-06` · **快照核对 / Snapshot checked：** `2026-10-24` · **下次复核：** `2027-03-06` · **生效日：** `creative and review guidance; built-in captions planned for the end of 2026; manage-guide display was US-only on the review date; no 2027-01-27` · **官方入口：** [主来源](https://support.google.com/googleplay/android-developer/answer/18611720?hl=en)
> 本页基于历史快照导入；**仓库更新 / Hub updated** 不等于整页实时官方页面重核。 发布决策前请重新核对实时官方原文。
<!-- kb-alert-end -->

## 范围与适用性

官方[入门指南](https://support.google.com/googleplay/android-developer/answer/18611720?hl=en)把 Play Shorts 描述为 Google Play 商店中的竖屏、可滑动短视频发现流，首批展示位置包括 Apps Home。它面向两类素材：展示工具/应用真实界面与工作流的功能演示，以及剧集、漫画/网络漫画、有声书或健康音频等内容预览。指南中的安装转化和留存提升是 Google 对产品效果的介绍，不是保证。

这是一项功能专项的创意、内容审核和素材规格指南，不能替代 Developer Program Policy、商店素材要求、内容分级或应用本身的审核。与[审核准备](../app-review-preparation/app-review-preparation.zh-CN.md)、[内容分级](../content-ratings/content-ratings.zh-CN.md)、[商店详情素材](../store-listing-best-practices/store-listing-best-practices.zh-CN.md)及[广告政策](../ads-and-advertising/ads-and-advertising.zh-CN.md)结合使用。

单独的[Play Shorts 管理指南](https://support.google.com/googleplay/android-developer/answer/17165227?hl=en)（不是上方创意指南正文的直接链接）截至 2026-10-23 说明：功能仅向部分合作伙伴开放，当前仅在美国展示；2026 年 6 月起上传/管理流程迁入 Play Console。不要把创意指南当成所有开发者都能提交或全球展示的承诺。

## 创意最佳实践

- **开头迅速展示价值：** 前 3–5 秒给出清楚的视觉/听觉钩子，避免缓慢淡入、静态 Logo 或空白片头。漫画类内容可以从封面开始。
- **兼顾静音观看：** 让旁白、画面和文字/字幕同步；关掉声音后仍能理解核心内容。字幕应易读、停留时间足够。官方称内置字幕计划于 2026 年底推出，且可能遮挡内嵌字幕；这是计划日期，应在提交前核实。
- **节奏清楚：** 文字画面留出阅读时间，转场平顺；轻量的点击提示或缩放可以引导视线，但不要堆叠视觉元素。
- **应用功能演示：** 优先使用可操作的教程、具体功能流程和真实使用情境；展示真实界面，或展示近期主要更新，避免只做无法说明应用用途的通用品牌广告。
- **剧集、网络漫画和漫画：** 以人物、冲突或剧情转折迅速建立上下文；漫画保留原阅读顺序、完整画格和对白可读性，避免画面被边框、页眉页脚或黑边挤小。指南提到剧集可采用 30–90 秒叙事样段，但其技术表把可上传素材上限定为 60 秒；以硬性技术上限为准，不要将 90 秒理解为可提交时长。
- **有声书/健康音频预览：** 使用能代表目录内容的清晰音频，不留静音前奏或突兀截断；配套海报应与音频主题一致、清晰且不失真。
- **真实性与元数据：** 素材应呈现应用内真实可用的界面、流程或目录内容；标题、字幕、剧集描述、警告提示和海报应准确匹配提交素材，不能展示不可实现的功能或误导性结果。

## 内容质量审核的四个方面

| 评估面 | 指南的重点 | 发布前检查 |
| --- | --- | --- |
| 真实、有用、准确 | 让用户看见真实应用流程或目录内容；素材要讲清价值，音频海报与音轨相符，元数据与素材一致。 | 用实际发行版本录制；逐项核对功能、商品、剧集、章节、音轨和警告。 |
| 制作质量 | 至少 720p、清晰稳定、竖屏充分铺满；音频清楚、同步且音量平衡；字幕/文字易读。快速闪烁超过每秒 3 次会被列为不合格问题。Listen 海报使用清晰、不变形的 JPG/PNG；避免圆角边框、竞争商店 Logo。 | 在小屏、静音、低亮度和不同裁切下检查；把 UI 和关键信息留在安全区域。指南正文提到顶部 15%、底部 20%、左右各 10% 的遮挡/裁切区域；所链接的安全区域文件本次无法读取，不能仅凭这些百分比推断全部精确坐标。 |
| 平台安全与完整性 | 所有素材仍须遵守 Google Play 开发者计划政策。指南列出仇恨/骚扰、儿童剥削或危害、极端血腥、鼓励自伤、违法/极端主义、非自愿性内容/严重虐待、虐待动物和未授权知识产权使用等风险。 | 对照[开发者计划政策](../developer-program-policy/developer-program-policy.zh-CN.md)、[不当内容](../inappropriate-content/inappropriate-content.zh-CN.md)、[儿童安全](../age-restricted-child-safety/age-restricted-child-safety.zh-CN.md)及知识产权规则审查画面、台词、音乐和美术。 |
| 发现页适宜性 | Shorts 等首页发现位面向大众用户，标准比单个应用详情页更严格。避免令人震惊/恶心的图像、现实灾难/大规模伤亡/正在发生的军事冲突或选举素材；指南列出加密货币交易、快速发薪日贷款、补偿性约会、真钱赌博等敏感服务不适合首页视频展示。 | 把“应用本身可上架”与“素材适合首页推荐”分开审核；发现页不适宜不自动等同于应用政策违规。 |

对剧情类内容，指南还要求避免色情化或无谓聚焦私密身体部位，尊重明确拒绝；允许服务叙事的有限戏剧冲突，但不应有写实严重伤害、血腥或自伤/非法药物指导。严重脏话、性辱骂和身份群体侮辱不适合大众发现位；偶发轻度口语表达须符合剧情语境。推广素材应避免第三方水印/社媒账号、外部广告或赞助叠层、未经授权的 Google Play Logo、竞品设备/系统以及无法核实的排名或奖项徽章。

## 当前列出的技术规格

| 项目 | 指南列出的要求/建议 | 操作提示 |
| --- | --- | --- |
| 时长 | 必须 10–60 秒；建议 15–45 秒，约 30 秒为参考甜点区间，前 3–5 秒最关键。 | 时长上限优先于剧情示例中的 30–90 秒。 |
| 画幅与分辨率 | 必须竖屏 9:16；最低 720p（720×1280），建议 1080p（1080×1920）。 | 让素材自然铺满屏幕，不加静态页眉/页脚或黑边。 |
| 格式与大小 | MP4、MPG 或 MOV；表格列出单文件最大 1 GB。 | 提交前在 Console 核对最新编码、文件大小与验证错误。 |
| 语言 | 指南当前写明 `en-US`、发布初期仅英语；音频和字幕语言需在 Console 中选择。 | 这是随功能发布状态变化的说明，不应当作长期语言政策。 |
| 文件/品牌约束 | 不使用第三方水印；文件名只用 ASCII 字符。 | 检查视频、音轨、海报、封面和导出文件名。 |

## 直接链接、侧栏与目标状态

英文正文于 2026-10-24 从 Target API 帮助页的未编号链接重新打开；对应 `?hl=zh-CN` 地址此前不可访问，因此中文摘要依据英文正文。正文的 3 个可点击素材目标均已尝试：

| 目标 | 与本指南的关系 | 状态 |
| --- | --- | --- |
| [Safe Zones 文档](https://docs.google.com/document/d/1gPLEQVwEn_PL8pPd5K4u4jxrNFQA79ELAKn-2F6vyzI/edit?resourcekey=0-Bw8Oxm3UBlegUqcCL0R9ww&tab=t.91in98cpanba) | 安全区域示意/细则。 | 2026-10-23 点击返回 Cache miss，内容未知；不根据链接标题补写。 |
| [Play Shorts 3P Pitch 演示文稿](https://docs.google.com/presentation/d/1U6hbvB966tQiurvRTGKJoApTbZ2uGeqbrtxWkMsaVUA/edit?resourcekey=0-oYMruFHsnIawdzbcDOjZvQ&slide=id.g3df62c6cf7e_0_0) | 指南在安全区域段落旁标注“MAKE A COPY”。 | 2026-10-23 点击返回 Cache miss，演示内容未知。 |
| 内嵌图片目标 | 指南中的示意图片。 | 点击返回 Internal Error，工具没有暴露目标 URL；不推测图片内容或地址。 |
| Play Console Help 导航 | 本页显示 30 个编号导航项（含 Help Center 首页和第 30 项 Version codes）；其后另有未编号的本 Shorts 指南链接。编号导航与素材/审核正文分开记录，也不构成本文政策条款。 | 30 个编号项见[审核准备专题](../app-review-preparation/app-review-preparation.zh-CN.md)的清单；Shorts 链接是清单之外的单独目标。当前页面的侧栏后代未逐项重新点击。 |

操作路径、上传语言设置、文件验证与政策摄取状态见[Manage Play Shorts in Play Console](https://support.google.com/googleplay/android-developer/answer/17165227?hl=en)：它把文件处理状态（Processing / Processing failed）与内容/政策审核状态（In review / Rejected / Live / Unpublished）分开；撤下内容可能延迟 2–3 天。该管理页也是精选合作伙伴/美国可用限制的当前来源。账号内实际按钮和应用资格须在有权限的 Play Console 中确认。

## 发布前工作流

1. 先确认账号/应用是否获得 Shorts 功能入口及目标市场可见资格。
2. 选定素材类型，并围绕真实功能或真实内容规划首 3–5 秒。
3. 按大众发现位标准做内容安全、授权、元数据、字幕、音频和安全区域检查。
4. 按 10–60 秒、9:16、分辨率、格式/大小、语言与文件名要求导出。
5. 从 Play Console 直接上传；确认原始文件处理状态和内容摄取/政策审核状态分别通过。
6. 若需要撤下，预留最多 2–3 天传播延迟并跟踪状态。

## 覆盖限制

本专题摘要覆盖了英文 Help 正文、可见技术表、最佳实践和内容审核章节；未读取的安全区域文档、演示文稿和内部图片均保留为未解决项。Play Shorts 的资格、国家范围、语言和 Console 流程会变化；本指南不是通用商店上架要求，也不证明某素材或应用已获批准。所有外部侧栏页面和素材链接的更深后代没有全部递归闭合。

<!-- kb-audit-start -->
<details>
<summary>📋 查看来源快照、批次说明与附加元数据（点击展开）</summary>

> **导入说明（Google batch 8）。** 正文来自已经分开的 2026-10-24 Google Play 知识库快照（`play.google-play-shorts`，核对日 2026-10-24）的改写摘要，不是官方页面的逐字副本。英文官方页面是效力来源。`snapshot_checked_at` 记录快照源文件的核对日；`kb_checked_at` 表示仓库更新 / Hub updated，不代表本次完成整页线上重核；本次导入没有重新打开线上官方页面。文中“本知识库”“本库”“本地专题”等说法描述的是该快照库的覆盖范围，不是本仓库已经导入的页面。指向本仓库没有收录的专题、链接图、台账或 CSV 的相对链接改为文字提及。指向 Google batch 1–7 或本批十三个专题的相对链接改为本仓库文件。核对日 2026-10-24。英文正文从 Target API 帮助页的未编号链接重新打开。`?hl=zh-CN` 无法访问，因此中文是英文正文的编辑改写。该访问失败不是政策变更。安全区域文档和第三方演示文稿在 2026-10-23 返回缓存未命中，内容未知。内置字幕被描述为计划在 2026 年年底提供。该计划不是 2027-01-27。另行打开的管理指南在 2026-10-23 写明访问限于选定合作伙伴，展示当时仅限美国。30–90 秒的叙事说法不覆盖 60 秒上传上限。这是操作层面的创意和审核指导，不替代开发者计划政策、商店详情规则或内容分级，也不是目标 API 要求。证据等级：Operational。

**附加快照与子链接元数据：**

- `snapshot_id`: play.google-play-shorts
- `snapshot_package`: GooglePlay-KnowledgeBase-2026-10-24-review.zip
- `source_url_2`: [https://support.google.com/googleplay/android-developer/answer/17165227?hl=en](https://support.google.com/googleplay/android-developer/answer/17165227?hl=en)

> **日期轨道说明。** `snapshot_checked_at` 为导入快照核对日 `2026-10-24`；`kb_checked_at` 为仓库更新 / Hub updated 日期，不表示本次完成整页线上重核；本页未记录 `live_checked_at`，因为本次导入没有重新打开线上官方页面。

</details>
<!-- kb-audit-end -->
