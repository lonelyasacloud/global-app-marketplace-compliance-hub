---
id: google-play.data-safety.baseline
platform: google-play
language: en-US
authority: normative
status: current
kb_checked_at: 2026-11-26
review_due: 2027-02-26
regions: [global]
topics: [data-safety, privacy, sdk, disclosure]
source_url: https://support.google.com/googleplay/android-developer/answer/10144311
coverage_status: detailed-summary
risk: medium
owner: platform-google
---

# Google Play Data Safety Baseline

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](data-safety-baseline.zh-CN.md) · 📍 **Navigate:** [Google Play Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `normative` (Official normative rule) · **Status:** `current` · **Checked:** `2026-11-26` · **Review due:** `2027-02-26` · **Official source:** [Primary Source](https://support.google.com/googleplay/android-developer/answer/10144311)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

## Core principle

The Data Safety form must reflect the app's actual runtime collection, sharing, use, and deletion behavior, including every third-party SDK. It cannot be completed from static code guesses or the privacy policy alone.

## Review scope

- App, backend, analytics, advertising, authentication, payments, support, and external services.
- SDK data types, transmission timing, purposes, recipients, and encryption.
- Account creation, account deletion, backups, caches, logs, crash analytics, and device identifiers.
- Children, health, location, contacts, photo/video, SMS/call-log, and accessibility features.
- Deletion requests, retention exceptions, consent withdrawal, and regional differences.

## Submission workflow

Build the data-flow and SDK inventories first, answer the collection and sharing questions, then reconcile the form with the app, backend, and privacy policy. Unknown SDK behavior belongs in the risk register; it should not be assumed to be “no.”

## Policy boundaries

The Data Safety declaration does not replace the User Data policy, sensitive-permission requirements, Families policy, account-deletion requirements, or local law. Android implementation guidance does not automatically establish Play eligibility.

## Official sources

- [User Data policy](https://support.google.com/googleplay/android-developer/answer/10144311)
- [Data safety section](https://support.google.com/googleplay/android-developer/answer/10787469)
- [Google Play Policy Center](https://play.google.com/about/developer-content-policy/)

## Detailed topic in this directory

[Data safety form](data-safety.en-US.md) is the 2026-10-24 snapshot topic, checked on 2026-10-24. It covers form categories, FAQs, and the source audit. This baseline does not replace that page, and the two pages use different check dates. The policy obligation is the [User Data](../user-data/user-data.en-US.md) topic. The form does not replace it.

This is an operational summary. Verify the current Play Console form and official pages before release.
