---
id: operations.digests.2026-12-06
platform: operations
language: en-US
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-01-20
regions: [global, US, EEA, EU, UK]
topics: [digests, apple, google-play, trader-status, ios-15, tax, foldables]
source_url: https://developer.apple.com/app-store/submitting/
source_url_google: https://support.google.com/googleplay/android-developer/answer/17594752?hl=en
coverage_status: detailed-summary
risk: high
owner: operations
---

# Bi-Weekly Compliance Digest (2026-12-06: Four Key Apple & Google Play Updates)

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](2026-12-06-biweekly-digest.zh-CN.md) · 📍 **Navigate:** [Docs Index](../../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `operational` (Official operational guidance) · **Status:** `current` · **Checked:** `2026-12-06` · **Review due:** `2027-01-20` · **Official source:** [Primary Source](https://developer.apple.com/app-store/submitting/)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

This issue consolidates **four critical platform updates** verified between mid-November and December 6, 2026, complete with a role-based impact matrix and a ready-to-copy broadcast block for engineering, product, finance, and publishing channels.

## 1. Role Impact & Deadline Matrix

| Update | Store | Key Dates | Impacted Teams | Action Summary |
| --- | --- | --- | --- | --- |
| **[Tax, SaaS Attribute & Price Updates](../../apple-app-store/payments/tax-and-price-updates.en-US.md)** | Apple | `2026-12-03` (Passed)<br>`2027-01-01` (CA Tax) | Finance, Monetization, ASC Admins | **Immediate check:** Verify post-Dec-3 equalized prices; review the new `SaaS` tax attribute before Jan 1, 2027; check Schedule 2/3 status in Business. |
| **[Trader Status Declaration & Contact Display](../../google-play/trader-status-declaration/trader-status-declaration.en-US.md)** | Google Play | `2027-02-01` (Cutoff)<br>`2027-03-01` (Global Display) | Play Console Admins, Legal, Product | **High-priority blocker:** Mandatory for all active accounts worldwide (non-EEA/UK distributors may declare Non-trader); **personal Trader accounts will expose phone & address globally on Mar 1**. |
| **[SDK 27 & iOS 15 Minimum Target Gate](../../apple-app-store/pre-submission/sdk-and-os-requirements.en-US.md)** | Apple | Starting `2027-04` | iOS/tvOS/visionOS/watchOS Eng, QA | **Roadmap planning:** Uploads to App Store Connect must use **iOS & iPadOS 27 SDK+** and **target iOS 15+** across all storefronts globally. |
| **[Large-Screen & Foldable Game Standards](../../google-play/games-foldables-and-large-screens/games-foldables-and-large-screens.en-US.md)** | Google Play | `2027-04` (Screenshots)<br>`2027-08` (Tier 3 Ready) | Game Client/Engine, Publishing Art | **Game roadmap (Official Blog preview):** Foldable screenshots required Apr 2027; Tier 3 (Ready) continuity required Aug 2027 to publish/update games. |

---

## 2. Ready-to-Copy Team Broadcast Card (Slack / Teams / Email)

> Click the Copy icon on the top right of the block below to share with product and engineering teams:

```text
[Mobile Store Compliance Alert | Verified 2026-12-06]
Four recent Apple App Store and Google Play updates require account, tax, and engineering roadmap action:

1) Google Play Trader Status Declaration (Due 2027-02-01 | Global Contact Display 2027-03-01)
- Scope: Mandatory for ALL active Google Play developer accounts worldwide (if you do not distribute in the EEA or UK, you may declare as Non-trader).
- Risk Warning: Traders must complete both account-level settings and per-app confirmation + Terms of Service URLs. Starting March 1, 2027, Trader contact details are shown globally—including phone number and physical address for Personal Developer Accounts! Missing the Feb 1 deadline risks update blocks or global removal; misrepresentation risks DDA termination.
- Official Help: https://support.google.com/googleplay/android-developer/answer/17594752?hl=en
- Hub Playbook: https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub/blob/main/docs/google-play/trader-status-declaration/trader-status-declaration.en-US.md

2) Apple App Store Upload Gate: iOS & iPadOS 27 SDK + iOS 15 Minimum Target (Starting April 2027)
- Requirement: Starting April 2027, iOS & iPadOS apps and games uploaded to App Store Connect must be built with the iOS & iPadOS 27 SDK or later AND target iOS 15 or later (tvOS/visionOS/watchOS uploads require 27 SDK+). Applies globally; existing live apps without new uploads are not retroactively removed.
- Official Source: https://developer.apple.com/app-store/submitting/
- Hub Playbook: https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub/blob/main/docs/apple-app-store/pre-submission/sdk-and-os-requirements.en-US.md

3) Apple Tax, New SaaS Attribute & Storefront Prices (2027-01-01 California Tax)
- Highlights: Proceeds adjusted in 4 countries and Schedule 2/3 Exhibits updated (Nov 17–18); post-Dec-3 equalized prices are now live for 5 storefronts unless set as base (auto-renewable subscriptions unaffected). Review the new "SaaS" tax attribute in Pricing and Availability before California sales/use tax takes effect on 2027-01-01.
- Official Notice: https://developer.apple.com/news/?id=4o5ie73a
- Hub Playbook: https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub/blob/main/docs/apple-app-store/payments/tax-and-price-updates.en-US.md

4) Google Play Games: Foldable Screenshots (Apr 2027) & Tier 3 Quality Baseline (Aug 2027) [Blog Preview]
- Roadmap: Dedicated foldable screenshots required Apr 2027 for new games or listing updates; Tier 3 (Ready) large-screen/foldable continuity required Aug 2027 to publish new games or updates (currently announced on Android Developers Blog; not yet in the formal Policy Deadlines table).
- Official Blog: https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play
- Hub Playbook: https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub/blob/main/docs/google-play/games-foldables-and-large-screens/games-foldables-and-large-screens.en-US.md
```

## 3. Related References

- [Policy Deadlines & Upcoming Timeline](../deadlines/README.en-US.md)
- [Pre-Submission Quick Check](../pre-submission/quick-check.en-US.md)
