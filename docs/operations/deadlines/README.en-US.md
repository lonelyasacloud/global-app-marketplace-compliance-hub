---
id: navigation.operations-deadlines
platform: operations
language: en-US
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-01-06
regions: [global]
topics: [deadlines, effective-date, release, maintenance]
source_url: https://support.google.com/googleplay/android-developer/table/12921780?hl=en
coverage_status: editorial-index
risk: high
owner: release
---

# Policy Deadlines & Upcoming Compliance Timeline

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](README.zh-CN.md) · 📍 **Navigate:** [Docs Index](../../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `operational` (Official operational guidance) · **Status:** `current` · **Checked:** `2026-12-06` · **Review due:** `2027-01-06` · **Official source:** [Primary Source](https://support.google.com/googleplay/android-developer/table/12921780?hl=en)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

Every tracked date must distinguish **binding effective dates (`effective_date`)**, **mandatory account declaration cutoffs**, **official blog previews (not yet listed on formal policy deadline tables)**, **recently passed price/tax cutoffs**, and **next KB review dates (`review_due`)**.

## 1. Master Cross-Platform Compliance Timeline (2026-12 – 2027-08, Verified 2026-12-06)

| Date / Window | Platform | Requirement & Scope | Official Channel Status | Local Topic |
| --- | --- | --- | --- | --- |
| **2026-12-03** (Passed) | Apple | Equalized app & one-time IAP price updates in Botswana, Colombia, Egypt, Rwanda, and Türkiye unless set as base storefront (subscriptions & manual pricing unaffected) | In effect—verify live prices in Pricing and Availability | [Tax, SaaS Attribute & Price Updates](../../apple-app-store/payments/tax-and-price-updates.en-US.md) |
| **2027-01-01** | Apple | California sales and use tax applies to `SaaS`, `App Store Software`, `Software Training Material`, `Dating`, and `Boosting` tax categories | Official notice (`4o5ie73a`)—review SaaS attributes before Jan 1 | [Tax, SaaS Attribute & Price Updates](../../apple-app-store/payments/tax-and-price-updates.en-US.md) |
| **2027-01-01** | US regulatory / both stores | California **AB 1043 (Digital Age Assurance Act)** reaches its statutory operative date; products using age assurance or platform Age Signal APIs must separately verify the statute, litigation/injunction posture, and current Apple/Google developer requirements | `regulatory`: statutory and platform implementation positions may differ; re-verify live sources before release | [US State Age Assurance & Age Signal APIs](../../regions/us/state-age-assurance-and-apis.en-US.md) |
| **2027-01-12** | Apple | Complete Shared Location and Dating & Relationships age-rating descriptors in App Store Connect for all apps | Official notice (`yxkh08us`) | [Age Rating Values & Definitions](../../apple-app-store/age-ratings/age-ratings.en-US.md) |
| **2027-01-27** | Google Play | Contacts & precise location minimum-scope preview, SMS/Call Log phone verification, and geofencing FGS changes take effect | Formal policy preview | [Contacts & Foreground Location](../../google-play/contacts-location-permissions/contacts-location-permissions.en-US.md) · [Foreground Services & Geofencing](../../google-play/foreground-services-and-geofencing/foreground-services-and-geofencing.en-US.md) |
| **2027-02-01** | Google Play | **All active developer accounts worldwide must complete Trader / Non-trader status declaration** (non-EEA/UK distributors may declare Non-trader; missing deadline risks update blocks or global removal) | Official Play Console Help (`answer/17594752`) | [Trader Status Declaration](../../google-play/trader-status-declaration/trader-status-declaration.en-US.md) |
| **2027-03-01** | Google Play | **Trader contact details displayed globally on Google Play** (including phone number and address for personal Trader accounts, D-U-N-S, and Terms of Service links) | Official Play Console Help (`answer/17594752`) | [Trader Status Declaration](../../google-play/trader-status-declaration/trader-status-declaration.en-US.md) |
| **2027-04** | Apple | Uploads to App Store Connect must use **iOS & iPadOS 27 SDK+** and **target iOS 15+** (tvOS/visionOS/watchOS must use 27 SDK+); iPhone Duo screenshots required | Live on **[Submitting](https://developer.apple.com/app-store/submitting/)** (not yet reflected on Upcoming Requirements) | [SDK & Minimum OS Target](../../apple-app-store/pre-submission/sdk-and-os-requirements.en-US.md) · [News Index](../../apple-app-store/news/news-rss-index.en-US.md) |
| **2027-04** | Google Play | Dedicated **foldable screenshots** required when publishing a new game or updating a game's store listing | **Official Blog preview** (not yet in `table/12921780`) | [Large-Screen & Foldable Game Requirements](../../google-play/games-foldables-and-large-screens/games-foldables-and-large-screens.en-US.md) |
| **2027-08** | Google Play | Games must meet at least **Tier 3 (Ready)** large-screen & foldable quality guidelines to publish new titles or updates | **Official Blog preview** (not yet in `table/12921780`) | [Large-Screen & Foldable Game Requirements](../../google-play/games-foldables-and-large-screens/games-foldables-and-large-screens.en-US.md) |

## 2. Official Timeline Portals

- **Google Play:** [Policy Operations Control Register](../../google-play/google-play-policy-operations/google-play-policy-operations.en-US.md) · [Official Deadlines Table](https://support.google.com/googleplay/android-developer/table/12921780?hl=en) · [Play Policies Timeline](https://developer.android.com/distribute/play-policies) · [Android Developers Blog](https://developer.android.com/blog)
- **Apple:** [Submitting](https://developer.apple.com/app-store/submitting/) · [Upcoming Requirements](https://developer.apple.com/support/upcoming-requirements/) · [Apple Developer News Index](../../apple-app-store/news/news-rss-index.en-US.md)

## 3. Date Governance Rules

- **Account for cross-page lag across official portals:** Apple's `Submitting` page frequently updates SDK/OS thresholds before `Upcoming Requirements`, and Google's Android Developers Blog or dedicated Help articles often announce milestones weeks before `table/12921780`.
- **Keep previews separate from current enforcement:** Never present a blog preview or future effective date as a currently active rejection ground.
- **Automated radar coverage:** `scripts/watch_upstream.py` monitors all 27 authoritative pages and RSS/Atom feeds simultaneously.
