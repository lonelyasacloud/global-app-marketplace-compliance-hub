---
id: apple.app-review.review-readiness
platform: apple
language: en-US
authority: operational
status: current
kb_checked_at: 2026-11-26
review_due: 2027-02-26
regions: [global]
topics: [review, metadata, demo-account, privacy, payments]
source_url: https://developer.apple.com/app-store/review/guidelines/
coverage_status: snapshot-summary
owner: platform-apple
risk: medium
---

# Apple Review Readiness

## Before review

- The submitted build matches the listing metadata, screenshots, previews, and released experience.
- App Review Information explains the purpose, core flows, special hardware, regional differences, and reproduction steps.
- When sign-in is required, provide working demo credentials, roles, test data, MFA instructions, and reset steps.
- For paid features or subscriptions, provide reproducible navigation, test products, and review notes.
- Privacy, support, account deletion, and required backend services remain reachable during review.
- No hidden, dormant, post-review-only, or undocumented functionality exists; remote configuration must not change the key reviewed experience.
- Keep evidence ready for age ratings, Kids, UGC, health, finance, VPN, gambling, crypto, and other regulated capabilities.

## Metadata and assets

The name, description, keywords, screenshots, previews, in-app events, and creative assets should accurately reflect the current build, intended audience, and real functionality. Prices, discounts, comparisons, and performance claims must be verifiable and compliant.

## Evidence

Retain the final build identifier, device matrix, account instructions, review notes, configuration snapshot, privacy and SDK inventory, IAP tests, regional differences, and submission status.

## Official sources

- [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)
- [Provide information for a complete review](https://developer.apple.com/help/app-review/before-submitting-for-review/complete-review/)
- [Overview of submitting for review](https://developer.apple.com/help/app-store-connect/manage-submissions-to-app-review/overview-of-submitting-for-review)

This page does not replace the current Apple guidelines or the live App Store Connect workflow.

## Related pages

This page is the short readiness brief. The more detailed Apple list is the [pre-submission checklist](../pre-submission/submission-checklist.en-US.md). The cross-platform gate remains the [pre-submission quick check](../../operations/pre-submission/quick-check.en-US.md).

- [App Review Guidelines summary](guidelines-summary.en-US.md)
- [Review materials, submission objects, and timing](../review-workflow/review-workflow.en-US.md)
