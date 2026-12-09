# Phase-2 Architecture Design: Interactive GitHub Pages Store Compliance Calendar (`calendar/index.html` Driven by `data/calendar/events.json`)

- **Date:** `2026-12-09`
- **Baseline Commit:** `31046ce` (`main`, 167 bilingual pairs, 72 unit tests, 38 watch sources, 16 validated calendar events)
- **Rollout Stage:** **Step 2 of 2** (Promote Codex's `demo/index.html` two-column prototype into a production, single-source-of-truth interactive calendar deployed via GitHub Pages `actions/deploy-pages`, while keeping Markdown `blob/main/docs/...` as the primary knowledge-base reading surface).

---

## 1. Architectural Goals & Design Decisions

1. **Single Source of Truth (`data/calendar/events.json` → Both Markdown & Interactive HTML):**
   - Never maintain a separate hardcoded JS array in HTML. Extend `scripts/sync_calendar.py` so a single run deterministically generates/updates:
     1. `docs/operations/deadlines/README.zh-CN.md` & `README.en-US.md` (GitHub-native Markdown tables);
     2. `calendar/index.html` (embedding the validated `data/calendar/events.json` payload + 5 Field Playbook metadata cards inside `<script id="calendar-data" type="application/json">`, so `calendar/index.html` works **both** on `https://lonelyasacloud.github.io/global-app-marketplace-compliance-hub/` **and** offline via local `file://` double-click with zero CORS errors and zero external CDN requests!).
   - `python3 scripts/sync_calendar.py --check-only` (already wired into `.github/workflows/validate-docs.yml`) verifies that **both** `docs/operations/deadlines/README.*` and `calendar/index.html` match `data/calendar/events.json` byte-for-byte!

2. **Preserve & Elevate `demo/index.html` Editorial Visual System:**
   - Retain the clean warm-paper & forest-ink aesthetic (`#f8f7f2` background, `#183d38` primary text, `Georgia` serif H1, `#cc761e` `:focus-visible` keyboard accessibility ring, zero webfont/CDN bloat).
   - **Strict Precision Layout Invariant:**
     - **Left Column (`minmax(0, 2fr)` on desktop):** Monthly 7-column calendar grid (`Mon–Sun` / `一～日`). **ONLY `precision === "day"`** events enter date cells (with clickable `#<event_id>` anchors).
     - **Right Sidebar (`minmax(0, 1fr)` on desktop, stacked immediately below the monthly grid on `@media (max-width: 780px)` mobile):** Dedicated **「本月已公告 · 日期待定 / Announced This Month · Exact Date TBD」** panel rendering `precision === "month"` cards for the active month—**never** placed on the 1st or last day of the grid, and **never** showing a synthetic day countdown!

3. **Full 16-Event Operational Feature Set:**
   - **Live `Asia/Shanghai` Urgent Countdown Ribbon (Top Bar):** Dynamically computes remaining days against the viewer's real-time `Asia/Shanghai` date (`Intl.DateTimeFormat('sv-SE', { timeZone: 'Asia/Shanghai' })`) for upcoming `precision === "day"` milestones (`2027-01-01`, `2027-01-12`, `2027-01-27`, `2027-01-31`, `2027-02-01`, `2027-03-01`). Clicking any countdown pill jumps to that month and scrolls/highlights the card.
   - **Month Switcher & Active-Month Quick-Jump Pills:** `← / →` month navigation plus quick-jump buttons for every month present in `events.json` (showing filtered card count per month, e.g. `2027年1月 (5)` / `Jan 2027 (5)`, `2027年4月 (6)` / `Apr 2027 (6)`, `2027年8月 (2)` / `Aug 2027 (2)`), defaulting on initial load to the earliest month containing an upcoming milestone (or honoring URL hash `#2027-04` / `#<event_id>`).
   - **Multi-Dimensional Filters:**
     - **Platform (`平台`)**: `All` / `Apple` / `Google Play` / `Shared & Regulatory`
     - **Category (`类型`)**: `All` / `technical-sdk` / `questionnaire-declaration` / `screenshots-assets` / `tax-billing` / `regulatory`
     - **Precision (`时间精度`)**: `All` / `Confirmed Date (已定具体日)` / `Month Window (仅公布月份)`
   - **Complete Bilingual Card Details & Hub Deep Links:**
     - Every card displays: Platform badge, Category badge, Date or Month window, `source_tier` badge (`公开官源` / `官方博客预告` / `法规节点`), live `Asia/Shanghai` countdown badge (strictly for `precision === "day"`), **Applies to (`适用对象`)**, **Action (`核心动作`)**, **Checked date (`最近核验`)**, all **Official source (`官方来源 ↗`)** links, **Hub Policy Topic (`政策专题 ↗`)** link, and (where present) **Field Playbook Sample (`实战手册样章 ↗`)** link—automatically switching link targets between `.zh-CN.md` and `.en-US.md` on `https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub/blob/main/...` based on the active UI language (`zh-CN` vs `en-US`, persisted in `localStorage` + `?lang=en` query support)!
   - **All-Upcoming Overview & Field Playbooks Directory Footer:**
     - Below the active month view, provide a collapsible/scannable **All Upcoming Milestones Timeline** (so filtered cross-month results are immediately visible without clicking through 8 months) and the **5 Field Playbooks Methodology Directory** linking directly to the 5 bilingual sample chapters + the expandable fictional `星屿图鉴 / Star Isles` preview!

4. **Lightweight Zero-Build GitHub Pages Deployment (`.github/workflows/deploy-calendar-pages.yml`):**
   - Triggered on `push` to `main` (paths: `calendar/**`, `data/calendar/**`, `.github/workflows/deploy-calendar-pages.yml`) + `workflow_dispatch`.
   - Stages a clean static `_site/` artifact containing `index.html` (copy of `calendar/index.html` at root `/` AND `/calendar/index.html` so both `https://lonelyasacloud.github.io/global-app-marketplace-compliance-hub/` and `.../calendar/` resolve cleanly!), plus `.nojekyll` and `events.json` (`data/calendar/events.json` for external consumers/bookmarks).
   - Uses official `actions/configure-pages@v5`, `actions/upload-pages-artifact@v3`, and `actions/deploy-pages@v4` with minimal `permissions: contents: read, pages: write, id-token: write`.
   - **Strict IP Guardrail Continues:** Local `playbooks/*.html` (and `demo/`) remain 100% `.gitignore`d and untouched—`_site/` ONLY copies `calendar/index.html` and `data/calendar/events.json`!
