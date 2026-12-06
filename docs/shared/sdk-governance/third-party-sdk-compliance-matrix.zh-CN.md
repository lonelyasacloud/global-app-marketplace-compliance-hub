---
id: shared.sdk.compliance-matrix
platform: shared
language: zh-CN
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [shared, sdk, privacy-manifest, data-safety, att, advertising-id, supply-chain]
source_url: https://developer.apple.com/support/third-party-SDK-requirements/
source_url_google: https://support.google.com/googleplay/android-developer/answer/12053663?hl=en
coverage_status: comparison-matrix
risk: high
owner: privacy
---

# 第三方 SDK 双端合规治理矩阵

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](third-party-sdk-compliance-matrix.en-US.md) · 📍 **导航：** [共性合规控制](../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `operational`（官方操作指南） · **状态：** `current` · **核查日：** `2026-12-06` · **下次复核：** `2027-03-06` · **官方入口：** [主来源](https://developer.apple.com/support/third-party-SDK-requirements/)
> 本页为原创合规摘要与执行核对清单，英文官方页面与当前开发者协议是效力基准；发布决策前请重新核对实时原文。
<!-- kb-alert-end -->

> [!NOTE]
> 本页是跨平台 `operational` 对照矩阵。Apple 指南、SDK 要求、Google Play SDK Index、Data Safety 和实际二进制行为优先；SDK 厂商的营销页不能替代平台来源。

## 使用边界

同一个 SDK 可能通过 CocoaPods、Swift Package Manager、Gradle、Flutter、React Native 或 Unity 间接进入最终包。

治理对象不是“依赖声明文件”，而是锁文件、传递依赖、合并权限、隐私 manifest、运行时网络和商店声明的组合。

| 治理问题 | Apple 检查面 | Google Play 检查面 |
| --- | --- | --- |
| SDK 身份 | 二进制签名、Bundle、`PrivacyInfo.xcprivacy` | SDK 名称/版本、AAR 签名、Play SDK Index |
| 数据声明 | App Privacy、Privacy Manifest、Required Reason API | Data Safety、User Data、隐私政策 |
| 跟踪广告 | ATT、`NSUserTrackingUsageDescription`、IDFA 访问 | `AD_ID` 权限、AAID 用途、广告 SDK 自认证 |
| 权限来源 | Info.plist、Entitlements、运行时权限 | Manifest 合并、运行时权限、前台服务 |
| 供应链 | Pod/SwiftPM 锁定、Xcode Privacy Report | Gradle/Version Catalog/锁定、依赖树 |
| 儿童/家庭 | 年龄分级、儿童数据、广告与跟踪 | Families 计划、目标受众、儿童广告限制 |

## 核心架构对照表

| 生命周期 | Apple 交付物 | Google Play 交付物 | 最小门禁 |
| --- | --- | --- | --- |
| 识别 SDK | `Podfile.lock`、`Package.resolved`、二进制签名 | `build.gradle*`、`pubspec.lock`、AAR/SDK 名称 | 每个直接/传递 SDK 有 owner 和版本 |
| 隐私声明 | `PrivacyInfo.xcprivacy`、Required Reason API、App Privacy | SDK Index、Data Safety、User Data | 声明来自最终包而非开发环境 |
| 广告标识 | ATT 请求时机、`NSUserTrackingUsageDescription`、IDFA 使用 | `com.google.android.gms.permission.AD_ID`、AAID 目的 | 未同意不读取或共享广告标识 |
| 权限合并 | Entitlements、Info.plist、系统权限 | 最终 `AndroidManifest.xml`、Manifest merge | 删除 SDK 无用权限并验证 Release |
| 二进制行为 | Xcode Privacy Report、网络请求、Required Reason API | `./gradlew dependencies`、合并 Manifest、运行时流量 | 代码、SDK、声明三者一致 |
| 家庭受众 | 儿童年龄分级、跟踪限制、广告内容 | Families 自认证广告 SDK、内容分级、目标受众 | 子女/家庭场景单独审批广告供应链 |

## SDK 类别风险矩阵

| SDK 类别 | Apple 要填/审计 | Google Play 要填/审计 | 权限与孩子场景风险 |
| --- | --- | --- | --- |
| Analytics / Attribution | Privacy Manifest 数据类型、Required Reason API、App Privacy；ATT 若触及跟踪 | Data Safety 的设备标识/诊断、SDK Index、`AD_ID` | 跨 App 归因、精确位置和儿童标识需要最小化 |
| Ads / Mediation | IDFA、ATT、Privacy Manifest、广告供应商列表 | `AD_ID`、Data Safety、SDK Index、Families 自认证 | 儿童广告素材、个性化广告和跨应用跟踪受限 |
| Crash / APM | 崩溃、诊断、设备信息的 Privacy Manifest 与 App Privacy | 诊断数据、设备 ID、Data Safety 和第三方共享 | 日志不得包含提示词、儿童内容或账号令牌 |
| Social Login / Share | Sign in with Apple 触发、邮箱 Relay、App Privacy | 登录 SDK 数据共享、权限和 Data Safety | 第三方身份不得成为未申报的儿童画像入口 |
| Payment / WebView | 支付数据、网页追踪、IAP 边界和 Privacy Manifest | Billing、WebView 数据流、付款资料和 Data Safety | 不把支付/身份信息发给广告 SDK |
| AI / LLM 客户端 | 5.1.2(i) 明示第三方、发送前同意、UGC 审核 | User Data、Prominent Disclosure、AI 内容与儿童安全 | 提示词、附件、未成年人数据和模型训练用途必须分开 |

## Analytics 与 Attribution

记录事件名、字段、发送者、收件者、用途、保留时间和是否用于跨应用跟踪。

Apple 侧检查 `PrivacyInfo.xcprivacy` 的数据类型和 Required Reason API；如果读取 IDFA 或进行跟踪，检查 ATT 的预授权流程和拒绝后的行为。

Google 侧检查 Data Safety、`AD_ID` 权限和 Play SDK Index，确认 SDK 的版本警告不会被传递依赖隐藏。

儿童/家庭场景关闭不必要的归因、精确位置和个性化广告，并保留配置证据。

## Ads 与 Mediation

建立广告网络、瀑布流/竞价适配器、素材过滤器和服务端配置的完整清单。

对每个网络确认是否需要 ATT、是否声明广告标识、是否属于 Families 自认证范围，以及是否存在地区性供应商切换。

不要只根据“没有展示广告”判断不收集数据；初始化 SDK、预取素材和崩溃日志也可能产生网络数据。

## Crash / APM

检查堆栈、面包屑、设备属性、网络 URL 和日志是否包含个人数据、提示词、令牌或儿童内容。

把 Debug 和 Release 的初始化配置分开审计；Release 关闭调试端点，采样率和保留时间写入控制台配置记录。

## Social Login、Payment、WebView 与 AI

第三方登录要与 [Apple 4.8 专题](../../apple-app-store/rejections/guideline-4-8-sign-in-with-apple.zh-CN.md)一起审计；支付 SDK 不能把 IAP、银行卡或身份数据交给广告供应商。

WebView 应记录外部域名、Cookie、追踪脚本和退出路径。AI/LLM SDK 还要检查传输前的 5.1.2(i) 明确同意和每条输出的举报控制。

## CI 与发布前 SDK 审计 SOP

### iOS

1. 在干净环境锁定 `Podfile.lock` 和 `Package.resolved`。
2. 生成 Release archive，收集嵌入 Framework、二进制签名和 `PrivacyInfo.xcprivacy`。
3. 导出并阅读 Xcode Privacy Report PDF，逐一映射 SDK、数据类型和 Required Reason API。
4. 用设备网络观察 ATT 前后行为，确认拒绝后无 IDFA/跟踪发送。
5. 将 App Privacy、商店隐私答案和最终流量做差异审阅。

### Android、Flutter、React Native、Unity

1. 执行 `./gradlew dependencies` 并保存 Release 依赖树。
2. 读取最终合并 `AndroidManifest.xml`，标记 SDK 引入的权限和 Provider。
3. 将 `pubspec.lock`、Node lockfile、Unity 插件版本和 Gradle 版本加入审计包。
4. 在 Play SDK Index 核对 SDK 版本、漏洞、期限和修复版本。
5. 重做 Data Safety 与隐私政策，验证运行时网络流量和广告标识行为。

## 变更触发器

- 升级、替换或新增 SDK。
- 改变广告、归因、登录、支付、WebView 或 AI 供应商。
- 新增权限、Required Reason API、广告标识或远程配置。
- 目标受众、年龄分级、地区或家庭计划发生变化。
- Play SDK Index、Apple SDK 要求或供应商隐私行为发生变化。

## 交付记录模板

```text
Release/build: <sanitized version>
Direct and transitive SDKs: <locked inventory>
Apple evidence: <Privacy Manifest / Privacy Report / ATT>
Google evidence: <SDK Index / merged Manifest / Data Safety>
Runtime data changes: <fields, recipients, purpose, retention>
Owner and next review: <team, date>
```

官方来源：[Apple third-party SDK requirements](https://developer.apple.com/support/third-party-SDK-requirements/)、[Google Play SDK Index](https://play.google.com/sdks)、[Google SDK requirements](https://support.google.com/googleplay/android-developer/answer/12053663?hl=en)。
