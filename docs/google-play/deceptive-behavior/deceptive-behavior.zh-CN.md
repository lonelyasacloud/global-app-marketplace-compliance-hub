---
id: google-play.deceptive-behavior
platform: google-play
language: zh-CN
authority: normative
status: current
kb_checked_at: 2026-12-10
snapshot_checked_at: 2026-10-22
review_due: 2027-03-10
effective_date: current-policy
regions: [global]
topics: [deceptive-behavior, truthful-metadata, manipulated-media, review-evasion, device-settings]
source_url: https://support.google.com/googleplay/android-developer/answer/17006354?hl=en
coverage_status: detailed-summary
risk: medium
owner: platform-google
---

# Google Play 欺骗性行为政策

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](deceptive-behavior.en-US.md) · 📍 **导航：** [Google Play 专题地图](../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `normative`（官方强制规则） · **状态：** `current` · **仓库更新 / Hub updated：** `2026-12-10` · **快照核对 / Snapshot checked：** `2026-10-22` · **下次复核：** `2027-03-10` · **官方入口：** [主来源](https://support.google.com/googleplay/android-developer/answer/17006354?hl=en)
> 本页基于历史快照导入；**仓库更新 / Hub updated** 不等于整页实时官方页面重核。 发布决策前请重新核对实时官方原文。
<!-- kb-alert-end -->

## 政策范围

现行英文帮助页为[Deceptive Behavior](https://support.google.com/googleplay/android-developer/answer/17006354?hl=en)。旧链接 [answer/16680223](https://support.google.com/googleplay/android-developer/answer/16680223?hl=en) 已重定向到新版。页面把政策分为误导性声明、欺骗性修改设备设置、促成不诚实行为、操纵媒体和行为透明度五部分。应用本体、第三方 SDK、广告和服务都要符合规则。

**与“虚假陈述”区分：** 欺骗性行为涵盖用户实际体验、设备设置、欺诈工具、操纵媒体、隐藏功能和规避审核；Misrepresentation（[Google Play 虚假陈述（Misrepresentation）政策](../misrepresentation/misrepresentation.zh-CN.md)） 是并列的独立政策主题，需同时核对商店页、开发者/政府身份声明等具体规则。

## 五类禁止行为与核验要点

| 政策分支 | 主要要求 |
| --- | --- |
| 误导性声明 | 名称、图标、描述、截图、视频、分类和评级应准确反映真实功能。禁止虚构无法实现的功能、错误分类、无授权宣称“官方”或伪称政府关联，也禁止可能干扰选举的可证伪虚假信息。 |
| 欺骗性修改设备设置 | 在应用外更改系统/浏览器设置、书签、快捷方式、小组件或桌面呈现前须取得用户明确知情和同意；改动须容易撤销。不得以广告或第三方服务为目的修改，也不得误导/奖励用户卸载或停用其他应用；可核验的安全服务例外需满足政策条件。 |
| 促成不诚实行为 | 不得帮助生成假身份证件、护照、文凭、社保号、信用卡、银行账户、政府印章 / 官方印鉴（`government seals`）或驾照；不得仿冒其他应用/网站诱取凭证、展示未经同意的个人信息、隐瞒关键的地区/设备差异或在版本大改时不告知用户。新增下载资源前须提示用户并明确下载大小。 |
| 操纵媒体 | 不得制作、传播或协助制作可能对敏感事件、政治、社会议题造成伤害的可证伪误导性图像、音频、视频或文字。公共利益、明显虚构、清楚可见的用户提示/水印、讽刺或戏仿可能构成例外，但仍须符合[受限内容政策](../inappropriate-content/inappropriate-content.zh-CN.md)。 |
| 行为透明度 | 不得藏入隐藏、休眠、未记录的功能，也不得侦测审核环境、动态下载并执行审核时不存在的新功能或混淆代码以逃避审核。应用须按商店页描述工作；应能向 Google 清楚解释应用功能和代码（包括 SDK）的用途。 |

**2026-12-09 官方澄清：** [Developer Program announcement: December 9, 2026](https://support.google.com/googleplay/android-developer/answer/19029379) 明确把 `government seals` 纳入禁止生成或促成生成的不诚实物品示例；本页将其译为“政府印章 / 官方印鉴”，并与假证件、银行账户和驾照并列核验。

## 直接链接及目标页分析

2026-10-22 核验到现行正文有 **11 个链接锚点、10 个不同目标**；“Restricted Content”索引在正文重复出现两次。图片例子和图标也按链接目标列出。页脚的政策分类目录另在下表记录，不计入正文链接数。

| 正文链接目标 | 关系与状态 |
| --- | --- |
| [两分钟政策反馈问卷](https://google.qualtrics.com/jfe/form/SV_9YPSYrwjw03d7cG/?Source=9888077) | 点击返回 cache miss，未读取问卷问题；属于反馈表，不是政策义务。 |
| 三个政策展示图标：[Policy Summary](https://lh3.googleusercontent.com/BPsAL28eke0gFbFJduiZupJyY6uR5X7_JHR_3vev1cApatT5KLrReyskdlNZXRGFsg%3Dw60-h60)、[Full Policy](https://lh3.googleusercontent.com/hnJIMKQ0lyssVbehdx4OCpjLHPBYy94NeG4dD-xZ40osbCjM8Lt3zS4P5JvA5Xsqig%3Dw30-h34)、[Key Considerations](https://lh3.googleusercontent.com/IfJhh8qlFSuw1U7A2DSeKi0B3jBYMC5fU0pGMUG40oyCU3urkOu4yGg0D24TkbUvwRk%3Dw40) | 是页面视觉组件，不增加独立政策要求。 |
| 示例图片：[不可实现的 breathalyzer 功能](https://x20web.corp.google.com/teams/play-kmt/no_crawl/arhc/images/quebec_deceptive_example1.png) | 指向 Google 内部 SSO 保护的图片，公开读取被拦截；正文文字示例仍可读。 |
| 示例图片：[无水印的误导性新闻视频编辑](https://lh3.googleusercontent.com/mRVacICnbXaC5GPY0SNdp9hKiBxYK0tHUsrSCZ70WK2i2F5kd5g65CD_1-cFFO00w2k%3Dw311) | 图片资源目标已打开；用于说明伪装真实新闻节目且未提供清晰免责声明/水印的风险。 |
| [What's new section / Prepare and roll out a release](https://support.google.com/googleplay/android-developer/answer/7159011?hl=en) | 旧目标跳转至现行发布说明页面。政策将“重大功能变化却不提醒用户/更新商店页”列为误导示例；发布页说明如何填写版本说明。另见[发布流程专题](../publishing/play-release-workflow.zh-CN.md)。 |
| [Restricted Content 类别目录](https://support.google.com/googleplay/android-developer/topic/9877466) | 正文两处锚点指向同一目录。目录含十项受限内容政策；下方逐项列出并已打开目标页。 |
| [Google Play Developer Help Community](https://support.google.com/googleplay/android-developer/community?help_center_link=CJL-jQgSEkRlY2VwdGl2ZSBCZWhhdmlvcg&hl=en) | 社区页已打开；公开页显示当前置顶内容、问答与培训视频，社区答复具有个案/时效性，不能替代正式政策。 |
| [Contact us](https://support.google.com/googleplay/android-developer/gethelp) | 跳转到登录后的 Play Console Help，账号专属支持内容无法公开核验。 |

### 历史链接与 2025-04-10 公告

旧 [Manipulated Media 页面](https://support.google.com/googleplay/android-developer/answer/9888077?hl=en)现重定向到本页对应的现行 Deceptive Behavior 政策；从 2024-04-03 公告点击的旧目标 [answer/14584985](https://support.google.com/googleplay/android-developer/answer/14584985) 也已核实跳转至本页。2024-04-03 公告说明政策将音频列为受涵盖媒体类型的新增示例；现行第 4.1 节明列图像、音频、视频和文字。Google 在[2025-04-10 政策公告](https://support.google.com/googleplay/android-developer/answer/15899442?hl=en)称，此次是对可用例外和违规示例的澄清；公告明确表示该类澄清不属于新规则或政策更新，执行标准/做法保持不变。历史变更与当前条款均可在下文的 Manipulated media 分支及公告子链接台账（[公告子链接目录](../google-play-announcement-resources/google-play-announcement-resources.zh-CN.md)）中追溯。

## Restricted Content 目录的十个政策后代

目录目标页已打开。每个主题都对应独立政策，点击可进入本地专题；本表不把目录页误算成一个统一政策。

| 目录子政策 | 专题 |
| --- | --- |
| [Child Endangerment](https://support.google.com/googleplay/android-developer/answer/9878809) | [年龄限制与儿童安全](../age-restricted-child-safety/age-restricted-child-safety.zh-CN.md) |
| [Inappropriate Content](https://support.google.com/googleplay/android-developer/answer/9878810) | [不当内容](../inappropriate-content/inappropriate-content.zh-CN.md) |
| [Financial Services](https://support.google.com/googleplay/android-developer/answer/9876821) | [金融服务与贷款](../financial-services-and-loans/financial-services-and-loans.zh-CN.md) |
| [Real-Money Gambling, Games, and Contests](https://support.google.com/googleplay/android-developer/answer/9877032) | [真钱赌博](../real-money-gambling/real-money-gambling.zh-CN.md) · [预测市场试点](../prediction-market-pilot/prediction-market-pilot.zh-CN.md) |
| [Illegal Activities](https://support.google.com/googleplay/android-developer/answer/9878877) | 非法活动（[Google Play 非法活动政策](../illegal-activities/illegal-activities.zh-CN.md)） |
| [User Generated Content](https://support.google.com/googleplay/android-developer/answer/9876937) | [用户生成内容](../user-generated-content/user-generated-content.zh-CN.md) |
| [Health Content and Services](https://support.google.com/googleplay/android-developer/answer/16679511) | 健康应用与 Health Connect（[健康应用、健康数据与 Health Connect](../health-apps-and-health-connect/health-apps-and-health-connect.zh-CN.md)） |
| [Blockchain-based Content](https://support.google.com/googleplay/android-developer/answer/13607354) | [加密资产与 NFT](../crypto-assets-and-nfts/crypto-assets-and-nfts.zh-CN.md) |
| [AI-Generated Content](https://support.google.com/googleplay/android-developer/answer/13985936) | [年龄限制与儿童安全](../age-restricted-child-safety/age-restricted-child-safety.zh-CN.md)（含 AI 生成内容要求） |
| [Age-Restricted Content and Functionality](https://support.google.com/googleplay/android-developer/answer/16302250) | [年龄限制与儿童安全](../age-restricted-child-safety/age-restricted-child-safety.zh-CN.md) |

## Privacy, Deception and Device Abuse 目录后代

政策页页脚的关联目录于 2026-10-22 打开。它是相关政策导航，不是欺骗性行为正文条款；其中用户数据、敏感权限、设备与网络滥用、虚假陈述和目标 API 均有独立专题。该目录的视频读取失败；“Contact us”仍需 Play Console 登录。

| 相关政策链接 | 关系 |
| --- | --- |
| [User Data](https://support.google.com/googleplay/android-developer/answer/10144311) | 数据收集、披露、同意、安全、删除和 SDK 责任；见[用户数据专题](../user-data/user-data.zh-CN.md)。 |
| [Permissions and APIs that Access Sensitive Information](https://support.google.com/googleplay/android-developer/answer/16558241) | 权限须与公开核心功能相符、按最小范围请求并尊重拒绝；见[敏感权限专题](../sensitive-permissions/sensitive-permissions.zh-CN.md)。 |
| [Device and Network Abuse](https://support.google.com/googleplay/android-developer/answer/16559646) | 禁止未授权干扰设备/网络、绕过沙盒、站外下载可执行代码等；见移动垃圾软件与设备滥用专题（[移动垃圾软件（MUwS）、广告欺诈与欺骗性行为](../mobile-unwanted-software/mobile-unwanted-software.zh-CN.md)）。 |
| [Deceptive Behavior](https://support.google.com/googleplay/android-developer/answer/17006354) | 当前专题本身。 |
| [Misrepresentation](https://support.google.com/googleplay/android-developer/answer/9888689) | 并列的虚假陈述政策；见虚假陈述专题（[Google Play 虚假陈述（Misrepresentation）政策](../misrepresentation/misrepresentation.zh-CN.md)）。 |
| [Google Play Target API Level Policy](https://support.google.com/googleplay/android-developer/answer/16561298) | 目标 API 专门政策；见[目标 API 专题](../target-api/target-api-level.zh-CN.md)。 |
| [Preview: Permissions and APIs that Access Sensitive Information](https://support.google.com/googleplay/android-developer/answer/16909972?hl=en) | 2026 年 4 月预览页；联系人和位置政策计划于 2027-01-27 生效，预览不是现行生效文本。 |

## 检查流程

1. 用真实运行的 APK/AAB、服务端配置、广告和第三方 SDK 对照商店名称、描述、截图、视频与分类，查出无法实现或按地区/设备变化但未披露的功能。
2. 检查是否有假登录页、仿冒系统警告、未授权政府/品牌声明、动态功能开关或审核环境差异；确保审查员看到的行为与普通用户一致。
3. 逐项审查应用外设备设置、后台下载、远端脚本/代码及自动化改动：是否核心必需、用户是否明确同意、能否轻松撤回、下载大小是否事前披露。
4. 对生成/编辑/传播图像、音频、视频和文本的功能，检查敏感事件语境、清晰水印/免责声明、讽刺语境及受限内容政策。
5. 将本专题与虚假陈述（[Google Play 虚假陈述（Misrepresentation）政策](../misrepresentation/misrepresentation.zh-CN.md)）、移动垃圾软件/设备滥用（[移动垃圾软件（MUwS）、广告欺诈与欺骗性行为](../mobile-unwanted-software/mobile-unwanted-software.zh-CN.md)）、[用户数据](../user-data/user-data.zh-CN.md)及商店素材最佳实践[商店详情与素材最佳实践](../store-listing-best-practices/store-listing-best-practices.zh-CN.md)一起复核。

## 核验边界

现行帮助页及其直接政策目录已打开；问卷 cache miss，Google 内部图片受 SSO 限制，帮助社区/Console 入口仅作辅助，不能证明应用通过审核。Restricted Content 与 Privacy/Deception 分类页面下的各主题已进入知识库，但它们各自的更深 API、地区法规、动态表单和侧栏链接仍按来源台账继续核验。

<!-- kb-audit-start -->
<details>
<summary>📋 查看来源快照、批次说明与附加元数据（点击展开）</summary>

> **导入说明（Google batch 3）。** 本页正文取自 2026-10-24 Google Play 知识库快照里已经分开的对应语言改写（`play.deceptive-behavior`，核对日 2026-10-22），不是官方页面的逐字文本。英文官方来源是效力来源。`snapshot_checked_at` 记录快照源文件的核对日；`kb_checked_at` 表示仓库更新 / Hub updated，不代表本次完成整页线上重核；本次导入没有重新打开线上官方页面。文中“本知识库”“本库”“本地专题”描述的是该快照知识库的覆盖范围，不是本仓库已经导入的页面清单。快照里指向尚未导入本仓库的专题、链接图、台账或 CSV 的相对链接，已改为文字提及；指向 Google batch 1、batch 2 或本批九个专题的相对链接已改到本仓库路径。快照记录的是 2026-10-22 核对的现行英文帮助页。它没有记录已核对的中文官方欺骗性行为页面。本中文页是快照对该英文文章的编辑改写，不是 Google 已发布的中文页面文本。源文件所引 2025-04-10 公告写明，其对操纵媒体的澄清不是新的或更新的政策。所链接的 2026 年 4 月权限预告把联系人与位置变更排在 2027-01-27；该预告不是现行欺骗性行为文本，两类日期保持分开。本政策是 `normative`。虚假陈述、用户数据、敏感权限、设备滥用和目标 API 仍是独立专题。

**附加快照与子链接元数据：**

- `snapshot_id`: play.deceptive-behavior
- `snapshot_package`: GooglePlay-KnowledgeBase-2026-10-24-review.zip

> **日期轨道说明。** `snapshot_checked_at` 为导入快照核对日 `2026-10-22`；`kb_checked_at` 为仓库更新 / Hub updated 日期，不表示本次完成整页线上重核；本页未记录 `live_checked_at`，因为本次导入没有重新打开线上官方页面。

</details>
<!-- kb-audit-end -->
