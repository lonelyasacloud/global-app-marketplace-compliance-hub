# Phase-1 Architecture Design: Store Compliance Calendar (`events.json` + Bilingual Markdown) & Public Field Playbook Sample Chapters (Clean-Room IP Protection)

- **Date:** `2026-12-09`
- **Baseline Commit:** `28163f4` (`main`, `v1.0.0`, 161 bilingual pairs, 67 unit tests passing)
- **Rollout Stage:** **Step 1 of 2** (Git structured calendar data + bilingual Markdown calendar + 5 CC BY 4.0 Field Playbook sample chapters + KB backfill; Step 2 GitHub Pages interactive monthly calendar UI follows after Step 1 acceptance)
- **Target Post-Step-1 Scale:** **167 paired bilingual topics** (`161` baseline + `1` Field Playbooks Hub Index + `5` Field Playbook Sample Chapters = `167` pairs / `334` controlled docs).

---

## 1. Core Architectural & IP Protection Principles

### 1.1 Physical & Clean-Room Isolation of Private HTML Originals (`playbooks/`) & Prototype Preservation (`demo/`)
1. **Immediate `.gitignore` Lock on `playbooks/`:** The author's 6 private `.html` files now live locally in `/playbooks/` (`playbooks/`). Add `playbooks/` (and legacy `Field Playbooks/` defensively) to `.gitignore` as the very first action. **Never delete, rename, move, read, or modify** any file inside local `playbooks/`—they remain untouched in private local storage.
2. **Preserve `demo/index.html` for Step 2 Promotion:** Codex authored a clean, 9 KB zero-dependency responsive monthly calendar prototype at `demo/index.html` (`#f8f7f2` paper / `#183d38` forest palette, 2fr grid + 1fr `Announced this month · Date pending` sidebar, `Asia/Shanghai` live countdown, bilingual toggle, and fictional `星屿图鉴 / Star Isles` sample). In **Step 1**, add `demo/` to `.gitignore` (keeping `demo/index.html` untouched locally so Step 1 stays cleanly scoped to data + Markdown + watch radar); in **Step 2**, `demo/index.html` will be promoted into a production `events.json`-driven GitHub Pages calendar (`calendar/index.html` via `actions/deploy-pages`) covering all 16 Hub milestones and linking directly to the Hub's bilingual topics and Field Playbook samples!
2. **Clean-Room Public Sample Authoring (`CC BY 4.0` Safe):**
   - Because `docs/` in this public repository is licensed under **CC BY 4.0** ([`LICENSE`](../../LICENSE)), anything committed under `docs/` grants irrevocable attribution-based reuse rights (and could conflict with employer work-for-hire / confidentiality boundaries if verbatim internal deliverables were uploaded).
   - Therefore, the executing Agent **MUST NOT read, extract, or copy** from `playbooks/*.html`. Instead, the 5 public pages under `docs/operations/field-playbooks/` are authored from scratch as **LonelyCloud Labs Methodology & Signed Sample Chapters (公开方法论与署名样章)** grounded **exclusively in verified public official sources and 1 purely fictional/synthetic app example (`<Example App>`) per chapter**.
   - Full decision matrices, 20–40 item interactive HTML checklists, internal RACI sign-off tables, and company-specific thresholds remain private and outside this repository.

### 1.2 Three-Pillar Content Positioning in the Hub
- **Platform Policy & Regional Pages (`docs/apple-app-store/`, `docs/google-play/`, `docs/regions/`)**: Answer **「平台要求什么」 (What the store requires)**.
- **Store Compliance Calendar (`data/calendar/events.json` → `docs/operations/deadlines/`)**: Answers **「还剩几天、当月有哪些排期、哪些是具体日 vs 仅公布月份」 (When & how to schedule without fake countdowns)**.
- **Field Playbooks Sample Chapters (`docs/operations/field-playbooks/`)**: Answer **「怎么判断受不受影响、谁来拍板、拿什么最小证据关单」 (How to judge applicability, assign ownership, and close with evidence)**.

Both **「🗓️ 商店合规日历 / Store Compliance Calendar」** and **「🧭 实战手册 / Field Playbooks」** become side-by-side first-class entry points on the root `README`, `docs/README`, and `knowledge-base-map`.

---

## 2. Store Compliance Calendar Data Model (`data/calendar/events.json`)

To serve both **Step 1 (GitHub Markdown Calendar)** and **Step 2 (GitHub Pages Monthly Grid + Filters UI)** from a single source of truth without schema migration later, `data/calendar/events.json` defines:

```json
{
  "schema_version": 1,
  "snapshot_date": "2026-12-09",
  "timezone": "Asia/Shanghai",
  "events": [
    {
      "event_id": "apple-2027-01-12-age-rating-questionnaire",
      "platform": "apple",
      "precision": "day",
      "date": "2027-01-12",
      "month": "2027-01",
      "category": "questionnaire-declaration",
      "source_tier": "public-official",
      "status": "upcoming",
      "regions": ["global", "BR"],
      "title_zh": "Apple 年龄分级新问卷全量补填截止（共享位置 / 约会与恋爱关系）",
      "title_en": "Apple Age Rating Questionnaire Mandatory Update (Shared Location & Dating/Relationships)",
      "applies_to_zh": "App Store 全部在架与待更新 App（含涉及真人约会或浪漫/性互动 AI 伴侣的产品）",
      "applies_to_en": "All existing and newly updated App Store apps (especially social, location-sharing, dating, and romantic AI companion apps)",
      "action_zh": "在 App Store Connect 完成新增两项年龄问卷申报；涉及约会与恋爱关系最低分级按 18+ 处理，巴西店面还须核对 A16/A18 本地影响。逾期将阻断后续更新提交。",
      "action_en": "Complete the two new age-rating questions in App Store Connect; Dating & Relationships sets an 18+ floor (and A16/A18 impacts in Brazil). Missing the deadline blocks future app updates.",
      "channel_note_zh": "Apple Developer 正式公告（yxkh08us）",
      "channel_note_en": "Official Apple Developer News (yxkh08us)",
      "official_sources": [
        {
          "label_zh": "Apple 官方公告 (yxkh08us)",
          "label_en": "Apple Developer News (yxkh08us)",
          "url": "https://developer.apple.com/news/?id=yxkh08us"
        }
      ],
      "kb_topic_stem": "docs/apple-app-store/age-ratings/age-ratings",
      "playbook_stem": "docs/operations/field-playbooks/apple-age-rating-2027-playbook",
      "checked_at": "2026-12-09",
      "history": [
        {
          "date": "2026-11-16",
          "note_zh": "App Store Connect 上线新增问卷项，宣布 2027-01-12 全量完成截止日。",
          "note_en": "New questionnaire items went live in App Store Connect with a Jan 12, 2027 completion deadline."
        }
      ]
    }
  ]
}
```

### 2.1 Iron Rules Enforced by `scripts/sync_calendar.py` & `validate_kb.py`
1. **Strict Precision Invariant (`precision: "day" | "month"`):**
   - If `precision == "day"`, `date` MUST be a valid ISO `YYYY-MM-DD` matching `month` (`YYYY-MM`). Only `precision == "day"` items with `status == "upcoming"` receive a countdown (`(date - snapshot_date).days` days as of `snapshot_date` in `Asia/Shanghai`).
   - If `precision == "month"`, `date` MUST be `null` and `month` MUST be `YYYY-MM`. **Never assign `01`, `15`, or month-end `30/31` to a month-only item, and never compute a synthetic day countdown.**
2. **In-Place Promotion Rule:**
   - Every card has a globally unique, immutable `event_id`. When a platform later announces a specific day for a month-only card, maintainers update `precision` from `"month"` to `"day"`, populate `date`, and append an entry to `history`—never creating a duplicate card.
3. **Honest `source_tier` Vocabulary:**
   - `public-official`: Exact date/month is printed on a public unauthenticated Apple/Google official page (including `2027-01-12` `yxkh08us`, `2027-01-31` `view-china-mainland-compliance-information`, `2027-04` `submitting/` & `screenshot-specifications`).
   - `official-blog-preview`: Announced on an official engineering blog (`developer.android.com/blog/...`), not yet listed in the consolidated policy deadlines table (`table/12921780`).
   - `regulatory-statute`: Statutory operative date (`2027-01-01` California `AB 1043`).
4. **Atomic Work-Item Cards (16 Cards Total in `events.json`):**
   - **Exact-Day Upcoming (`7` cards, sorted chronologically with countdown from `2026-12-09` CST):**
     - `2027-01-01` (`23 天 / 23d`): `apple-2027-01-01-ca-saas-tax` (Apple CA SaaS & 4 tax categories)
     - `2027-01-01` (`23 天 / 23d`): `us-2027-01-01-ca-ab1043-age-signals` (California `AB 1043` Digital Age Assurance Act)
     - `2027-01-12` (`34 天 / 34d`): `apple-2027-01-12-age-rating-questionnaire` (Apple Age Rating new questions)
     - `2027-01-27` (`49 天 / 49d`): `gp-2027-01-27-permissions-min-scope` (Google Play Contacts/Location/SMS/Geofencing FGS)
     - `2027-01-31` (`53 天 / 53d`): `apple-2027-01-31-cn-app-compliance-verification` (China Mainland existing-app compliance/AIGC declarations completed & verified ahead of next submission — `public-official` per `https://developer.apple.com/help/app-store-connect/manage-compliance-information/view-china-mainland-compliance-information/`)
     - `2027-02-01` (`54 天 / 54d`): `gp-2027-02-01-trader-declaration-deadline` (Google Play global Trader status declaration)
     - `2027-03-01` (`82 天 / 82d`): `gp-2027-03-01-trader-public-contact-display` (Google Play global public Trader contact info display)
   - **Month-Only Announced (`8` cards — rendered in dedicated 「按月已公告 · 日期待定」 tables by month):**
     - **`2027-04` (`6` cards):**
       1. `apple-2027-04-sdk-27`: iOS/iPadOS 27 SDK+ build requirement (plus tvOS/visionOS/watchOS 27 SDK+ — `developer.apple.com/app-store/submitting/`)
       2. `apple-2027-04-min-ios-15`: Minimum deployment target iOS 15+ (shares `submitting/` source; separate product/QA card)
       3. `apple-2027-04-iphone-duo-screenshots`: `iPhone Duo` screenshots requirement on App Store Connect submissions for apps using `iOS 27.1 SDK+` (outer `1398×2034` & inner `2007×2853` — `https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications`)
       4. `gp-2027-04-general-app-foldable-tier3`: Google Play **General Android Apps** Foldable Adaptive Quality Tier 3 (`https://developer.android.com/blog/posts/google-play-adaptive-quality-standards`)
       5. `gp-2027-04-general-app-foldable-screenshots`: Google Play **General Android Apps** `2 standard phone + 3 foldable` screenshots on new/updated submissions (`google-play-adaptive-quality-standards`)
       6. `gp-2027-04-game-foldable-screenshots`: Google Play **Games** `1 phone + at least 3 foldable` screenshots in primary orientation on new games or store listing updates (`elevating-game-quality-foldables-large-screens-google-play`)
     - **`2027-08` (`2` cards — separate schedules, not assumed same day):**
       7. `gp-2027-08-target-api-37`: Google Play `Target API 37 (Android 17)` for new apps & updates (`google-play-adaptive-quality-standards`)
       8. `gp-2027-08-game-foldable-tier3`: Google Play **Games** Large-Screen & Foldable Tier 3 (Ready) baseline (`elevating-game-quality-foldables-large-screens-google-play`)
   - **Recently Passed Checkpoints (`1` card — rendered in collapsed `<details>` or recent-review section):**
     - `2026-12-03`: `apple-2026-12-03-price-equalization` (Apple 5-storefront one-time price equalization post-check)

---

## 3. Public Field Playbooks Module (`docs/operations/field-playbooks/` — 6 Bilingual Pairs)

### 3.1 Standardized Signed Sample Chapter Template
Every one of the 5 playbook sample chapters MUST include:
1. **Attribution & Scope Callout (`[!IMPORTANT]`):**
   - Explicitly credits **LonelyCloud Labs Field Playbook — Public Methodology Sample (CC BY 4.0)**, stating that this public brief demonstrates **how to layer evidence, triage applicability, assign decision owners, and define close-out proof**, using a purely fictional app example (`<Example App>`), while full operational checklists and interactive assessment workbenches are maintained separately in private release governance.
2. **Section 1 — Evidence Layering (官方已确认事实 vs 外部报道/待账户核验边界)**
3. **Section 2 — 3-Step Applicability & Ownership Triage (怎么判断、谁来拍板)**
4. **Section 3 — Fictional Walkthrough Case (`<Example App>` 虚构演练示例)**
5. **Section 4 — Minimum Close-Out Evidence & Cross-Links (拿什么证据关单 + 关联日历节点与政策页)**

### 3.2 Exact 6 Bilingual Pairs Under `docs/operations/field-playbooks/`
1. **`README.{zh-CN,en-US}.md`** (`id: navigation.operations-field-playbooks`, `authority: editorial`, `coverage_status: editorial-index`) — Explains the "What vs How/Who/Evidence" distinction, CC BY 4.0 attribution & clean-room boundary, and routes readers across all 5 sample chapters + the Store Compliance Calendar.
2. **`apple-age-rating-2027-playbook.{zh-CN,en-US}.md`** (`id: operations.playbooks.apple-age-rating-2027`) — Public official anchor: `https://developer.apple.com/news/?id=yxkh08us`. Triage method distinguishing map/device location vs user-to-user `Shared Location`, and general chat vs `Dating and Relationships` / romantic AI companions (`18+` floor + Brazil `A16/A18`). Fictional case: `TrailBuddy` (outdoor hiking app with live group beacon).
3. **`apple-cn-aigc-compliance-playbook.{zh-CN,en-US}.md`** (`id: operations.playbooks.apple-cn-aigc`) — Public official anchors: `https://developer.apple.com/help/app-store-connect/manage-compliance-information/view-china-mainland-compliance-information/`, `https://developer.apple.com/help/app-store-connect/reference/app-information/app-and-compliance-information/`, & `https://developer.apple.com/help/app-store-connect/release-notes/` (`2026-11-16`) + CAC `2026-11-09` unified filing portal notice. Three-chain decomposition (Service Declaration & Model Filing / Third-Party Provider Authorization Agreement / Conditional Security Assessment) + verifying `2027-01-31` existing-app completion vs immediate new-app submission + noting how official Help sub-pages caught up after early Nov 2026 media reports. Fictional case: `NoteSpark CN` (productivity note app calling a third-party licensed LLM API in China mainland).
4. **`apple-retention-messaging-playbook.{zh-CN,en-US}.md`** (`id: operations.playbooks.apple-retention-messaging`) — Public official anchors: `https://developer.apple.com/news/?id=fk9ps3gv` & `https://developer.apple.com/documentation/retentionmessaging/responding-to-realtime-retention-messaging-requests`. Decision method choosing App Store Connect static setup vs Real-Time API (`700 ms` latency budget + mandatory default fallback message) + anti-dark-pattern cancellation transparency. Fictional case: `LingoFlow` (language subscription app).
5. **`apple-oct-2026-ab-governance-playbook.{zh-CN,en-US}.md`** (`id: operations.playbooks.apple-ab-hidden-feature-audit`) — Public official anchors: `https://developer.apple.com/news/?id=92th7e5i` & `https://developer.apple.com/news/?id=vvzx6cul`. Staged 24–72h / mid-term / ongoing audit method ensuring A/B feature flags, remote configs, ad deep links, and dynamic web backends never create reviewer-vs-user divergence under `Guideline 2.5.19` & `2.3.14`. Fictional case: `PhotoCraft` (creative editor running remote paywall & AI tool experiments).
6. **`google-play-adaptive-foldables-api37-playbook.{zh-CN,en-US}.md`** (`id: operations.playbooks.google-play-adaptive-api37`) — Public official anchors: `https://developer.android.com/blog/posts/google-play-adaptive-quality-standards` & `https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play`. Three-track decomposition separating General Apps (`2027-04` Foldable Tier 3 + `2+3` screenshots; `2027-08` `Target API 37` / Android 17 resizability) from Games (`2027-04` foldable screenshots; `2027-08` Game Tier 3). Fictional case: `FitLedger` (non-game utility app locking portrait orientation on tablets/foldables).

---

## 4. Knowledge-Base & Radar Synchronization

1. **Backfill General-App Foldable Tier 3 + `2+3` Screenshots + `API 37` in KB & Radar:**
   - Expand `docs/google-play/games-foldables-and-large-screens/games-foldables-and-large-screens.{zh-CN,en-US}.md` (keep stable `id` & filename so zero external links break, while broadening title & sections to cover **both General Apps & Games Adaptive/Foldable Quality & API 37 2027 Roadmap**) AND add a concise `2027-08 API 37 (Android 17) Blog Preview` callout in `docs/google-play/target-api/target-api-level.{zh-CN,en-US}.md`.
   - Add **3 newly linked official upstream sources** to `data/watch/sources.json` (`35` → `38` live watch sources) and sync `baseline.json`:
     1. `android.blog-adaptive-quality-standards` (`https://developer.android.com/blog/posts/google-play-adaptive-quality-standards`)
     2. `apple.asc-china-compliance` (`https://developer.apple.com/help/app-store-connect/manage-compliance-information/view-china-mainland-compliance-information/`)
     3. `apple.asc-screenshot-specs` (`https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications`)
2. **Bidirectional Cross-Links:**
   - Cross-link the 5 corresponding policy/regional pages (`age-ratings`, `china/apple-app-store-release`, `subscriptions`, `guideline-2-1-and-2-5-19-completeness`, `games-foldables-and-large-screens`) to their matching Field Playbook sample chapter and the Store Compliance Calendar!
3. **Bi-Weekly Digest Automation Synergy:**
   - Update `.github/workflows/biweekly-digest.yml` to also run `python scripts/sync_calendar.py --as-of "$(TZ=Asia/Shanghai date +%F)"` before opening the bi-weekly PR so the static Markdown countdown baseline automatically refreshes twice a month!
