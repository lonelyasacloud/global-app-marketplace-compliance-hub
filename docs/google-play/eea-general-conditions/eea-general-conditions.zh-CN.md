---
id: google-play.eea-general-conditions
platform: google-play
language: zh-CN
authority: operational
status: current
kb_checked_at: 2026-12-06
snapshot_checked_at: 2026-10-23
review_due: 2027-03-06
effective_date: access conditions; 2026-06-30 fee cutover recorded; parent and child fee text stay separate; no 2027-01-27
regions: [EEA]
topics: [eea, dma, alternative-billing, external-offers, mediation, service-fees]
source_url: https://support.google.com/googleplay/android-developer/answer/14659200?hl=en
source_url_zh: https://support.google.com/googleplay/android-developer/answer/14659200?hl=zh-Hans
coverage_status: detailed-summary
risk: medium
owner: platform-google
---

# Google Play 欧洲经济区（EEA）通用访问条件

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](eea-general-conditions.en-US.md) · 📍 **导航：** [Google Play 专题地图](../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `operational`（官方操作指南） · **状态：** `current` · **仓库更新 / Hub updated：** `2026-12-06` · **快照核对 / Snapshot checked：** `2026-10-23` · **下次复核：** `2027-03-06` · **生效日：** `access conditions; 2026-06-30 fee cutover recorded; parent and child fee text stay separate; no 2027-01-27` · **官方入口：** [主来源](https://support.google.com/googleplay/android-developer/answer/14659200?hl=en) · [中文官方页](https://support.google.com/googleplay/android-developer/answer/14659200?hl=zh-Hans)
> 本页基于历史快照导入；**仓库更新 / Hub updated** 不等于整页实时官方页面重核。 发布决策前请重新核对实时官方原文。
<!-- kb-alert-end -->

**核对日期：2026-10-23。** Google 将此页定位为面向通过 Play 向 EEA 用户提供应用的开发者的通用访问条件说明，并称 EEA 以外的条件可能不同。英文正文已完整打开；`zh-CN` 链接本次无法读取，以下中文为英文正文的结构化改写，不代表官方中文页面已独立核验。

## 适用范围与基本关系

- EEA 开发者关系仍以 [Developer Distribution Agreement（DDA）](../developer-distribution-agreement/developer-distribution-agreement.zh-CN.md)和全球适用的 Developer Program Policies 为基础。此页不是取代 DDA 的另一份完整合同；它汇集注册流程、Play 服务说明、费用、EEA 专项项目和申诉/调解入口。
- 若参与 EEA 专项计费或 External Offers 项目，须遵守相应项目条款，并确保参加项目的应用不向 EEA 以外用户提供。
- 页面 A 部分所列的开发者账号注册、接受 DDA 与 [Play Console 条款](../play-console-terms/play-console-terms.zh-CN.md)、一次性 25 美元注册费、账号类型、身份核验，以及符合条件的新个人账号封闭测试，属于 Play Console 使用/发布前置事项；它们并非 DMA 对所有 EEA 应用新增的独立年龄或内容规则。
- 页面 B 部分介绍安全审查、开发工具、分发基础设施、获客及用户互动能力。这些产品介绍和数据指标不是额外的政策义务；应按各自具体政策、产品说明和账号状态核验。

## 费用、替代计费与外部优惠

### 服务费口径

EEA 费用按交易类型、是否使用 Play Billing、应用参与的项目以及用户属于新安装还是现有安装区分。此页把 **2026-06-30** 作为新旧安装分界：用户在该日或之后首次从 Play 安装应用，或首次从 Play 更新应用，归为新安装；其余归为现有安装。费率表与项目档位可能变化，发布或报价前应同时核对[付款与订阅专题](../payments/payments-and-subscriptions.zh-CN.md)、Play Console 当前账单，以及该页直链的帮助文章。不要把账户是否符合某个优惠档位仅凭公开页面推定。

### 两种替代计费路径不能混为一谈

- **User Choice Billing（UCB）：** 在符合条件的地区，用户可在 Google Play Billing 与替代计费之间选择。项目要求、用户界面、API 集成、交易上报和服务费见[付款与订阅专题](../payments/payments-and-subscriptions.zh-CN.md)。
- **EEA Alternative Billing：** 该项目允许已注册企业在 EEA 应用内只提供替代计费，不同时提供 Play Billing；必须满足支付安全、用户支持、争议处理、披露和交易上报要求。
- **注意父子页面的费率版本差异：** 本通用条件页的 E 部分仍写“标准服务费减 3 个百分点”；其直接链接的现行[EEA 替代计费帮助页](https://support.google.com/googleplay/android-developer/answer/12348241?hl=en)说明 2026-06-30 起按新安装/现有安装与交易类型采用新版费率，旧的 3 个百分点减免仅对应此前规则。执行时应以现行项目帮助页和 Console 账单为准，知识库的[付款专题](../payments/payments-and-subscriptions.zh-CN.md)保留此差异说明。

### External Offers

External Offers 允许已加入项目的开发者在 Play 应用内向 EEA 用户展示自有外部优惠链接。必须事先报名并获批；链接目的地、应用下载、用户离开 Play 的提示、恶意软件/严重有害内容、客户支持、退款/争议和 24 小时内交易上报均受项目条款约束。页面显示自 **2026-06-04** 起，初始获客费为 0%；持续服务费按交易类型计算，标准档包括自动续订订阅 10%、其他数字商品/服务 20%，经链接下载应用按每次安装 1.20 欧元（可调整）。参与指定 Apps & Games 计划或符合首 100 万美元收入档时会有不同费率；具体资格和当前费率见[现行 External Offers 条款](https://support.google.com/googleplay/android-developer/answer/14372887?hl=en)与付款专题。

## 申诉、EEA 调解与退出

- 开发者认为 Play 错误适用政策时，可以先走 Google 内部申诉；若争议涉及对面向 EEA 用户应用适用 Play 政策且内部申诉未解决，符合 EEA 一般访问条件的开发者可申请由 CEDR 管理的 [Google Play Mediation Scheme（GPMS）](https://www.cedr.com/mediation-services/schemes/platform-to-business-services/google-play-mediation-scheme)。该机制依据 DMA Article 6(12) 的替代争议解决要求；它不是 P2B Help Center 区域提示，也不处理消费者购买纠纷。双方须同意调解；调解员不作有约束力的裁决。若双方达成协议，CEDR 说明条款会写入并签署最终和解协议；Google 的 EEA 条件将调解“结果”表述为不具约束力，知识库据此区分“调解员无权裁决”与“双方签署的和解文件”，个案效力仍应以签署文本及适用法律核对。Google 承担调解项目/调解员费用，开发者仍承担自身准备、法律和出席费用；参与不影响依法采取其他途径。详细路线、CEDR 表格与程序材料见[执行与申诉专题](../enforcement-and-appeals/enforcement-and-appeals.zh-CN.md)。
- 页面 H 部分说，停止使用 Play Console 前应先取消发布通过 Console 提供的软件、内容和其他项目/服务，再停止使用 Console 和相关开发者凭据；DDA 第 10 节仍适用。退出 Console 不等于自动消灭先前交易、退款、支持或法律义务。

## 正文直链清单与访问状态

英文正文的链接 ID 3–40 共 **38 个直接链接/锚点**，已逐项尝试；32 项 “Policy education and app requirements” 帮助侧栏另行统计，见[年龄限制与儿童安全专题](../age-restricted-child-safety/age-restricted-child-safety.zh-CN.md)中的 32 项清单。正文链接的定位和关系如下；重复 DDA、页内 Section E 锚点、产品营销入口与登录后 Console 路由均不另算政策条款。

| 正文链接组 | 目标页面与关系 | 核验状态 |
| --- | --- | --- |
| A：入驻 | [Play Console](https://play.google.com/console/about/) · [DDA](../developer-distribution-agreement/developer-distribution-agreement.zh-CN.md) · [Play Console 条款](../play-console-terms/play-console-terms.zh-CN.md) · [新个人账号测试要求](https://support.google.com/googleplay/android-developer/answer/14151465) | Play Console 链接转到 Google Play 商业介绍页，不是开发者登录后的账号页；DDA 与测试要求已有独立摘要；Console Terms 本轮全页打开并新建双语专题。 |
| B：学习、测试、优化 | [Play Academy](https://playacademy.exceedlms.com/student/catalog) · [Internal testing](https://google.play/business/internal-testing/) · [Pre-launch reports](https://google.play/business/pre-launchreports/) · [高质量应用博客](https://android-developers.googleblog.com/2023/11/ensuring-high-quality-apps-on-google-play.html) · [Android Performance Tuner](https://google.play/business/androidperformancetuner/) · [Android Vitals](https://developer.android.com/google/play/vitals) · [Developer Reporting API](https://developers.google.com/play/developer/reporting) · [Play Asset Delivery](https://developer.android.com/guide/playcore/asset-delivery) | 目标均已打开。博客的“使用测试工具应用增长 3 倍”是 Google 的推广性统计，不是结果保证或政策要求；Android 技术/API 页面与 Play 资格条款分开看。 |
| B：获客与留存 | [Discovery and Ranking](https://support.google.com/googleplay/android-developer/answer/9958766) · [Pre-registration](https://google.play/business/pre-registration/) · [Promotional content](https://google.play/business/programs/promotionalcontent/) · [Translation services](https://google.play/business/translationservices/) · [Statistics](https://google.play/business/stats/) · [Custom store listings](https://support.google.com/googleplay/android-developer/answer/9867158) · [Android notifications guide](https://developer.android.com/develop/ui/views/notifications) · tailoring-training 链接 | 可解析的目标已打开并按应用发现、商店页、通知、增长工具归类；tailoring-training 点击返回 Internal Error，抓取结果未暴露目标 URL，未推断课程内容。这些是产品/培训资源，不是额外政策条文。 |
| C–D：服务费与政策 | [Payments policy](https://support.google.com/googleplay/android-developer/answer/9858738) · [Service Fee](https://support.google.com/googleplay/android-developer/answer/112622) · [首 100 万美元费率说明](https://support.google.com/googleplay/android-developer/answer/10632485) · [DDA](../developer-distribution-agreement/developer-distribution-agreement.zh-CN.md) · Developer Policy Center（[开发者政策中心](../google-play-developer-policy-center/google-play-developer-policy-center.zh-CN.md)） · 页内 Section E · [Policy status](https://play.google.com/console/about/policystatus/) · [Play Academy policy collection](https://playacademy.exceedlms.com/student/collection/263275) · [Play Academy courses](https://playacademy.withgoogle.com/courses/) | DDA、政策中心、付款专题和课程目录均已打开/交叉引用；Console policy-status 链接落到公开功能介绍，具体账号状态需登录。首 100 万美元帮助目标的本次点击超时，但同一目标已有独立正文审计；Service Fee 链接经历旧路由/重定向，当前费率按付款专题所连现行页面复核。 |
| E：替代计费 | [User Choice Billing](https://support.google.com/googleplay/android-developer/answer/12570971) · [EEA alternative billing](https://support.google.com/googleplay/android-developer/answer/12348241) · [Alternative Billing APIs](https://developer.android.com/google/play/billing/alternative) | 三个目标已打开；UCB、EEA 仅替代计费和 API 实现各有不同资格/流程，不能互相替代。现行 EEA Help 对 2026-06-30 之后的费率比本页 E 部分更新。 |
| F：External Offers | [Enroll your app in External Offers](https://support.google.com/googleplay/android-developer/answer/14372887) | 已打开完整正文并并入付款专题；本页只作入口，目的地、报名、费率和期限以现行项目条款为准。 |
| G：申诉与调解 | [Enforcement Process](https://support.google.com/googleplay/android-developer/answer/9899234) · [Appeal/contact troubleshooter](https://support.google.com/googleplay/android-developer/troubleshooter/2993242) · [App removal and resubmission guidance](https://support.google.com/googleplay/android-developer/answer/2477981) · [CEDR scheme](https://www.cedr.com/mediation-services/schemes/platform-to-business-services/google-play-mediation-scheme) · [CEDR application form](https://forms.cedr.com/240441968516966) · [EU DMA](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A32022R1925) | Google Help、CEDR 流程和表单已打开并纳入申诉专题；另在 EUR-Lex 官方可检索法规文本中核对 Article 6(12)：适用的 app store 等 gatekeeper 须提供公平、合理、非歧视的 business-user 访问条件并公开含替代争议解决机制的一般条件。这里只核对该条及其流程关系，不声称完成 DMA 全文法律分析；表单字段/个案资格仍取决于账号和案件。 |
| H：退出 | DDA 第 10 节（与 A/D 的 DDA 链接为同一目标） | 已由 DDA 双语专题核对；页面的退出摘要不替代协议原文。 |

### 重要非政策直链页面摘要

下列页面是 EEA 通用条件页正文的直接目标。它们有助于理解 Play 的工具、质量和增长资源，但不自动增加审核义务。访问状态与摘要已逐 URL 写入来源台账；页面自身更深的技术/API/课程链接仍按各专题的范围单独处理。

| 直接目标 | 页面内容及其与 EEA 条件的关系 |
| --- | --- |
| [Ensuring high-quality apps on Google Play（2023 博客，2024 更新）](https://android-developers.googleblog.com/2023/11/ensuring-high-quality-apps-on-google-play.html) | 讨论应用质量、测试工具、账号验证和审核投入。旧正文写 20 名测试者，2024-12-11 更新写新个人账号改为 12 名；执行时应以现行 Play Console Requirements/测试帮助和账号通知为准。文中“安装量/互动高 3 倍”是 Google 的平均值宣传表述，不是保证或门槛。 |
| [Android 通知指南](https://developer.android.com/develop/ui/views/notifications) | Android Views 通知的实现参考；帮助开发者使用系统通知机制，不是 EEA 分发资格条款。 |
| [Android Vitals](https://developer.android.com/google/play/vitals) 与 [Android Performance Tuner](https://google.play/business/androidperformancetuner/) | Vitals 概览用户同意后收集的稳定性、性能、电量和权限问题指标，可经 Play Console/Reporting API 查看；Performance Tuner 面向游戏帧率稳定性、加载时间和设备画质。二者是质量诊断工具，不构成独立的 Play 政策阈值。 |
| [Pre-launch reports](https://google.play/business/pre-launchreports/) | 介绍在多种 Android 设备上提前发现稳定性、性能、无障碍等问题的测试报告；不能当作通过政策审核或达到所有设备质量门槛的保证。 |
| [Pre-registration](https://google.play/business/pre-registration/) | 允许用户在正式发布前登记，合资格设备可选择发布日自动安装。页面建议在预定发布前 3–6 周、且先于营销活动开启；核对自动安装资格、使用官方徽章和定制商店详情，并视情况使用推广活动或 Instant 版本。这些是增长建议，不是硬性政策要求。 |
| [Promotional content](https://google.play/business/programs/promotionalcontent/) | 产品页描述面向目标用户推广应用内活动、优惠和重大更新，并展示 Gemini 辅助素材创建功能；实际资格/素材政策仍应单独核对。 |
| [Statistics](https://google.play/business/stats/) | 介绍自定义维度分析、同类应用基准比较、保存/分享分析和 CSV 导出。页面建议挑选关键 KPI、比较同类表现、查看事件时间线及报表导出；指标定义与实际访问权限以 Console/Help 为准。 |
| [Translation services](https://google.play/business/translationservices/) | 介绍商店详情、应用内商品和应用字符串的机器/人工翻译及 Gemini 工作流。最佳实践包括依据语言/安装数据选择目标市场、检查生成译文、翻译服务器端内容，并在需要语境细节时考虑人工翻译。页面宣称的语言数量和功能可能变动。 |
| [Policy status](https://play.google.com/console/about/policystatus/) | 旧 Console 路径重定向至公开产品介绍页，讲解查看拒绝/下架/暂停、Console 收件箱和问题处理；开发者自己的合规状态需要登录 Console，本库不能以公开介绍页代替账号证据。 |
| [Play Academy 课程目录](https://playacademy.exceedlms.com/student/catalog)、[Google Play Policy 课程集](https://playacademy.exceedlms.com/student/collection/263275)、[所有课程目录](https://playacademy.withgoogle.com/courses/) | 公开页面展示设计、测试/发布、增长、变现、政策、Families、位置权限、垃圾内容和欺骗行为等学习主题；课程正文/活动跟踪需要登录，目录也会变化。课程是辅助培训，不替代政策原文。 |

## 使用前检查

1. 先确认目标用户所在地区及所选业务模式，再判断是否需要 UCB、EEA alternative billing 或 External Offers 项目；项目页面、批准状态和交易报表须在 Console 核验。
2. 将交易地区、用户新旧安装状态、交易类型、Play Billing 使用情况和项目资格分别记录；不要将外部 Offers、替代计费和 DDA 的 2024 MFN 合同豁免视为同一制度。
3. 发现本通用条件页与现行项目 Help 的费率/日期表述不一致时，按对应项目的最新条款、Console 账单和通知复核，保留本知识库记录的冲突与核验日。

本页为英文官方页面的双语改写摘要，不是完整合同或法律意见。Google 称调解结果本身不具约束力；CEDR 说明调解员不作裁决、双方同意的和解将写入并签署最终协议。本库保留这一表述差异，不据“调解结果”标签推断某份已签和解协议的个案效力；应核对签署文本及适用法律。

<!-- kb-audit-start -->
<details>
<summary>📋 查看来源快照、批次说明与附加元数据（点击展开）</summary>

> **导入说明（Google batch 6）。** 正文来自已经分开的 2026-10-24 Google Play 知识库快照（`play.eea-general-conditions`，核对日 2026-10-23）的改写摘要，不是官方页面的逐字副本。英文官方页面是效力来源。`snapshot_checked_at` 记录快照源文件的核对日；`kb_checked_at` 表示仓库更新 / Hub updated，不代表本次完成整页线上重核；本次导入没有重新打开线上官方页面。文中“本知识库”“本库”“本地专题”等说法描述的是该快照库的覆盖范围，不是本仓库已经导入的页面。指向本仓库没有收录的专题、链接图、台账或 CSV 的相对链接改为文字提及。指向 Google batch 1–5 或本批九个专题的相对链接改为本仓库文件。核对日 2026-10-23。英文正文已完整打开。所链接的 `hl=zh-CN` 页面无法读取。本仓库中文正文是快照中的结构化翻译，不是对 Google 中文页面的独立核验。该访问失败不是政策变更。本页记录的费用分界是 2026-06-30。通用条件页 E 部分仍写旧的“标准服务费减 3 个百分点”。所链接的现行 EEA 替代计费帮助页使用 2026-06-30 的新安装/现有安装费率。两类表述保持分开。本页没有记录 2027-01-27。本页是 operational 的访问条件与计划说明。它不替代开发者分发协议；协议仍是 `normative`。EEA External Offers、替代计费和 2024 年的 MFN 合同调整是不同机制。本页的服务费数字不能代替付款专题和 Console 账单。**

**附加快照与子链接元数据：**

- `snapshot_id`: play.eea-general-conditions
- `snapshot_package`: GooglePlay-KnowledgeBase-2026-10-24-review.zip
- `source_url_external_offers`: [https://support.google.com/googleplay/android-developer/answer/14372887?hl=en](https://support.google.com/googleplay/android-developer/answer/14372887?hl=en)
- `source_url_eea_alternative_billing`: [https://support.google.com/googleplay/android-developer/answer/12348241?hl=en](https://support.google.com/googleplay/android-developer/answer/12348241?hl=en)
- `source_url_cedr`: [https://www.cedr.com/mediation-services/schemes/platform-to-business-services/google-play-mediation-scheme](https://www.cedr.com/mediation-services/schemes/platform-to-business-services/google-play-mediation-scheme)

> **日期轨道说明。** `snapshot_checked_at` 为导入快照核对日 `2026-10-23`；`kb_checked_at` 为仓库更新 / Hub updated 日期，不表示本次完成整页线上重核；本页未记录 `live_checked_at`，因为本次导入没有重新打开线上官方页面。

</details>
<!-- kb-audit-end -->
