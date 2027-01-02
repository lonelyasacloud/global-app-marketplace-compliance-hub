---
id: regions.us.app-marketplace-release
platform: regional
language: en-US
authority: regulatory
status: partial
kb_checked_at: 2026-12-05
review_due: 2027-01-05
effective_date: 2026-10-01
regions: [US]
topics: [regional, payment, external-content, distribution, compliance]
source_url: https://support.google.com/googleplay/android-developer/answer/15582165?hl=en
source_ids: [regional.us.google-play, regional.us.apple]
coverage_status: entry-map
risk: high
owner: regional
---

# United States App Marketplace Release Map

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](app-marketplace-release.zh-CN.md) · 📍 **Navigate:** [Regional Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `regulatory` (Regulatory / legal source) · **Status:** `partial` · **Checked:** `2026-12-05` · **Review due:** `2027-01-05` · **Effective:** `2026-10-01` · **Official source:** [Primary Source](https://support.google.com/googleplay/android-developer/answer/15582165?hl=en)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

## Scope and boundary

This map separates United States storefront and program entry points from general global policy. It is not a fifty-state legal survey or an approval decision. Confirm the app category, user flow, state requirements, and current platform program terms before release.

## Platform entry points

- **Google Play:** Google’s US policy update describes communication about external availability/pricing, external content links, alternative billing programs, third-party US app stores, reporting, and service fees. The external content links program is limited to users in the United States and its territories. For enrolled US ECL developers, February 1, 2027 is the deadline for qualifying successful app downloads and their related service fees only; other qualifying transaction reporting and fees started October 1, 2026 ([program guidance](https://support.google.com/googleplay/android-developer/answer/16470497?hl=en); deadline rechecked January 2, 2027).
- **Apple:** The current App Review Guidelines contain United States storefront-specific treatment for some buttons, external links, calls to action, and purchase methods. The exact rule depends on the product, entitlement, app category, and current agreement.
- **Age assurance and APIs:** See the [US State Age Assurance & Apple DeclaredAgeRange / Google Play Age Signals crosswalk](state-age-assurance-and-apis.en-US.md) for statutory dates, litigation/injunction posture, and engineering boundaries on both stores.

## Release decision record

Record whether the app serves US users, which storefront and platform are involved, whether links lead to digital purchases or downloads, whether a program enrollment/entitlement is required, what data/transaction reporting is due, and what legal/state restrictions apply.

## High-risk checks

- Do not apply a US external-content or alternative-billing path to other countries without a separate eligibility review.
- Register or declare linked external apps and landing pages where the program requires it.
- Test new and existing installs, transaction attribution, download reporting, fee calculations, user disclosures, refunds, and support.
- Preserve enrollment confirmation, terms, reporting exports, and the exact app configuration.

## Official sources

- [Google Play policy update for developers serving US users](https://support.google.com/googleplay/android-developer/answer/15582165?hl=en)
- [Google Play US external content links program](https://support.google.com/googleplay/android-developer/answer/16470497?hl=en)
- [Apple App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)
- [Google Play US topic](../../google-play/us-external-content-links/us-external-content-links.en-US.md)

The `partial` status is intentional: US federal/state law, program eligibility, and app-specific facts are outside this index.

<!-- kb-audit-start -->
<details>
<summary>📋 View source snapshot, import batch notes & additional metadata (Click to expand)</summary>

**Additional snapshot & sub-source metadata:**

- `source_url_apple`: [https://developer.apple.com/app-store/review/guidelines/](https://developer.apple.com/app-store/review/guidelines/)

</details>
<!-- kb-audit-end -->
