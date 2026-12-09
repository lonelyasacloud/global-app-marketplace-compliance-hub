---
id: google-play.games-foldables-large-screens
platform: google-play
language: en-US
authority: operational
status: future-dated
kb_checked_at: 2026-12-09
review_due: 2027-03-09
effective_date: 2027-04
regions: [global]
topics: [games, foldables, large-screens, store-listing, screenshots, app-quality]
source_url: https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play
source_url_en: https://developer.android.com/blog/posts/google-play-adaptive-quality-standards
source_url_zh: https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play?hl=zh-cn
coverage_status: detailed-summary
risk: high
owner: platform-google
---

# Google Play Large-Screen & Foldable Quality Preview for General Apps and Games (April & August 2027)

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](games-foldables-and-large-screens.zh-CN.md) · 📍 **Navigate:** [Google Play Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!WARNING]
> **Authority:** `operational` (Official operational guidance) · **Status:** `future-dated` · **Checked:** `2026-12-09` · **Review due:** `2027-03-09` · **Effective:** `2027-04` · **Official source:** [Primary Source](https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play) · [English Official](https://developer.android.com/blog/posts/google-play-adaptive-quality-standards) · [Simplified Chinese](https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play?hl=zh-cn)
> This page documents **upcoming or preview requirements**—keep future effective dates separate from current enforcement and verify the live official source before release.
<!-- kb-alert-end -->

> [!TIP]
> **Field route:** use the [Google Play Adaptive, Foldables & API 37 Field Playbook sample](../../operations/field-playbooks/google-play-adaptive-foldables-api37-playbook.en-US.md) to separate General App and Game tracks, then use the [Store Compliance Calendar](../../operations/deadlines/README.en-US.md) for the April and August 2027 month-only previews (no synthetic day countdowns).

On **November 18, 2026**, the Android Developers Blog announced two parallel tracks: [adaptive quality standards for apps](https://developer.android.com/blog/posts/google-play-adaptive-quality-standards) and [large-screen and foldable quality standards for games](https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play). Both are official blog previews and are not yet listed in the [Google Play Policy Deadlines table](https://support.google.com/googleplay/android-developer/table/12921780?hl=en).

## 1. Source Authority & Channel Status (Verified 2026-12-06)

- **Announced via official blog; not yet added to formal policy deadline tables:** As of `2026-12-09`, both tracks are official engineering and asset roadmap previews, not currently enforced rejection clauses.
- Keep the audiences, screenshot counts, quality tiers, and Target API milestone separate; a game Tier 3 assessment does not satisfy the General Apps track and vice versa.

## 2. Two Parallel Tracks: General Apps vs. Games

| Track | April 2027 | August 2027 | Scope |
| --- | --- | --- | --- |
| **Track A — General Android Apps** | Foldable adaptive quality at least **Tier 3**; new apps and updates submit **2 standard-phone + 3 foldable screenshots** | New apps and updates target **API 37 (Android 17)**; validate Android 17 orientation and resizability restrictions | General Apps, not the game track |
| **Track B — Games** | New games or store-listing updates submit **1 phone + at least 3 foldable screenshots** in the primary orientation | New games and updates meet the large-screen/foldable **Tier 3 (Ready)** baseline | Games, not the General Apps API track |

For General Apps, **Tier 3** means filling the available display area, preserving state across folding, unfolding, rotation, and resizing, and supporting multi-window. **Tier 2** (multi-pane and peripheral input) and **Tier 1** (posture-aware experiences) are higher tiers. The game Tier 3 baseline focuses on engine viewports, HUD safe areas, orientation, and touch continuity.

## 3. Phased Rollout Milestones for Games

| Milestone | Requirement | Publishing Impact |
| --- | --- | --- |
| **November 2026 (Live now)** | Dedicated foldable screenshot slots available in Play Console | Optional early upload available today. |
| **April 2027 (Store listing gate)** | **Dedicated foldable screenshots required when publishing a new game or updating an existing game's store listing** | Missing foldable screenshots will block new game launches and store-listing updates. |
| **August 2027 (Technical quality gate)** | **Games must meet at least [Tier 3 (Ready)](https://developer.android.com/games/large-screen/tier-3) large-screen and foldable quality guidelines** | Games below Tier 3 (Ready) will be blocked from publishing new titles or app updates on Google Play. |

## 4. Tier 3 (Ready) Technical Baseline for Games

Built around game engines (Unity, Unreal, custom engines), viewports, and touch input on unfolded foldables and tablets:

1. **Full-screen viewport & unobstructed HUD safe areas** in supported orientations without camera-cutout or system-bar clipping.
2. **Clean in-engine letterboxing or pillarboxing** when rotated into an unsupported orientation, without stretched aspect ratios or clipped controls.
3. **Seamless state & touch-input continuity** across folding, unfolding, rotation, and multi-window resizing—**no mid-session restarts, no lost unsaved level progress, and no desynchronized touch hitboxes**.

> Tier 2 (Optimized) and Tier 1 (Differentiated) remain recommended higher tiers; **Tier 3 (Ready)** is the minimum baseline required starting August 2027.

## 5. General-App and Game Preparation Checklist

- [ ] **Store listing & art pipeline (before April 2027):** Capture unfolded foldable gameplay screenshots and add foldable assets to store-listing release SOPs.
- [ ] **General Apps (before April 2027):** Prepare 2 standard-phone and 3 foldable screenshots and verify Tier 3 full-screen, state-preservation, and resizability behavior.
- [ ] **General Apps (before August 2027):** Add Target API 37, orientation strategy, and Android 17 large-screen regression to the release gate.
- [ ] **Engine & QA testing (before August 2027):** Test live fold/unfold transitions, orientation changes, and multi-window resizing on Pixel Fold and tablet emulators/devices to eliminate activity-recreation restarts and touch-offset bugs.
- [ ] **Monitor formal policy-center integration:** Watch for corresponding entries in `table/12921780` for exact enforcement day-of-month and exemption rules.

## 6. Official Sources & Related Topics

- [Elevating games: New large screens and foldables quality standards on Google Play (2026-11-18)](https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play) · [Simplified Chinese](https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play?hl=zh-cn)
- [Elevating apps: New adaptive quality standards on Google Play (2026-11-18)](https://developer.android.com/blog/posts/google-play-adaptive-quality-standards)
- [Large screen & foldables game quality: Tier 3 (Ready)](https://developer.android.com/games/large-screen/tier-3)
- [App Quality & Form-Factor Guidelines](../app-quality-and-form-factor-guidelines/app-quality-and-form-factor-guidelines.en-US.md) · [Store Listing Best Practices](../store-listing-best-practices/store-listing-best-practices.en-US.md) · [Policy Deadlines & Previews](../../operations/deadlines/README.en-US.md)
