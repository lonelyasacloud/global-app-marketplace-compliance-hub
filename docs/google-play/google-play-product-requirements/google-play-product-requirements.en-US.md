---
id: google-play.google-play-product-requirements
platform: google-play
language: en-US
authority: normative
status: current
kb_checked_at: 2026-12-10
review_due: 2027-02-01
effective_date: 2027-02-15
regions: [global]
topics: [app-quality, android-vitals, memory, dex]
source_url: https://support.google.com/googleplay/android-developer/answer/19029379
coverage_status: detailed-summary
risk: high
owner: platform-google
---

# Google Play Product Requirements: Memory and DEX optimization

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](google-play-product-requirements.zh-CN.md) · 📍 **Navigate:** [Google Play Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `normative` (Official normative rule) · **Status:** `current` · **Checked:** `2026-12-10` · **Review due:** `2027-02-01` · **Effective:** `2027-02-15` · **Official source:** [Primary Source](https://support.google.com/googleplay/android-developer/answer/19029379)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

**Announced December 9, 2026. Enforcement begins February 15, 2027.** These are Play quality requirements, not the Android 17 OS memory limits or a privacy permissions policy. [Store compliance calendar](https://lonelyasacloud.github.io/global-app-marketplace-compliance-hub/).

## Memory: check production versions in Android vitals

Phones and tablets are in scope. Metrics are reported on Android 16+ devices. Google uses the daily P90 over a rolling seven-day period. A local profiling run is not a substitute for Play Console evidence.

- **Anonymous RSS + Swap** is a combined metric. Check the app/game, device RAM tier, and process state. For example, in the 4 GB tier, the foreground thresholds are 2 GB for apps and 2.25 GB for games. Advertised RAM can differ from measured Total Memory. See the [official tables](https://support.google.com/googleplay/android-developer/answer/18852573?hl=en) for all tiers, states and N/A entries.
- **Bitmap** thresholds are 200 MB each for user-perceived services and background, and 400 MB for cached processes. No foreground bitmap threshold applies. Do not reuse the cached bitmap threshold for Anonymous RSS + Swap.

## DEX: check the uploaded AAB in App Bundle Explorer

All form factors are in scope. The requirement applies when app DEX exceeds **10 MB** or game DEX exceeds **50 MB**. Each available optimization, shrinking and obfuscation metric must independently reach **25%**; do not average them. Record unavailable metrics as such, not as passes. R8 is an option, not the only optimizer. Use the bundle actually uploaded to Play.

## Engineering self-check and evidence

1. Have the release owner list published packages, app/game category, production and pending versions, tracks and owners.
2. Capture the Android vitals dates, RAM tier, state, observed metric and threshold. Insufficient samples stay pending, not passed. Allow time for staged rollout and for the rolling window.
3. Capture the uploaded version, DEX size and each available percentage in App Bundle Explorer. Compare before and after. Regress features affected by shrinking and obfuscation.
4. Recheck the uploaded bundle and production Vitals. Record exceptions, owner, regression outcome and recheck date. Keep company packages and Console evidence out of the public repository.

Noncompliance **may** result in reduced visibility, update limits or paused new installs. The enforcement guide also lists warnings, regional limits, rejection and removal. These are possible actions, not automatic delisting at the deadline. If affected, follow the remedy or appeal instructions in Google's email.

[December 9 announcement](https://support.google.com/googleplay/android-developer/answer/19029379) · [Deadline table](https://support.google.com/googleplay/android-developer/table/12921780?hl=en) · [Enforcement guide](https://support.google.com/googleplay/android-developer/answer/18948494?hl=en)
