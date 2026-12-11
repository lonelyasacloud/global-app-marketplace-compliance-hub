---
id: apple.payments.in-app-purchase
platform: apple
language: en-US
authority: normative
status: current
kb_checked_at: 2026-12-05
snapshot_checked_at: 2026-11-10
review_due: 2027-03-05
regions: [global]
topics: [payments, iap, storekit, review]
source_url: https://developer.apple.com/help/app-review/before-submitting-for-review/configure-in-app-purchases
source_url_zh: https://developer.apple.com/cn/help/app-review/before-submitting-for-review/configure-in-app-purchases
source_ids: [apple.in-app-purchase]
coverage_status: detailed-summary
risk: high
owner: payments
---

# In-App Purchase

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](in-app-purchase.zh-CN.md) · 📍 **Navigate:** [Apple App Store Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `normative` (Official normative rule) · **Status:** `current` · **Hub updated:** `2026-12-05` · **Snapshot checked:** `2026-11-10` · **Review due:** `2027-03-05` · **Official source:** [Primary Source](https://developer.apple.com/help/app-review/before-submitting-for-review/configure-in-app-purchases) · [Simplified Chinese](https://developer.apple.com/cn/help/app-review/before-submitting-for-review/configure-in-app-purchases)
> This page is imported from a historical snapshot; **Hub updated** does not mean the full live official page was reread. Re-verify the live official source before making a release decision.
<!-- kb-alert-end -->

## Scope

Digital features, content, subscriptions, and virtual goods generally require Apple In-App Purchase when the current App Review Guidelines say the purchase belongs in the App Store payment system. This page is a release-control summary; eligibility, entitlements, storefront exceptions, and agreement terms must be checked for the actual app.

The relevant Apple purchase and review pages were checked on 2026-12-05. Do not infer global eligibility from a regional payment exception.

## Release controls

- Identify every paid digital capability, consumable, non-consumable, subscription, virtual currency, trial, and restore path.
- Configure products and review metadata in App Store Connect, use stable product identifiers, and include the products in the submission when required.
- Implement StoreKit purchase, transaction verification, entitlement delivery, restore, refund/revocation handling, and a service-side state model.
- Make price, duration, renewal, trial, eligibility, and additional purchase requirements clear before purchase.
- Test sandbox and production-like paths across storefronts, devices, account states, interrupted payments, refunds, and network failures.

## Boundaries

- A custom unlock or external payment flow is not automatically acceptable for a digital feature.
- External purchase, reader-app, alternative payment, and regional entitlements are separate topics with separate conditions; use [External Purchase](external-purchase.en-US.md) and [regional terms](../regional/terms-and-storefronts.en-US.md).
- Physical goods or services consumed outside the app can have a different payment treatment, but the actual business model and metadata must be documented.

## Evidence checklist

- [ ] Product IDs, price tiers, tax/storefront settings, and review notes are archived.
- [ ] Purchase, restore, refund, revocation, and subscription-state tests have results.
- [ ] The app’s claims, screenshots, paywall, terms, and privacy disclosures match the configured products.

## Official sources

- [Configure In-App Purchases for review](https://developer.apple.com/help/app-review/before-submitting-for-review/configure-in-app-purchases)
- [Overview for configuring In-App Purchases](https://developer.apple.com/help/app-store-connect/configure-in-app-purchase-settings/overview-for-configuring-in-app-purchases)
- [App Review Guidelines, 3.1](https://developer.apple.com/app-store/review/guidelines/)
- [Subscriptions](subscriptions.en-US.md)

<!-- kb-audit-start -->
<details>
<summary>📋 View source snapshot, import batch notes & additional metadata (Click to expand)</summary>

**Additional snapshot & sub-source metadata:**

- `snapshot_package`: 2026-11-10

> **Date-track note.** `snapshot_checked_at` is the imported snapshot review date `2026-11-10`; `kb_checked_at` is the repository update / Hub updated date, not a full live reread; this page has no `live_checked_at` because this import did not reopen the live official pages.

</details>
<!-- kb-audit-end -->
