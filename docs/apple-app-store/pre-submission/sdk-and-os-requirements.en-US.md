---
id: apple.pre-submission.sdk-and-os-requirements
platform: apple
language: en-US
authority: normative
status: future-dated
kb_checked_at: 2026-12-09
review_due: 2027-03-09
effective_date: 2027-04-01
regions: [global]
topics: [submitting, sdk, xcode, minimum-os, ios-15, app-store-connect]
source_url: https://developer.apple.com/app-store/submitting/
source_url_zh: https://developer.apple.com/cn/app-store/submitting/
coverage_status: detailed-summary
risk: high
owner: platform-apple
---

# App Store Submission SDK & Minimum OS Target Requirements (April 2027 Update)

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](sdk-and-os-requirements.zh-CN.md) · 📍 **Navigate:** [Apple App Store Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!WARNING]
> **Authority:** `normative` (Official normative rule) · **Status:** `future-dated` · **Checked:** `2026-12-09` · **Review due:** `2027-03-09` · **Effective:** `2027-04-01` · **Official source:** [Primary Source](https://developer.apple.com/app-store/submitting/) · [Simplified Chinese](https://developer.apple.com/cn/app-store/submitting/)
> This page documents **upcoming or preview requirements**—keep future effective dates separate from current enforcement and verify the live official source before release.
<!-- kb-alert-end -->

This topic tracks both the currently enforced build requirements and the **April 2027 upload threshold** for **App Store Connect**—including **iOS & iPadOS 27 SDK** and the raised **iOS 15 minimum deployment target**. These upload gates apply globally across all storefronts.

## 1. Current vs. April 2027 Upload Requirements

| Platform & Dimension | Currently Enforced (as of 2026-12-06) | Starting April 2027 (Preview) | Operational Scope |
| --- | --- | --- | --- |
| **iOS & iPadOS Build SDK** | Xcode 26 or later + **iOS / iPadOS 26 SDK** (since April 28, 2026) | Must be built with the **iOS & iPadOS 27 SDK or later** (Xcode 27+) | Applies to **apps and games uploaded to App Store Connect** (new apps and updates) |
| **iOS & iPadOS Minimum Deployment Target** | **iOS 13 or later** (since September 9, 2026) | Must **target iOS 15 or later** | Teams supporting iOS 13 / iOS 14 devices must plan deprecation and user messaging ahead of April 2027 |
| **tvOS / visionOS / watchOS Build SDK** | Platform **26 SDK** (since April 28, 2026) | Must be built with **tvOS 27 SDK / visionOS 27 SDK / watchOS 27 SDK or later** | No simultaneous minimum deployment-target bump is stated for tvOS, visionOS, or watchOS on the Submitting page |
| **Already-live apps without new uploads** | Remain on the store | Scoped to builds **uploaded to App Store Connect**; Apple does not state that live apps without new uploads are removed automatically | Any urgent hotfix or compliance update after April 2027 will immediately hit the new upload gate |

### iPhone Duo Screenshots (April 2027, exact day TBD)

Apple’s [Screenshot specifications](https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications) state that apps submitted with the **iOS 27.1 SDK or later** will need iPhone Duo screenshots starting **April 2027**. The outer display is **1398×2034** pixels (2034×1398 landscape), and the inner display is **2007×2853** pixels (2853×2007 landscape). The [October 5, 2026 Developer News announcement](https://developer.apple.com/news/?id=kkphp5qo) uses the broader wording that any app or game submitted from April 2027 must include iPhone Duo screenshots. Plan to the stricter preparation interpretation; **iOS 27.0 App Store Connect Console behavior is not independently verified here and is not an exemption**, so prepare the assets and test the real account. Both official pages publish a month, not an exact day, so the schedule must remain month-only.

## 2. Cross-Page Discrepancies Verified on 2026-12-06

Apple's own pages currently show different update states—rely on **[Submitting](https://developer.apple.com/app-store/submitting/)** as the primary source for this gate:

1. **[Submitting](https://developer.apple.com/app-store/submitting/)** (and its Simplified Chinese convenience page [提交](https://developer.apple.com/cn/app-store/submitting/)) explicitly states that starting **April 2027**, iOS and iPadOS apps uploaded to App Store Connect must be built with the **iOS & iPadOS 27 SDK or later** and **target iOS 15 or later**.
2. **[Upcoming Requirements](https://developer.apple.com/support/upcoming-requirements/)** (as checked on `2026-12-06`) still lists only the already-active `September 9, 2026` (`iOS 13`) and `April 28, 2026` (`SDK 26`) rows and **has not yet been updated to reflect iOS 15 or SDK 27**.
3. The **[September 9, 2026 news post (`k1mtkt1k`)](https://developer.apple.com/news/?id=k1mtkt1k)** mentioned the April 2027 SDK 27 requirement without mentioning the `iOS 15` minimum target bump.
4. Plan alongside the companion April 2027 asset gate in **[Prepare and submit your apps for iPhone Duo (`kkphp5qo`)](https://developer.apple.com/news/?id=kkphp5qo)**; the [Screenshot specifications](https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications) page supplies the 27.1 SDK+ wording and dimensions, but does not establish an iOS 27.0 Console exemption.

## 3. Engineering & Release Readiness Checklist

- [ ] **Measure active & paying users on iOS 13 and iOS 14** and schedule a final legacy-compatible build before April 2027 if needed.
- [ ] **Test CI runners and third-party binary SDKs under Xcode 27** with `IPHONEOS_DEPLOYMENT_TARGET = 15.0`, and re-verify bundled [Privacy Manifests](../privacy/privacy-manifest.en-US.md) after upgrading vendor SDKs.
- [ ] **State the exact scope in internal release plans:** "Apps and games uploaded to App Store Connect starting April 2027 must use the iOS & iPadOS 27 SDK or later and target iOS 15 or later."

## 4. Official Sources & Related Topics

- [Submitting to the App Store (English)](https://developer.apple.com/app-store/submitting/) · [提交 (Simplified Chinese)](https://developer.apple.com/cn/app-store/submitting/)
- [Prepare and submit your apps for iPhone Duo (2026-10-05)](https://developer.apple.com/news/?id=kkphp5qo) · [Screenshot specifications](https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications)
- [Upcoming Requirements](https://developer.apple.com/support/upcoming-requirements/)
- [Pre-submission Checklist](submission-checklist.en-US.md) · [Policy Deadlines & Previews](../../operations/deadlines/README.en-US.md)
