---
id: operations.templates.rejection-reply-and-appeals
platform: operations
language: en-US
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [templates, rejection, appeals, resolution-center, play-console, testing-tracks]
source_url: https://support.google.com/googleplay/android-developer/answer/9899142?hl=en
coverage_status: detailed-summary
risk: high
owner: release
---

# Rejection Reply & Formal Appeal Copy-Paste Templates

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](rejection-reply-and-appeal-templates.zh-CN.md) · 📍 **Navigate:** [Docs Index](../../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `operational` (Official operational guidance) · **Status:** `current` · **Checked:** `2026-12-06` · **Review due:** `2027-03-06` · **Official source:** [Primary Source](https://support.google.com/googleplay/android-developer/answer/9899142?hl=en)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

## Reply or New Binary?

| Decision | Resolution Center / Console reply | New build or resubmission |
| --- | --- | --- |
| Missing account, test path, screenshot, or description | Reply with facts, static credentials, and path first | Only when the current package behavior or entry point must change |
| Code, permission, SDK, Manifest, or AAB remains non-compliant | A reply cannot replace remediation | Submit the corrected version and preserve old-track audit evidence |
| The reviewer missed a feature that is already shipped | Use a four-block factual reply and video/screenshots | Only when the evidence cannot be reproduced in the current build |
| An old versionCode remains on a Play testing track | Fix each Console track before explaining the fix | Confirm Production, Open, Closed, and Internal are all superseded or deactivated |

## Template 1: Apple Guideline 2.1 factual reply

Use for Information Needed, access failures, missing feature paths, or dormant-feature clarification. Keep the four blocks; do not say that the reviewer “looked in the wrong place” without a reproducible path.

```text
Subject: Guideline 2.1 — Access and feature verification for <App Name> <Version and Build Number>

1. Root cause of the reviewer block
The review was blocked because <precise reproducible issue: missing path / expired credential / dormant feature state>. We confirmed the issue on build <Version and Build Number> and did not rely on an undocumented switch.

2. Updated static credentials and exact path
Username: reviewer-demo@example.invalid
Password: <STATIC_DEMO_PASSWORD_NO_OTP>
OTP or phone verification: Not required.
Path: Launch <App Name> > <Menu> > <Feature> > <Action>.
Expected result: <Observable Result>.

3. No undocumented or hidden switches
All review-relevant features are reachable from the documented UI path above. <Demo Mode, if applicable> is disclosed in Review Notes at <Documented Entry Path>; it is not an undisclosed production backdoor.

4. Verification attachments
- Build: <Version and Build Number>
- Evidence video: <UNLISTED_DEMO_VIDEO_URL>
- Screenshot set: <SCREENSHOT_SET_REFERENCE>
- Relevant change or configuration: <CHANGE_REFERENCE>

Please re-review the exact path above. We will keep the synthetic account available throughout review.
```

## Template 2: Apple Guideline 4.2 / 4.3 capability reply

Use to document real native capabilities, device value, offline value, or a workflow that differs from a mobile web page. If the product is genuinely private to an organization, state a Custom Apps transition rather than exaggerating public-market value.

```text
Subject: Guideline 4.2 / 4.3 — Product capability and audience clarification for <App Name>

Feature-value inventory:
- Native OS APIs: <Core Location / Bluetooth LE / HealthKit / Camera / Background Tasks>
- Physical-device capability: <Hardware or sensor interaction>
- Offline capability: <Specific workflow that works without network>
- User workflow that differs from mobile web: <Concrete steps and outcome>
- Primary audience: <Audience and legitimate use case>
- Review path: <Exact in-app path>

The app's value is <specific user outcome>. A mobile web page cannot provide <device, offline, notification, sensor, or secure-container capability> because <technical reason>.

Evidence:
- Physical-device or feature video: <UNLISTED_DEMO_VIDEO_URL>
- Test account: reviewer-demo@example.invalid / <STATIC_DEMO_PASSWORD_NO_OTP>
- Build and screenshots: <Version and Build Number> / <SCREENSHOT_SET_REFERENCE>

If Apple determines that this workflow is intended only for a private organization or education group, we are prepared to distribute it through Apple Business Manager Custom Apps rather than represent it as a general public consumer app.
```

## Template 3: App Review Board formal appeal

Use only after the Resolution Center has completed factual clarification and the team still believes the rule was misapplied. Read the [review workflow and appeal guide](../../apple-app-store/review-workflow/review-workflow.en-US.md) first.

```text
Subject: App Review Board appeal — <App Name> — <Version and Build Number>

1. Cited guideline and decision
The review decision cites Guideline <2.1 / 4.2 / 4.3 / 4.8> and states: <brief factual summary of the decision>.

2. Objective technical fact
In the submitted build, a reviewer can reproduce <behavior> through <exact path>. The app uses <API or capability> and presents <disclosure or UI state>. Evidence: <UNLISTED_DEMO_VIDEO_URL> and <SCREENSHOT_SET_REFERENCE>.

3. Alignment with the guideline
We believe the shipped behavior aligns with <specific guideline requirement> because <short, testable reasoning>. We are not claiming an exemption that does not apply, and we have removed <non-applicable or misleading metadata>.

4. Requested review
After the Resolution Center exchange on <DATE_PLACEHOLDER>, we request an independent review of the cited rule against build <Version and Build Number>. We can provide additional reproducible evidence through the official channel.

Developer: <Developer or Organization Name>
Contact: <REVIEW_CONTACT_EMAIL>
```

## Template 4: Google Play resubmission note and all-track clean-slate audit

Read the [common rejection playbooks](../../google-play/common-rejection-playbooks/common-rejection-playbooks.en-US.md), especially the stale testing-track artifact check. The table must be backed by real Console screenshots or export records.

```text
Google Play remediation submission — <App Name> (<com.example.app>)

Policy issue: <Policy Category>
Offending versionCode: <OLD_VERSION_CODE>
Corrected versionCode: <NEW_VERSION_CODE>

We removed or corrected <permission / SDK / disclosure / metadata issue> in <NEW_VERSION_CODE>. Before resubmission, we audited every track and confirmed the old artifact is no longer active or reachable:

Track                         Active versionCode        Old code superseded/deactivated   Evidence
Production                    <PRODUCTION_VERSION>      <yes/no>                          <EVIDENCE_REFERENCE>
Open testing                  <OPEN_VERSION>            <yes/no>                          <EVIDENCE_REFERENCE>
Closed testing - <TRACK>      <CLOSED_VERSION>          <yes/no>                          <EVIDENCE_REFERENCE>
Internal testing              <INTERNAL_VERSION>        <yes/no>                          <EVIDENCE_REFERENCE>

The corrected build was tested with <STATIC_TEST_ACCOUNT_OR_TEST_PATH>. The merged manifest, Data Safety answers, store listing, and screenshots match the submitted artifact. Please review <NEW_VERSION_CODE>.
```

## Template 5: Google Play policy enforcement or suspension appeal

Use the [Google Play appeal entry point](https://support.google.com/googleplay/android-developer/answer/9899142?hl=en) and the account recovery guidance for the 180-day window. Do not create a new package name to bypass enforcement.

```text
Google Play policy enforcement appeal — <Developer or Organization Name>

Account: <DEVELOPER_ACCOUNT_IDENTIFIER>
App / package: <App Name> / <com.example.app>
Notice date: <DATE_PLACEHOLDER>
Notice reference: <CASE_REFERENCE>

1. Erroneous-flag evidence
The notice identifies <policy category>. We believe the flag is incorrect because <objective fact>. Reproduction path: <CONSOLE_OR_APP_PATH>. Evidence: <EVIDENCE_REFERENCE>.

2. Corrective engineering record
Even where we disagreed with the flag, we completed <remediation> in commit or build <CHANGE_REFERENCE>. We audited Production, Open testing, Closed testing - <TRACK>, and Internal testing.

3. Account and related-app controls
We reviewed <related apps, users, permissions, and payment profile> and found <truthful result>. We have not bypassed enforcement with a new package or account.

4. Requested action
Please review the attached evidence and restore <app or account scope> if the policy record confirms compliance. We will respond through the official Console or appeal channel and can provide additional logs without exposing user data.
```

## ❌ Instant-Rejection Anti-Patterns / 高频踩坑反例

```text
WRONG: "The reviewer is wrong and must approve this immediately."
WRONG: Uploading a new binary when the only problem is an absent review path or stale credential.
WRONG: Claiming every testing track is clean without listing active versionCode values.
WRONG: Omitting the package name, build number, policy category, or evidence reference.
WRONG: Creating a new package name or developer account to bypass an enforcement decision.

REPLACE WITH: A cited rule, reproducible facts, exact paths, track-by-track evidence, and a narrow request.
```
