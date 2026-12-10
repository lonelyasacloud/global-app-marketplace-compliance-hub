# Phase-2.1 Architecture & Handoff Plan: Fix GitHub Pages `@v4` Deployment & Expand Store Compliance Calendar to 44 Pure Apple / Google Play Platform Milestones

> [!IMPORTANT]
> **历史归档防呆：** 本计划已执行归档。文中的 `push to main` / `push to origin/main` 仅是当时一次性历史记录，后续严禁照做；现行变更必须新建分支、提 Pull Request，等待人工审阅与仓库所有者批准后合并。

> **🚨 CRITICAL CLEAN-ROOM & PRIVACY GUARDRAILS FOR THE EXECUTING AGENT:**
> 1. **NEVER touch, read, or stage `playbooks/` or `demo/`**, and **NEVER reference any external local filesystem path or CSV filename** in code, comments, commit messages, or documentation.
> 2. Every calendar card below is defined directly from public official Apple Developer and Google Play Help / Android Developers URLs. **Keep the calendar 100% pure Apple App Store & Google Play platform nodes (`platform: "apple" | "google-play"` ONLY — exclude all statutory/legal-regulation entries including `us-2027-01-01-ca-ab1043-age-signals`, YD/T standards, CVEs, or non-store statutes).**
> 3. Execute Tasks 1 through 4 in order, run all verification gates, push to `main`, and verify the `Deploy store compliance calendar` GitHub Actions workflow turns **green (`✓`)**! **（历史归档批注：该直推指令仅为当时一次性记录，后续必须改为开分支提 PR 并等待人工批准。）**

---

## Task 1: Fix GitHub Pages Deployment Failure (`.github/workflows/deploy-calendar-pages.yml`)

In `.github/workflows/deploy-calendar-pages.yml` line 53:
- Upgrade `uses: actions/upload-pages-artifact@v3` → **`uses: actions/upload-pages-artifact@v4`** (required by `actions/deploy-pages@v4`, resolving `Error: No artifacts named "github-pages" were found for this workflow run. Ensure artifacts are uploaded with actions/upload-artifact@v4 or later`).
- Also sanitize line 151 of `.dev-notes/plans/2026-12-09-phase2-github-pages-calendar-handoff-plan.md` by replacing the literal author-handle check example with `"/Users/" in line` so zero tracked files contain any personal handle string.

---

## Task 2: Support `precision: "window"` & Adjacent-Cell Today Fix in `scripts/sync_calendar.py`

Extend `scripts/sync_calendar.py` (+ `tests/test_sync_calendar.py`):
1. **Three Explicit Precision Tiers (`"day" | "month" | "window"`):**
   - `precision == "day"`: `date` is `YYYY-MM-DD`, `month` is `YYYY-MM` (matching `date[:7]`). Enters monthly calendar date cell and displays `Asia/Shanghai` day countdown when `date >= snapshot_date`.
   - `precision == "month"`: `date` MUST be `null`, `month` MUST be `YYYY-MM`. Rendered exclusively in the **「本月已公告 · 日期待定 / Announced This Month · Exact Date TBD」** panel/section (no synthetic day, no countdown).
   - `precision == "window"` (NEW): `date` MUST be `null`, `month` MUST be `null`, and `window_label_zh` + `window_label_en` MUST be non-empty strings (e.g. `"2027 年初" / "Early 2027"`, `"2027 年夏季" / "Summer 2027"`, `"待公布" / "TBD"`, `"按通知 / 首笔日本交易触发" / "Triggered by notice / first JP transaction"`). Never placed into any month cell; rendered in a dedicated **「待定窗口与触发型观察清单 / Seasonal, TBD & Trigger-Based Watchlist」** section in both `docs/operations/deadlines/README.{zh-CN,en-US}.md` and `calendar/index.html`!
2. **UI Refinements in `calendar/index.html` Generator (`scripts/sync_calendar.py`):**
   - **Adjacent-Month Today Guard:** Change grid cell today-highlighting to `const isToday = !adjacent && date === today;` so greyed-out adjacent-month padding cells never highlight as today or render the `"· 今天 / Today"` badge.
   - **Pure Store Platform Filter:** Since all 44 events are pure `apple` or `google-play`, set the Platform `<select>` options to `All / Apple / Google Play` (no `Shared & Regulatory` clutter).
   - **Precision Filter:** Include `All / Confirmed Date (已定具体日) / Month Window (仅公布月份) / Seasonal & Trigger Watchlist (待定与触发观察)`.
   - Render the **Seasonal, TBD & Trigger-Based Watchlist (`待定窗口与触发型观察清单`)** band right below `Confirmed Compliance Events` (filtered by active Platform / Category / Precision filters) and include `window` items in `All Matching Milestones` using `window_label_{zh,en}` as their date column!

---

## Task 3: Populate `data/calendar/events.json` with All **44 Pure Apple & Google Play Milestones**

Keep `snapshot_date: "2026-12-09"`, `timezone: "Asia/Shanghai"`. Remove `us-2027-01-01-ca-ab1043-age-signals` (keeping `docs/regions/us/state-age-assurance-and-apis.*` intact in `docs/regions/`) and replace the single combined `gp-2027-01-27-permissions-min-scope` card with its 5 atomic `2027-01-27` cards so `data/calendar/events.json` contains **exact 44 pure platform events** (`1` recently-passed `day` + `23` upcoming `day` + `16` `month` + `4` `window`), every one mapped to an existing `kb_topic_stem`:

### A. `precision: "day"` (`24` Cards: `1` Recently Passed + `23` Upcoming)
1. `apple-2026-12-03-price-equalization` (`2026-12-03`, `apple`, `tax-billing`, `recently-passed`, `https://developer.apple.com/news/?id=4o5ie73a`, stem: `docs/apple-app-store/payments/tax-and-price-updates`) — keep existing.
2. `gp-2026-12-31-kr-tr-za-billing-choice` (`2026-12-31`, `google-play`, `tax-billing`, `public-official`, `https://support.google.com/googleplay/android-developer/answer/16954621?hl=en`, stem: `docs/google-play/country-specific-distribution/country-specific-distribution`) — South Korea, Turkey & South Africa **Expanded Billing Choice** rollout (optional participation; verify eligibility, external-link/alternative-billing APIs, reporting & payment data flows).
3. `gp-2026-12-31-kr-tr-za-service-fees` (`2026-12-31`, `google-play`, `tax-billing`, `public-official`, `https://support.google.com/googleplay/android-developer/answer/16954621?hl=en`, stem: `docs/google-play/payments/payments-and-subscriptions`) — South Korea, Turkey & South Africa **new service-fee model** rollout (verify new-install vs existing-install fee tiers, SKU mapping & settlement).
4. `gp-2026-12-31-kr-tr-za-level-up` (`2026-12-31`, `google-play`, `tax-billing`, `public-official`, `https://support.google.com/googleplay/android-developer/answer/16954621?hl=en`, stem: `docs/google-play/apps-experience-and-level-up/apps-experience-and-level-up`) — South Korea, Turkey & South Africa **Apps Experience / Games Level Up** program availability (optional program; assess enrollment criteria & engineering integration).
5. `apple-2027-01-01-ca-saas-tax` (`2027-01-01`, `apple`) — keep existing.
6. `apple-2027-01-12-age-rating-questionnaire` (`2027-01-12`, `apple`) — keep existing (note enabled in ASC `2026-11-16`/`11-19`, required on app updates/questionnaire edits and for all existing apps by `2027-01-12`; Brazil `Shared Location = A16`, `Dating = A18`).
7. `gp-2027-01-27-call-log-verification` (`2027-01-27`, `google-play`, `technical-sdk`, `public-official`, `https://support.google.com/googleplay/android-developer/table/12921780?hl=en`, stem: `docs/google-play/sms-call-log/sms-call-log`) — **`READ_CALL_LOG` account verification restriction** (migrate phone-number verification to Digital Credentials or SMS Retriever).
8. `gp-2027-01-27-read-contacts-baseline` (`2027-01-27`, `google-play`, `technical-sdk`, `public-official`, `https://support.google.com/googleplay/android-developer/answer/16935362?hl=en`, stem: `docs/google-play/contacts-location-permissions/contacts-location-permissions`) — **`READ_CONTACTS` baseline compliance** (applies to `targetSdk 37+` apps needing broad contact read; evaluate Contact Picker, Console declaration, 30-day self-service extension & enterprise/private-app exemptions).
9. `gp-2027-01-27-geofencing-fgs` (`2027-01-27`, `google-play`, `technical-sdk`, `public-official`, `https://support.google.com/googleplay/android-developer/table/12921780?hl=en`, stem: `docs/google-play/foreground-services-and-geofencing/foreground-services-and-geofencing`) — **Geofencing foreground service policy** (migrate to Geofencing API and audit FGS declarations).
10. `gp-2027-01-27-fine-location-baseline` (`2027-01-27`, `google-play`, `technical-sdk`, `public-official`, `https://support.google.com/googleplay/android-developer/answer/17033915?hl=en`, stem: `docs/google-play/contacts-location-permissions/contacts-location-permissions`) — **`ACCESS_FINE_LOCATION` declaration & baseline compliance** (all eligible apps requesting fine location; Location Button obligation scoped to `API 37+`; 60-day self-service extension option, background location reviewed separately).
11. `gp-2027-01-27-eligibility-subscriptions` (`2027-01-27`, `google-play`, `tax-billing`, `public-official`, `https://support.google.com/googleplay/android-developer/table/12921780?hl=en`, stem: `docs/google-play/payments/payments-and-subscriptions`) — **Eligibility-based subscriptions policy** (disclose offer eligibility criteria, verification flow, and post-ineligibility pricing).
12. `apple-2027-01-31-cn-app-compliance-verification` (`2027-01-31`, `apple`) — keep existing (emphasize that **all** existing mainland China apps must complete Yes/No compliance declarations & pass verification, even if they do not require an AIGC filing).
13. `apple-2027-02-01-legacy-dev-id-cert` (`2027-02-01`, `apple`, `technical-sdk`, `public-official`, `https://developer.apple.com/help/account/certificates/replace-developer-id-certificates`, stem: `docs/apple-app-store/developer-program/license-agreement`) — **Apple legacy Sub-CA Developer ID certificate expiration** (migrate macOS outside-App-Store signing certificates and verify updates & notarization).
14. `gp-2027-02-01-16kb-page-size-block` (`2027-02-01`, `google-play`, `technical-sdk`, `public-official`, `https://developer.android.com/guide/practices/page-sizes`, stem: `docs/google-play/target-api/target-api-level`) — **Google Play `16 KB` memory page compatibility release block** (blocks non-compliant app updates targeting `API 35+` on 64-bit devices; audit native `.so` alignment & test on Android 15+ 16 KB images).
15. `gp-2027-02-01-trader-declaration-deadline` (`2027-02-01`, `google-play`) — keep existing.
16. `gp-2027-03-01-dev-verification-distributors` (`2027-03-01`, `google-play`, `questionnaire-declaration`, `public-official`, `https://developer.android.com/developer-verification/guides/distributor-resources`, stem: `docs/google-play/android-developer-verification/android-developer-verification`) — **Android Developer Verification distributor readiness target** (participating Android distribution channels verify package names & APK signing certificate SHA-256; distributor readiness target rather than universal device cutoff).
17. `gp-2027-03-01-eea-uk-marketplace-mode` (`2027-03-01`, `google-play`, `questionnaire-declaration`, `public-official`, `https://support.google.com/googleplay/android-developer/answer/17594752?hl=en`, stem: `docs/google-play/trader-status-declaration/trader-status-declaration`) — **Google Play EEA / UK online marketplace mode begins** (verify legal entity, contact disclosures, Terms of Service & user notices for EEA/UK distribution).
18. `gp-2027-03-01-trader-public-contact-display` (`2027-03-01`, `google-play`) — keep existing.
19. `gp-2027-03-31-jp-billing-choice-migration` (`2027-03-31`, `google-play`, `tax-billing`, `public-official`, `https://support.google.com/googleplay/android-developer/answer/16787536?hl=en`, stem: `docs/regions/japan/app-marketplace-release`) — **Google Play Japan External Payments → Billing Choice migration deadline** (legacy external payments program closed to new apps `2026-09-30` and terminates after `2027-03-31`; enroll in Billing Choice and migrate APIs, reporting & disclosures).
20. `gp-2027-04-14-appfunctions-policy` (`2027-04-14`, `google-play`, `technical-sdk`, `public-official`, `https://support.google.com/googleplay/android-developer/table/12921780?hl=en`, stem: `docs/google-play/ai-generated-content/ai-generated-content`) — **Google Play `AppFunctions` API policy** takes effect (audit Android apps exposing `AppFunctions` for AI agent privilege escalation, deceptive cross-app actions & security boundaries).
21. `gp-2027-08-25-local-network-permission` (`2027-08-25`, `google-play`, `technical-sdk`, `public-official`, `https://support.google.com/googleplay/android-developer/answer/16935362?hl=en`, stem: `docs/google-play/sensitive-permissions/sensitive-permissions`) — **Google Play Local Network (`ACCESS_LOCAL_NETWORK`) permission policy** takes effect for `targetSdk 37+` (justify core necessity where system device pickers cannot substitute & submit Console declaration; 30-day self-service extension option).
22. `gp-2027-09-30-row-billing-choice` (`2027-09-30`, `google-play`, `tax-billing`, `public-official`, `https://support.google.com/googleplay/android-developer/answer/16954621?hl=en`, stem: `docs/google-play/country-specific-distribution/country-specific-distribution`) — Rest-of-World remaining markets **Expanded Billing Choice** rollout.
23. `gp-2027-09-30-row-service-fees` (`2027-09-30`, `google-play`, `tax-billing`, `public-official`, `https://support.google.com/googleplay/android-developer/answer/16954621?hl=en`, stem: `docs/google-play/payments/payments-and-subscriptions`) — Rest-of-World remaining markets **new service-fee model** rollout.
24. `gp-2027-09-30-row-level-up` (`2027-09-30`, `google-play`, `tax-billing`, `public-official`, `https://support.google.com/googleplay/android-developer/answer/16954621?hl=en`, stem: `docs/google-play/apps-experience-and-level-up/apps-experience-and-level-up`) — Rest-of-World remaining markets **Apps Experience / Games Level Up** rollout.

### B. `precision: "month"` (`16` Cards — `date: null`, No Fake Day or Countdown)
25. `gp-2026-12-fine-location-declaration-open` (`month: "2026-12"`, `google-play`, `questionnaire-declaration`, `public-official`, `https://support.google.com/googleplay/android-developer/answer/17033915?hl=en`, stem: `docs/google-play/contacts-location-permissions/contacts-location-permissions`) — `ACCESS_FINE_LOCATION` Console declaration expected opening window (Help page specifies month only; verify live Console timeline & prepare technical justification).
26. `gp-2027-01-android-dev-verification-rollout` (`month: "2027-01"`, `google-play`, `questionnaire-declaration`, `official-blog-preview`, `https://developer.android.com/blog/posts/android-developer-verification-2027`, stem: `docs/google-play/android-developer-verification/android-developer-verification`) — **Android Developer Verification phased global rollout begins** (certified Android devices & initial 7 distributors; verify package name & production APK signing SHA-256).
27. `gp-2027-02-bitmap-memory-threshold` (`month: "2027-02"`, `google-play`, `technical-sdk`, `public-official`, `https://support.google.com/googleplay/android-developer/answer/17492799?hl=en`, stem: `docs/google-play/app-quality-and-form-factor-guidelines/app-quality-and-form-factor-guidelines`) — **Google Play Bitmap memory quality threshold** (200 MB perceptible-service/background, 400 MB cache for phone/tablet apps & games; exact day TBD).
28. `gp-2027-02-dex-shrinking-optimization` (`month: "2027-02"`, `google-play`, `technical-sdk`, `public-official`, `https://support.google.com/googleplay/android-developer/answer/17492799?hl=en`, stem: `docs/google-play/app-quality-and-form-factor-guidelines/app-quality-and-form-factor-guidelines`) — **Google Play DEX code optimization, obfuscation & shrinking threshold** (App DEX > 10 MB, Game DEX > 50 MB across form factors; >=25% each in Bundle Explorer; exact day TBD).
29. `gp-2027-02-rss-swap-memory-threshold` (`month: "2027-02"`, `google-play`, `technical-sdk`, `public-official`, `https://support.google.com/googleplay/android-developer/answer/17492799?hl=en`, stem: `docs/google-play/app-quality-and-form-factor-guidelines/app-quality-and-form-factor-guidelines`) — **Google Play Anonymous RSS + Swap memory quality threshold** (audit 28-day Android Vitals P90 by RAM tier & state; exact day TBD).
30–35. Keep all 6 existing `2027-04` cards (`apple-2027-04-sdk-27`, `apple-2027-04-min-ios-15`, `apple-2027-04-iphone-duo-screenshots`, `gp-2027-04-general-app-foldable-tier3`, `gp-2027-04-general-app-foldable-screenshots`, `gp-2027-04-game-foldable-screenshots`).
36. `gp-2027-04-zero-tap-restore-credentials` (`month: "2027-04"`, `google-play`, `technical-sdk`, `public-official`, `https://support.google.com/googleplay/android-developer/answer/17492799?hl=en`, stem: `docs/google-play/app-quality-and-form-factor-guidelines/app-quality-and-form-factor-guidelines`) — **Google Play Zero-Tap Sign-In (`Restore Credentials`) device migration** (applies to eligible sign-in apps; games, permanently private & enterprise device-management apps exempt; pre-2026-09-30 compliant Block Store integrations recognized; regulated apps may apply early for exemption).
37. `gp-2027-06-local-network-declaration-window` (`month: "2027-06"`, `google-play`, `questionnaire-declaration`, `public-official`, `https://support.google.com/googleplay/android-developer/answer/16935362?hl=en`, stem: `docs/google-play/sensitive-permissions/sensitive-permissions`) — **`ACCESS_LOCAL_NETWORK` declaration prompt window** (month-level prep ahead of `2027-08-25` enforcement).
38–39. Keep existing `2027-08` cards (`gp-2027-08-target-api-37`, `gp-2027-08-game-foldable-tier3`).
40. `gp-2027-08-manage-contacts-month-level` (`month: "2027-08"`, `google-play`, `technical-sdk`, `public-official`, `https://support.google.com/googleplay/android-developer/answer/16935362?hl=en`, stem: `docs/google-play/contacts-location-permissions/contacts-location-permissions`) — **Google Play `MANAGE_CONTACTS` compliance (month-level on Help detail page)** (audit `ACTION_INSERT/EDIT` alternatives & Console declaration; detail page states August with 30-day extension—kept at month precision rather than assuming Aug 25 until official pages reconcile).

### C. `precision: "window"` (`4` Cards — `date: null`, `month: null`, Seasonal / TBD / Trigger Watchlist)
41. `apple-2027-early-odr-upload-limit` (`window_label_zh: "2027 年初"`, `window_label_en: "Early 2027"`, `apple`, `technical-sdk`, `public-official`, `https://developer.apple.com/help/app-store-connect/release-notes/`, stem: `docs/apple-app-store/pre-submission/sdk-and-os-requirements`) — **Apple On-Demand Resources (ODR) upload restriction for new/non-ODR apps** (noted in `2026-11-12` ASC Release Notes; evaluate migration to **Background Assets**; exact date TBD).
42. `gp-2027-summer-manage-contacts-declare` (`window_label_zh: "2027 年夏季"`, `window_label_en: "Summer 2027"`, `google-play`, `questionnaire-declaration`, `public-official`, `https://support.google.com/googleplay/android-developer/answer/16935362?hl=en`, stem: `docs/google-play/contacts-location-permissions/contacts-location-permissions`) — **`MANAGE_CONTACTS` declaration prompt window** (seasonal window; prepare narrow-intent review & core justification).
43. `gp-tbd-adaptive-higher-tiers` (`window_label_zh: "待公布"`, `window_label_en: "TBD"`, `google-play`, `technical-sdk`, `official-blog-preview`, `https://developer.android.com/blog/posts/google-play-adaptive-quality-standards`, stem: `docs/google-play/games-foldables-and-large-screens/games-foldables-and-large-screens`) — **Google Play Adaptive Quality higher Tiers 2 / 1 phased rollout** (no mandatory date announced; never assign artificial countdowns).
44. `gp-trigger-japan-isa-declaration` (`window_label_zh: "按通知 / 首笔日本交易触发"`, `window_label_en: "Triggered by notice / first JP sale"`, `google-play`, `tax-billing`, `public-official`, `https://support.google.com/paymentscenter/answer/17595997?hl=en`, stem: `docs/regions/japan/app-marketplace-release`) — **Google Payments Center Japan Installment Sales Act (ISA) supplemental entity & legal-history declaration** (triggered upon account notice or first Japan revenue for new sellers; distinct from PSA prepaid-coin rules).

Update `data/calendar/README.md` and unit tests in `tests/test_sync_calendar.py` (`44` events, `precision: "window"` validation, adjacent-month `today` exclusion, pure `apple | google-play` platform invariant!).

---

## Task 4: Verification Gates, Push & Live GitHub Pages Verification

Run all local checks, push to `main`, and verify the live GitHub Pages deployment succeeds: **（历史归档批注：仅为当时一次性记录，后续不得直推 `main`。）**

```bash
python3 scripts/sync_calendar.py
python3 scripts/normalize_github_ux.py
python3 scripts/sync_indexes.py
python3 scripts/sync_calendar.py --check-only
python3 -m unittest discover -s tests -v
python3 scripts/validate_kb.py
python3 scripts/check_links.py --root .
```

After pushing to `origin/main`: **（历史归档批注：仅为当时一次性记录，后续不得直推 `main`。）**
- Watch the triggered `Deploy store compliance calendar` workflow via `gh run list --workflow deploy-calendar-pages.yml` / `gh run watch` until it completes **`✓` green**!
- Verify `https://lonelyasacloud.github.io/global-app-marketplace-compliance-hub/` returns **`HTTP 200`**!
