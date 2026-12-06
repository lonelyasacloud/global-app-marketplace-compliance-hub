---
id: google-play.common-rejection-playbooks
platform: google-play
language: zh-CN
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [rejection, permissions, data-safety, app-access, store-listing, sdk, testing-tracks]
source_url: https://support.google.com/googleplay/android-developer/answer/9859455?hl=en
coverage_status: detailed-summary
risk: high
owner: platform-google
---

# Google Play 高频拒审排障剧本

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](common-rejection-playbooks.en-US.md) · 📍 **导航：** [Google Play 专题地图](../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `operational`（官方操作指南） · **状态：** `current` · **核查日：** `2026-12-06` · **下次复核：** `2027-03-06` · **官方入口：** [主来源](https://support.google.com/googleplay/android-developer/answer/9859455?hl=en)
> 本页为原创合规摘要与执行核对清单，英文官方页面与当前开发者协议是效力基准；发布决策前请重新核对实时原文。
<!-- kb-alert-end -->

> [!NOTE]
> 本页是 `operational` 排障摘要。政策条文、Console 当前提示和官方表单优先；案例中的标题、包名、账号和版本均为泛化示例。

## 使用方法：先复现，再提交

拒审处理不是只修改邮件中出现的一行文字。先把受影响版本、测试轨道、合并 Manifest、依赖锁文件、商店资料和审核账号固定下来。

每个剧本都按“根因 → 官方规则入口 → 证据 → 修复 → 提交说明”执行。

如果问题涉及账号暂停、终止或疑似钓鱼，先阅读[执行与申诉](../enforcement-and-appeals/enforcement-and-appeals.zh-CN.md)和[Action Required 邮件分流](../action-required-email-triage/action-required-email-triage.zh-CN.md)。

## 剧本 1：生产轨道修好了，旧测试包仍导致拒审

### 根因

`Production` 中的新 AAB 已修复，但 Open testing、Closed testing 或 Internal testing 仍有包含旧权限、旧 target SDK 或漏洞 SDK 的 version code。

草稿发布、暂停发布和测试轨道残留也可能继续出现在审核面，而不仅是当前生产版本。

### 核验

1. 打开 App bundle explorer，按 version code 列出所有构建。
2. 逐一进入 Production、Open、Closed、Internal testing。
3. 搜索 `READ_SMS`、`QUERY_ALL_PACKAGES`、`READ_MEDIA_IMAGES`、旧 target SDK 和已撤销依赖。
4. 保存轨道、版本、状态和处置动作的清单。

### 修复与提交

上传覆盖每条受影响轨道的合规 AAB，或按 Console 允许的流程停用、丢弃旧发布。

不要只重复提交 Production，也不要在审核队列中连续上传相同版本。提交说明写明每个轨道的 version code 和验证结果。

官方操作入口见 [App bundle explorer 与发布管理](../app-version-codes-and-apk-distribution/app-version-codes-and-apk-distribution.zh-CN.md) 和 [执行与申诉](../enforcement-and-appeals/enforcement-and-appeals.zh-CN.md)。

## 剧本 2：审核账号登录失败

### 根因

常见原因包括缺少演示账号、SMS OTP 或 MFA 阻塞、IP/地区限制、账号过期、空白初始化数据和审核员不知道下一步怎么走。

只给一个用户名和密码，而登录后还要求真实手机号、邀请、付费或复杂设备配对，同样不能视为可审查访问。

### 核验

在干净设备、Release 构建和无缓存状态下，用独立审查账号走完整流程。记录首次启动、登录、核心功能、退出登录和重装后的结果。

检查 `App content > App access` 中的说明是否包含：入口路径、账号、密码、必要的种子数据、地区说明和不应发生的 OTP 挑战。

### 修复与提交

提供不依赖实时短信、不受地区限制、权限最小化的静态演示账号，并预置足够但不含真实个人数据的样例。

若产品必须有受限能力，在 App access 中解释限制和可复现的替代路径，不要把审核员引向私聊或邮件外部验证。

参考 [Play Console 审核访问要求](../play-console-requirements/play-console-requirements.zh-CN.md) 和官方 [App access 帮助](https://support.google.com/googleplay/android-developer/answer/9859455?hl=en)。

## 剧本 3：敏感权限、醒目披露与声明视频

### 根因

`ACCESS_BACKGROUND_LOCATION`、`READ_MEDIA_IMAGES/VIDEO`、`QUERY_ALL_PACKAGES`、`READ_SMS/CALL_LOG`、`VpnService` 或 `AccessibilityService` 可能由应用或第三方 SDK 的 Manifest 合并带入。

没有核心功能必要性、没有独立的 Prominent Disclosure 和肯定同意、没有合格的 YouTube 声明视频，都会导致拒审。

### 核验

运行 `./gradlew :app:processReleaseMainManifest`，检查最终合并 Manifest，而不是只看源码 Manifest。

逐项证明权限与核心功能的直接关系、最小范围和用户可见流程。

确认醒目披露是独立页面，先于系统权限弹窗出现，并由用户主动同意；Privacy Policy 链接不能替代独立披露。

### 修复与提交

删除不必要的权限；对 SDK 引入的权限使用受控的 Manifest 合并规则，例如 `tools:node="remove"`，并在 Release 构建中验证结果。

一次性选图迁移到 Android Photo Picker；敏感权限需要声明时，提交真实的功能演示和符合要求的视频。

参考[敏感权限](../sensitive-permissions/sensitive-permissions.zh-CN.md)、[权限声明](../permissions-declaration/permissions-declaration.zh-CN.md)和[照片与视频权限](../photo-video-permissions/photo-video-permissions.zh-CN.md)。

## 剧本 4：Data Safety、隐私政策和账户删除不一致

### 根因

分析、广告、崩溃 SDK 可能把设备 ID、AAID、IP 或诊断数据发送到网络，但 Data Safety 仍填写“未收集”。隐私政策还可能是 PDF、404、登录墙或不支持公开访问的内部页面。

账户删除外部 URL 失效、只删除本地账号、不说明第三方数据处理，也会触发复核。

### 核验

从 Release 包启动并抓取经过授权的网络流量；对照 SDK 文档、合并依赖和实际事件。

逐一测试商店页、应用内隐私政策链接、账户删除入口和外部删除网页，不使用开发环境 mock 结果。

### 修复与提交

按实际数据类型、用途、共享对象、保留和删除流程更新 Data Safety 与隐私政策；保证外部页面无需登录即可访问且对移动端可用。

如果第三方 SDK 在更新后改变数据流，重新提交声明，不要沿用上一版本的答案。

参考[Data Safety](../data-safety/data-safety.zh-CN.md)、[账户删除](../account-deletion/account-deletion.zh-CN.md)和[用户数据](../user-data/user-data.zh-CN.md)。

## 剧本 5：Play SDK Index 中的过期或不合规 SDK

### 根因

打包的第三方 SDK 版本在 Play SDK Index 中被标记为不合规、存在漏洞或需要升级；转发依赖和预编译 AAR 也不能因为不在主仓库 Manifest 中就忽略。

### 核验

生成依赖树，锁定直接和传递依赖的版本、来源和最终 AAB 中的 SDK 签名。

在 Play SDK Index 查询名称、版本、警告、截止日期和修复版本；将结果与 Pod/Gradle/Flutter/Node 锁文件交叉核对。

### 修复与提交

升级到官方建议版本，删除不再使用的依赖并重新生成 Release 包。若升级会改变数据收集，重新检查 Data Safety、隐私政策和同意流程。

参考[第三方 SDK 要求](../sdk-requirements/sdk-requirements.zh-CN.md)和[广告 ID](../advertising-id/advertising-id.zh-CN.md)。

## 剧本 6：商店元数据、冒充与 Families 广告不匹配

### 根因

`#1`、`Best`、`Free` 等无证据的绝对化或价格表述，第三方品牌 Logo/名称出现在图标和截图，或面向一般/儿童受众的应用展示高成熟度广告素材，可能被视为虚假陈述、冒充或受众不匹配。

### 核验

把商店标题、短描述、完整描述、图标、截图、视频、应用内页面和广告素材放在同一份发布包中审阅。

验证每个比较、排名、免费承诺和品牌授权；按目标受众、内容分级和广告 SDK 的 Families 资格检查展示内容。

### 修复与提交

移除无法证明的绝对化表述，使用自有品牌和已授权素材，保证商店资料与当前二进制一致。

面向儿童或一般家庭受众时，使用符合计划要求的广告 SDK 和素材筛选；不能靠在审核地区隐藏高风险广告。

参考[冒充身份](../impersonation/impersonation.zh-CN.md)、[虚假陈述](../misrepresentation/misrepresentation.zh-CN.md)、[广告与推广](../ads-and-advertising/ads-and-advertising.zh-CN.md)和[Families 自认证广告](../families-self-certified-ads-program/families-self-certified-ads-program.zh-CN.md)。

## 提交前统一核对表

- [ ] 所有轨道、草稿发布和 version code 已审计。
- [ ] Release 包能在无 OTP、无地区锁、无登录墙的条件下让审核员完成核心流程。
- [ ] 最终合并 Manifest、权限、SDK 版本与 Data Safety 一致。
- [ ] Prominent Disclosure 先于系统权限弹窗，且用户有肯定操作。
- [ ] 隐私政策、账户删除和 App access 页面可公开访问。
- [ ] 元数据、图标、截图、视频、广告和实际功能一致。
- [ ] 提交说明包含修复、验证、受影响版本和剩余限制。

## 复盘记录模板

```text
Issue category: <policy / access / permission / data safety / sdk / metadata>
Affected version codes and tracks: <sanitized list>
Root cause: <reproducible fact>
Fix: <code, declaration, listing, or track action>
Verification: <clean install / release build / console path>
Evidence location: <controlled ticket, never private data in this repository>
Residual risk and next review date: <owner and date>
```

本页的通用拒审模式是操作信号，实际裁量仍以 Google Play 当前政策、Console 通知和开发者协议为准。
