---
id: operations.templates.review-notes-and-demo-pack
platform: operations
language: en-US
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

# Review Notes & Demo Video Copy-Paste Templates

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](review-notes-and-demo-pack.zh-CN.md) · 📍 **Navigate:** [Docs Index](../../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `operational` (Official operational guidance) · **Status:** `current` · **Checked:** `2026-12-06` · **Review due:** `2027-03-06` · **Official source:** [Primary Source](https://developer.apple.com/help/app-review/before-submitting-for-review/complete-review/)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

## Choose the submission artifact

| Situation | Primary artifact | Facts to prove |
| --- | --- | --- |
| The reviewer cannot sign in or find the feature | Review Notes / App access | Static account, roles, path, no OTP, no geo-IP or VPN block |
| A real hardware, Bluetooth, or IoT pairing flow is required | Review Notes + unedited video | Physical device, pairing steps, documented demo/simulation entry |
| Background location, audio, or VoIP is core | Permission note and demo | User initiation, visible indicator, and why foreground APIs are insufficient |
| A paywall, subscription, or restore flow is hard to locate | Review Notes | Sandbox path, Restore Purchases location, and product identifier |

## Template 1: Account access and multiple roles

Use this for App Store Connect `App Review Information > Notes` and Google Play Console `App content > App access`. The account must be synthetic and must not require SMS, TOTP, a real phone number, or a region switch.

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

Keep the role names and paths identical in both store forms. Do not write “log in normally”; state what each account can see and which data is pre-seeded.

## Template 2: Hardware, BLE, or IoT companion app

Use this for Guideline 2.1 or any feature that cannot be fully verified without a physical device. A simulation mode must be documented for review, not disguised as a secret switch or backdoor.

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

Replace the video slot with a non-expiring, accessible unlisted URL before submission. Do not upload footage containing real serial numbers, addresses, or private Console screens.

## Template 3: Background location, audio, or VoIP justification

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

“It is more convenient in the background” is not a justification. State the user trigger, visible state, and stop condition.

## Template 4: IAP, subscriptions, and restore navigation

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

## Template 5: Guideline 4.8 login exemption note

Use this only when the first-party, enterprise, education, or another official exemption genuinely applies. Read the [Guideline 4.8 playbook](../../apple-app-store/rejections/guideline-4-8-sign-in-with-apple.en-US.md) first.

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

## 60–90 second demo video storyboard and narration

| Time | Apple: hardware / feature demo | Google Play: sensitive-permission unlisted video |
| --- | --- | --- |
| 00:00–00:10 | Show the physical iOS device, app icon, `<App Name>`, and the real hardware label. | Show the app icon, app name, package `<com.example.app>`, and build version. |
| 00:10–00:25 | Enter `<Feature>` on the device and show real pairing or hardware interaction without edits that hide waiting. | Open the feature entry and show the standalone Prominent Disclosure modal in full. |
| 00:25–00:40 | Show the user tapping `<Start>` and the visible hardware feedback. | The user gives affirmative consent; only then show the Android OS runtime permission dialog. Do not trigger it by tapping outside or pressing Back. |
| 00:40–00:75 | Complete the end-to-end flow from hardware input to the app result. | Show the core feature working end to end and state the data purpose. |
| 00:75–00:90 | Show the result, stop control, and device state with natural interaction. | Return to the result, and confirm YouTube is public or unlisted, unexpired, and not login-gated. |

```text
Narration script / 旁白脚本

00:00–00:10 — This is <App Name>, build <Version and Build Number>, running on a physical device. The package or bundle is <com.example.app>.
00:10–00:25 — I open <Feature> from <Menu Path>. The app displays the full disclosure before requesting any operating-system permission.
00:25–00:40 — I tap <Allow or Continue> to give affirmative consent. Only now does the OS permission prompt appear.
00:40–00:75 — The user-visible feature is now active. The app uses <Permission or Hardware> for <Concrete Purpose>, and the visible result is <Expected Outcome>.
00:75–00:90 — I stop the session. The video is an unedited or lightly edited review recording, with English captions, and the review link is <UNLISTED_DEMO_VIDEO_URL>.
```

## ❌ Instant-Rejection Anti-Patterns / 高频踩坑反例

```text
WRONG: "Please review the app normally; all features are easy to find."
WRONG: "Use any account and contact us if login fails."
WRONG: "The hardware mode is hidden behind a secret gesture."
WRONG: Triggering the OS permission dialog before an in-app disclosure or by tapping outside the modal.
WRONG: A private, expired, heavily edited, emulator-only, or login-gated demo video.

REPLACE WITH: A static synthetic account, exact tap path, documented review mode, physical-device evidence, and a truthful public/unlisted link.
```
