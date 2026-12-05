---
id: regions.eu.app-marketplace-release
platform: regional
language: en-US
authority: regulatory
status: partial
kb_checked_at: 2026-12-05
review_due: 2027-01-05
effective_date: 2026-10-01
regions: [EU, EEA]
topics: [regional, payment, distribution, storefront, privacy, dsa]
source_url: https://developer.apple.com/support/apps-in-the-eu
source_url_google: https://support.google.com/googleplay/android-developer/answer/14659200?hl=en
source_ids: [regional.eu.apple, regional.eu.google-play]
coverage_status: entry-map
risk: high
owner: regional
---

# European Union App Marketplace Release Map

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](app-marketplace-release.zh-CN.md) · 📍 **Navigate:** [Regional Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `regulatory` (Regulatory / legal source) · **Status:** `partial` · **Checked:** `2026-12-05` · **Review due:** `2027-01-05` · **Effective:** `2026-10-01` · **Official source:** [Primary Source](https://developer.apple.com/support/apps-in-the-eu)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

## Scope and boundary

This is a release-planning map for apps offered to users in the EU/EEA. It is not a complete Digital Markets Act, consumer, privacy, tax, or platform-contract analysis. Check the current platform terms, the app’s business model, and local counsel before enabling a region-specific path.

## Platform entry points

- **Apple:** Apple’s EU support page describes Apple In-App Purchase, alternative payment processing, out-of-app offers, alternative marketplaces, web distribution, reader-app conditions, and the business terms effective October 1, 2026. Developers selecting payment options must preserve the selected combination for the stated continuity period.
- **Google Play:** Google’s EEA general conditions describe external offers, payment choices, user communications, service fees, and alternative dispute settlement. Eligibility, enrollment, reporting, and fee treatment depend on the program and transaction path.

## Release decision record

Record the target member states, storefronts, user population, app category, payment/distribution path, entitlement or enrollment, agreement/addendum, tax/fee treatment, age and safety controls, privacy disclosures, and fallback behavior. Attach the current source URL, source language, effective date, owner, and approval evidence.

## High-risk checks

- Do not use Apple EU entitlements or Google EEA programs outside their documented scope.
- Keep App Store distribution, alternative distribution, web offers, and external payment paths as separate release configurations.
- Test user location/storefront changes, travel, account eligibility, link destinations, disclosures, refunds/cancellations, reporting, and support.
- Preserve a record of the accepted terms and the exact configuration shipped.

## Official sources

- [Apple: Changes for apps in the European Union](https://developer.apple.com/support/apps-in-the-eu)
- [Google Play: General conditions of access in the EEA](https://support.google.com/googleplay/android-developer/answer/14659200?hl=en)
- [Apple External Purchase](../../apple-app-store/payments/external-purchase.en-US.md)
- [Google Play EEA general conditions](../../google-play/eea-general-conditions/eea-general-conditions.en-US.md)

The `partial` status is intentional: member-state law, account terms, and app-specific qualification still require separate review.
