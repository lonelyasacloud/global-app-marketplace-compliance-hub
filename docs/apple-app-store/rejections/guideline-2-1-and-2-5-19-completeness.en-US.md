---
id: apple.rejections.completeness-and-hidden-features
platform: apple
language: en-US
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [app-review, rejection, guideline-2-1, guideline-2-5-19, completeness, demo-account]
source_url: https://developer.apple.com/app-store/review/guidelines/#performance
coverage_status: detailed-summary
risk: high
owner: platform-apple
---

# Guideline 2.1 and 2.5.19: Completeness, Reviewer Access, and Hidden Features

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](guideline-2-1-and-2-5-19-completeness.zh-CN.md) · 📍 **Navigate:** [Apple App Store Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `operational` (Official operational guidance) · **Status:** `current` · **Checked:** `2026-12-06` · **Review due:** `2027-03-06` · **Official source:** [Primary Source](https://developer.apple.com/app-store/review/guidelines/#performance)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

> [!TIP]
> **Field route:** when remote flags, A/B experiments, or reviewer-visible feature differences are involved, use the [Hidden-Feature & A/B Governance Field Playbook sample](../../operations/field-playbooks/apple-oct-2026-ab-governance-playbook.en-US.md) and log release gates and review milestones in the [Store Compliance Calendar](../../operations/deadlines/README.en-US.md).

> [!NOTE]
> This is an `operational` troubleshooting summary, not the Apple guideline text. The current reviewer message, Resolution Center, and live English guidelines control.

## Separate the three faces of 2.1

The same `Guideline 2.1` label can describe different root causes. Do not upload a new build merely because the number is 2.1.

| Face | Typical symptom | First verification |
| --- | --- | --- |
| A. Real runtime failure | Launch crash, blank screen, IPv6-only failure, or a US reviewer network timeout | Clean install, Release build, non-China IP, and no-proxy reproduction |
| B. Incomplete reviewer access | OTP lock, regional phone requirement, empty feed, insufficient role, or unconfigured IAP not submitted with the binary | Review notes, demo account, seeded backend data, and submission objects |
| C. Incomplete or hidden feature | `Information Needed`, or 2.3.1/2.5.2 suspicion about dormant switches and undisclosed behavior | First-run path, remote config, feature flags, and review video |

## A: Real launch and network failures

Test the actual App Store package rather than a Debug build. Record device model, OS, language, storefront, network type, and build number.

Run at least one IPv6-only test; a company Wi-Fi or local proxy result is not sufficient.

Keep symbolicated crash evidence, the time of failure, and the last user action. For a blank page, distinguish rendering, authentication loops, backend timeout, and an unavailable regional service.

If the feature relies on a region or hardware, provide a reviewer-accessible alternative instead of asking the reviewer to request a temporary permission.

## B: Incomplete reviewer access

The review account must complete the core flow without a personal phone number, SMS OTP, enterprise VPN, region allowlist, or manual invitation.

In App Store Connect Review Notes, state the account, password, entry path, role, seeded data, subscription/IAP path, hardware alternative, and limitations.

Never put one-time codes, personal phone numbers, or real customer data in public documentation. Sensitive handoff data belongs only in the controlled submission fields.

### Empty feeds and role problems

- Seed non-personal sample data.
- Provide separate accounts for separate roles and state the expected permissions.
- Do not require manual approval or an asynchronous invitation after first login.
- Verify the core path after logout, reinstall, and a second login.

### IAP and submission objects

When the feedback concerns unconfigured products, failed purchase, or failed restore, submit the relevant IAP products with the App version and verify purchase and restore in Sandbox.

See [Review materials, submission objects, and timing](../review-workflow/review-workflow.en-US.md) and [In-App Purchase](../payments/in-app-purchase.en-US.md).

## C: Information Needed and hidden-feature suspicion

`Guideline 2.1 - Information Needed` often means the reviewer could not find the entry point, lacked usable data, or saw behavior that did not match the listing.

Review these high-risk conditions:

1. First launch requires a country, phone number, or invitation that permanently blocks the reviewer.
2. Remote configuration hides menus by country, IP, device, or account.
3. Store metadata promises a feature absent from the submitted build.
4. A debug menu, hidden gesture, or dormant switch suggests an undisclosed feature.
5. A remote flag appears to bypass the boundaries of 2.3.1 metadata or 2.5.2 private/hidden capabilities.

Do not cloak a feature by reviewer region. Provide a publicly reproducible route and describe its conditions in Review Notes.

## Hardware, IoT, and regional-service video checklist

When hardware or a special environment is required, provide verifiable material and re-check Apple's [complete review help](https://developer.apple.com/help/app-review/before-submitting-for-review/complete-review/).

- [ ] The video shows the submitted binary's version and launch path.
- [ ] It walks from login to the core feature rather than showing static screenshots.
- [ ] It shows pairing, Bluetooth/LAN discovery, sensor feedback, and recovery from failure.
- [ ] It explains how a reviewer gets the hardware or provides an equivalent no-hardware path.
- [ ] It shows regional-service entry conditions, supported countries, and fallback behavior.
- [ ] It contains no real customer names, phone numbers, addresses, orders, or private cases.
- [ ] The link works without temporary developer approval throughout review.

## Reproduce before choosing a reply path

Do not argue with the reviewer before reproducing the issue with a clean install, non-China IP, Release build, and the actual review account.

| Evidence result | Preferred path | Include |
| --- | --- | --- |
| Crash or blank screen is reproducible | New Binary | Fix note, crash/network verification, build number, and regression matrix |
| Only the entry or account instructions are insufficient | Resolution Center reply | Exact path, account, sample data, and limitation note |
| Hardware or regional service is needed but an alternative is possible | Resolution Center reply, with video if needed | Video, device steps, fallback path, and supported region |
| Listing and binary disagree | Metadata fix or New Binary | Before/after comparison and real build entry |
| Cause is still uncertain | Ask for clarification first; do not resubmit guesses | Minimal reproduction, timestamps, device, and log summary |

## Minimal reproduction protocol

1. Install the Release build from App Store or TestFlight.
2. Clear local data and sign in with the review account.
3. Test once with a non-China IP and once on an IPv6-only network.
4. Follow the core path in Review Notes.
5. Record launch, authentication, network, permissions, IAP, hardware, and retry results.
6. Separate facts, hypotheses, and fixes; do not write a hypothesis as an Apple rule.

## Submission gate

- [ ] No launch crash, infinite loop, blank screen, or unhandled network timeout.
- [ ] The account has no OTP, regional phone, manual invitation, or expiry trap.
- [ ] Feed, products, permissions, and hardware are seeded or have a documented fallback.
- [ ] Remote flags cannot hide the core feature by reviewer geography.
- [ ] Listing, Review Notes, video, and binary describe the same experience.
- [ ] Evidence is redacted and only necessary data is placed in controlled review fields.

## Official entries and next review

- [Apple App Review Guidelines: Performance](https://developer.apple.com/app-store/review/guidelines/#performance)
- [Complete review](https://developer.apple.com/help/app-review/before-submitting-for-review/complete-review/)
- [Review workflow](../review-workflow/review-workflow.en-US.md)
- [Using community evidence](../community-evidence/community-evidence.en-US.md)

This page helps choose the next action; the case-specific notice and current English official pages remain the final authority.
