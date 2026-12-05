---
id: apple.payments.subscriptions
platform: apple
language: en-US
authority: normative
status: current
kb_checked_at: 2026-12-05
review_due: 2027-03-05
snapshot_package: 2026-11-10
regions: [global]
topics: [payments, subscriptions, storekit, renewal]
source_url: https://developer.apple.com/app-store/subscriptions/
source_url_zh: https://developer.apple.com/cn/app-store/subscriptions/
source_ids: [apple.subscriptions]
coverage_status: detailed-summary
risk: high
owner: payments
---

# Auto-Renewable Subscriptions

## Core model

Auto-renewable subscriptions provide ongoing access to content, services, or premium features and renew until the user cancels. They are configured in App Store Connect and implemented with StoreKit and, where needed, App Store Server API/Notifications.

Apple’s subscription page was checked on 2026-12-05. Pricing, proceeds, offer, storefront, and OS details change; use the live page and the current agreement for release decisions.

## Design and release controls

- Put products with different access levels in a coherent subscription group; define upgrade, downgrade, and crossgrade behavior.
- Explain duration, renewal price, trial or offer transition, cancellation, and the value delivered during the recurring period.
- Provide a clear way to view and manage subscription status, and reconcile entitlement state with server notifications and transaction verification.
- Test new purchase, restore, renewal, billing retry, grace period, cancellation, refund, revocation, price change, offer eligibility, family or multiseat behavior, and network failure.
- Review storefront availability, tax/price configuration, organization purchasing, and any regional agreement or entitlement.

## Evidence and boundaries

Keep product configuration, paywall copy, screenshots, offer eligibility rules, server-state logs, test results, and customer-support instructions. A subscription page is not a license to use an alternative payment path; use the [External Purchase](external-purchase.en-US.md) and [regional terms](../regional/terms-and-storefronts.en-US.md) pages for scoped exceptions.

## Official sources

- [Auto-renewable subscriptions](https://developer.apple.com/app-store/subscriptions/)
- [App Store Connect: subscription information](https://developer.apple.com/help/app-store-connect/reference/in-app-purchases-and-subscriptions/auto-renewable-subscription-information)
- [Handling subscription billing](https://developer.apple.com/documentation/storekit/handling-subscriptions-billing)
- [In-App Purchase](in-app-purchase.en-US.md)
