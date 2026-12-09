---
id: navigation.operations-deadlines
platform: operations
language: en-US
authority: operational
status: current
kb_checked_at: 2026-12-09
review_due: 2027-01-09
regions: [global]
topics: [deadlines, store-compliance-calendar, effective-date, release, maintenance]
source_url: https://support.google.com/googleplay/android-developer/table/12921780?hl=en
coverage_status: editorial-index
risk: high
owner: release
---

# Store Compliance Calendar & Milestone Countdowns

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](README.zh-CN.md) · 📍 **Navigate:** [Docs Index](../../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `operational` (Official operational guidance) · **Status:** `current` · **Checked:** `2026-12-09` · **Review due:** `2027-01-09` · **Official source:** [Primary Source](https://support.google.com/googleplay/android-developer/table/12921780?hl=en)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

> 🗓️ [Interactive Monthly Calendar View (grid, multi-dimensional filters, and live countdowns)](https://lonelyasacloud.github.io/global-app-marketplace-compliance-hub/)

## 1. Confirmed Date Countdowns (`precision: day`, Baseline: `2026-12-09` Asia/Shanghai)

Only published exact dates that have not passed receive a countdown; month windows are never assigned synthetic days.

| Date | Days left | Platform | Category | Requirement, scope & action | Channel confidence | Policy topic & field playbook |
| --- | ---: | --- | --- | --- | --- | --- |
| `2027-01-01` | **23d** | Apple | Tax & billing | **Apple California SaaS and Four Software Tax Categories Take Effect**<br>Apps and in-app purchases sold in California, especially SaaS, software, training, dating, and boosting categories<br>**Action:** Review tax attributes, product categories, and California sales-tax settings in App Store Connect and retain the pricing/tax review record. | `public-official`<br>Apple Developer News (4o5ie73a) | [Policy topic](../../apple-app-store/payments/tax-and-price-updates.en-US.md) |
| `2027-01-01` | **23d** | Shared / US regulatory | Regulatory | **California AB 1043 Digital Age Assurance Act Operative Date**<br>Apps and services serving California users that handle age assurance or use platform Age Signal APIs<br>**Action:** Verify the statutory date separately from current Apple and Google implementation guidance; record litigation, injunction, Age Signal API, and product-data-flow decisions. | `regulatory-statute`<br>Statutory milestone and official platform Age Signal material | [Policy topic](../../regions/us/state-age-assurance-and-apis.en-US.md) |
| `2027-01-12` | **34d** | Apple | Questionnaire / declaration | **Apple Age-Rating Questionnaire Update Deadline (Shared Location and Dating & Relationships)**<br>All existing and newly updated App Store apps, especially social, location-sharing, dating, and romantic AI companion products<br>**Action:** Complete the new age-rating questions in App Store Connect; assess Shared Location and Dating & Relationships from actual product behavior, including the 18+ floor and Brazil A16/A18 impact where applicable. | `public-official`<br>Apple Developer News (yxkh08us) | [Policy topic](../../apple-app-store/age-ratings/age-ratings.en-US.md) · [Field playbook](../field-playbooks/apple-age-rating-2027-playbook.en-US.md) |
| `2027-01-27` | **49d** | Google Play | Technical / SDK | **Google Play Contacts, Location, SMS, and Geofencing Foreground-Service Requirements Take Effect**<br>Apps requesting Contacts, precise Location, SMS/Call Log permissions, or using geofencing foreground services<br>**Action:** Recheck minimum-scope permission declarations, phone verification, and foreground-service types; align product behavior, runtime permissions, and Play Console declarations item by item. | `public-official`<br>Google Play Developer official announcement | [Policy topic](../../google-play/contacts-location-permissions/contacts-location-permissions.en-US.md) |
| `2027-01-31` | **53d** | Apple | Questionnaire / declaration | **Apple China Mainland Existing-App Compliance Information Verification Deadline**<br>Existing apps available on the China mainland App Store; new apps are subject to the new flow immediately from 2026-11-16<br>**Action:** Complete the AIGC Services Declaration and Security Assessment Declaration in App Store Connect App Compliance, then confirm verification before the next version submission. | `public-official`<br>Apple App Store Connect official Help page | [Policy topic](../../regions/china/apple-app-store-release.en-US.md) · [Field playbook](../field-playbooks/apple-cn-aigc-compliance-playbook.en-US.md) |
| `2027-02-01` | **54d** | Google Play | Questionnaire / declaration | **Google Play Trader / Non-trader Status Declaration Deadline**<br>All active Google Play developer accounts<br>**Action:** Complete the Trader or Non-trader declaration in Play Console and retain the account-status and region-scope review record. | `public-official`<br>Google Play Developer official Help (answer/17594752) | [Policy topic](../../google-play/trader-status-declaration/trader-status-declaration.en-US.md) |
| `2027-03-01` | **82d** | Google Play | Questionnaire / declaration | **Google Play Trader Public Contact-Information Display Milestone**<br>Developer accounts declared as Trader and distributing on Google Play<br>**Action:** Verify that the public phone number, address, D-U-N-S details, and Terms of Service link are accurate and continuously reachable. | `public-official`<br>Google Play Developer official Help (answer/17594752) | [Policy topic](../../google-play/trader-status-declaration/trader-status-declaration.en-US.md) |


## 2. Month-Announced · Exact Date TBD (No Synthetic Day or Fake Countdown)

Each card keeps its own milestone and source; promote the original `event_id` only when an official exact day is published.

### 📅 2027-04

| Platform | Category | Independent milestone card | Scope & action | Official source & checked | Policy topic & field playbook |
| --- | --- | --- | --- | --- | --- |
| Apple | Screenshots / assets | **Apple iPhone Duo Screenshots for April 2027 Submissions** | Apps and games submitted to App Store Connect from April 2027; the current screenshot-specification page explicitly identifies iOS 27.1 SDK or later<br>**Action:** Prepare every app/game submission from April 2027 under the October 5, 2026 announcement, and test paired screenshots at 1398×2034 for the outer display and 2007×2853 for the inner display. iOS 27.0 Console behavior is not independently verified and must not be treated as an exemption; the official window is month-only. | [Screenshot specifications](https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications) · [Prepare and submit your apps for iPhone Duo](https://developer.apple.com/news/?id=kkphp5qo)<br>`2026-12-09` | [Policy topic](../../apple-app-store/pre-submission/sdk-and-os-requirements.en-US.md) |
| Apple | Technical / SDK | **Apple Minimum Deployment Target Moves to iOS 15+** | iOS/iPadOS apps planning submissions from April 2027 onward<br>**Action:** Verify the engineering deployment target, third-party SDKs, device coverage, and regression matrix separately; do not convert the month window into a day. | [Submitting to the App Store](https://developer.apple.com/app-store/submitting/)<br>`2026-12-09` | [Policy topic](../../apple-app-store/pre-submission/sdk-and-os-requirements.en-US.md) |
| Apple | Technical / SDK | **Apple iOS/iPadOS 27 SDK+ (and Other Platform 27 SDK+) Submission Requirement** | Teams submitting iOS, iPadOS, tvOS, visionOS, or watchOS builds to App Store Connect<br>**Action:** Put the build pipeline, Xcode version, minimum OS target, and screenshot assets into the April 2027 release window; no exact day is published. | [Submitting to the App Store](https://developer.apple.com/app-store/submitting/)<br>`2026-12-09` | [Policy topic](../../apple-app-store/pre-submission/sdk-and-os-requirements.en-US.md) |
| Google Play | Screenshots / assets | **Google Play Games: 1 Phone + At Least 3 Foldable Screenshots** | Games teams publishing a new game or updating a listing and needing to show the primary-orientation experience<br>**Action:** Prepare 1 phone and at least 3 foldable screenshots in the primary orientation and make asset review part of the game-listing release gate. | [Game quality for large screens and foldables](https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play)<br>`2026-12-09` | [Policy topic](../../google-play/games-foldables-and-large-screens/games-foldables-and-large-screens.en-US.md) · [Field playbook](../field-playbooks/google-play-adaptive-foldables-api37-playbook.en-US.md) |
| Google Play | Screenshots / assets | **Google Play General-App Submission: 2 Standard-Phone + 3 Foldable Screenshots** | Store-listing assets for new and updated General Android Apps<br>**Action:** Create an asset checklist with at least 2 standard-phone and 3 foldable screenshots, verifying that the set represents the same core experience; the month is announced but the exact day is TBD. | [Google Play adaptive quality standards](https://developer.android.com/blog/posts/google-play-adaptive-quality-standards)<br>`2026-12-09` | [Policy topic](../../google-play/games-foldables-and-large-screens/games-foldables-and-large-screens.en-US.md) · [Field playbook](../field-playbooks/google-play-adaptive-foldables-api37-playbook.en-US.md) |
| Google Play | Technical / SDK | **Google Play General-App Foldable Adaptive Quality Tier 3** | New and updated General Android Apps, especially apps distributed to foldable devices<br>**Action:** Validate fold/unfold continuity, resizability, and large-screen experience on the General Apps track; this is an official blog preview with no exact day and is not yet in the formal deadlines table. | [Google Play adaptive quality standards](https://developer.android.com/blog/posts/google-play-adaptive-quality-standards)<br>`2026-12-09` | [Policy topic](../../google-play/games-foldables-and-large-screens/games-foldables-and-large-screens.en-US.md) · [Field playbook](../field-playbooks/google-play-adaptive-foldables-api37-playbook.en-US.md) |

### 📅 2027-08

| Platform | Category | Independent milestone card | Scope & action | Official source & checked | Policy topic & field playbook |
| --- | --- | --- | --- | --- | --- |
| Google Play | Technical / SDK | **Google Play Games Large-Screen and Foldable Tier 3 (Ready) Baseline** | New and updated games, especially teams targeting the Ready quality baseline for large screens and foldables<br>**Action:** Separate game-quality tier, store-screenshot, and technical-compatibility evidence, and schedule a Tier 3 precheck early; only the month is published. | [Game quality for large screens and foldables](https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play)<br>`2026-12-09` | [Policy topic](../../google-play/games-foldables-and-large-screens/games-foldables-and-large-screens.en-US.md) · [Field playbook](../field-playbooks/google-play-adaptive-foldables-api37-playbook.en-US.md) |
| Google Play | Technical / SDK | **Google Play General-App Target API 37 (Android 17)** | New and updated General Android Apps, especially apps affected by Android 17 resizability and orientation restrictions<br>**Action:** Include targetSdk, orientation strategy, fold/unfold continuity, and large-screen regression in engineering and release review; the official window is August 2027 with no exact day. | [Google Play adaptive quality standards](https://developer.android.com/blog/posts/google-play-adaptive-quality-standards)<br>`2026-12-09` | [Policy topic](../../google-play/target-api/target-api-level.en-US.md) · [Field playbook](../field-playbooks/google-play-adaptive-foldables-api37-playbook.en-US.md) |


## 3. Recently Effective Checkpoints

These checkpoints are not counted as upcoming; any day-precision card earlier than a new `snapshot_date` moves here automatically.

<details>
<summary>Expand recently effective checkpoints</summary>

| Date | Platform | Checkpoint | Scope & close-out action | Policy topic & field playbook |
| --- | --- | --- | --- | --- |
| `2026-12-03` | Apple | **Apple Five-Storefront One-Time App and IAP Price Equalization Review** | Teams selling one-time apps or IAP in storefronts such as Botswana, Colombia, Egypt, Rwanda, or Türkiye<br>**Close-out:** Review actual prices, base storefront, and exception settings in Pricing and Availability; auto-renewable subscriptions and manual pricing are outside this card. | [Policy topic](../../apple-app-store/payments/tax-and-price-updates.en-US.md) |

</details>

## 4. Calendar Governance Rules & Official Portals

- Promote `month` → `day` in place: keep the unique `event_id`, populate the official date, and append to `history`; never duplicate a card or create a fake countdown.
- `public-official` means a public official page states the date or month; `official-blog-preview` means an official blog preview that remains separate from the formal deadline table; `regulatory-statute` marks a statutory milestone.
- Google Play: [Official deadlines table](https://support.google.com/googleplay/android-developer/table/12921780?hl=en) · [Android Developers Blog](https://developer.android.com/blog)
- Apple: [Submitting](https://developer.apple.com/app-store/submitting/) · [Upcoming Requirements](https://developer.apple.com/support/upcoming-requirements/) · [Developer News](https://developer.apple.com/news/)
