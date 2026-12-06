---
id: shared.privacy-data-protection.baseline
platform: shared
language: en-US
authority: normative
status: current
kb_checked_at: 2026-12-06
review_due: 2027-02-26
regions: [global]
topics: [privacy, sdk, consent, deletion]
source_url: https://developer.apple.com/app-store/app-privacy-details/
coverage_status: detailed-summary
risk: medium
owner: privacy
---

# Privacy and Data Protection Baseline

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](privacy-baseline.zh-CN.md) · 📍 **Navigate:** [Shared Controls](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `normative` (Official normative rule) · **Status:** `current` · **Checked:** `2026-12-06` · **Review due:** `2027-02-26` · **Official source:** [Primary Source](https://developer.apple.com/app-store/app-privacy-details/)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

## Scope

This is a cross-platform control baseline. Apple App Store, Google Play, and local law may impose different fields, declarations, exemptions, and deadlines; verify them separately.

## Core conclusion

Privacy disclosures must describe the app's actual runtime collection, use, sharing, retention, and deletion behavior, including the backend, analytics, advertising, authentication, payment, and third-party SDK supply chain.

## Required controls

- Maintain a data-flow inventory covering the app, backend, SDKs, third parties, and cross-border transfers.
- For every data type, record purpose, legal basis, collection timing, necessity, recipients, retention, and deletion method.
- Keep the privacy policy reachable in-app and consistent with store declarations.
- Obtain valid consent before tracking, sensitive-data processing, or third-party transfer when required.
- Test denial, withdrawal, account deletion, and post-deletion behavior.
- Recheck the final build for SDKs, permissions, Privacy Manifest, Data Safety, and store privacy fields before release.

## Platform differences

- Apple: review App Privacy Details, Privacy Manifest, Required Reason APIs, ATT, account deletion, and App Review Information.
- Google Play: review Data Safety, User Data policy, sensitive-permission declarations, prominent disclosure and consent, account deletion, and SDK behavior.
- Regional law may add requirements for children, health, location, cross-border transfer, automated decisions, retention, and data-subject requests.

## Evidence and testing

Retain the data-flow diagram, SDK inventory, permission matrix, consent and withdrawal tests, deletion tests, privacy-policy version, store-form evidence, and final-build verification record.

## Sources

- [Apple App Privacy Details](https://developer.apple.com/app-store/app-privacy-details/)
- [Apple Privacy Manifest](https://developer.apple.com/documentation/bundleresources/adding-a-privacy-manifest-to-your-app-or-third-party-sdk)
- [Google Play User Data policy](https://support.google.com/googleplay/android-developer/answer/10144311)
- [Google Play Data safety](https://support.google.com/googleplay/android-developer/answer/10787469)

## Related hub pages

- Google Play: [User Data](../../google-play/user-data/user-data.en-US.md), [Data safety form](../../google-play/data-safety/data-safety.en-US.md), [Data Safety baseline](../../google-play/data-safety/data-safety-baseline.en-US.md), [account deletion](../../google-play/account-deletion/account-deletion.en-US.md).
- Apple: [guidelines summary](../../apple-app-store/app-review-guidelines/guidelines-summary.en-US.md), [Privacy Manifest](../../apple-app-store/privacy/privacy-manifest.en-US.md), [Required Reason API](../../apple-app-store/privacy/required-reason-api.en-US.md), [App Privacy Details](../../apple-app-store/privacy/app-privacy-details.en-US.md), and [ATT](../../apple-app-store/privacy/app-tracking-transparency.en-US.md). The Apple pages are source-backed summaries; the live sources and final app evidence control.

This page is an operational summary, not a privacy policy or legal advice.
