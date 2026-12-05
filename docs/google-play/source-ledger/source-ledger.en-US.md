---
id: google-play.governance.source-ledger
platform: google-play
language: en-US
authority: operational
status: partial
kb_checked_at: 2026-12-05
review_due: 2027-01-05
regions: [global]
topics: [sources, ledger, snapshot, coverage, language]
source_url: https://play.google.com/about/developer-content-policy/
source_ids: [google-play.policy-center, google-play.snapshot.2026-10-24]
coverage_status: comparison-matrix
risk: high
owner: platform-google
---

# Google Play Source Ledger

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](source-ledger.zh-CN.md) · 📍 **Navigate:** [Google Play Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `operational` (Official operational guidance) · **Status:** `partial` · **Checked:** `2026-12-05` · **Review due:** `2027-01-05` · **Official source:** [Primary Source](https://play.google.com/about/developer-content-policy/)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

## What this page records

This is a repository-level comparison between the read-only reference directory `/Users/xuzhujie/Documents/MyProjects/GooglePlay/knowledge` and `docs/google-play`. It records evidence boundaries and migration decisions; it does not copy the reference vault, generated HTML, CSV audits, ZIP snapshots, Obsidian state, or private materials.

The comparison was completed on 2026-12-05. The current Google topic set has 85 bilingual topic pairs. The reference directory has 85 topic pairs plus auxiliary source-ledger and policy-index files.

## Source families

| Family | Canonical entry | Use |
| --- | --- | --- |
| Developer Program Policy | [Policy Center](https://play.google.com/about/developer-content-policy/) | Normative policy baseline |
| Play Console Help | [Console Help](https://support.google.com/googleplay/android-developer/) | Operational workflows and account-specific guidance |
| Developer Distribution Agreement | [Agreement](https://play.google.com/about/developer-distribution-agreement.html) | Contract terms |
| Policy deadlines | [Deadlines table](https://support.google.com/googleplay/android-developer/table/12921780?hl=en) | Date evidence; verify current rows |
| Policy announcements | [Announcements](https://support.google.com/googleplay/android-developer/announcements/13412212?hl=en) | Historical changes and previews |
| Android implementation | [Android Developers](https://developer.android.com/) | Implementation note, not automatic Play eligibility |

## Migration decisions

- Existing topic pairs are kept as the main content surface; path renames such as target API, permissions declaration, and release workflow are mapped in the platform map.
- A source ledger and policy link graph are represented by these concise, bilingual operational pages instead of importing generated CSV/HTML artifacts.
- Snapshot dates remain visible. A 2026-10-24 snapshot is not treated as a live verification of every URL.
- Current rules, future-dated previews, historical notices, account-gated Console pages, and AI-translated or unavailable Chinese pages remain separate.

## Known gaps

- Legacy topic pages still need front-matter `source_url`, `coverage_status`, and `owner` migration.
- A full recursive link graph and URL audit are not committed; the weekly source-health report checks the external links currently present in this repository.
- Login-gated Console states and account-specific deadlines cannot be verified from a public repository.

## Maintenance action

When a Google policy changes, update the affected topic, source URL/date, current-vs-future status, language boundary, and the generated coverage report together. Do not overwrite a historical snapshot with a newer assertion without an explicit review note.
