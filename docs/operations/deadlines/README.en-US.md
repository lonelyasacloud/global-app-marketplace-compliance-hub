---
id: navigation.operations-deadlines
platform: operations
language: en-US
authority: operational
status: current
kb_checked_at: 2026-12-05
review_due: 2027-01-05
regions: [global]
topics: [deadlines, effective-date, release, maintenance]
source_url: https://support.google.com/googleplay/android-developer/table/12921780?hl=en
coverage_status: editorial-index
risk: high
owner: release
---

# Policy Deadlines & Previews

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](README.zh-CN.md) · 📍 **Navigate:** [Docs Index](../../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `operational` (Official operational guidance) · **Status:** `current` · **Checked:** `2026-12-05` · **Review due:** `2027-01-05` · **Official source:** [Primary Source](https://support.google.com/googleplay/android-developer/table/12921780?hl=en)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

Every tracked date must distinguish **policy/statutory effective date (`effective_date`)**, **mandatory enforcement deadline**, **case-specific response window**, **migration window**, **internal engineering cutoff**, and **next KB review date (`review_due`)**.

## Primary Platform Timeline Entries

- **Google Play deadlines & previews:** [Google Play Policy Operations Control Register](../../google-play/google-play-policy-operations/google-play-policy-operations.en-US.md) · [Official Deadlines Table](https://support.google.com/googleplay/android-developer/table/12921780?hl=en)
- **Google Play 2027-01-27 preview topics:** [Contacts & Foreground Location](../../google-play/contacts-location-permissions/contacts-location-permissions.en-US.md) · [Foreground Services & Geofencing](../../google-play/foreground-services-and-geofencing/foreground-services-and-geofencing.en-US.md) · [SMS & Call Log](../../google-play/sms-call-log/sms-call-log.en-US.md)
- **Apple announcements & review timing:** [Apple Developer News Index](../../apple-app-store/news/news-rss-index.en-US.md) · [Review Workflow & Timing](../../apple-app-store/review-workflow/review-workflow.en-US.md) · [Regional Terms & Storefronts](../../apple-app-store/regional/terms-and-storefronts.en-US.md) · [Official Apple News](https://developer.apple.com/news/)

## Date Governance Rules

- **Separate future previews from current enforcement:** Never present a future preview date as a currently binding obligation.
- **Preserve conflicting dates explicitly:** When official articles disagree on a rollout date, record both dates and their respective URLs rather than silently picking one.
- **Record time zones and account-specific extensions:** Account-level extensions (such as Target API extensions or Console enforcement notices) must record the exact time zone and owner.
- **Automated monitoring:** `scripts/build_coverage_report.py` and `scripts/watch_upstream.py` track upcoming `review_due` items and upstream deadline-table changes automatically.
