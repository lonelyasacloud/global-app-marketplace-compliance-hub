---
id: apple.privacy.app-tracking-transparency
platform: apple
language: en-US
authority: normative
status: current
kb_checked_at: 2026-12-05
review_due: 2027-03-05
snapshot_package: 2026-11-10
regions: [global, EU]
topics: [privacy, att, tracking, advertising]
source_url: https://developer.apple.com/app-store/user-privacy-and-data-use/
source_url_zh: https://developer.apple.com/cn/app-store/user-privacy-and-data-use/
source_ids: [apple.app-tracking-transparency]
coverage_status: detailed-summary
risk: high
owner: privacy
---

# App Tracking Transparency

## Scope and evidence

App Tracking Transparency (ATT) governs permission to track users across apps and websites or access the advertising identifier for that purpose. This page summarizes the control model and records an EU-specific implementation boundary observed in Apple’s current user-privacy documentation.

The live Apple page was checked on 2026-12-05. The exact framework behavior, OS availability, and regional prompt options must be tested against the supported OS matrix before release.

## Required controls

- Define whether each data flow is tracking, analytics, first-party measurement, fraud prevention, or another purpose; do not classify by SDK marketing language alone.
- Request ATT authorization before the relevant tracking behavior or advertising-identifier access.
- Do not gate core functionality, offer incentives, manipulate, or force people to grant tracking permission.
- Respect denial, device-level restrictions, withdrawal, and changes in Settings. A separate consent flow for local law does not replace ATT permission where Apple requires it.
- Keep purpose strings, App Privacy Details, privacy policy, SDK configuration, and review notes consistent.

## EU boundary

Apple’s current page describes an alternative ATT prompt option beginning with iOS/iPadOS 27.2 in the EU. It also identifies storefronts where the alternative prompt is required and describes additional-information and reprompt behavior. Treat this as a version- and region-scoped implementation requirement; do not generalize it to every storefront or OS.

## Test matrix

- [ ] first install with permission allowed
- [ ] first install with permission denied
- [ ] permission changed in Settings
- [ ] “Allow Apps to Request to Track” disabled
- [ ] supported and unsupported OS versions
- [ ] EU storefronts and prompt variants where applicable
- [ ] web views, ad SDKs, attribution, and withdrawal behavior

## Official sources

- [User Privacy and Data Use](https://developer.apple.com/app-store/user-privacy-and-data-use/)
- [App Tracking Transparency framework](https://developer.apple.com/documentation/apptrackingtransparency)
- [App Privacy Details](app-privacy-details.en-US.md)
- [Apple App Review Guidelines, 5.1.2](https://developer.apple.com/app-store/review/guidelines/)
