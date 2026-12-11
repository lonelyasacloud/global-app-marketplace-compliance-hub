---
id: apple.privacy.app-privacy-details
platform: apple
language: en-US
authority: normative
status: current
kb_checked_at: 2026-12-05
snapshot_checked_at: 2026-11-10
review_due: 2027-03-05
regions: [global]
topics: [privacy, app-store-connect, data-disclosure, sdk]
source_url: https://developer.apple.com/app-store/app-privacy-details/
source_url_zh: https://developer.apple.com/cn/app-store/app-privacy-details/
source_ids: [apple.app-privacy-details]
coverage_status: detailed-summary
risk: high
owner: privacy
---

# App Privacy Details

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](app-privacy-details.zh-CN.md) · 📍 **Navigate:** [Apple App Store Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `normative` (Official normative rule) · **Status:** `current` · **Hub updated:** `2026-12-05` · **Snapshot checked:** `2026-11-10` · **Review due:** `2027-03-05` · **Official source:** [Primary Source](https://developer.apple.com/app-store/app-privacy-details/) · [Simplified Chinese](https://developer.apple.com/cn/app-store/app-privacy-details/)
> This page is imported from a historical snapshot; **Hub updated** does not mean the full live official page was reread. Re-verify the live official source before making a release decision.
<!-- kb-alert-end -->

## Purpose

App Privacy Details are the App Store disclosures that help users understand what data the app and its integrated partners collect, whether data is linked to the user, and whether it is used for tracking. Apple requires these answers for new apps and updates and expects them to remain accurate.

The page was checked against Apple’s live App Privacy Details page on 2026-12-05. This is a structured disclosure summary, not a substitute for the App Store Connect questionnaire or the current Apple definitions.

## Build the answer from evidence

1. Inventory app, backend, analytics, advertising, authentication, payment, customer-support, crash, and SDK data flows.
2. For each data type, record collection timing, purpose, linkage, sharing, retention, deletion, region, and whether the user can opt out.
3. Reconcile the inventory with the SDK privacy manifests, Required Reason API declarations, privacy policy, consent flows, and runtime tests.
4. Answer the App Store Connect questions conservatively. Optional disclosure exceptions apply only when every stated condition is met.
5. Update the answers when practices change; a new binary submission is not necessarily required merely to update the answers, but the release evidence must show the new state.

## Important boundaries

- Payment information handled outside the app by a payment service may have a different disclosure outcome when the developer never receives it; document the data path instead of assuming an exemption.
- On-device-only processing may have a different outcome from data sent off device, but derived or transmitted data must be assessed separately.
- Third-party SDK behavior belongs in the answer. Unknown SDK behavior is an evidence gap, not “no collection.”
- App Privacy Details do not replace a privacy policy, consent, ATT, deletion, or local-law analysis.

## Evidence checklist

- [ ] Data-flow and SDK inventories have owners and dates.
- [ ] Every declared data type maps to code, backend logs, SDK documentation, or a runtime test.
- [ ] Tracking and linkage choices reconcile with ATT and consent behavior.
- [ ] The submitted answer, privacy policy version, and final build identifier are archived together.

## Official sources

- [App Privacy Details](https://developer.apple.com/app-store/app-privacy-details/)
- [Privacy Manifest](privacy-manifest.en-US.md)
- [Required Reason API](required-reason-api.en-US.md)
- [Shared privacy baseline](../../shared/privacy-data-protection/privacy-baseline.en-US.md)

<!-- kb-audit-start -->
<details>
<summary>📋 View source snapshot, import batch notes & additional metadata (Click to expand)</summary>

**Additional snapshot & sub-source metadata:**

- `snapshot_package`: 2026-11-10

> **Date-track note.** `snapshot_checked_at` is the imported snapshot review date `2026-11-10`; `kb_checked_at` is the repository update / Hub updated date, not a full live reread; this page has no `live_checked_at` because this import did not reopen the live official pages.

</details>
<!-- kb-audit-end -->
