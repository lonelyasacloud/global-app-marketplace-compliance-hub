---
id: google-play.games-foldables-large-screens
platform: google-play
language: en-US
authority: operational
status: future-dated
kb_checked_at: 2026-12-06
review_due: 2027-02-06
effective_date: 2027-04-01
regions: [global]
topics: [games, foldables, large-screens, store-listing, screenshots, app-quality]
source_url: https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play
source_url_zh: https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play?hl=zh-cn
coverage_status: detailed-summary
risk: high
owner: platform-google
---

# Google Play Large-Screen & Foldable Quality Requirements for Games (April & August 2027 Preview)

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](games-foldables-and-large-screens.zh-CN.md) · 📍 **Navigate:** [Google Play Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!WARNING]
> **Authority:** `operational` (Official operational guidance) · **Status:** `future-dated` · **Checked:** `2026-12-06` · **Review due:** `2027-02-06` · **Effective:** `2027-04-01` · **Official source:** [Primary Source](https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play) · [Simplified Chinese](https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play?hl=zh-cn)
> This page documents **upcoming or preview requirements**—keep future effective dates separate from current enforcement and verify the live official source before release.
<!-- kb-alert-end -->

On **November 18, 2026**, Google announced upcoming Play Store listing and technical quality requirements for **games** on the official Android Developers Blog ([Elevating games: New large screens and foldables quality standards on Google Play](https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play) · [Simplified Chinese](https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play?hl=zh-cn)).

## 1. Source Authority & Channel Status (Verified 2026-12-06)

- **Announced via official blog; not yet added to formal policy deadline tables:** As of `2026-12-06`, these milestones appear on the Android Developers Blog and game quality docs, but have **not yet been added** to the [Google Play Policy Deadlines table](https://support.google.com/googleplay/android-developer/table/12921780?hl=en) or the [Play Policies timeline](https://developer.android.com/distribute/play-policies) (and the latest formal entry in [Policy Announcements](https://support.google.com/googleplay/android-developer/announcements/13412212?hl=en) remains `2026-10-29`).
- Treat these dates as **official `future-dated` engineering and asset roadmap requirements**, not as currently enforced rejection clauses today—and keep them distinct from non-game [Adaptive app quality guidelines](../app-quality-and-form-factor-guidelines/app-quality-and-form-factor-guidelines.en-US.md).

## 2. Phased Rollout Milestones for Games

| Milestone | Requirement | Publishing Impact |
| --- | --- | --- |
| **November 2026 (Live now)** | Dedicated foldable screenshot slots available in Play Console | Optional early upload available today. |
| **April 2027 (Store listing gate)** | **Dedicated foldable screenshots required when publishing a new game or updating an existing game's store listing** | Missing foldable screenshots will block new game launches and store-listing updates. |
| **August 2027 (Technical quality gate)** | **Games must meet at least [Tier 3 (Ready)](https://developer.android.com/games/large-screen/tier-3) large-screen and foldable quality guidelines** | Games below Tier 3 (Ready) will be blocked from publishing new titles or app updates on Google Play. |

## 3. Tier 3 (Ready) Technical Baseline for Games

Built around game engines (Unity, Unreal, custom engines), viewports, and touch input on unfolded foldables and tablets:

1. **Full-screen viewport & unobstructed HUD safe areas** in supported orientations without camera-cutout or system-bar clipping.
2. **Clean in-engine letterboxing or pillarboxing** when rotated into an unsupported orientation, without stretched aspect ratios or clipped controls.
3. **Seamless state & touch-input continuity** across folding, unfolding, rotation, and multi-window resizing—**no mid-session restarts, no lost unsaved level progress, and no desynchronized touch hitboxes**.

> Tier 2 (Optimized) and Tier 1 (Differentiated) remain recommended higher tiers; **Tier 3 (Ready)** is the minimum baseline required starting August 2027.

## 4. Game Studio Preparation Checklist

- [ ] **Store listing & art pipeline (before April 2027):** Capture unfolded foldable gameplay screenshots and add foldable assets to store-listing release SOPs.
- [ ] **Engine & QA testing (before August 2027):** Test live fold/unfold transitions, orientation changes, and multi-window resizing on Pixel Fold and tablet emulators/devices to eliminate activity-recreation restarts and touch-offset bugs.
- [ ] **Monitor formal policy-center integration:** Watch for corresponding entries in `table/12921780` for exact enforcement day-of-month and exemption rules.

## 5. Official Sources & Related Topics

- [Elevating games: New large screens and foldables quality standards on Google Play (2026-11-18)](https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play) · [Simplified Chinese](https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play?hl=zh-cn)
- [Large screen & foldables game quality: Tier 3 (Ready)](https://developer.android.com/games/large-screen/tier-3)
- [App Quality & Form-Factor Guidelines](../app-quality-and-form-factor-guidelines/app-quality-and-form-factor-guidelines.en-US.md) · [Store Listing Best Practices](../store-listing-best-practices/store-listing-best-practices.en-US.md) · [Policy Deadlines & Previews](../../operations/deadlines/README.en-US.md)
