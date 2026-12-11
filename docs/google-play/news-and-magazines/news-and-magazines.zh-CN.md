---
id: google-play.news-and-magazines
platform: google-play
language: zh-CN
authority: normative
status: current
kb_checked_at: 2026-12-06
snapshot_checked_at: 2026-10-22
review_due: 2027-03-06
effective_date: declaration required since 2025-08-27; that start date has passed; no future effective date
regions: [global]
topics: [news, magazines, declaration, content-freshness, publishing]
source_url: https://support.google.com/googleplay/android-developer/answer/9935326?hl=en
source_url_zh: https://support.google.com/googleplay/android-developer/answer/9935326?hl=zh-Hans
coverage_status: detailed-summary
risk: medium
owner: platform-google
---

# Google Play 新闻与杂志应用

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](news-and-magazines.en-US.md) · 📍 **导航：** [Google Play 专题地图](../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `normative`（官方强制规则） · **状态：** `current` · **仓库更新 / Hub updated：** `2026-12-06` · **快照核对 / Snapshot checked：** `2026-10-22` · **下次复核：** `2027-03-06` · **生效日：** `declaration required since 2025-08-27; that start date has passed; no future effective date` · **官方入口：** [主来源](https://support.google.com/googleplay/android-developer/answer/9935326?hl=en) · [中文官方页](https://support.google.com/googleplay/android-developer/answer/9935326?hl=zh-Hans)
> 本页基于历史快照导入；**仓库更新 / Hub updated** 不等于整页实时官方页面重核。 发布决策前请重新核对实时官方原文。
<!-- kb-alert-end -->

## 适用范围与申报

主要来源是官方 [News & Magazines 政策](https://support.google.com/googleplay/android-developer/answer/9935326?hl=en)及[新闻和杂志应用要求指南](https://support.google.com/googleplay/android-developer/answer/10523915?hl=en)，核对日期 2026-10-22。政策页将范围描述为：应用在 Play Console 声明为 News/Magazine，或同时位于 News and Magazine 类别且在名称/图标/开发者名/说明中自称新闻或杂志。实施指南另列既往申报、类别和自我描述特征，并提示拥有其中任一或全部特征的应用可能在 Console 收到申报提示；两篇文章的边界措辞不完全相同。保守做法是按当前 Console 提示完成申报，并在不确定时向官方支持核实。每个符合范围的应用须单独完成并在信息变化时更新声明。

新闻或杂志应用包括新闻、报纸、杂志、突发新闻、本地新闻和新闻/杂志聚合应用（包括使用 AI 的聚合应用）。指南列出的范围外示例包括一般媒体聚合、媒体流媒体、主要为用户生成内容的社交媒体、主要用于销售商品服务的应用；含新闻节目的流媒体也被列为范围外。名称、分类和功能组合会影响 Console 提示，边界不确定时以当前 Console 表单和官方指南核实。

声明自 **2025-08-27** 起要求提交。若无法在 Console 指定期限内完成，指南称可通过 Console profile 请求延期；具体资格和期限应登录账号核对。声明答案须与应用和母体新闻/杂志实体相关，并由开发者负责维护。

### 单独的申报帮助页：字段与关系

官方[如何声明新闻和杂志应用](https://support.google.com/googleplay/android-developer/answer/16189314?hl=zh-CN)进一步说明，声明可能要求填写联系信息、母体实体及实体类型，并可能询问应用的新闻重点、关联、编辑准则、奖项等。页面列出的实体类型包括公共/政府、商业/私营、社区/非营利和其他。若应用代表另一新闻实体提供服务，应按实际情况声明该法律实体。编辑准则、协会关系和奖项是可能出现的背景问题，不应误读成所有应用都必须具备的资格条件。

该帮助页将“聚合应用”描述为全部或大部分内容来自第三方的应用，并明确包括 AI 新闻聚合器；此类应用应清楚标示第三方来源。联系 URL 必须可访问、当前有效、在应用内容易找到，并至少能联系到邮箱或电话；只有社交媒体链接不满足要求。每个应用单独申报，实体、内容或联系信息变化后及时更新。

申报页正文还链接回[新闻与杂志政策](https://support.google.com/googleplay/android-developer/answer/9935326?hl=zh-CN)、[要求指南](https://support.google.com/googleplay/android-developer/answer/10523915?hl=zh-CN)和 [Play Console 要求](https://support.google.com/googleplay/android-developer/answer/10788890?hl=zh-CN)。Console 申报入口及 UNESCO 分类链接在本轮读取器中未解析出可复核的目标地址；不能据此声称表单字段或 UNESCO 分类细节已被公开核实。Play Console 要求专题用于核对开发者账号与身份义务，不替代新闻内容申报。

## 内容、透明度与变现要求

| 领域 | 应满足的要求 |
| --- | --- |
| 内容来源 | 每篇文章标出来源，至少包括原始出版方或作者；如果行业惯例不逐篇署名，应用应作为原始出版方清楚列出。聚合第三方内容时还须说明第三方发布来源。 |
| 内容时效 | 不得只有静态内容。提供时事/当前新闻的应用应定期更新，内容不得超过 30 天；其他新闻/杂志应用应定期更新，内容不得超过 3 个月以保持该商店类别资格。文章应显示最近发布时间。 |
| 联系方式 | 应用内通过可访问 URL 提供清晰、容易找到且最新的联系方式，使用与 Console 声明相同的 URL；至少提供邮件或电话。仅放社交媒体链接不符合要求。 |
| 付费内容 | 若会员或订阅才能访问，购买前必须在应用内提供内容预览。 |
| 营收目的 | 可用广告或其他营销变现，但联盟营销或广告收入不得成为应用的主要目的；应用主要目的不能是销售商品/服务或产生广告收入。 |
| Play 声明 | 每个符合范围的应用完成声明并保持准确；有关实体和应用的信息可与商店详情元数据一致。 |

## 页面直接子链接与关系

| 目标 | 来源页中的用途 | 核验状态 |
| --- | --- | --- |
| [Requirements for news and magazine apps](https://support.google.com/googleplay/android-developer/answer/10523915?hl=en) | 政策页要求的适用范围、申报期限和执行指引。 | 正文已打开并作为本专题第二主来源；其高价值子链接另列如下。 |
| [How to declare a news and magazine app](https://support.google.com/googleplay/android-developer/answer/16189314?hl=en) | 申报字段、母体实体类型、聚合应用识别、联系信息和逐应用维护要求。 | 正文已打开并纳入本专题；其中指向 Console 的登录后路由未公开解析。 |
| [Play Console 声明入口](https://play.google.com/console/developers/app/app-content) | 提交或修改应用声明。 | 目标需要开发者账号登录，无法公开核验表单字段或账号状态。 |
| [Google Play Terms of Service（消费者条款）](https://play.google.com/about/play-terms/) | 该链接落到消费者使用 Google Play 的服务条款（当前页标注 2026-07-29，并预告 2026-11-17 更新），不是开发者分发协议。 | 若需核对开发者合同，应单独看[Developer Distribution Agreement 双语专题](../developer-distribution-agreement/developer-distribution-agreement.zh-CN.md)；不将消费者条款当作开发者协议。 |
| [Journalism Trust Initiative (JTI)](https://journalismtrustinitiative.org/) | 新闻申报指南引用的第三方行业/监管背景资源；首页将 JTI 描述为促进新闻透明度与减少错误信息的倡议。 | 首页已打开，不能据此认定 Play 要求新闻应用取得 JTI 认证。 |
| [JTI 标准说明页](https://journalismtrustinitiative.org/jti-the-standard/) | 展示 JTI 宣言与条款，围绕新闻伦理、治理、编辑独立、组织身份/所有权/管理、收入透明和公众问责。 | 已打开；属于第三方标准/认证框架，不是 Google Play 政策或资格条件。 |
| [CEN-CENELEC CWA 17493:2019](https://www.cencenelec.eu/media/CEN-CENELEC/CWAs/ICT/cwa17493.pdf) | JTI 标准说明页直链到的 55 页 Workshop Agreement；覆盖新闻伦理声明及组织透明/治理要求。PDF 明确说明它不是由 CEN 及其成员制定的正式标准。 | 正文已打开并核对免责声明；只记录改写摘要，不复制标准全文，也未穷举 PDF 内引用。 |
| [印度信息与广播部](https://mib.gov.in/) | 指南附注：依据印度《中介指南与数字媒体道德准则规则》2021，新闻和时事内容发布者可能需按 Rule 18 向该部门提供其 Google Play 账号资料。 | 政府门户本轮读取超时；仅保留 Play 指南中的来源提醒，不构成印度法律意见。 |

新闻政策链接至 JTI 首页；JTI 首页的“标准”入口进一步链接 CWA 17493。该外部链条提供新闻行业透明度背景，但不增加 Google Play 的独立认证义务。JTI 站点中的注册/项目导航和 CWA 的一般引用不属于 Play 政策正文，本专题不将其无限扩展。印度政府门户本轮超时，Rule 18 提示仍仅归因于 Play 自身指南。该政策页的 Help Center 社区、联系支持、问卷和图片不构成可公开核验的政策正文；Console 和表单内的字段应登录后逐项核查。本次已阅读两篇公开正文，尚未逐一归档其 Help Center 推荐栏的所有相关文章。

## 发布前自查

- [ ] 检查应用名称、图标、开发者名称、描述、商店类别和 Console 既有答案，判断每个 app 是否触发独立申报。
- [ ] 每个 app 分别完成声明；如果内容、实体或联系方式变化，更新答案。
- [ ] 文章可见原始来源/作者和发布日期；聚合内容能识别第三方发布方。
- [ ] 最近内容符合 30 天或 3 个月时效区间，且有持续更新计划。
- [ ] 应用内联系方式易发现，与 Console URL 一致；付费墙前可预览内容。
- [ ] 审核广告/联盟收入及应用主要目的，确保广告不是应用的主要业务目标。

## 相关专题

- 商店详情与素材最佳实践[商店详情与素材最佳实践](../store-listing-best-practices/store-listing-best-practices.zh-CN.md)
- [广告与推广](../ads-and-advertising/ads-and-advertising.zh-CN.md)
- Play Console 要求[Play Console 要求](../play-console-requirements/play-console-requirements.zh-CN.md)

<!-- kb-audit-start -->
<details>
<summary>📋 查看来源快照、批次说明与附加元数据（点击展开）</summary>

> **导入说明（Google batch 6）。** 正文来自已经分开的 2026-10-24 Google Play 知识库快照（`play.news-and-magazines`，核对日 2026-10-22）的改写摘要，不是官方页面的逐字副本。英文官方页面是效力来源。`snapshot_checked_at` 记录快照源文件的核对日；`kb_checked_at` 表示仓库更新 / Hub updated，不代表本次完成整页线上重核；本次导入没有重新打开线上官方页面。文中“本知识库”“本库”“本地专题”等说法描述的是该快照库的覆盖范围，不是本仓库已经导入的页面。指向本仓库没有收录的专题、链接图、台账或 CSV 的相对链接改为文字提及。指向 Google batch 1–5 或本批九个专题的相对链接改为本仓库文件。核对日 2026-10-22。中文源文件把政策、要求指南和申报文章记为 `hl=zh-CN`，中文正文引用这些路由。英文文件使用 `hl=en`。快照没有记录 `hl=zh-CN` 抓取失败，也没有记录中英文逐行对照。本仓库中文正文是快照的编辑改写。申报自 2025-08-27 起要求提交。该起始日已经过去，属于现行要求。没有记录未来生效日，也没有 2027-01-27。印度 MIB 门户超时。Rule 18 的背景仍归属于 Play 指南，不是法律意见。Console 申报入口和 UNESCO 分类链接没有解析出可公开复核的目标。新闻政策是 `normative`。申报步骤是 operational。JTI 与 CWA 17493 是行业背景，不是 Play 认证要求。CWA PDF 写明它不是 CEN 及其成员制定的正式标准。**

**附加快照与子链接元数据：**

- `snapshot_id`: play.news-and-magazines
- `snapshot_package`: GooglePlay-KnowledgeBase-2026-10-24-review.zip
- `source_url_requirements`: [https://support.google.com/googleplay/android-developer/answer/10523915?hl=en](https://support.google.com/googleplay/android-developer/answer/10523915?hl=en)
- `source_url_declaration`: [https://support.google.com/googleplay/android-developer/answer/16189314?hl=en](https://support.google.com/googleplay/android-developer/answer/16189314?hl=en)
- `source_url_jti`: [https://journalismtrustinitiative.org/](https://journalismtrustinitiative.org/)
- `source_url_jti_standard`: [https://journalismtrustinitiative.org/jti-the-standard/](https://journalismtrustinitiative.org/jti-the-standard/)
- `source_url_jti_cwa`: [https://www.cencenelec.eu/media/CEN-CENELEC/CWAs/ICT/cwa17493.pdf](https://www.cencenelec.eu/media/CEN-CENELEC/CWAs/ICT/cwa17493.pdf)
- `source_url_india_mib`: [https://mib.gov.in/](https://mib.gov.in/)
- `source_url_requirements_zh`: [https://support.google.com/googleplay/android-developer/answer/10523915?hl=zh-CN](https://support.google.com/googleplay/android-developer/answer/10523915?hl=zh-CN)
- `source_url_declaration_zh`: [https://support.google.com/googleplay/android-developer/answer/16189314?hl=zh-CN](https://support.google.com/googleplay/android-developer/answer/16189314?hl=zh-CN)

> **日期轨道说明。** `snapshot_checked_at` 为导入快照核对日 `2026-10-22`；`kb_checked_at` 为仓库更新 / Hub updated 日期，不表示本次完成整页线上重核；本页未记录 `live_checked_at`，因为本次导入没有重新打开线上官方页面。

</details>
<!-- kb-audit-end -->
