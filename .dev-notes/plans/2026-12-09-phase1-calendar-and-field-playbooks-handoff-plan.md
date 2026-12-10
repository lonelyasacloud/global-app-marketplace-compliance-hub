# Phase-1 Implementation Handoff Plan: Store Compliance Calendar (`events.json`) & Public Field Playbook Sample Chapters

> [!IMPORTANT]
> **历史归档防呆：** 本计划已执行归档。文中的 `push to main` / `push to origin/main` 仅是当时一次性历史记录，后续严禁照做；现行变更必须新建分支、提 Pull Request，等待人工审阅与仓库所有者批准后合并。

> **🚨 CRITICAL IP & CLEAN-ROOM RULE FOR THE EXECUTING AGENT (READ FIRST!):**
> 1. **DO NOT read, open, copy, move, rename, or delete ANY file inside the local `playbooks/` directory (renamed from `Field Playbooks/`)!** Those `.html` files are the author's private deliverables and must remain 100% untouched on disk and excluded from Git.
> 2. **DO NOT delete or overwrite `demo/index.html`!** Keep `demo/` untouched locally and ignored in `.gitignore` during Step 1 (it will be promoted into the `events.json`-driven GitHub Pages calendar UI in Step 2).
> 3. Your **very first edit** in Task 1 MUST add `playbooks/`, `Field Playbooks/`, and `demo/` to `.gitignore`, and you must verify `git status --porcelain` never lists `playbooks/` or `demo/`.
> 4. Author all 5 public sample chapters under `docs/operations/field-playbooks/` **strictly from the public official URLs and synthetic fictional examples (`TrailBuddy`, `NoteSpark CN`, `LingoFlow`, `PhotoCraft`, `FitLedger` / `星屿图鉴 Star Isles`) defined in Task 3 below** after reading [`.dev-notes/specs/2026-12-09-phase1-store-calendar-and-field-playbooks-design.md`](../specs/2026-12-09-phase1-store-calendar-and-field-playbooks-design.md).

---

## Global Invariants (Zero Exceptions)

1. **Controlled Vocabulary (`scripts/kb_core.py`):** Use only valid enums in `kb_core.py`; every `authority != editorial` page MUST include an external `https://...` `source_url`.
2. **Same-Locale Links & GFM Table Discipline (`scripts/check_links.py`, `scripts/validate_kb.py`):**
   - `*.zh-CN.md` links ONLY to `*.zh-CN.md` (except explicit `English` / `en-US` labels); `*.en-US.md` links ONLY to `*.en-US.md` (except explicit `简体中文` / `zh-CN` labels).
   - Every GFM Markdown table row MUST have the exact same column count as its header row.
3. **Zero Internal Jargon in Reader Docs:** Never write `"交接单"`, `"handoff plan"`, `"handoff spec"`, `"clean-room"`, or `"wave"` in `docs/` or root `README*`.
4. **Python 3.9+ Compatibility:** `from __future__ import annotations`, stdlib only, no backslashes inside `{...}` f-strings.

---

## Task 1: Lock `.gitignore` & Build Structured Calendar Engine (`data/calendar/events.json` + `scripts/sync_calendar.py`)

### 1.1 Update `.gitignore`
Append `playbooks/`, `Field Playbooks/`, and `demo/` to `.gitignore`. Run `git status -s` immediately to confirm neither `playbooks/` nor `demo/` appears as untracked (`??`). Do not delete or modify any file inside `playbooks/` or `demo/`.

### 1.2 Create `data/calendar/events.json` & `data/calendar/README.md`
Create `data/calendar/events.json` (`schema_version: 1`, `snapshot_date: "2026-12-09"`, `timezone: "Asia/Shanghai"`) containing all **16 structured events** defined in Section 2.1 of the Design Spec:
- **7 Exact-Day Upcoming Events (`precision: "day"`, `status: "upcoming"`):**
  1. `apple-2027-01-01-ca-saas-tax` (`2027-01-01`, `tax-billing`, `public-official`, `https://developer.apple.com/news/?id=4o5ie73a`, stem: `docs/apple-app-store/payments/tax-and-price-updates`)
  2. `us-2027-01-01-ca-ab1043-age-signals` (`2027-01-01`, `regulatory`, `regulatory-statute`, `https://developer.android.com/google/play/age-signals/overview`, stem: `docs/regions/us/state-age-assurance-and-apis`)
  3. `apple-2027-01-12-age-rating-questionnaire` (`2027-01-12`, `questionnaire-declaration`, `public-official`, `https://developer.apple.com/news/?id=yxkh08us`, stem: `docs/apple-app-store/age-ratings/age-ratings`, playbook: `docs/operations/field-playbooks/apple-age-rating-2027-playbook`)
  4. `gp-2027-01-27-permissions-min-scope` (`2027-01-27`, `technical-sdk`, `public-official`, `https://support.google.com/googleplay/android-developer/announcements/13412212?hl=en`, stem: `docs/google-play/contacts-location-permissions/contacts-location-permissions`)
  5. `apple-2027-01-31-cn-app-compliance-verification` (`2027-01-31`, `questionnaire-declaration`, `public-official`, `https://developer.apple.com/help/app-store-connect/manage-compliance-information/view-china-mainland-compliance-information/`, stem: `docs/regions/china/apple-app-store-release`, playbook: `docs/operations/field-playbooks/apple-cn-aigc-compliance-playbook` — existing apps in mainland China must complete & pass compliance declarations ahead of next version submission; new apps effective immediately since `2026-11-16`)
  6. `gp-2027-02-01-trader-declaration-deadline` (`2027-02-01`, `questionnaire-declaration`, `public-official`, `https://support.google.com/googleplay/android-developer/answer/17594752?hl=en`, stem: `docs/google-play/trader-status-declaration/trader-status-declaration`)
  7. `gp-2027-03-01-trader-public-contact-display` (`2027-03-01`, `questionnaire-declaration`, `public-official`, `https://support.google.com/googleplay/android-developer/answer/17594752?hl=en`, stem: `docs/google-play/trader-status-declaration/trader-status-declaration`)
- **8 Month-Only Events (`precision: "month"`, `date: null`, `status: "upcoming"` — NO synthetic date, NO day countdown):**
  - **`month: "2027-04"` (`6` events):**
    8. `apple-2027-04-sdk-27` (`apple`, `technical-sdk`, `public-official`, `https://developer.apple.com/app-store/submitting/`, stem: `docs/apple-app-store/pre-submission/sdk-and-os-requirements`)
    9. `apple-2027-04-min-ios-15` (`apple`, `technical-sdk`, `public-official`, `https://developer.apple.com/app-store/submitting/`, stem: `docs/apple-app-store/pre-submission/sdk-and-os-requirements`)
    10. `apple-2027-04-iphone-duo-screenshots` (`apple`, `screenshots-assets`, `public-official`, `https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications`, stem: `docs/apple-app-store/pre-submission/sdk-and-os-requirements` — mandatory starting April 2027 for submissions using `iOS 27.1 SDK+`; outer `1398×2034` & inner `2007×2853`)
    11. `gp-2027-04-general-app-foldable-tier3` (`google-play`, `technical-sdk`, `official-blog-preview`, `https://developer.android.com/blog/posts/google-play-adaptive-quality-standards`, stem: `docs/google-play/games-foldables-and-large-screens/games-foldables-and-large-screens`, playbook: `docs/operations/field-playbooks/google-play-adaptive-foldables-api37-playbook`)
    12. `gp-2027-04-general-app-foldable-screenshots` (`google-play`, `screenshots-assets`, `official-blog-preview`, `https://developer.android.com/blog/posts/google-play-adaptive-quality-standards`, stem: `docs/google-play/games-foldables-and-large-screens/games-foldables-and-large-screens`, playbook: `docs/operations/field-playbooks/google-play-adaptive-foldables-api37-playbook` — `2 phone + 3 foldable` screenshots)
    13. `gp-2027-04-game-foldable-screenshots` (`google-play`, `screenshots-assets`, `official-blog-preview`, `https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play`, stem: `docs/google-play/games-foldables-and-large-screens/games-foldables-and-large-screens`, playbook: `docs/operations/field-playbooks/google-play-adaptive-foldables-api37-playbook` — `1 phone + at least 3 foldable` screenshots in primary orientation)
  - **`month: "2027-08"` (`2` events):**
    14. `gp-2027-08-target-api-37` (`google-play`, `technical-sdk`, `official-blog-preview`, `https://developer.android.com/blog/posts/google-play-adaptive-quality-standards`, stem: `docs/google-play/target-api/target-api-level`, playbook: `docs/operations/field-playbooks/google-play-adaptive-foldables-api37-playbook`)
    15. `gp-2027-08-game-foldable-tier3` (`google-play`, `technical-sdk`, `official-blog-preview`, `https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play`, stem: `docs/google-play/games-foldables-and-large-screens/games-foldables-and-large-screens`, playbook: `docs/operations/field-playbooks/google-play-adaptive-foldables-api37-playbook`)
- **1 Recently Passed Checkpoint (`precision: "day"`, `status: "recently-passed"`):**
  16. `apple-2026-12-03-price-equalization` (`2026-12-03`, `tax-billing`, `public-official`, `https://developer.apple.com/news/?id=4o5ie73a`, stem: `docs/apple-app-store/payments/tax-and-price-updates`)

Also create a concise bilingual `data/calendar/README.md` documenting the schema, precision rules, and in-place promotion rule (`month` → `day` via `history` without duplicating `event_id`).

### 1.3 Create `scripts/sync_calendar.py` (+ `tests/test_sync_calendar.py`)
Create zero-dependency `scripts/sync_calendar.py`:
- CLI flags:
  - `--events` (default `data/calendar/events.json`)
  - `--docs` (default `docs`)
  - `--as-of` (optional `YYYY-MM-DD`; if passed, updates `snapshot_date` in `events.json` before rendering; otherwise uses `events.json`'s `snapshot_date`)
  - `--check-only` (validates schema, unique `event_id`, `precision` rules, `kb_topic_stem` / `playbook_stem` existence in `.zh-CN.md` & `.en-US.md`, and verifies rendered `docs/operations/deadlines/README.{zh-CN,en-US}.md` is up to date without writing).
- Deterministic Markdown rendering of **`docs/operations/deadlines/README.zh-CN.md` and `docs/operations/deadlines/README.en-US.md`** (keeping `id: navigation.operations-deadlines`, updating title to `# 商店合规日历与关键节点倒计时` / `# Store Compliance Calendar & Milestone Countdowns`, `kb_checked_at: 2026-12-09`, `review_due: 2027-01-09`):
  - **Section 1 — 精确日期倒计时（`precision: "day"`，基准日：`2026-12-09` 北京时间 UTC+8） / Confirmed Date Countdowns (`precision: "day"`, Baseline: `2026-12-09` Asia/Shanghai):**
    - Renders a 7-column GFM table: `日期 | 剩余天数 | 平台 | 分类 | 事项、适用对象与核心动作 | 渠道可信度 | 政策专题与实战手册` (verify `2027-01-12` shows `34 天` / `34d` and `2027-01-31` shows `53 天` / `53d` when `snapshot_date == "2026-12-09"`!).
  - **Section 2 — 按月已公告 · 具体日期待定（不占具体日期格，不生成假倒计时） / Month-Announced · Exact Date TBD (No Synthetic Day or Fake Countdown):**
    - Grouped by `### 📅 2027-04` and `### 📅 2027-08`, rendering each work card separately with `平台 | 分类 | 独立排期事项 | 适用对象与动作 | 官源与核验日 | 政策专题与实战手册`.
  - **Section 3 — 近期已生效节点复盘 / Recently Effective Checkpoints** (`<details>` folded table for `recently-passed` events, plus auto-moving any `precision == "day"` event where `date < snapshot_date` into Section 3!).
  - **Section 4 — 日历治理红线与官方总表直达** (explaining the `month` → `day` in-place promotion rule, `source_tier` badges, and official portals).
  - Run `normalize_github_ux.normalize_page_text` when writing so nav and alert bars stay canonical!
- Add unit tests in `tests/test_sync_calendar.py` testing:
  1. Rejecting a `precision == "month"` event that sets a non-null `date`;
  2. Exact countdown calculation (`2026-12-09` → `2027-01-12` = `34`, `2027-01-31` = `53`);
  3. Auto-transitioning past dates (`date < snapshot_date`) out of upcoming countdowns into recently passed;
  4. Validating the real `data/calendar/events.json` against `docs/` (`0` missing stems).

---

## Task 2: Backfill Google Play General-App Adaptive Tier 3 / `API 37`, China Mainland `2027-01-31` Official Page & `iPhone Duo` Specs + Expand Watch Radar (`35` → `38`)

1. **Update `docs/google-play/games-foldables-and-large-screens/games-foldables-and-large-screens.{zh-CN,en-US}.md`:**
   - Keep `id: google-play.games-foldables-large-screens` and file path unchanged (preserving 100% link stability), update `kb_checked_at: 2026-12-09`, `review_due: 2027-03-09`, add `source_url_en` / body reference to [`https://developer.android.com/blog/posts/google-play-adaptive-quality-standards`](https://developer.android.com/blog/posts/google-play-adaptive-quality-standards), and expand H1 & sections to clearly contrast the **Two Parallel Google Play Tracks announced Nov 18, 2026**:
     - **Track A — General Android Apps (`google-play-adaptive-quality-standards`):** **April 2027** Foldable Adaptive Quality **Tier 3** + **`2 standard phone + 3 foldable` screenshots** on new apps & updates; **August 2027** **`Target API 37 (Android 17)`** requirement for new apps & updates (noting Android 17 orientation/resizability restrictions).
     - **Track B — Games (`elevating-game-quality-foldables-large-screens-google-play`):** **April 2027** `1 phone + at least 3 foldable` screenshots in primary orientation on new games / store listing updates; **August 2027** Game Large-Screen & Foldable **Tier 3 (Ready)** baseline.
     - Keep the explicit caveat that both are currently official Android Developers Blog previews not yet listed on `table/12921780`.
2. **Update `docs/google-play/target-api/target-api-level.{zh-CN,en-US}.md`, `docs/regions/china/apple-app-store-release.{zh-CN,en-US}.md`, and `docs/apple-app-store/pre-submission/sdk-and-os-requirements.{zh-CN,en-US}.md`:**
   - In `target-api-level`: Add a clearly labeled **2027-08 Official Blog Preview (`Target API 37 / Android 17`)** subsection referencing `google-play-adaptive-quality-standards`.
   - In `china/apple-app-store-release`: Add a concise subsection summarizing Apple's official [`View China mainland compliance information`](https://developer.apple.com/help/app-store-connect/manage-compliance-information/view-china-mainland-compliance-information/) requirements (`App Compliance` sidebar: AIGC Services Declaration & Security Assessment Declaration, mandatory immediately since `2026-11-16` for new apps and by **`2027-01-31`** for existing mainland China apps) and cross-linking to `../../operations/field-playbooks/apple-cn-aigc-compliance-playbook.{lang}.md`.
   - In `sdk-and-os-requirements`: Add a concise subsection noting Apple's [`Screenshot specifications`](https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications) April 2027 **`iPhone Duo` screenshots** requirement for apps submitted with `iOS 27.1 SDK+` (outer `1398×2034`, inner `2007×2853`).
3. **Update `data/watch/sources.json` & `data/watch/baseline.json` (+ `data/watch/README.md`):**
   - Add **3 official sources** (`35` → `38`):
     1. `android.blog-adaptive-quality-standards` (`https://developer.android.com/blog/posts/google-play-adaptive-quality-standards`, `platform: "google-play"`, `kind: "html_fingerprint"`, `impacted_topic_ids: ["google-play.games-foldables-large-screens", "google-play.target-api-level", "operations.playbooks.google-play-adaptive-api37", "navigation.operations-deadlines"]`)
     2. `apple.asc-china-compliance` (`https://developer.apple.com/help/app-store-connect/manage-compliance-information/view-china-mainland-compliance-information/`, `platform: "apple"`, `kind: "html_fingerprint"`, `impacted_topic_ids: ["regions.cn.apple-app-store-release", "operations.playbooks.apple-cn-aigc", "navigation.operations-deadlines"]`)
     3. `apple.asc-screenshot-specs` (`https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications`, `platform: "apple"`, `kind: "html_fingerprint"`, `impacted_topic_ids: ["apple.pre-submission.sdk-and-os-requirements", "navigation.operations-deadlines"]`)
   - Run `python3 scripts/watch_upstream.py --update-baseline` if live network is reachable (confirming `200 OK` and canonical URLs in `baseline.json`), and update `35` → `38` in `data/watch/README.md` & root `README*` / governance docs where source count is mentioned.

---

## Task 3: Author Field Playbooks Hub & 5 Clean-Room Bilingual Sample Chapters (`6` Pairs = `12` Files)

Create `docs/operations/field-playbooks/` (**remember: NEVER open `playbooks/*.html`; write purely from the official sources and synthetic examples below!**):

### 3.1 `docs/operations/field-playbooks/README.{zh-CN,en-US}.md`
- `id: navigation.operations-field-playbooks` | `platform: operations` | `authority: editorial` | `status: current` | `kb_checked_at: 2026-12-09` | `review_due: 2027-03-09` | `regions: [global]` | `topics: [operations, field-playbooks, methodology, triage, close-out-evidence]` | `coverage_status: editorial-index` | `risk: high` | `owner: release`
- Explain the division of labor (`Policy Pages = What is required` · `Store Compliance Calendar = When & countdowns` · `Field Playbooks = How to triage, who decides, and what minimum evidence closes the task`), explain the **LonelyCloud Labs Public Methodology Sample (CC BY 4.0)** boundary (fictional examples + decision framework published; full enterprise decision matrices & interactive HTML assessment workbenches retained privately), and render a 5-row routing table to all 5 sample chapters + reciprocal link to `../deadlines/README.{lang}.md`.

### 3.2 Five Paired Sample Chapters (`platform: operations`, `authority: operational`, `status: current`, `kb_checked_at: 2026-12-09`, `review_due: 2027-03-09`, `coverage_status: detailed-summary`, `risk: high`, ~110–150 lines each)

Each chapter MUST follow the 4-section Signed Sample structure from Section 3.1 of the Design Spec:

1. **`apple-age-rating-2027-playbook.{zh-CN,en-US}.md`**
   - `id: operations.playbooks.apple-age-rating-2027` | `regions: [global, BR]` | `topics: [field-playbooks, apple, age-ratings, shared-location, dating]` | `source_url: https://developer.apple.com/news/?id=yxkh08us` | `owner: trust-safety`
   - Fictional example: `TrailBuddy` (outdoor group hiking app evaluating whether temporary live trail-beacon sharing with hike members triggers `Shared Location`, while confirming zero romantic matching).
2. **`apple-cn-aigc-compliance-playbook.{zh-CN,en-US}.md`**
   - `id: operations.playbooks.apple-cn-aigc` | `regions: [CN]` | `topics: [field-playbooks, apple, china-mainland, aigc, app-store-connect]` | `source_url: https://developer.apple.com/help/app-store-connect/manage-compliance-information/view-china-mainland-compliance-information/` | `owner: regional`
   - Also cite `https://developer.apple.com/help/app-store-connect/reference/app-information/app-and-compliance-information/` & `https://developer.apple.com/help/app-store-connect/release-notes/` (`2026-11-16` App Compliance page move). Show how to separate the three submission chains (AIGC declaration & approved model/algorithm filing info, third-party provider authorization agreement, conditional security-assessment proof for public-opinion/mobilization or EIM features), track new-app immediate gating vs existing-app `2027-01-31` verification deadline, and note how teams handle early media alerts before official Help pages catch up. Fictional example: `NoteSpark CN` (meeting-notes summarizer calling a licensed third-party mainland LLM API without public feed/EIM).
3. **`apple-retention-messaging-playbook.{zh-CN,en-US}.md`**
   - `id: operations.playbooks.apple-retention-messaging` | `regions: [global]` | `topics: [field-playbooks, apple, subscriptions, retention-messaging, storekit]` | `source_url: https://developer.apple.com/news/?id=fk9ps3gv` | `owner: payments`
   - Also cite `https://developer.apple.com/documentation/retentionmessaging/responding-to-realtime-retention-messaging-requests`. Show how teams choose between static App Store Connect configuration vs Real-Time API (enforcing a strict sub-second / ~`700 ms` end-to-end latency budget + static default fallback message on timeout), transparent post-promo renewal price disclosure, and zero obstruction of user cancellation. Fictional example: `LingoFlow` (monthly language-learning subscription testing win-back copy vs discounted offer).
4. **`apple-oct-2026-ab-governance-playbook.{zh-CN,en-US}.md`**
   - `id: operations.playbooks.apple-ab-hidden-feature-audit` | `regions: [global]` | `topics: [field-playbooks, apple, guideline-2-5-19, ab-testing, remote-config]` | `source_url: https://developer.apple.com/news/?id=92th7e5i` | `owner: release`
   - Also cite `https://developer.apple.com/news/?id=vvzx6cul` (hidden/dormant features moved explicitly to `2.5.19`, plus `1.2`, `2.3.14` ad/screenshot parity, `3.1.1(a)`, and Section 5 red lines). Show the 3-horizon governance method (72h A/B flag & ad-entry parity sweep → release-gate diffing between reviewer account & production cohorts → ongoing radar ownership). Fictional example: `PhotoCraft` (image utility running a remote feature-flag experiment on an AI restyle tab).
5. **`google-play-adaptive-foldables-api37-playbook.{zh-CN,en-US}.md`**
   - `id: operations.playbooks.google-play-adaptive-api37` | `regions: [global]` | `topics: [field-playbooks, google-play, foldables, adaptive-quality, target-api-37]` | `source_url: https://developer.android.com/blog/posts/google-play-adaptive-quality-standards` | `owner: platform-google`
   - Also cite `https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play`. Show how to separate General App gates (`2027-04` Tier 3 + `2+3` screenshots; `2027-08` `API 37`) from Game gates (`2027-04` `1 phone + >=3 foldable` screenshots; `2027-08` Game Tier 3) across engineering, UI/art, and release owners. Fictional example: `星屿图鉴 / Star Isles Atlas` or `FitLedger` (verifying fold/unfold continuity—e.g. opening a star chart/workout view, unfolding inner screen, refolding outer screen without losing state/zoom or resetting to home).

---

## Task 4: Wire Top-Level Navigation, Bidirectional Links & Automation Hooks

1. **Root `README.{md,zh-CN.md,en-US.md}`:**
   - Promote **「🗓️ 商店合规日历与倒计时 / Store Compliance Calendar」** (`docs/operations/deadlines/`) and **「🧭 实战手册（署名样章） / Field Playbooks」** (`docs/operations/field-playbooks/`) side-by-side at the top of the quick-entry table and highlights section!
2. **`scripts/sync_indexes.py`:**
   - In `_sync_root_navigation`:
     - Highlight **商店合规日历** & **实战手册（署名样章）** side-by-side in Section 1 of `knowledge-base-map.{zh-CN,en-US}.md`.
     - Add `[实战手册](operations/field-playbooks/README.{lang}.md)` / `[Field Playbooks](operations/field-playbooks/README.{lang}.md)` and update `[截止日期]` → `[商店合规日历]` in `docs/README.{zh-CN,en-US,md}` (`7 组 / 7 sets` → `8 组 / 8 sets`).
   - In `_sync_subdirectory_readmes`:
     - Add `("operations/field-playbooks", "实战手册（方法论署名样章）", "Field Playbooks (Methodology Samples)")` and update `("operations/deadlines", "商店合规日历与关键节点倒计时", "Store Compliance Calendar & Countdowns")`.
3. **Add Reciprocal `[!TIP]` Playbook & Calendar Links in 5 Existing Policy Docs:**
   - `docs/apple-app-store/age-ratings/age-ratings.{zh-CN,en-US}.md`
   - `docs/regions/china/apple-app-store-release.{zh-CN,en-US}.md`
   - `docs/apple-app-store/payments/subscriptions.{zh-CN,en-US}.md`
   - `docs/apple-app-store/rejections/guideline-2-1-and-2-5-19-completeness.{zh-CN,en-US}.md`
   - `docs/google-play/games-foldables-and-large-screens/games-foldables-and-large-screens.{zh-CN,en-US}.md`
4. **Automation Synergy:**
   - Add `python3 scripts/sync_calendar.py --check-only` to `.github/workflows/validate-docs.yml` (so CI guarantees `events.json` and `deadlines/README.*` never drift!).
   - Add `TZ=Asia/Shanghai python scripts/sync_calendar.py --as-of "$(TZ=Asia/Shanghai date +%F)"` in `.github/workflows/biweekly-digest.yml` right before `normalize_github_ux.py` so bi-weekly PRs automatically refresh the Markdown countdown baseline!
   - Update `scripts/README.md` to list `sync_calendar.py`.

---

## Task 5: Mandatory Verification Gates & Clean Commit

Run every check below and confirm **zero errors**:

```bash
# 1. Sync calendar Markdown, UX headers, and all directory indexes
python3 scripts/sync_calendar.py
python3 scripts/normalize_github_ux.py
python3 scripts/sync_indexes.py
python3 scripts/sync_calendar.py --check-only

# 2. Run full unit test suite
python3 -m unittest discover -s tests -v

# 3. Validate KB (expect 167 English pages, 167 Chinese pages, 167 pairs, 0 issues, 0 GFM table mismatches)
python3 scripts/validate_kb.py

# 4. Validate all local Markdown links, anchors & same-locale consistency
python3 scripts/check_links.py --root .

# 5. Verify playbooks/ & demo/ are 100% excluded from git while preserved locally, & zero privacy/jargon leaks exist
python3 -c '
from pathlib import Path
import re, subprocess, sys

tracked = subprocess.check_output(["git", "ls-files"], text=True).splitlines()
status = subprocess.check_output(["git", "status", "--porcelain"], text=True).splitlines()
private_prefixes = ("playbooks/", "Field Playbooks/", "demo/")
assert not any(f.startswith(private_prefixes) for f in tracked), "CRITICAL: playbooks/ and demo/ must NEVER be tracked in Step 1!"
assert not any(line[3:].startswith(private_prefixes) for line in status), f"CRITICAL: playbooks/ and demo/ must be gitignored! {status}"
assert Path("playbooks").exists() and len(list(Path("playbooks").glob("*.html"))) >= 5, "CRITICAL: Local playbooks/*.html originals must remain untouched!"
assert Path("demo/index.html").exists(), "CRITICAL: Local demo/index.html prototype must remain untouched for Step 2!"

bad = []
for rel in tracked:
    p = Path(rel)
    if not p.is_file():
        continue
    txt = p.read_text(encoding="utf-8", errors="ignore")
    for i, line in enumerate(txt.splitlines(), 1):
        if "/Users" + "/" in line or "xuzhu" + "jie" in line.lower():
            bad.append(f"Privacy leak {rel}:{i}")
        if (rel.startswith("docs/") or rel.startswith("README")) and re.search(r"交接单|handoff plan|handoff spec|clean-room", line, re.I):
            bad.append(f"Internal jargon {rel}:{i}: {line}")
if bad:
    print("\n".join(bad))
    sys.exit(1)
print("IP isolation, privacy, and prose checks 100% passed.")
'
```

Stage and commit all intended files (`.gitignore`, `data/calendar/`, `data/watch/`, `docs/`, `scripts/`, `tests/`, `.github/workflows/`, `README*`, `.dev-notes/`), push to `origin/main`, and confirm `git status -s` is completely empty while local `playbooks/*.html` and `demo/index.html` remain untouched on disk! **（历史归档批注：仅为当时一次性记录，后续不得直推 `main`。）**
