---
id: apple.payments.external-purchase
platform: apple
language: en-US
authority: normative
status: partial
kb_checked_at: 2026-12-05
review_due: 2027-02-05
snapshot_package: 2026-11-10
regions: [EU, US, KR, global]
topics: [payments, external-purchase, entitlements, regional]
source_url: https://developer.apple.com/documentation/storekit/external-purchase
source_url_zh: https://developer.apple.com/cn/documentation/storekit/external-purchase
source_ids: [apple.external-purchase]
coverage_status: regional-and-entitlement-summary
risk: high
owner: payments
---

# External Purchase and Alternative Payment Paths

## Evidence boundary

Apple’s external-purchase APIs, entitlements, agreements, and storefront terms are scope-sensitive. This page records the control boundary and links to the current technical documentation; it is intentionally `partial` because eligibility and regional terms must be checked for the specific app, platform, storefront, and entitlement.

The technical page and EU support page were checked on 2026-12-05. The current Developer Program License Agreement and any required addendum remain binding for an actual implementation.

## Decision gate

Before enabling an external purchase flow, record:

- storefront, platform, app category, user location, and distribution channel;
- the exact entitlement or approved program;
- whether the flow is in-app alternative payment, an out-of-app offer, an external purchase link, a reader-app path, or alternative distribution;
- required enrollment, agreement acceptance, API/entitlement configuration, disclosures, reporting, and support obligations;
- the 12-month or other continuity rule, if the current regional terms impose one;
- the fallback behavior when the user or storefront is ineligible.

## Technical controls

- Use only the entitlement, API, link configuration, and regions permitted by the current Apple documentation.
- Keep product, price, destination, disclosure, and support text accurate and non-misleading.
- Do not expose an external path to an ineligible storefront or user.
- Test region detection, link rendering, purchase completion, cancellation/refund support, analytics, and error fallback.
- Preserve a copy of the accepted agreement/addendum and the configuration used for the release.

## Official sources

- [External Purchase](https://developer.apple.com/documentation/storekit/external-purchase)
- [Changes for apps in the European Union](https://developer.apple.com/support/apps-in-the-eu)
- [Reader apps](https://developer.apple.com/support/reader-apps/)
- [App Review Guidelines, 3.1.1](https://developer.apple.com/app-store/review/guidelines/)
- [Regional terms and storefronts](../regional/terms-and-storefronts.en-US.md)

Do not treat this page as an eligibility approval. A payment or legal owner must sign off on the exact storefront and agreement path.
