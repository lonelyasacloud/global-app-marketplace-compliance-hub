---
id: operations.templates.review-notes-and-demo-pack
platform: operations
language: zh-CN
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [templates, review-notes, app-access, demo-video, hardware, permissions, iap]
source_url: https://developer.apple.com/help/app-review/before-submitting-for-review/complete-review/
coverage_status: detailed-summary
risk: high
owner: release
---

# 提审备注与演示视频可复制模板

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](review-notes-and-demo-pack.en-US.md) · 📍 **导航：** [文档目录](../../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `operational`（官方操作指南） · **状态：** `current` · **核查日：** `2026-12-06` · **下次复核：** `2027-03-06` · **官方入口：** [主来源](https://developer.apple.com/help/app-review/before-submitting-for-review/complete-review/)
> 本页为原创合规摘要与执行核对清单，英文官方页面与当前开发者协议是效力基准；发布决策前请重新核对实时原文。
<!-- kb-alert-end -->

## 先判断提交形式

| 实际问题 | 优先提交 | 需要证明的事实 |
| --- | --- | --- |
| 审核员无法登录或找不到入口 | Review Notes / App access | 静态账号、角色、路径、无 OTP、无地区或 VPN 阻断 |
| 需要真实硬件、蓝牙或 IoT 配对 | Review Notes + 未剪辑视频 | 物理设备、配对步骤、公开说明的演示/模拟入口 |
| 后台定位、音频或 VoIP 是核心功能 | 权限说明与演示 | 用户主动触发、可见指示器、前台 API 不足的原因 |
| 付费墙、订阅或恢复购买不明显 | Review Notes | Sandbox 测试路径、Restore Purchases 入口、产品 ID |

## 模板 1：账号访问与多角色说明

用途：App Store Connect `App Review Information > Notes` 与 Google Play Console `App content > App access`。账号必须是不需要短信、TOTP、真实手机号或地区切换的合成审查账号。

```text
App / package / bundle:
- App name: <App Name>
- Package or bundle ID: <com.example.app>
- Build / version: <Version and Build Number>

Reviewer account:
- Username: reviewer-demo@example.invalid
- Password: <STATIC_DEMO_PASSWORD_NO_OTP>
- OTP / 2FA / phone verification: Not required for this synthetic review account.
- Geo-IP, VPN, or country restriction: None. The account can be used from the reviewer's network.

Available roles:
1. Standard User: reviewer-demo@example.invalid
   Path: Open <App Name> > Sign in > choose Standard User > Home > <Feature Name>.
2. Creator / Admin: <CREATOR_DEMO_USERNAME>
   Path: Open <App Name> > Sign in > choose Creator/Admin > Dashboard > <Creator Feature>.

Exact review path:
1. Launch <App Name>.
2. Tap <Entry Button> on the welcome screen.
3. Enter the credentials above; no OTP is requested.
4. Tap <Menu Name> > <Feature Name>.
5. Use the pre-seeded item named <Seeded Test Item>.
6. Expected result: <Expected Reviewable Outcome>.

The review account contains synthetic data only. No live customer data is used, and no payment or external contact is required to reach the feature.
```

填写时要同时更新两个平台的角色和路径，不能只写“请正常登录”。如果产品有角色权限差异，说明每个账号能看到的功能和预置数据。

## 模板 2：硬件、BLE 或 IoT Companion App

用途：Guideline 2.1 或需要实际硬件才能完整验证的功能。模拟模式必须是公开记录的审查辅助入口，不得伪装成隐藏开关或后门。

```text
Hardware review note — <App Name>

The core feature <Feature Name> communicates with the physical <Device Type> over <Bluetooth LE / USB / Wi-Fi>. A physical <Device Type> is required for the complete live flow.

Physical-device path:
1. Turn on the synthetic device labelled <Device Label>.
2. In <App Name>, tap <Menu> > Add Device > <Device Type>.
3. Select <Device Label> and confirm the pairing code <PAIRING_CODE_PLACEHOLDER>.
4. Tap <Start Feature>; the indicator <Visible Indicator> confirms the active session.

Reviewer Demo / Simulation Mode:
1. From the welcome screen, tap <Menu> > Review Tools > Demo Mode.
2. Enter the documented review code <DEMO_MODE_CODE>.
3. Choose <Simulated Device Profile> to reproduce the same user-visible workflow without hardware.
4. Demo Mode is an explicitly documented review aid, not a hidden switch, and is unavailable to ordinary production users.

Unedited physical-device video:
- URL: <UNLISTED_DEMO_VIDEO_URL>
- The video shows the physical iOS device, the device label, pairing, and the complete user-visible result without heavy post-editing.
- Captions: English captions are enabled.
```

视频链接必须在提交前用无到期、可访问的 unlisted URL 替换；不要上传包含真实序列号、住址或内部控制台画面的原片。

## 模板 3：后台定位、音频或 VoIP 核心功能说明

```text
Background capability justification — <App Name>

Capability requested: <Background Location / Background Audio / VoIP>
User-initiated trigger: The user taps <Start Button> after selecting <User-Visible Task>.
Visible indicator: <Status Bar / In-App Banner / Call Screen> remains visible while the active session is running.
User benefit: The capability lets the user <Concrete User Outcome>, which is the core function described in the store listing.

Why foreground-only APIs are insufficient:
- The user expects <Feature> to continue during <locked screen / an active call / a route in progress>.
- Stopping when the app is not foregrounded would interrupt <specific safety, communication, or recording outcome>.
- The app stops the capability when <user action or end condition> occurs and does not run it for unrelated background work.

Test path:
1. Open <App Name> > <Feature Menu>.
2. Tap <Start Button> and confirm the visible disclosure.
3. Lock the device or switch apps.
4. Observe <Visible Indicator> and the expected result <Expected Outcome>.
5. Tap <Stop Button>; the capability ends immediately.
```

不要把“后台运行更方便”当作理由；填写具体用户触发、可见状态和停止条件。

## 模板 4：IAP、订阅与恢复购买定位

```text
In-App Purchase and subscription review path — <App Name>

Store environment: <Apple Sandbox / Google Play License Tester>
Product or subscription: <PRODUCT_ID_OR_SUBSCRIPTION_NAME>

Navigation:
1. Launch <App Name> and sign in with reviewer-demo@example.invalid.
2. Tap <Account or Settings> > <Premium / Plans>.
3. Select <Plan Name> to open the paywall.
4. The price, renewal interval, trial terms, and cancellation information are shown before purchase.
5. Use the platform's test purchase account; no real charge is required.
6. To restore access, return to <Account or Settings> > <Restore Purchases> and tap the button.
7. Expected result: <Restored Entitlement Result>.

The app does not require an external payment page to complete the in-app purchase flow. Active subscriptions can be managed through <Apple or Google subscription management path>.
```

## 模板 5：Guideline 4.8 登录豁免说明

只有在确实满足第一方账号、企业/教育账号或其他官方豁免条件时使用，并先阅读 [Guideline 4.8 专题](../../apple-app-store/rejections/guideline-4-8-sign-in-with-apple.zh-CN.md)。

```text
Guideline 4.8 exemption note — <App Name>

Login type: <First-party account / Enterprise account / Education institution account>
Why this is not a third-party social login:
- The account is issued and managed by <Organization or First-Party Service>.
- Users cannot create a general-purpose consumer account through this login.
- The login is restricted to <Eligible Users or Organization Domain>.

Reviewer path:
1. Launch <App Name> > <Sign-in Entry>.
2. Tap <Enterprise or Education Login>.
3. Use reviewer-demo@example.invalid with <STATIC_DEMO_PASSWORD_NO_OTP>.
4. The app displays <Organization Scope> and does not offer an unrelated social identity provider.

We understand that a different account model or a public third-party social login may require Sign in with Apple. This note describes only the shipped flow in build <Version and Build Number>.
```

## 60–90 秒演示视频分镜与旁白

| 时间 | Apple：硬件/功能演示视频 | Google Play：敏感权限 unlisted 视频 |
| --- | --- | --- |
| 00:00–00:10 | 物理 iOS 设备、应用图标和 `<App Name>` 同时入镜；显示真实硬件标签。 | 显示应用图标、应用名、包名 `<com.example.app>` 和构建版本。 |
| 00:10–00:25 | 在设备上进入 `<Feature>`，展示真实配对或硬件操作，不用重剪隐藏等待过程。 | 进入功能入口，完整展示独立的 Prominent Disclosure 弹窗。 |
| 00:25–00:40 | 展示用户点击 `<Start>` 后的可见状态与硬件反馈。 | 用户点击肯定同意，再出现 Android OS runtime permission 对话框；不要用点击空白或返回键触发。 |
| 00:40–00:75 | 从硬件输入到应用结果完成一遍端到端流程。 | 展示权限授予后核心功能端到端工作，并说明数据用途。 |
| 00:75–00:90 | 显示结果、停止按钮和设备状态；保留必要的自然操作。 | 回到功能结果页，确认 YouTube 设置为 public 或 unlisted、链接未过期且不要求登录。 |

```text
Narration script / 旁白脚本

00:00–00:10 — This is <App Name>, build <Version and Build Number>, running on a physical device. The package or bundle is <com.example.app>.
00:10–00:25 — I open <Feature> from <Menu Path>. The app displays the full disclosure before requesting any operating-system permission.
00:25–00:40 — I tap <Allow or Continue> to give affirmative consent. Only now does the OS permission prompt appear.
00:40–00:75 — The user-visible feature is now active. The app uses <Permission or Hardware> for <Concrete Purpose>, and the visible result is <Expected Outcome>.
00:75–00:90 — I stop the session. The video is an unedited or lightly edited review recording, with English captions, and the review link is <UNLISTED_DEMO_VIDEO_URL>.
```

## ❌ 高频踩坑反例（切勿照抄）

```text
WRONG: "Please review the app normally; all features are easy to find."
WRONG: "Use any account and contact us if login fails."
WRONG: "The hardware mode is hidden behind a secret gesture."
WRONG: Triggering the OS permission dialog before an in-app disclosure or by tapping outside the modal.
WRONG: A private, expired, heavily edited, emulator-only, or login-gated demo video.

REPLACE WITH: A static synthetic account, exact tap path, documented review mode, physical-device evidence, and a truthful public/unlisted link.
```
