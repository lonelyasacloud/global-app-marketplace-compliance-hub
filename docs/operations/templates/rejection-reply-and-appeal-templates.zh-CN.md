---
id: operations.templates.rejection-reply-and-appeals
platform: operations
language: zh-CN
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [templates, rejection, appeals, resolution-center, play-console, testing-tracks]
source_url: https://support.google.com/googleplay/android-developer/answer/9899142?hl=en
coverage_status: detailed-summary
risk: high
owner: release
---

# 拒审回复与正式申诉可复制模板

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](rejection-reply-and-appeal-templates.en-US.md) · 📍 **导航：** [文档目录](../../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `operational`（官方操作指南） · **状态：** `current` · **核查日：** `2026-12-06` · **下次复核：** `2027-03-06` · **官方入口：** [主来源](https://support.google.com/googleplay/android-developer/answer/9899142?hl=en)
> 本页为原创合规摘要与执行核对清单，英文官方页面与当前开发者协议是效力基准；发布决策前请重新核对实时原文。
<!-- kb-alert-end -->

## Reply 还是 New Binary？

| 判断 | 适合 Resolution Center / Console 回复 | 适合新构建或重提包 |
| --- | --- | --- |
| 账号、测试入口、截图、描述遗漏 | 先回复事实、静态凭据和路径 | 只有当前包的入口或行为确实需要修改时 |
| 代码、权限、SDK、Manifest 或 AAB 仍不合规 | 回复不能替代修复 | 提交修复后的版本，并保留旧包/测试轨道审计证据 |
| 审核员误解了已存在的功能 | 用四段式事实回复和视频/截图 | 只有证据无法在当前包中体现时 |
| Google Play 某测试轨道仍挂着旧 versionCode | 先在 Console 逐轨修正，再提交说明 | 确认 Production、Open、Closed、Internal 都已清理或替换 |

## 模板 1：Apple Guideline 2.1 事实回复

适用：Information Needed、访问失败、未找到功能或休眠功能澄清。回复必须有四个区块，不要声称审核员“看错了”而不提供路径。

```text
Subject: Guideline 2.1 — Access and feature verification for <App Name> <Version and Build Number>

1. Root cause of the reviewer block
The review was blocked because <precise reproducible issue: missing path / expired credential / dormant feature state>. We confirmed the issue on build <Version and Build Number> and did not rely on an undocumented switch.

2. Updated static credentials and exact path
Username: reviewer-demo@example.invalid
Password: <STATIC_DEMO_PASSWORD_NO_OTP>
OTP or phone verification: Not required.
Path: Launch <App Name> > <Menu> > <Feature> > <Action>.
Expected result: <Observable Result>.

3. No undocumented or hidden switches
All review-relevant features are reachable from the documented UI path above. <Demo Mode, if applicable> is disclosed in Review Notes at <Documented Entry Path>; it is not an undisclosed production backdoor.

4. Verification attachments
- Build: <Version and Build Number>
- Evidence video: <UNLISTED_DEMO_VIDEO_URL>
- Screenshot set: <SCREENSHOT_SET_REFERENCE>
- Relevant change or configuration: <CHANGE_REFERENCE>

Please re-review the exact path above. We will keep the synthetic account available throughout review.
```

## 模板 2：Apple Guideline 4.2 / 4.3 功能价值回复

适用：需要证明真实原生能力、设备能力、离线价值或与移动网页不同的用户工作流；如果产品确实只适合组织内部使用，应诚实说明转向 Custom Apps，而不是夸大公开市场价值。

```text
Subject: Guideline 4.2 / 4.3 — Product capability and audience clarification for <App Name>

Feature-value inventory:
- Native OS APIs: <Core Location / Bluetooth LE / HealthKit / Camera / Background Tasks>
- Physical-device capability: <Hardware or sensor interaction>
- Offline capability: <Specific workflow that works without network>
- User workflow that differs from mobile web: <Concrete steps and outcome>
- Primary audience: <Audience and legitimate use case>
- Review path: <Exact in-app path>

The app's value is <specific user outcome>. A mobile web page cannot provide <device, offline, notification, sensor, or secure-container capability> because <technical reason>.

Evidence:
- Physical-device or feature video: <UNLISTED_DEMO_VIDEO_URL>
- Test account: reviewer-demo@example.invalid / <STATIC_DEMO_PASSWORD_NO_OTP>
- Build and screenshots: <Version and Build Number> / <SCREENSHOT_SET_REFERENCE>

If Apple determines that this workflow is intended only for a private organization or education group, we are prepared to distribute it through Apple Business Manager Custom Apps rather than represent it as a general public consumer app.
```

## 模板 3：App Review Board 正式申诉

仅当 Resolution Center 已经完成事实澄清、团队仍认为规则适用错误时使用。请先阅读 [审核流程与申诉专题](../../apple-app-store/review-workflow/review-workflow.zh-CN.md)。

```text
Subject: App Review Board appeal — <App Name> — <Version and Build Number>

1. Cited guideline and decision
The review decision cites Guideline <2.1 / 4.2 / 4.3 / 4.8> and states: <brief factual summary of the decision>.

2. Objective technical fact
In the submitted build, a reviewer can reproduce <behavior> through <exact path>. The app uses <API or capability> and presents <disclosure or UI state>. Evidence: <UNLISTED_DEMO_VIDEO_URL> and <SCREENSHOT_SET_REFERENCE>.

3. Alignment with the guideline
We believe the shipped behavior aligns with <specific guideline requirement> because <short, testable reasoning>. We are not claiming an exemption that does not apply, and we have removed <non-applicable or misleading metadata>.

4. Requested review
After the Resolution Center exchange on <DATE_PLACEHOLDER>, we request an independent review of the cited rule against build <Version and Build Number>. We can provide additional reproducible evidence through the official channel.

Developer: <Developer or Organization Name>
Contact: <REVIEW_CONTACT_EMAIL>
```

## 模板 4：Google Play 重提说明与全轨道 clean-slate 审计

先阅读 [常见拒审剧本](../../google-play/common-rejection-playbooks/common-rejection-playbooks.zh-CN.md)，尤其是测试轨道残包检查。下方表格必须由 Console 实际截图或导出记录支持。

```text
Google Play remediation submission — <App Name> (<com.example.app>)

Policy issue: <Policy Category>
Offending versionCode: <OLD_VERSION_CODE>
Corrected versionCode: <NEW_VERSION_CODE>

We removed or corrected <permission / SDK / disclosure / metadata issue> in <NEW_VERSION_CODE>. Before resubmission, we audited every track and confirmed the old artifact is no longer active or reachable:

Track                         Active versionCode        Old code superseded/deactivated   Evidence
Production                    <PRODUCTION_VERSION>      <yes/no>                          <EVIDENCE_REFERENCE>
Open testing                  <OPEN_VERSION>            <yes/no>                          <EVIDENCE_REFERENCE>
Closed testing - <TRACK>      <CLOSED_VERSION>          <yes/no>                          <EVIDENCE_REFERENCE>
Internal testing              <INTERNAL_VERSION>        <yes/no>                          <EVIDENCE_REFERENCE>

The corrected build was tested with <STATIC_TEST_ACCOUNT_OR_TEST_PATH>. The merged manifest, Data Safety answers, store listing, and screenshots match the submitted artifact. Please review <NEW_VERSION_CODE>.
```

## 模板 5：Google Play 政策执行或暂停申诉

适用：政策误判、账号执行或暂停处置。请根据 [Google Play 申诉入口](https://support.google.com/googleplay/android-developer/answer/9899142?hl=zh-CN) 和账号恢复说明（180 天窗口）提交，不要创建新包名绕过处置。

```text
Google Play policy enforcement appeal — <Developer or Organization Name>

Account: <DEVELOPER_ACCOUNT_IDENTIFIER>
App / package: <App Name> / <com.example.app>
Notice date: <DATE_PLACEHOLDER>
Notice reference: <CASE_REFERENCE>

1. Erroneous-flag evidence
The notice identifies <policy category>. We believe the flag is incorrect because <objective fact>. Reproduction path: <CONSOLE_OR_APP_PATH>. Evidence: <EVIDENCE_REFERENCE>.

2. Corrective engineering record
Even where we disagreed with the flag, we completed <remediation> in commit or build <CHANGE_REFERENCE>. We audited Production, Open testing, Closed testing - <TRACK>, and Internal testing.

3. Account and related-app controls
We reviewed <related apps, users, permissions, and payment profile> and found <truthful result>. We have not bypassed enforcement with a new package or account.

4. Requested action
Please review the attached evidence and restore <app or account scope> if the policy record confirms compliance. We will respond through the official Console or appeal channel and can provide additional logs without exposing user data.
```

## ❌ 高频踩坑反例（切勿照抄）

```text
WRONG: "The reviewer is wrong and must approve this immediately."
WRONG: Uploading a new binary when the only problem is an absent review path or stale credential.
WRONG: Claiming every testing track is clean without listing active versionCode values.
WRONG: Omitting the package name, build number, policy category, or evidence reference.
WRONG: Creating a new package name or developer account to bypass an enforcement decision.

REPLACE WITH: A cited rule, reproducible facts, exact paths, track-by-track evidence, and a narrow request.
```
