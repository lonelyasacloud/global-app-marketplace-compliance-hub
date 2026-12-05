---
id: shared.payments.billing-matrix
platform: shared
language: en-US
authority: operational
status: current
kb_checked_at: 2026-12-05
review_due: 2027-03-05
regions: [global, EU, EEA, US]
topics: [payments, iap, play-billing, subscriptions, external-purchase]
source_url: https://developer.apple.com/app-store/review/guidelines/#business
source_url_google: https://support.google.com/googleplay/android-developer/answer/9858738?hl=en
coverage_status: comparison-matrix
risk: high
owner: payments
---

# Dual-Store Billing, Subscriptions & External Links Matrix (Apple IAP ↔ Google Play Billing)

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](billing-and-external-links-matrix.zh-CN.md) · 📍 **Navigate:** [Shared Controls](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `operational` (Official operational guidance) · **Status:** `current` · **Checked:** `2026-12-05` · **Review due:** `2027-03-05` · **Official source:** [Primary Source](https://developer.apple.com/app-store/review/guidelines/#business)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

Monetization compliance combines **global baseline rules** with **strictly scoped regional programs (EU DMA/EEA, US storefront rules, and local pilots)**. Never ship a regional external-link or alternative-billing flow globally without storefront gating and approved program enrollment.

## 1. Global Rules & Regional Programs Side by Side

| Monetization Area | Apple App Store (StoreKit / Guideline 3.1) | Google Play (Play Billing / Payments Policy) | Architectural & Review Red Lines |
| --- | --- | --- | --- |
| **In-app digital goods & memberships** | Must use **Apple In-App Purchase (IAP)** by default (feature unlocks, ad removal, virtual currency, cloud quota, digital/AI subscriptions). | Must use **Google Play Billing** by default (game items, ad removal, subscriptions, digital content, or in-app AI credits). | Never embed unapproved third-party web checkouts or hidden H5 top-up routes for digital goods outside an enrolled regional program. |
| **Physical goods & real-world services** | Physical goods or person-to-person real-world services consumed outside the app (ride-hailing, food delivery, physical retail) must use payment methods other than IAP. | Physical goods and offline services do not use Play Billing. | Mixed bundles combining digital app perks with offline services require careful decomposition before submission. |
| **Cross-platform consumption (Multiplatform)** | Users may consume content/subscriptions purchased on the web inside the app (3.1.3(b)), but **anti-steering rules prohibit external purchase links or calls-to-action** without an eligible regional rule/entitlement. | Users may sign in to consume cross-platform entitlements, while in-app steering/linking to external web checkout remains restricted outside enrolled programs. | Audit embedded WebViews, Help/FAQ articles, and support chatbots—indirect links leading two hops to a web checkout are routinely flagged in review. |
| **Auto-renewable subscription UI & restore** | Clearly disclose title, duration, price per period, trial-to-paid conversion, and cancellation terms before purchase; provide **Restore Purchases** / StoreKit sync. | Clearly disclose trial length, recurring charge amount, billing cycle, and how to cancel in Google Play; do not obscure renewal pricing behind oversized intro-offer text. | Test paywalls under reviewer network/storefront conditions so localized currency strings never render blank or hardcoded. |
| **EU / EEA alternative billing & external links** | Requires enrolling in applicable **Apple EU business terms / StoreKit External Purchase entitlements**, displaying mandatory disclosure sheets, and meeting reporting/fee obligations. | Requires enrollment in **Google Play EEA External Offers or User Choice Billing**, integrating required APIs, UX disclosures, transaction reporting, and service fees. | Isolate EU paths behind strict storefront/country eligibility checks—never expose EU external-link UI on non-EU storefronts. |
| **United States (US) external link paths** | Governed by specific US storefront guideline provisions and program terms—verify live Apple US storefront conditions before enabling any external link. | Covered by the **US External Content Links (ECL) program**: requires prior approval, US-user scoping, External Links API integration, and timely transaction/download reporting & fees. | Treat US and EU programs as completely separate release configurations with distinct APIs, reporting windows, and fee schedules. |

## 2. Pre-Submission Monetization Checklist

- [ ] Confirm all IAP products / subscription groups are attached to the submitted App Store Connect version (with review screenshots) and active on Play Console test tracks.
- [ ] Audit every WebView, account page, and FAQ link to verify zero unauthorized external-checkout steering.
- [ ] Test storefront fallback behavior on real devices to prove regional external-link flows remain hidden outside approved storefronts.

## 3. Related Topics & Primary Sources

- **Apple topics:** [In-App Purchase](../../apple-app-store/payments/in-app-purchase.en-US.md) · [Auto-Renewable Subscriptions](../../apple-app-store/payments/subscriptions.en-US.md) · [External Purchase](../../apple-app-store/payments/external-purchase.en-US.md) · [Regional Terms & Storefronts](../../apple-app-store/regional/terms-and-storefronts.en-US.md)
- **Google Play topics:** [Payments, Billing & Subscriptions](../../google-play/payments/payments-and-subscriptions.en-US.md) · [EEA General Conditions](../../google-play/eea-general-conditions/eea-general-conditions.en-US.md) · [US External Content Links (ECL)](../../google-play/us-external-content-links/us-external-content-links.en-US.md)
- **Regional maps:** [EU Release Map](../../regions/eu/app-marketplace-release.en-US.md) · [US Release Map](../../regions/us/app-marketplace-release.en-US.md)
- **Official sources:** [Apple App Review Guidelines §3 Business](https://developer.apple.com/app-store/review/guidelines/#business) · [Google Play Payments Policy](https://support.google.com/googleplay/android-developer/answer/9858738?hl=en)
