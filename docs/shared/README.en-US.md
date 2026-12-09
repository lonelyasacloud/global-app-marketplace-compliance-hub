---
id: navigation.shared-controls
platform: shared
language: en-US
authority: editorial
status: current
kb_checked_at: 2026-12-09
review_due: 2027-03-09
regions: [global]
topics: [shared, privacy, account, ugc, sdk, payments]
coverage_status: entry-map
risk: high
owner: privacy
---

# Shared Controls & Cross-Platform Comparison Matrices

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](README.zh-CN.md) · 📍 **Navigate:** [Docs Index](../README.en-US.md) · [Knowledge-Base Map](../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../README.en-US.md)
<!-- kb-nav-end -->

For teams shipping on both iOS and Android, this directory provides unified control baselines and **side-by-side Apple App Store ↔ Google Play crosswalk matrices**.

> [!NOTE]
> Passing review on one store never automatically satisfies the other. Use these crosswalks to unify engineering and privacy data-flow intake, then verify store-specific rules in each platform topic.

## 1. Functional Baselines & Crosswalk Matrices (6 pairs)

| Topic | Authority | Status | Risk | Checked | 中文对照 |
| --- | --- | --- | --- | --- | --- |
| [Dual-Store Account & Data Deletion Matrix (Apple 5.1.1(v) ↔ Google Play)](account-lifecycle/account-deletion-matrix.en-US.md) | `operational` | `current` | `high` | `2026-12-05` | [简体中文](account-lifecycle/account-deletion-matrix.zh-CN.md) |
| [AIGC and UGC Moderation Risk Matrix](ai-and-ugc/aigc-and-ugc-moderation-matrix.en-US.md) | `operational` | `current` | `high` | `2026-12-06` | [简体中文](ai-and-ugc/aigc-and-ugc-moderation-matrix.zh-CN.md) |
| [Dual-Store Billing, Subscriptions & External Links Matrix (Apple IAP ↔ Google Play Billing)](payments-and-links/billing-and-external-links-matrix.en-US.md) | `operational` | `current` | `high` | `2026-12-05` | [简体中文](payments-and-links/billing-and-external-links-matrix.zh-CN.md) |
| [Privacy and Data Protection Baseline](privacy-data-protection/privacy-baseline.en-US.md) | `normative` | `current` | `medium` | `2026-12-06` | [简体中文](privacy-data-protection/privacy-baseline.zh-CN.md) |
| [Apple App Privacy Details ↔ Google Play Data Safety Crosswalk](privacy-data-protection/privacy-labels-vs-data-safety.en-US.md) | `operational` | `current` | `high` | `2026-12-05` | [简体中文](privacy-data-protection/privacy-labels-vs-data-safety.zh-CN.md) |
| [Third-Party SDK Compliance Governance Matrix](sdk-governance/third-party-sdk-compliance-matrix.en-US.md) | `operational` | `current` | `high` | `2026-12-06` | [简体中文](sdk-governance/third-party-sdk-compliance-matrix.zh-CN.md) |

## 2. High-Risk Outbound Vertical Playbooks (5 pairs)

| Topic | Authority | Status | Risk | Checked | 中文对照 |
| --- | --- | --- | --- | --- | --- |
| [AI Companion & Generative Apps: Dual-Store Outbound One-Pager](verticals/ai-companion-and-generative-apps.en-US.md) | `operational` | `current` | `high` | `2026-12-06` | [简体中文](verticals/ai-companion-and-generative-apps.zh-CN.md) |
| [Fintech Lending, Wallet, and Crypto/NFT Apps: Dual-Store Outbound One-Pager](verticals/fintech-lending-and-crypto.en-US.md) | `operational` | `current` | `high` | `2026-12-06` | [简体中文](verticals/fintech-lending-and-crypto.zh-CN.md) |
| [Short Drama, Serialized Content & Subscription Apps: Dual-Store Outbound One-Pager](verticals/short-drama-and-content-subscriptions.en-US.md) | `operational` | `current` | `high` | `2026-12-06` | [简体中文](verticals/short-drama-and-content-subscriptions.zh-CN.md) |
| [Voice Chat, Live Social, and Tipping Apps: Dual-Store Outbound One-Pager](verticals/voice-chat-live-and-social-tipping.en-US.md) | `operational` | `current` | `high` | `2026-12-06` | [简体中文](verticals/voice-chat-live-and-social-tipping.zh-CN.md) |
| [VPN, Network Utility, and Health Hardware Apps: Dual-Store Outbound One-Pager](verticals/vpn-utility-and-health-hardware.en-US.md) | `operational` | `current` | `high` | `2026-12-06` | [简体中文](verticals/vpn-utility-and-health-hardware.zh-CN.md) |

## Platform-Specific Deep Dives

- **Privacy disclosures & manifests:** [Apple App Privacy Details](../apple-app-store/privacy/app-privacy-details.en-US.md) · [Apple Privacy Manifest](../apple-app-store/privacy/privacy-manifest.en-US.md) ↔ [Google Play User Data](../google-play/user-data/user-data.en-US.md) · [Google Play Data Safety](../google-play/data-safety/data-safety.en-US.md)
- **Account & data deletion:** [Apple Account Deletion](../apple-app-store/privacy/account-deletion.en-US.md) ↔ [Google Play Account Deletion](../google-play/account-deletion/account-deletion.en-US.md)
- **Billing, subscriptions & external links:** [Apple IAP](../apple-app-store/payments/in-app-purchase.en-US.md) · [Subscriptions](../apple-app-store/payments/subscriptions.en-US.md) · [External Purchase](../apple-app-store/payments/external-purchase.en-US.md) ↔ [Google Play Payments & Subscriptions](../google-play/payments/payments-and-subscriptions.en-US.md) · [EEA Conditions](../google-play/eea-general-conditions/eea-general-conditions.en-US.md) · [US ECL](../google-play/us-external-content-links/us-external-content-links.en-US.md)
- **Children & UGC moderation:** [Apple Children & UGC](../apple-app-store/safety/children-and-ugc.en-US.md) ↔ [Google Play UGC](../google-play/user-generated-content/user-generated-content.en-US.md) · [Child Safety](../google-play/age-restricted-child-safety/age-restricted-child-safety.en-US.md)
- **Third-party SDK supply chain:** [SDK Compliance Matrix](sdk-governance/third-party-sdk-compliance-matrix.en-US.md) ↔ [Apple SDK Requirements](../apple-app-store/pre-submission/sdk-and-os-requirements.en-US.md) · [Google Play SDK Requirements](../google-play/sdk-requirements/sdk-requirements.en-US.md)
- **AIGC and UGC moderation:** [AIGC/UGC Moderation Matrix](ai-and-ugc/aigc-and-ugc-moderation-matrix.en-US.md) ↔ [Apple Children & UGC](../apple-app-store/safety/children-and-ugc.en-US.md) · [Google Play AI-Generated Content](../google-play/ai-generated-content/ai-generated-content.en-US.md)
