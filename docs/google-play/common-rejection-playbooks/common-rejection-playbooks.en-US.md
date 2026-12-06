---
id: google-play.common-rejection-playbooks
platform: google-play
language: en-US
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [rejection, permissions, data-safety, app-access, store-listing, sdk, testing-tracks]
source_url: https://support.google.com/googleplay/android-developer/answer/9859455?hl=en
coverage_status: detailed-summary
risk: high
owner: platform-google
---

# Google Play Common Rejection Troubleshooting Playbooks

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](common-rejection-playbooks.zh-CN.md) · 📍 **Navigate:** [Google Play Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `operational` (Official operational guidance) · **Status:** `current` · **Checked:** `2026-12-06` · **Review due:** `2027-03-06` · **Official source:** [Primary Source](https://support.google.com/googleplay/android-developer/answer/9859455?hl=en)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

> [!NOTE]
> This is an `operational` troubleshooting summary. Current policy text, the Console notice, and official forms control; all app names, accounts, package names, and versions below are sanitized.

## How to use these playbooks

A rejection is not fixed by changing only the sentence quoted in an email. Freeze the affected version, testing tracks, merged manifest, dependency lockfiles, store listing, and reviewer account first.

Each playbook follows root cause → official rule entry point → evidence → fix → submission note.

For account suspension, termination, or suspected phishing, start with [Enforcement and appeals](../enforcement-and-appeals/enforcement-and-appeals.en-US.md) and [Action Required email triage](../action-required-email-triage/action-required-email-triage.en-US.md).

## Playbook 1: Production is fixed but an old testing bundle still fails review

### Root cause

The new Production AAB is compliant, but an older version code containing a legacy permission, target SDK, or vulnerable SDK remains in Open, Closed, or Internal testing.

Draft releases, paused releases, and testing-track artifacts can remain in the review surface instead of being limited to the current Production version.

### Verification

1. Open App bundle explorer and list every version code.
2. Enter Production, Open, Closed, and Internal testing separately.
3. Search for `READ_SMS`, `QUERY_ALL_PACKAGES`, `READ_MEDIA_IMAGES`, an obsolete target SDK, and retired dependencies.
4. Record each track, version, state, and disposition.

### Fix and submission

Upload a compliant superseding AAB to every affected track, or deactivate/discard the old release using the Console workflow that applies.

Do not resubmit only Production and do not repeatedly upload the same build while a review is queued. State each track's version code and verification result in the submission note.

Use [App bundle explorer and release management](../app-version-codes-and-apk-distribution/app-version-codes-and-apk-distribution.en-US.md) and [Enforcement and appeals](../enforcement-and-appeals/enforcement-and-appeals.en-US.md) as the operational references.

## Playbook 2: Reviewer access credentials are unusable

### Root cause

Typical causes are missing demo credentials, an SMS OTP or MFA challenge, IP or regional restrictions, an expired account, empty first-run data, or instructions that do not tell the reviewer what to do next.

A username and password are not sufficient if login still requires a personal phone number, an invitation, payment, or a complex device-pairing step.

### Verification

Use an independent review account on a clean device and a Release build. Walk through first launch, login, core features, logout, and reinstall. Record each result.

Check `App content > App access` for the entry path, account, password, required seed data, region notes, and an explicit statement that an OTP challenge should not occur.

### Fix and submission

Provide a static demo account without real-time SMS, geo restrictions, or unnecessary permissions. Seed enough sample data to exercise the core feature without exposing personal information.

If a capability is inherently restricted, explain the restriction and a reproducible alternative in App access. Do not send reviewers to private chat or external email verification.

See [Play Console review requirements](../play-console-requirements/play-console-requirements.en-US.md) and the official [App access help](https://support.google.com/googleplay/android-developer/answer/9859455?hl=en).

## Playbook 3: Sensitive permissions, prominent disclosure, and declaration video

### Root cause

`ACCESS_BACKGROUND_LOCATION`, `READ_MEDIA_IMAGES/VIDEO`, `QUERY_ALL_PACKAGES`, `READ_SMS/CALL_LOG`, `VpnService`, or `AccessibilityService` may enter through the app or a third-party SDK's merged manifest.

Without core-feature necessity, a standalone Prominent Disclosure with affirmative consent, and a valid YouTube declaration video where required, the submission can be rejected.

### Verification

Run `./gradlew :app:processReleaseMainManifest` and inspect the final merged manifest, not only the source manifest.

For every sensitive permission, prove the direct core-feature relationship, minimum scope, and user-visible flow.

Confirm that the Prominent Disclosure is a separate screen before the OS permission prompt and requires an affirmative user action. A Privacy Policy link is not a substitute for the disclosure.

### Fix and submission

Remove unnecessary permissions. For permissions introduced by an SDK, use a controlled manifest merge rule such as `tools:node="remove"`, then verify the Release output.

Migrate one-shot media selection to Android Photo Picker. When a sensitive permission is necessary, submit an accurate feature demonstration and the required video.

See [Sensitive permissions](../sensitive-permissions/sensitive-permissions.en-US.md), [Permission declarations](../permissions-declaration/permissions-declaration.en-US.md), and [Photo and video permissions](../photo-video-permissions/photo-video-permissions.en-US.md).

## Playbook 4: Data Safety, privacy policy, and account deletion disagree

### Root cause

Analytics, ads, or crash SDKs may transmit device IDs, AAID, IP addresses, or diagnostics while Data Safety still says “no data collected.” A privacy-policy URL may also be a PDF, 404, login wall, or internal page that cannot be reached publicly.

An external account-deletion URL that fails, deletes only local state, or omits third-party data handling can trigger another review.

### Verification

Run the Release build and capture authorized network evidence. Reconcile SDK documentation, dependency resolution, and actual events.

Test the store page, in-app privacy-policy link, account-deletion entry point, and external deletion page without development mocks.

### Fix and submission

Update Data Safety and the privacy policy for actual data types, purposes, sharing recipients, retention, and deletion. Make external pages public and usable on mobile without a login wall.

If an SDK update changes data behavior, revisit the declarations instead of reusing the previous version's answers.

See [Data Safety](../data-safety/data-safety.en-US.md), [Account deletion](../account-deletion/account-deletion.en-US.md), and [User data](../user-data/user-data.en-US.md).

## Playbook 5: An outdated or non-compliant third-party SDK is bundled

### Root cause

The bundled SDK version is marked non-compliant, vulnerable, or upgrade-required in Play SDK Index. Transitive dependencies and prebuilt AARs still count even when they are not listed in the main manifest.

### Verification

Generate a dependency tree and record direct and transitive versions, origins, and SDK signatures in the final AAB.

Check Play SDK Index for the SDK name, version, warning, deadline, and fixed version. Reconcile the result with Pod, Gradle, Flutter, or Node lockfiles.

### Fix and submission

Upgrade to the recommended version, remove unused dependencies, and rebuild the Release package. If the upgrade changes data collection, revisit Data Safety, the privacy policy, and consent flows.

See [Third-party SDK requirements](../sdk-requirements/sdk-requirements.en-US.md) and [Advertising ID](../advertising-id/advertising-id.en-US.md).

## Playbook 6: Store metadata, impersonation, and Families ad mismatch

### Root cause

Unsupported superlatives or pricing claims such as `#1`, `Best`, or `Free`, third-party logos or names in icons and screenshots, and mature ad creatives shown to general or younger audiences can create misrepresentation, impersonation, or audience-mismatch findings.

### Verification

Review the title, short description, full description, icon, screenshots, video, in-app surfaces, and ad creatives as one release package.

Verify each comparison, ranking, free claim, and brand authorization. Check target audience, content rating, and Families eligibility for the ad SDK and displayed creative.

### Fix and submission

Remove unsupported superlatives, use owned or licensed branding, and keep listing assets consistent with the current binary.

For children or family audiences, use eligible ad SDKs and creative filters. Never hide a high-risk ad only in the review region.

See [Impersonation](../impersonation/impersonation.en-US.md), [Misrepresentation](../misrepresentation/misrepresentation.en-US.md), [Ads and advertising](../ads-and-advertising/ads-and-advertising.en-US.md), and [Families self-certified ads](../families-self-certified-ads-program/families-self-certified-ads-program.en-US.md).

## Unified pre-submission checklist

- [ ] Every track, draft release, and version code has been audited.
- [ ] The Release build completes the core flow without OTP, geo lock, or login wall.
- [ ] The final merged manifest, permissions, SDK versions, and Data Safety answers agree.
- [ ] Prominent Disclosure precedes the OS permission prompt and requires affirmative action.
- [ ] Privacy, account deletion, and App access pages are publicly reachable.
- [ ] Metadata, icon, screenshots, video, ads, and the binary tell the same product story.
- [ ] The submission note includes fix, verification, affected versions, and remaining limitations.

## Retrospective template

```text
Issue category: <policy / access / permission / data safety / sdk / metadata>
Affected version codes and tracks: <sanitized list>
Root cause: <reproducible fact>
Fix: <code, declaration, listing, or track action>
Verification: <clean install / release build / console path>
Evidence location: <controlled ticket, never private data in this repository>
Residual risk and next review date: <owner and date>
```

These common rejection patterns are operational signals. Google Play's current policy, Console notice, and Developer Distribution Agreement remain the source of truth.
