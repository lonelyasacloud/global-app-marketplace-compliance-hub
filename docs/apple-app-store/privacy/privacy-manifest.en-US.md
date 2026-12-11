---
id: apple.privacy.privacy-manifest
platform: apple
language: en-US
authority: normative
status: current
kb_checked_at: 2026-12-05
snapshot_checked_at: 2026-11-10
review_due: 2027-03-05
regions: [global]
topics: [privacy, sdk, privacy-manifest, supply-chain]
source_url: https://developer.apple.com/documentation/bundleresources/adding-a-privacy-manifest-to-your-app-or-third-party-sdk
source_url_zh: https://developer.apple.com/cn/documentation/bundleresources/adding-a-privacy-manifest-to-your-app-or-third-party-sdk
source_ids: [apple.privacy-manifest]
coverage_status: detailed-summary
risk: high
owner: privacy
---

# Privacy Manifest

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](privacy-manifest.zh-CN.md) · 📍 **Navigate:** [Apple App Store Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `normative` (Official normative rule) · **Status:** `current` · **Hub updated:** `2026-12-05` · **Snapshot checked:** `2026-11-10` · **Review due:** `2027-03-05` · **Official source:** [Primary Source](https://developer.apple.com/documentation/bundleresources/adding-a-privacy-manifest-to-your-app-or-third-party-sdk) · [Simplified Chinese](https://developer.apple.com/cn/documentation/bundleresources/adding-a-privacy-manifest-to-your-app-or-third-party-sdk)
> This page is imported from a historical snapshot; **Hub updated** does not mean the full live official page was reread. Re-verify the live official source before making a release decision.
<!-- kb-alert-end -->

## Scope and evidence

This page summarizes Apple’s privacy-manifest documentation and the related third-party SDK requirement. It is an implementation and submission aid, not a copy of Apple’s property-list schema. The live documentation and the final archived app are authoritative.

The page was checked against Apple’s live documentation on 2026-12-05. The repository’s Apple snapshot package is dated 2026-11-10 and is retained as historical evidence; it does not replace the live check.

## What the manifest covers

- An app or third-party SDK can ship a `PrivacyInfo.xcprivacy` file describing collected data and the reasons it uses covered APIs.
- The manifest must contain Apple-supported keys and values. Invalid keys or values can cause App Store Connect validation problems.
- The manifest is part of the shipped bundle or SDK bundle. Verify the location for every platform and packaging format, including frameworks and Swift packages.
- The app team remains responsible for understanding the behavior of integrated SDKs. A vendor manifest is evidence, not a substitute for inspecting the final archive.

## Release controls

1. Inventory first-party code, binary frameworks, Swift packages, static-library replacements, analytics, advertising, authentication, payment, and crash SDKs.
2. Collect the vendor manifest, SDK version, signature/provenance evidence, and the vendor’s declared data/API reasons.
3. Compare those declarations with runtime behavior, the app’s data-flow inventory, App Privacy Details, and the final privacy policy.
4. Archive the final `.xcarchive` and inspect every app, extension, framework, and package bundle for the expected manifest.
5. Re-run validation after any SDK upgrade, build-system change, packaging change, or new data flow.

## Boundaries

- A manifest does not grant permission to collect data, track users, or use an API for an unapproved purpose.
- A manifest does not replace App Privacy Details, ATT authorization, permission prompts, consent, deletion controls, or applicable law.
- If a third-party manifest is invalid or missing, contact the vendor and record the exception and release decision; do not silently assume that the SDK is compliant.

## Official sources

- [Adding a privacy manifest to your app or third-party SDK](https://developer.apple.com/documentation/bundleresources/adding-a-privacy-manifest-to-your-app-or-third-party-sdk)
- [Describing data use in privacy manifests](https://developer.apple.com/documentation/bundleresources/describing-data-use-in-privacy-manifests)
- [Third-party SDK requirements](https://developer.apple.com/support/third-party-SDK-requirements/)
- [App Privacy Details](app-privacy-details.en-US.md)
- [Required Reason API](required-reason-api.en-US.md)

## Evidence checklist

- [ ] SDK inventory includes version, vendor, bundle path, and owner.
- [ ] Every relevant manifest is present in the final archive and contains only supported values.
- [ ] Vendor declarations reconcile with runtime tests and App Privacy Details.
- [ ] The build artifact, validation output, and any exception approval are retained with the release evidence.

<!-- kb-audit-start -->
<details>
<summary>📋 View source snapshot, import batch notes & additional metadata (Click to expand)</summary>

**Additional snapshot & sub-source metadata:**

- `snapshot_package`: 2026-11-10

> **Date-track note.** `snapshot_checked_at` is the imported snapshot review date `2026-11-10`; `kb_checked_at` is the repository update / Hub updated date, not a full live reread; this page has no `live_checked_at` because this import did not reopen the live official pages.

</details>
<!-- kb-audit-end -->
