---
id: apple.privacy.account-deletion
platform: apple
language: en-US
authority: normative
status: current
kb_checked_at: 2026-12-05
snapshot_checked_at: 2026-11-10
review_due: 2027-03-05
regions: [global]
topics: [privacy, account, deletion, subscriptions]
source_url: https://developer.apple.com/help/app-review/guideline-reference/5-1-1-account-deletion/
source_url_zh: https://developer.apple.com/cn/help/app-review/guideline-reference/5-1-1-account-deletion/
source_ids: [apple.account-deletion]
coverage_status: detailed-summary
risk: high
owner: privacy
---

# Account Deletion

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](account-deletion.zh-CN.md) · 📍 **Navigate:** [Apple App Store Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `normative` (Official normative rule) · **Status:** `current` · **Hub updated:** `2026-12-05` · **Snapshot checked:** `2026-11-10` · **Review due:** `2027-03-05` · **Official source:** [Primary Source](https://developer.apple.com/help/app-review/guideline-reference/5-1-1-account-deletion/) · [Simplified Chinese](https://developer.apple.com/cn/help/app-review/guideline-reference/5-1-1-account-deletion/)
> This page is imported from a historical snapshot; **Hub updated** does not mean the full live official page was reread. Re-verify the live official source before making a release decision.
<!-- kb-alert-end -->

## Core rule

Apps that support account creation must let people initiate account deletion within the app. The control should be easy to find, should delete the account record and associated data that the developer is not legally required to retain, and should not be reduced to sign-out, deactivation, or hiding the account.

Apple’s guideline reference was checked on 2026-12-05. The actual deletion design must also satisfy applicable legal retention, fraud, financial, safety, and record-keeping requirements.

## Implementation checklist

- Make the deletion entry point discoverable in account settings or an equivalent clear location.
- If a web page completes the process, link directly to that deletion page; do not send the user to a generic support landing page.
- Explain confirmation, processing time, retained data, and the effect on purchases or active subscriptions.
- Delete user-generated content and account-linked data where required, or explain the legal retention exception.
- For Sign in with Apple, revoke associated tokens and process server-side account changes.
- Test automatic/guest accounts, failed deletion, re-authentication, retries, backups, caches, logs, and post-deletion access.

## Subscription boundary

Deleting an app account does not automatically cancel Apple billing. If an active auto-renewable subscription exists, explain cancellation and provide the system subscription-management path. A delayed deletion aligned to subscription expiry may be offered only if an immediate deletion option is also available and the current guidance is met.

## Evidence

Retain the UI path, API request/response, deletion job status, data inventory, retention decision, subscription state, notification to the user, and a completed test record. Do not store private user notices in this public knowledge base.

## Official source

- [Offering account deletion in your app](https://developer.apple.com/help/app-review/guideline-reference/5-1-1-account-deletion/)
- [Human Interface Guidelines: Managing accounts](https://developer.apple.com/design/human-interface-guidelines/managing-accounts)
- [Shared privacy baseline](../../shared/privacy-data-protection/privacy-baseline.en-US.md)

<!-- kb-audit-start -->
<details>
<summary>📋 View source snapshot, import batch notes & additional metadata (Click to expand)</summary>

**Additional snapshot & sub-source metadata:**

- `snapshot_package`: 2026-11-10

> **Date-track note.** `snapshot_checked_at` is the imported snapshot review date `2026-11-10`; `kb_checked_at` is the repository update / Hub updated date, not a full live reread; this page has no `live_checked_at` because this import did not reopen the live official pages.

</details>
<!-- kb-audit-end -->
