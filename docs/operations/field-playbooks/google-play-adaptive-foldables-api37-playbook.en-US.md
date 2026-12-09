---
id: operations.playbooks.google-play-adaptive-api37
platform: operations
language: en-US
authority: operational
status: current
kb_checked_at: 2026-12-09
review_due: 2027-03-09
regions: [global]
topics: [field-playbooks, google-play, foldables, adaptive-quality, target-api-37]
source_url: https://developer.android.com/blog/posts/google-play-adaptive-quality-standards
coverage_status: detailed-summary
risk: high
owner: platform-google
---

# Google Play General Apps, Games, Foldables, and API 37

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](google-play-adaptive-foldables-api37-playbook.zh-CN.md) · 📍 **Navigate:** [Docs Index](../../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `operational` (Official operational guidance) · **Status:** `current` · **Checked:** `2026-12-09` · **Review due:** `2027-03-09` · **Official source:** [Primary Source](https://developer.android.com/blog/posts/google-play-adaptive-quality-standards)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

> [!IMPORTANT]
> **LonelyCloud Labs Field Playbook — Public Methodology Sample (CC BY 4.0):** this brief demonstrates how to layer evidence, triage applicability, assign decision owners, and define close-out proof. `FitLedger` is fictional; full enterprise decision matrices and interactive HTML assessment workbenches remain in private release governance.

## 1. Evidence layering: official facts vs. external reporting or account verification

**Officially confirmed**:

- The [Google Play adaptive quality standards](https://developer.android.com/blog/posts/google-play-adaptive-quality-standards) post is an official Android Developers Blog preview dated November 18, 2026: from **April 2027**, General Android Apps need at least foldable adaptive quality **Tier 3**, and new apps and updates need **2 standard-phone + 3 foldable screenshots**; from **August 2027**, new and updated apps need to target **API 37 (Android 17)**.
- General-App Tier 3 covers filling the available display area, preserving state through folding, unfolding, rotation, and resizing, and supporting multi-window. Tier 2 and Tier 1 are higher tiers, not substitutes for the April baseline.
- The [Google Play game-quality post](https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play) is a separate track: April 2027 requires **1 phone + at least 3 foldable screenshots** in the primary orientation, and August 2027 requires game large-screen/foldable **Tier 3 (Ready)**.
- Both posts are official previews not yet listed in the [Google Play Policy Deadlines table](https://support.google.com/googleplay/android-developer/table/12921780?hl=en); month-only milestones must not receive an invented day or countdown.

**Still requiring external or account-level verification**:

- Whether Play Console accepts a screenshot set, target API, or device configuration must be checked in the current account and test track; a blog preview is not an account exemption or final error code.
- General-App and game Tier 3, screenshot counts, primary orientation, and API 37 scope cannot be reduced to one “foldable compliant” label.
- Android 17 orientation/resizability behavior, activity recreation, backend recovery, and the actual listing state need version-level evidence.

## 2. Three-step applicability and ownership triage

1. **Choose the track first (Product + Release):** classify the package as a General App or a game. General Apps use April Tier 3 + `2+3` screenshots + August API 37; games use `1+3` screenshots + August game Tier 3.
2. **Split engineering and asset evidence (Engineering + UI/Art):** test fold/unfold continuity, state preservation, orientation, resizability, and multi-window; separately verify screenshot counts, form factors, primary orientation, and listing-upload records.
3. **Make the release decision (Release owner):** the Google Platform owner signs the interpretation, Engineering signs target API and device coverage, UI/Art signs assets, and Release binds the month windows to Play Console records.

Do not collapse April and August into one day, and do not use game evidence to satisfy General-App evidence; the calendar keeps separate `event_id` cards.

### 2.1 Boundary tests and escalation conditions

- Record package type, listing scope, and target users before choosing the General-App or Game track.
- Test General-App Tier 3, 2 standard-phone + 3 foldable screenshots, and API 37 separately from the Game 1-phone + at-least-3-foldable and Game Tier 3 evidence.
- The device matrix covers fold, unfold, outer display, inner display, rotation, resizability, and multi-window, with state-recovery results.
- Screenshot evidence must represent the same core experience, primary orientation, and actual Play Console upload record.
- Android 17 orientation/resizability limits, activity recreation, and home-screen resets stay separate from screenshot-asset findings.
- When the blog preview has no formal policy-table day, keep month precision; do not turn an engineering forecast into an official deadline.
- If Play Console behavior differs from the preview, the Google Platform owner saves account evidence and escalates the interpretation instead of widening scope.
- A package, form-factor, or listing change reopens the evidence record for the relevant `event_id`.

### 2.2 Minimum decision record

- `track`: General Apps or Games, with the reason the other track is excluded.
- `milestones`: independent April and August 2027 month cards and official sources.
- `device_matrix`: form factor, orientation, window size, continuity, and regression result.
- `assets`: screenshot count, primary orientation, build version, and Play Console record.
- `api37`: targetSdk, Android 17 configuration, orientation/resizability strategy, and exception handling.
- `owners`: Engineering, UI/Art, Google Platform, and Release decisions with dates.

## 3. Fictional walkthrough: `<Example App>` / FitLedger

`FitLedger` is a non-game fitness log whose older build locks portrait orientation, compresses the workout view after unfolding, and returns to the home screen.

1. Product classifies it as a General App: April requires Tier 3 and 2 standard-phone + 3 foldable screenshots, while August requires API 37. The game’s 1+3 asset rule does not apply.
2. Engineering tests 1:1 and 4:3 inner screens, folded outer screens, rotation, and multi-window. The timer, scroll position, and current set survive each transition, and the old orientation lock no longer blocks reasonable resizability.
3. UI/Art captures the same workout view across two standard-phone and three foldable screenshots. Release binds the assets, targetSdk, test build, and Play Console draft together.
4. If FitLedger later ships a small game mode, Release creates a separate game-track evidence set rather than copying the General-App result.

### Walkthrough pause points

- If FitLedger’s package becomes a game, rebuild the screenshot, quality-tier, and owner records.
- If the timer or current set disappears after unfolding, return the General-App Tier 3 evidence to Engineering instead of hiding the issue with screenshots.
- If screenshots come from a different build or core flow, UI/Art recaptures them and binds the set to the Play Console draft.
- If the Android 17 strategy still relies on forced portrait, Engineering records the resizability limitation and user impact before Release decides.
- If the formal policy table later publishes an exact day, promote the original `event_id` in place rather than duplicating the month card.

## 4. Minimum close-out evidence and cross-links

Keep at least these artifacts:

- A track decision identifying General Apps or Games and naming the corresponding April and August calendar cards.
- A device matrix and recordings covering fold, unfold, 1:1, 4:3, rotation, multi-window, state recovery, and orientation policy.
- `targetSdk` and Android 17 build evidence, orientation/resizability configuration, regression results, and rollback notes.
- Play Console listing-upload records: 2+3 for General Apps, or 1+at-least-3 in the primary orientation for games; signed by Engineering, UI/Art, Google Platform, and Release.

### Close-out fields

- Track: General Apps or Games, with the scope that applies.
- Month milestones: independent April/August cards, precision, and source check date.
- Experience evidence: form factors, orientation, window changes, continuity, and recording location.
- Asset evidence: screenshot counts, build version, primary orientation, and Play Console upload state.
- Engineering evidence: targetSdk, Android 17 orientation/resizability strategy, and rollback result.
- Reopen triggers: package type, device behavior, screenshots, Target API, or formal policy-date changes.

Return to the [games and large-screen foldables topic](../../google-play/games-foldables-and-large-screens/games-foldables-and-large-screens.en-US.md) and [Target API topic](../../google-play/target-api/target-api-level.en-US.md), then track the April and August 2027 month windows in the [Store Compliance Calendar](../deadlines/README.en-US.md).
