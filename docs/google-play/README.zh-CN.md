---
id: navigation.google-play
platform: google-play
language: zh-CN
authority: editorial
status: current
kb_checked_at: 2026-12-09
review_due: 2027-03-09
regions: [global]
topics: [google-play, policy, data-safety, payments, release]
coverage_status: entry-map
risk: high
owner: platform-google
---

# Google Play 专题地图（7 大业务域全集）

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](README.en-US.md) · 📍 **导航：** [文档目录](../README.zh-CN.md) · [知识库总导航](../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../README.zh-CN.md)
<!-- kb-nav-end -->

本目录按研发与合规决策路径，将全部 **92 对 Google Play 双语专题**划分为 **7 大业务域**，涵盖强制政策、控制台申报、Android API 实现边界、地区专项计划及历史政策档案。

> [!IMPORTANT]
> 英文官方政策页、Play Console Help 与当前《开发者分发协议》是效力基准；**2027-01-27** 等未来生效预告已在对应专题内与现行规则严格隔离。

## 1. 核心协议、合并版政策与政策中心（7 篇）

| 专题 | 权威等级 | 状态 | 风险 | 核查日 | 英文对照 |
| --- | --- | --- | --- | --- | --- |
| [按应用功能定位 Google Play 政策](app-policy-scope-intake/app-policy-scope-intake.zh-CN.md) | `operational` | `current` | `medium` | `2026-12-06` | [English](app-policy-scope-intake/app-policy-scope-intake.en-US.md) |
| [Google Play 开发者分发协议](developer-distribution-agreement/developer-distribution-agreement.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](developer-distribution-agreement/developer-distribution-agreement.en-US.md) |
| [Google Play 开发者计划政策（合并版）](developer-program-policy/developer-program-policy.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-10` | [English](developer-program-policy/developer-program-policy.en-US.md) |
| [Google Play 开发者政策中心](google-play-developer-policy-center/google-play-developer-policy-center.zh-CN.md) | `operational` | `current` | `medium` | `2026-12-06` | [English](google-play-developer-policy-center/google-play-developer-policy-center.en-US.md) |
| [Google Play 政策执行控制总表](google-play-policy-operations/google-play-policy-operations.zh-CN.md) | `operational` | `current` | `medium` | `2026-12-10` | [English](google-play-policy-operations/google-play-policy-operations.en-US.md) |
| [Google Play Console 服务条款](play-console-terms/play-console-terms.zh-CN.md) | `normative` | `current` | `medium` | `2026-10-22` | [English](play-console-terms/play-console-terms.en-US.md) |
| [Google Play 交易者身份声明（Trader Status）与全球联系信息公开要求](trader-status-declaration/trader-status-declaration.zh-CN.md) | `normative` | `future-dated` | `high` | `2026-12-06` | [English](trader-status-declaration/trader-status-declaration.en-US.md) |

## 2. 用户数据、Data Safety、账户删除与 SDK 供应链（9 篇）

| 专题 | 权威等级 | 状态 | 风险 | 核查日 | 英文对照 |
| --- | --- | --- | --- | --- | --- |
| [应用账号与关联数据删除](account-deletion/account-deletion.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](account-deletion/account-deletion.en-US.md) |
| [Google Play 广告 ID（AAID）与设备标识符](advertising-id/advertising-id.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](advertising-id/advertising-id.en-US.md) |
| [Android 隐私清单、权限最小化与数据保护](android-privacy-checklist/android-privacy-checklist.zh-CN.md) | `operational` | `current` | `medium` | `2026-12-06` | [English](android-privacy-checklist/android-privacy-checklist.en-US.md) |
| [Google Play Data Safety 基线](data-safety/data-safety-baseline.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](data-safety/data-safety-baseline.en-US.md) |
| [Google Play 数据安全表单](data-safety/data-safety.zh-CN.md) | `operational` | `partial` | `medium` | `2026-12-06` | [English](data-safety/data-safety.en-US.md) |
| [Google Play 第三方 SDK 要求与安全集成](sdk-requirements/sdk-requirements.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](sdk-requirements/sdk-requirements.en-US.md) |
| [间谍软件、数据外传与监控类应用](spyware-and-data-exfiltration/spyware-and-data-exfiltration.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](spyware-and-data-exfiltration/spyware-and-data-exfiltration.en-US.md) |
| [用户数据（User Data）](user-data/user-data.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](user-data/user-data.en-US.md) |
| [用户数据政策的外部法律与参考资源](user-data-policy-references/user-data-policy-references.zh-CN.md) | `regulatory` | `current` | `medium` | `2026-12-06` | [English](user-data-policy-references/user-data-policy-references.en-US.md) |

## 3. 敏感权限、设备能力与目标 API 级别（12 篇）

| 专题 | 权威等级 | 状态 | 风险 | 核查日 | 英文对照 |
| --- | --- | --- | --- | --- | --- |
| [后台位置访问与声明审核](background-location/background-location.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](background-location/background-location.en-US.md) |
| [联系人与前台位置权限：最小范围和替代方案](contacts-location-permissions/contacts-location-permissions.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](contacts-location-permissions/contacts-location-permissions.en-US.md) |
| [设备与网络滥用、前台服务与安全环境](device-and-network-abuse/device-and-network-abuse.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](device-and-network-abuse/device-and-network-abuse.en-US.md) |
| [前台服务与地理围栏迁移](foreground-services-and-geofencing/foreground-services-and-geofencing.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](foreground-services-and-geofencing/foreground-services-and-geofencing.en-US.md) |
| [健康应用、健康数据与 Health Connect](health-apps-and-health-connect/health-apps-and-health-connect.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](health-apps-and-health-connect/health-apps-and-health-connect.en-US.md) |
| [Play Console 权限声明与审核](permissions-declaration/permissions-declaration.zh-CN.md) | `operational` | `current` | `medium` | `2026-12-06` | [English](permissions-declaration/permissions-declaration.en-US.md) |
| [照片与视频权限、Photo Picker 和最小范围访问](photo-video-permissions/photo-video-permissions.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](photo-video-permissions/photo-video-permissions.en-US.md) |
| [Google Play Integrity API：数据边界、反滥用与实施实践](play-integrity-api/play-integrity-api.zh-CN.md) | `operational` | `current` | `medium` | `2026-12-06` | [English](play-integrity-api/play-integrity-api.en-US.md) |
| [敏感信息权限与 API](sensitive-permissions/sensitive-permissions.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](sensitive-permissions/sensitive-permissions.en-US.md) |
| [SMS 与通话记录权限](sms-call-log/sms-call-log.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](sms-call-log/sms-call-log.en-US.md) |
| [Google Play 目标 API 级别要求与 Android 迁移](target-api/target-api-level.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-09` | [English](target-api/target-api-level.en-US.md) |
| [Google Play VpnService 政策与 Android VPN 实现](vpnservice-policy-and-implementation/vpnservice-policy-and-implementation.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](vpnservice-policy-and-implementation/vpnservice-policy-and-implementation.en-US.md) |

## 4. 支付计费、订阅与地区外部链接计划（4 篇）

| 专题 | 权威等级 | 状态 | 风险 | 核查日 | 英文对照 |
| --- | --- | --- | --- | --- | --- |
| [Google Play 特定国家/地区分发要求](country-specific-distribution/country-specific-distribution.zh-CN.md) | `operational` | `current` | `medium` | `2026-12-06` | [English](country-specific-distribution/country-specific-distribution.en-US.md) |
| [Google Play 欧洲经济区（EEA）通用访问条件](eea-general-conditions/eea-general-conditions.zh-CN.md) | `operational` | `current` | `medium` | `2026-12-06` | [English](eea-general-conditions/eea-general-conditions.en-US.md) |
| [Google Play 付款、计费与订阅政策](payments/payments-and-subscriptions.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](payments/payments-and-subscriptions.en-US.md) |
| [美国 Google Play 外部内容链接（External Content Links）计划](us-external-content-links/us-external-content-links.zh-CN.md) | `operational` | `current` | `medium` | `2026-12-06` | [English](us-external-content-links/us-external-content-links.en-US.md) |

## 5. 内容安全、UGC、AI 生成内容与未成年人保护（16 篇）

| 专题 | 权威等级 | 状态 | 风险 | 核查日 | 英文对照 |
| --- | --- | --- | --- | --- | --- |
| [年龄限制、匿名聊天与儿童安全](age-restricted-child-safety/age-restricted-child-safety.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](age-restricted-child-safety/age-restricted-child-safety.en-US.md) |
| [Google Play AI 生成内容政策与安全实践](ai-generated-content/ai-generated-content.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](ai-generated-content/ai-generated-content.en-US.md) |
| [儿童安全：DSA 未成年人指南与透明度实践](child-safety-dsa-transparency/child-safety-dsa-transparency.zh-CN.md) | `regulatory` | `current` | `medium` | `2026-12-06` | [English](child-safety-dsa-transparency/child-safety-dsa-transparency.en-US.md) |
| [儿童安全地区举报渠道目录](child-safety-regional-reporting/child-safety-regional-reporting.zh-CN.md) | `operational` | `current` | `medium` | `2026-12-06` | [English](child-safety-regional-reporting/child-safety-regional-reporting.en-US.md) |
| [Google Play 内容分级、目标受众与广告适配](content-ratings/content-ratings.zh-CN.md) | `operational` | `current` | `medium` | `2026-12-06` | [English](content-ratings/content-ratings.en-US.md) |
| [Google Play 欺骗性行为政策](deceptive-behavior/deceptive-behavior.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-10` | [English](deceptive-behavior/deceptive-behavior.en-US.md) |
| [Google Play Families 自认证广告 SDK 计划](families-self-certified-ads-program/families-self-certified-ads-program.zh-CN.md) | `operational` | `current` | `medium` | `2026-12-06` | [English](families-self-certified-ads-program/families-self-certified-ads-program.en-US.md) |
| [Google Play 非法活动政策](illegal-activities/illegal-activities.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](illegal-activities/illegal-activities.en-US.md) |
| [Google Play 冒充身份政策](impersonation/impersonation.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](impersonation/impersonation.en-US.md) |
| [Google Play 不当内容政策](inappropriate-content/inappropriate-content.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](inappropriate-content/inappropriate-content.en-US.md) |
| [Google Play 知识产权政策](intellectual-property/intellectual-property.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](intellectual-property/intellectual-property.en-US.md) |
| [Google Play 恶意软件（Malware）与 Play Protect 威胁分类](malware/malware.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](malware/malware.en-US.md) |
| [Google Play 虚假陈述（Misrepresentation）政策](misrepresentation/misrepresentation.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](misrepresentation/misrepresentation.en-US.md) |
| [移动垃圾软件（MUwS）、广告欺诈与欺骗性行为](mobile-unwanted-software/mobile-unwanted-software.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](mobile-unwanted-software/mobile-unwanted-software.en-US.md) |
| [Google Play 垃圾信息、功能性与用户体验政策](spam-and-functionality/spam-and-functionality.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](spam-and-functionality/spam-and-functionality.en-US.md) |
| [用户生成内容（UGC）与内容审核](user-generated-content/user-generated-content.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](user-generated-content/user-generated-content.en-US.md) |

## 6. 广告商业化与受监管垂直行业（7 篇）

| 专题 | 权威等级 | 状态 | 风险 | 核查日 | 英文对照 |
| --- | --- | --- | --- | --- | --- |
| [Google Play 广告与推广](ads-and-advertising/ads-and-advertising.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](ads-and-advertising/ads-and-advertising.en-US.md) |
| [加密资产交易所、软件钱包与 NFT](crypto-assets-and-nfts/crypto-assets-and-nfts.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](crypto-assets-and-nfts/crypto-assets-and-nfts.en-US.md) |
| [金融服务声明、个人贷款与工资预支](financial-services-and-loans/financial-services-and-loans.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](financial-services-and-loans/financial-services-and-loans.en-US.md) |
| [Google Play Books 出版内容政策](google-play-books-content-policies/google-play-books-content-policies.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](google-play-books-content-policies/google-play-books-content-policies.en-US.md) |
| [Google Play 新闻与杂志应用](news-and-magazines/news-and-magazines.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](news-and-magazines/news-and-magazines.en-US.md) |
| [Google Play 预测市场真钱功能试点](prediction-market-pilot/prediction-market-pilot.zh-CN.md) | `operational` | `current` | `medium` | `2026-12-06` | [English](prediction-market-pilot/prediction-market-pilot.en-US.md) |
| [Google Play 真钱赌博、游戏与竞赛](real-money-gambling/real-money-gambling.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](real-money-gambling/real-money-gambling.en-US.md) |

## 7. Play Console 运营、提审发布、申诉与生态档案（37 篇）

| 专题 | 权威等级 | 状态 | 风险 | 核查日 | 英文对照 |
| --- | --- | --- | --- | --- | --- |
| [Google Play 开发者账号所有权转移](account-ownership-transfer/account-ownership-transfer.zh-CN.md) | `operational` | `current` | `medium` | `2026-12-06` | [English](account-ownership-transfer/account-ownership-transfer.en-US.md) |
| [Google Play “Action Required”邮件分流、真伪核验与限期整改手册](action-required-email-triage/action-required-email-triage.zh-CN.md) | `operational` | `current` | `high` | `2026-12-06` | [English](action-required-email-triage/action-required-email-triage.en-US.md) |
| [Google Play App Security Improvement 安全改进活动与整改指南](android-app-security-improvement-campaigns/android-app-security-improvement-campaigns.zh-CN.md) | `historical` | `current` | `medium` | `2026-10-23` | [English](android-app-security-improvement-campaigns/android-app-security-improvement-campaigns.en-US.md) |
| [Android Developer Console 账号、身份核验与服务条款](android-developer-console-accounts/android-developer-console-accounts.zh-CN.md) | `operational` | `current` | `medium` | `2026-12-06` | [English](android-developer-console-accounts/android-developer-console-accounts.en-US.md) |
| [Android 开发者验证与应用包注册](android-developer-verification/android-developer-verification.zh-CN.md) | `operational` | `current` | `medium` | `2026-12-06` | [English](android-developer-verification/android-developer-verification.en-US.md) |
| [Google Play Android Emoji 支持政策](android-emoji-support/android-emoji-support.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](android-emoji-support/android-emoji-support.en-US.md) |
| [Android Instant Apps（已停用）：政策与历史实现指南](android-instant-apps/android-instant-apps.zh-CN.md) | `historical` | `historical` | `medium` | `2026-10-22` | [English](android-instant-apps/android-instant-apps.en-US.md) |
| [Android XR 应用质量与政策要求](android-xr-app-quality-and-policies/android-xr-app-quality-and-policies.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](android-xr-app-quality-and-policies/android-xr-app-quality-and-policies.en-US.md) |
| [Android 17 位置隐私与测试反馈链](android17-beta-feedback/android17-beta-feedback.zh-CN.md) | `operational` | `current` | `medium` | `2026-12-06` | [English](android17-beta-feedback/android17-beta-feedback.en-US.md) |
| [Google Play 上架准备与发布最佳实践](app-publishing-readiness/app-publishing-readiness.zh-CN.md) | `operational` | `current` | `medium` | `2026-12-06` | [English](app-publishing-readiness/app-publishing-readiness.en-US.md) |
| [Google Play 应用质量与设备形态指南](app-quality-and-form-factor-guidelines/app-quality-and-form-factor-guidelines.zh-CN.md) | `operational` | `current` | `medium` | `2026-12-06` | [English](app-quality-and-form-factor-guidelines/app-quality-and-form-factor-guidelines.en-US.md) |
| [Play Console App content 与应用审核准备](app-review-preparation/app-review-preparation.zh-CN.md) | `operational` | `current` | `medium` | `2026-12-06` | [English](app-review-preparation/app-review-preparation.en-US.md) |
| [Google Play 版本号、App Bundle 与设备筛选](app-version-codes-and-apk-distribution/app-version-codes-and-apk-distribution.zh-CN.md) | `operational` | `current` | `medium` | `2026-12-06` | [English](app-version-codes-and-apk-distribution/app-version-codes-and-apk-distribution.en-US.md) |
| [Apps Experience 与 revamped Level Up 自愿计划](apps-experience-and-level-up/apps-experience-and-level-up.zh-CN.md) | `operational` | `current` | `medium` | `2026-12-06` | [English](apps-experience-and-level-up/apps-experience-and-level-up.en-US.md) |
| [Google Play 高频拒审排障剧本](common-rejection-playbooks/common-rejection-playbooks.zh-CN.md) | `operational` | `current` | `high` | `2026-12-06` | [English](common-rejection-playbooks/common-rejection-playbooks.en-US.md) |
| [Google Play 自定义受众与 Grouping API](custom-audiences-and-grouping-api/custom-audiences-and-grouping-api.zh-CN.md) | `operational` | `current` | `medium` | `2026-12-06` | [English](custom-audiences-and-grouping-api/custom-audiences-and-grouping-api.en-US.md) |
| [Google Play 执行处置、申诉与 EEA 调解](enforcement-and-appeals/enforcement-and-appeals.zh-CN.md) | `operational` | `current` | `medium` | `2026-12-06` | [English](enforcement-and-appeals/enforcement-and-appeals.en-US.md) |
| [Google Play 普通应用与游戏的大屏/折叠屏质量新规预告（2027 年 4 月 / 8 月）](games-foldables-and-large-screens/games-foldables-and-large-screens.zh-CN.md) | `operational` | `future-dated` | `high` | `2026-12-09` | [English](games-foldables-and-large-screens/games-foldables-and-large-screens.en-US.md) |
| [Google Play 政策公告子链接清单与分析](google-play-announcement-resources/google-play-announcement-resources.zh-CN.md) | `operational` | `current` | `medium` | `2026-12-06` | [English](google-play-announcement-resources/google-play-announcement-resources.en-US.md) |
| [Google Play 政策公告汇编](google-play-policy-announcements/google-play-policy-announcements.zh-CN.md) | `historical` | `current` | `medium` | `2026-12-10` | [English](google-play-policy-announcements/google-play-policy-announcements.en-US.md) |
| [Google Play 政策档案与历史版本索引](google-play-policy-archive/google-play-policy-archive.zh-CN.md) | `historical` | `current` | `medium` | `2026-10-22` | [English](google-play-policy-archive/google-play-policy-archive.en-US.md) |
| [Google Play 产品要求：内存占用与 DEX 优化](google-play-product-requirements/google-play-product-requirements.zh-CN.md) | `normative` | `current` | `high` | `2026-12-10` | [English](google-play-product-requirements/google-play-product-requirements.en-US.md) |
| [Google Play Shorts 创意素材、内容审核与技术指南](google-play-shorts-creative-guidelines/google-play-shorts-creative-guidelines.zh-CN.md) | `operational` | `current` | `medium` | `2026-12-06` | [English](google-play-shorts-creative-guidelines/google-play-shorts-creative-guidelines.en-US.md) |
| [Google Play Academy 政策课程与学习资源](play-academy-policy-courses/play-academy-policy-courses.zh-CN.md) | `operational` | `current` | `medium` | `2026-12-06` | [English](play-academy-policy-courses/play-academy-policy-courses.en-US.md) |
| [Play Asset Delivery：政策边界、交付模式与实现核查](play-asset-delivery/play-asset-delivery.zh-CN.md) | `operational` | `current` | `medium` | `2026-12-06` | [English](play-asset-delivery/play-asset-delivery.en-US.md) |
| [Google Play Console 创建应用与上架准备](play-console-app-setup/play-console-app-setup.zh-CN.md) | `operational` | `current` | `medium` | `2026-12-06` | [English](play-console-app-setup/play-console-app-setup.en-US.md) |
| [Play Console 要求](play-console-requirements/play-console-requirements.zh-CN.md) | `operational` | `current` | `medium` | `2026-12-06` | [English](play-console-requirements/play-console-requirements.en-US.md) |
| [Play Console 用户、权限与访问审计](play-console-user-permissions/play-console-user-permissions.zh-CN.md) | `operational` | `current` | `medium` | `2026-12-06` | [English](play-console-user-permissions/play-console-user-permissions.en-US.md) |
| [Android Play Policy Insights 技能：代码审查辅助、资源清单与范围边界](play-policy-insights-skill/play-policy-insights-skill.zh-CN.md) | `implementation-note` | `current` | `medium` | `2026-12-06` | [English](play-policy-insights-skill/play-policy-insights-skill.en-US.md) |
| [Google Play 商店用户评分与评价发布政策](play-store-review-posting/play-store-review-posting.zh-CN.md) | `normative` | `current` | `medium` | `2026-10-23` | [English](play-store-review-posting/play-store-review-posting.en-US.md) |
| [Google Play Promotional Content 与活动素材最佳实践](promotional-content-and-best-practices/promotional-content-and-best-practices.zh-CN.md) | `operational` | `current` | `medium` | `2026-12-06` | [English](promotional-content-and-best-practices/promotional-content-and-best-practices.en-US.md) |
| [Google Play 测试、审核与发布流程](publishing/play-release-workflow.zh-CN.md) | `operational` | `current` | `medium` | `2026-12-06` | [English](publishing/play-release-workflow.en-US.md) |
| [Google Play 政策链接图](source-ledger/policy-link-graph.zh-CN.md) | `operational` | `partial` | `medium` | `2026-12-05` | [English](source-ledger/policy-link-graph.en-US.md) |
| [Google Play 来源台账](source-ledger/source-ledger.zh-CN.md) | `operational` | `partial` | `high` | `2026-12-05` | [English](source-ledger/source-ledger.en-US.md) |
| [Google Play 商店详情与素材最佳实践](store-listing-best-practices/store-listing-best-practices.zh-CN.md) | `operational` | `current` | `medium` | `2026-12-06` | [English](store-listing-best-practices/store-listing-best-practices.en-US.md) |
| [Google Play 系统服务与预装软件豁免入口](system-services-and-preinstalled-software/system-services-and-preinstalled-software.zh-CN.md) | `operational` | `current` | `medium` | `2026-12-06` | [English](system-services-and-preinstalled-software/system-services-and-preinstalled-software.en-US.md) |
| [Google Play 评分、评价与安装量政策](user-ratings-reviews-installs/user-ratings-reviews-installs.zh-CN.md) | `normative` | `current` | `medium` | `2026-12-06` | [English](user-ratings-reviews-installs/user-ratings-reviews-installs.en-US.md) |

## 官方直达入口

- [Google Play Developer Policy Center](https://play.google.com/about/developer-content-policy/)
- [Google Play Policy Deadlines](https://support.google.com/googleplay/android-developer/table/12921780?hl=en)
- [Google Play Console Help](https://support.google.com/googleplay/android-developer/)
