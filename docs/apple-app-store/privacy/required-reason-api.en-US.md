---
id: apple.privacy.required-reason-api
platform: apple
language: en-US
authority: normative
status: current
kb_checked_at: 2026-12-05
snapshot_checked_at: 2026-11-10
review_due: 2027-03-05
regions: [global]
topics: [privacy, required-reason-api, sdk, fingerprinting]
source_url: https://developer.apple.com/documentation/bundleresources/describing-use-of-required-reason-api
source_url_zh: https://developer.apple.com/cn/documentation/bundleresources/describing-use-of-required-reason-api
source_ids: [apple.required-reason-api]
coverage_status: detailed-summary
risk: high
owner: platform-apple
---

# Required Reason API

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](required-reason-api.zh-CN.md) · 📍 **Navigate:** [Apple App Store Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `normative` (Official normative rule) · **Status:** `current` · **Hub updated:** `2026-12-05` · **Snapshot checked:** `2026-11-10` · **Review due:** `2027-03-05` · **Official source:** [Primary Source](https://developer.apple.com/documentation/bundleresources/describing-use-of-required-reason-api) · [Simplified Chinese](https://developer.apple.com/cn/documentation/bundleresources/describing-use-of-required-reason-api)
> This page is imported from a historical snapshot; **Hub updated** does not mean the full live official page was reread. Re-verify the live official source before making a release decision.
<!-- kb-alert-end -->

## Scope and evidence

Apple identifies certain APIs as capable of exposing device signals that could be misused for fingerprinting. This page summarizes the declaration workflow for an app and its third-party SDKs. It does not reproduce Apple’s changing API and reason lists.

The live Apple documentation was checked on 2026-12-05. Recheck the API categories and approved reason values before every release; Apple states that the lists can change.

## Required controls

- Identify covered API use in first-party code, linked libraries, binary SDKs, extensions, and transitive dependencies.
- For each category, declare one or more approved reasons in the privacy manifest and ensure the reason describes the real use.
- Confirm the API and derived data are used only for the declared purpose and not for tracking or fingerprinting.
- Keep the declaration consistent with the app’s user-facing functionality, App Privacy Details, SDK documentation, and review notes.
- Test the final archive, not only the source tree, because a dependency may introduce covered API use.

## Evidence package

Keep a dependency scan, API-to-reason mapping, manifest diff, SDK vendor confirmation, archive inspection output, and the owner’s sign-off. If the business use case is not represented by an approved reason, pause the release and use Apple’s request path rather than inventing a reason value.

## Common failure modes

- Declaring a broad or convenient reason that does not describe the actual feature.
- Checking only application code and missing a binary or transitive SDK.
- Treating a declaration as permission to use derived data for tracking.
- Updating a manifest without reconciling App Privacy Details and runtime behavior.

## Official sources

- [Describing use of required reason API](https://developer.apple.com/documentation/bundleresources/describing-use-of-required-reason-api)
- [Privacy manifest](privacy-manifest.en-US.md)
- [App Privacy Details](app-privacy-details.en-US.md)
- [App Tracking Transparency](app-tracking-transparency.en-US.md)

This is a source-backed operational summary. The current Apple documentation controls the list of covered APIs and allowed reasons.

<!-- kb-audit-start -->
<details>
<summary>📋 View source snapshot, import batch notes & additional metadata (Click to expand)</summary>

**Additional snapshot & sub-source metadata:**

- `snapshot_package`: 2026-11-10

> **Date-track note.** `snapshot_checked_at` is the imported snapshot review date `2026-11-10`; `kb_checked_at` is the repository update / Hub updated date, not a full live reread; this page has no `live_checked_at` because this import did not reopen the live official pages.

</details>
<!-- kb-audit-end -->
