# Tier-1 Implementation Handoff Plan (For Delegated Coding Agent)

> **Instructions for the Executing Agent:**
> Read [`.dev-notes/specs/2026-12-06-tier1-rejections-matrices-and-preflight-design.md`](../specs/2026-12-06-tier1-rejections-matrices-and-preflight-design.md) first. Execute Tasks 1 through 6 in order. Do **NOT** invent front-matter fields or vocabulary values outside `scripts/kb_core.py`. Run all verification gates in Task 6 until 100% green before committing.

---

## Global Rules You Must Follow (Zero Exceptions)

1. **Python 3.9 Compatibility:** Always start Python files with `from __future__ import annotations`. Do not use third-party libraries (`pyyaml`, `requests`, etc.)—use Python stdlib and `scripts/kb_core.py`. Never put backslashes inside `{...}` f-string expressions.
2. **Locale Link Discipline:**
   - Inside `*.zh-CN.md`, every relative link to another KB doc MUST point to `*.zh-CN.md` (unless the link label is literally `English` / `en-US`).
   - Inside `*.en-US.md`, every relative link to another KB doc MUST point to `*.en-US.md` (unless the link label is literally `简体中文` / `zh-CN`).
3. **Sanitization & Editorial Honesty:**
   - Never fabricate official rules. Separate binding `normative` rules from `operational` Console steps and `community` / practitioner triage signals.
   - Never write real developer PII, private package names, or ticket IDs. Use `<App Name>` and `<com.example.app>`.
4. **Index & UX Automation:**
   - After creating or editing any `docs/**/*.md` files, ALWAYS run:
     ```bash
     python3 scripts/normalize_github_ux.py
     python3 scripts/sync_indexes.py
     ```
     This automatically creates top navigation bars, GitHub Alert headers, platform map tables, and `README.md` directory cards so no orphan-page errors occur.

---

## Task 1: Wave 1A — Google Play `"Action Required"` Triage & Common Rejection Playbooks

### 1.1 Create `docs/google-play/action-required-email-triage/action-required-email-triage.{zh-CN,en-US}.md`

**Exact YAML Front Matter (`zh-CN` / `en-US` differ only in `language`):**
```yaml
---
id: google-play.action-required-email-triage
platform: google-play
language: zh-CN # (en-US in English file)
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [enforcement, action-required, policy-status, phishing, appeals, deadlines]
source_url: https://support.google.com/googleplay/android-developer/answer/9842754?hl=en
coverage_status: detailed-summary
risk: high
owner: platform-google
---
```

**Required Content Sections (in both `zh-CN` and `en-US`, substantive & thorough — 140–200 lines each):**
1. **`# Google Play "Action Required" 邮件分流、真伪核验与限期整改手册` / `# Google Play "Action Required" Email Triage, Phishing Verification & Deadline Runbook`**
2. **30-Second Security & Anti-Phishing Gate (`[!CAUTION]` or dedicated top section):**
   - Document the widespread phishing campaign impersonating Google Play termination/violation notices.
   - Red flags: non-`@google.com` sender domains, links to external forms/lookalike login pages, demands to reply with 2FA/screenshots, requests to invite an external email to Play Console, or Google Chat support links.
   - Mandatory SOP: **Never click links inside the email.** Open `https://play.google.com/console` manually → verify **Notifications (Bell)**, **App > Policy status** (`answer/9842754`), **Account details**, or `https://pay.google.com`.
3. **5-Track Taxonomy Table of `"Action Required"` Notifications:**
   - Explicitly note that generic email subject patterns are **operational triage clues (排障分流特征，非官方合同条文)**, while Console `Policy status` controls:
     - **Track 1 — App Policy Non-Compliance (`Policy status` / `App content`):** `Action Required: Your app <App Name> (<com.example.app>) is not compliant with Google Play Policies`, `Issue found with your app`, `Update <App Name> to comply with Account Deletion policy`. Link to `../enforcement-and-appeals/enforcement-and-appeals.{lang}.md`, `../data-safety/data-safety.{lang}.md`, `../account-deletion/account-deletion.{lang}.md`.
     - **Track 2 — SDK Supply Chain & Technical Deadlines (`Play SDK Index` / `Target API`):** `Update your SDK dependencies`, `Vulnerable SDK version detected`, `Meet Google Play's target API level requirement`. Link to `../sdk-requirements/sdk-requirements.{lang}.md` and `../target-api/target-api-level.{lang}.md`.
     - **Track 3 — Account Identity, Trader Status & Dormancy (`Account details`):** `Verify your Google Play Developer account` (`../android-developer-verification/android-developer-verification.{lang}.md`), `Declare your trader status` (`../trader-status-declaration/trader-status-declaration.{lang}.md` — **2027-02-01** deadline / **2027-03-01** public display), `Closure of inactive developer accounts` (`answer/11605267` — 60/30/7-day reminders).
     - **Track 4 — Merchant, Tax & Payments Profile (`Google Payments Center`):** Payment profile verification / tax holds (`../payments/payments-and-subscriptions.{lang}.md`).
     - **Track 5 — Fake / Phishing Notices:** Close ticket & report phishing if Console `Policy status` + `Notifications` + `Payments Center` are completely clean.
4. **Countdown Windows & Enforcement Escalation Ladder:**
   - Distinguish **Rejection** (update blocked, live version stays online) vs **Warning with Countdown Deadline** (7 / 14 / 30 / 60+ days) vs **Removal** vs **Suspension** (account strike; NEVER re-upload under new package name) vs **Account Termination** (**180-day** appeal limit per `answer/16659089`).
   - Explain why the warning banner remains visible while a submitted fix is `"In review"`, and when an in-console deadline extension button appears (e.g., Target API).
5. **End-to-End Resolution Checklist (Metadata/Declaration Fix vs Code/AAB Fix across ALL Tracks).**

### 1.2 Create `docs/google-play/common-rejection-playbooks/common-rejection-playbooks.{zh-CN,en-US}.md`

**Exact YAML Front Matter:**
```yaml
---
id: google-play.common-rejection-playbooks
platform: google-play
language: zh-CN # (en-US in English file)
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [rejection, permissions, data-safety, app-access, store-listing, sdk, testing-tracks]
source_url: https://support.google.com/googleplay/android-developer/answer/9859455?hl=en
coverage_status: detailed-summary
risk: high
owner: platform-google
---
```

**Required Content Sections (6 High-Frequency Rejection Playbooks with Root Cause → Official Rule → Verification & Fix):**
1. **Playbook 1 — Multi-Track Old Bundle Residue (`Production` Fixed, Review Still Rejected):**
   - Root cause: Non-compliant `versionCode` still active or in draft on `Open testing`, `Closed testing`, or `Internal testing` (`answer/2477981`).
   - Fix: Audit **App bundle explorer** and every testing track; upload superseding compliant `.aab` or deactivate/discard old releases across all tracks before resubmitting.
2. **Playbook 2 — Broken Reviewer Login Credentials (`App access`):**
   - Root cause: Missing demo credentials, SMS OTP / MFA challenge blocking reviewer, IP/geo-restriction blocking Google review servers, or expired test account (`answer/9859455`, `../play-console-requirements/play-console-requirements.{lang}.md`).
   - Fix: Dedicated static demo account without OTP/geo-block, step-by-step instructions in `App content > App access`, pre-seeded sample data.
3. **Playbook 3 — Sensitive Permissions, Prominent Disclosure & Declaration Video Rejections:**
   - Root cause: `ACCESS_BACKGROUND_LOCATION`, `READ_MEDIA_IMAGES/VIDEO`, `QUERY_ALL_PACKAGES`, `READ_SMS/CALL_LOG`, `VpnService`, or `AccessibilityService` declared (often transitively via third-party SDK `AndroidManifest.xml` merge!) without core-feature eligibility, standalone pre-prompt Prominent Disclosure with affirmative consent, or valid YouTube declaration video (`../sensitive-permissions/sensitive-permissions.{lang}.md`, `../permissions-declaration/permissions-declaration.{lang}.md`).
   - Fix: Inspect merged manifest (`./gradlew :app:processReleaseMainManifest`), use `tools:node="remove"` for unwanted transitive SDK permissions, migrate one-shot selection to Android Photo Picker, verify standalone Prominent Disclosure precedes OS dialog.
4. **Playbook 4 — Data Safety Mismatch & Broken Privacy Policy / Account Deletion Links:**
   - Root cause: Runtime network traffic from analytics/ads/crash SDKs transmits Device ID / AAID / IP / Diagnostics while `Data safety` declares "No data collected", Privacy Policy URL points to PDF/404/login wall, or external Account Deletion web URL fails (`../data-safety/data-safety.{lang}.md`, `../account-deletion/account-deletion.{lang}.md`).
5. **Playbook 5 — Outdated / Non-Compliant Third-Party SDKs (`Play SDK Index`):**
   - Root cause: Bundled SDK version marked non-compliant or vulnerable in [Google Play SDK Index](https://play.google.com/sdks) (`../sdk-requirements/sdk-requirements.{lang}.md`).
6. **Playbook 6 — Store Listing Metadata, Impersonation & Families Ad-Content Mismatch:**
   - Root cause: Unsubstantiated superlatives (`#1`, `Best`, `Free` pricing claims), third-party brand logos/names in icon/screenshots (`../impersonation/impersonation.{lang}.md`, `../misrepresentation/misrepresentation.{lang}.md`), or high-maturity ad creatives shown in apps targeting general/younger audiences (`../ads-and-advertising/ads-and-advertising.{lang}.md`).

---

## Task 2: Wave 1B — Apple App Store High-Frequency Rejection Playbooks & Router

Create directory `docs/apple-app-store/rejections/` with **4 bilingual topic pairs** (each `platform: apple`, `authority: operational`, `status: current`, `kb_checked_at: 2026-12-06`, `review_due: 2027-03-06`, `regions: [global]`, `coverage_status: detailed-summary`, `risk: high`, `owner: platform-apple`):

### 2.1 `docs/apple-app-store/rejections/guideline-2-1-and-2-5-19-completeness.{zh-CN,en-US}.md`
- `id: apple.rejections.completeness-and-hidden-features`
- `topics: [app-review, rejection, guideline-2-1, guideline-2-5-19, completeness, demo-account]`
- `source_url: https://developer.apple.com/app-store/review/guidelines/#performance`
- **Must cover:**
  - Three faces of `Guideline 2.1`: (A) Real launch crash / blank screen / IPv6-only / US reviewer network timeout; (B) Incomplete Reviewer Access (OTP lock, regional phone number requirement, empty feed, unconfigured IAP products not submitted alongside binary); (C) `"Guideline 2.1 - Information Needed"` & `2.3.1 / 2.5.2` hidden/dormant feature switch suspicion.
  - Mandatory Hardware / IoT / Regional-Service Demo Video checklist (`https://developer.apple.com/help/app-review/before-submitting-for-review/complete-review/`).
  - Resolution Center reply vs New Binary decision matrix (never argue without reproducing under clean install + non-CN IP + Release build).
  - Cross-links: `../review-workflow/review-workflow.{lang}.md`, `../community-evidence/community-evidence.{lang}.md`, `../payments/in-app-purchase.{lang}.md`.

### 2.2 `docs/apple-app-store/rejections/guideline-4-2-and-4-3-functionality-spam.{zh-CN,en-US}.md`
- `id: apple.rejections.minimum-functionality-and-spam`
- `topics: [app-review, rejection, guideline-4-2, guideline-4-3, webview, custom-apps]`
- `source_url: https://developer.apple.com/app-store/review/guidelines/#design`
- **Must cover:**
  - `Guideline 4.2` (Minimum Functionality): Pure `WKWebView` / HTML5 shell red lines, marketing brochure apps, mandatory login wall blocking core utility preview (`5.1.1(v)` / `4.2` intersection), and how to add genuine native iOS capabilities rather than cosmetic native tab bars.
  - `Guideline 4.3(a) & 4.3(b)` (Design Spam / Duplicate Apps): Multi-brand white-label apps, regional/city clones, saturated category templates.
  - Official architectural remedies: Consolidating white-label tenants into a single App Store app vs migrating B2B/franchise/partner apps to **Apple Business Manager / Custom Apps** (`https://developer.apple.com/business/custom-apps/`).
  - Strict warning (`community` D-tier exclusion): Never attempt code obfuscation or reviewer geo-cloaking—triggers `2.3.1` account termination risk.

### 2.3 `docs/apple-app-store/rejections/guideline-4-8-sign-in-with-apple.{zh-CN,en-US}.md`
- `id: apple.rejections.sign-in-with-apple`
- `topics: [app-review, rejection, guideline-4-8, sign-in-with-apple, authentication, account-deletion]`
- `source_url: https://developer.apple.com/app-store/review/guidelines/#sign-in-with-apple`
- **Must cover:**
  - Exact `Guideline 4.8` trigger: Offering any third-party or social login service (Google, Facebook, WeChat, Line, X, etc.) to set up or authenticate the user's primary account.
  - Apple's 5 official exemptions (exclusively first-party own-company credentials; education/enterprise/business account requirement; government/industry-backed citizen ID; client for a specific third-party service; non-account apps).
  - Design & HIG pitfalls: Button prominence/branding (`Human Interface Guidelines`), hiding Sign in with Apple under secondary menus, forcing real email/phone collection after Apple Private Email Relay login (`5.1.1`).
  - Mandatory coupling with `Guideline 5.1.1(v)`: Calling Apple's `Sign in with Apple REST API` token revocation endpoint during in-app account deletion (`../../shared/account-lifecycle/account-deletion-matrix.{lang}.md`).

### 2.4 `docs/apple-app-store/rejections/guideline-1-2-and-5-1-2-ai-ugc.{zh-CN,en-US}.md`
- `id: apple.rejections.ai-and-ugc-moderation`
- `topics: [app-review, rejection, guideline-1-2, guideline-5-1-2, ai, ugc, privacy]`
- `source_url: https://developer.apple.com/app-store/review/guidelines/#safety`
- **Must cover:**
  - `Guideline 1.2` mandatory 4-pillar baseline for UGC & Generative AI outputs: (1) EULA/Terms before posting, (2) Automated filtering for objectionable material, (3) In-app item/output reporting mechanism, (4) User blocking / abusive content removal + developer contact info.
  - `Guideline 5.1.2(i)` Third-Party AI Data Sharing: Explicit disclosure of *what* personal data is sent to *which* third-party AI/LLM providers (OpenAI, Anthropic, Gemini, etc.) and obtaining **explicit user permission** before transmission—privacy policy text alone is insufficient.
  - Age rating alignment (`../age-ratings/age-ratings.{lang}.md`) when AI chatbots or open web/UGC access exist.
  - Cross-links: `../safety/children-and-ugc.{lang}.md`, `../../shared/ai-and-ugc/aigc-and-ugc-moderation-matrix.{lang}.md`.

### 2.5 Upgrade `docs/operations/rejection-and-appeals/README.{zh-CN,en-US}.md`
Keep existing YAML front matter (`id: navigation.operations-rejection-appeals`, update `kb_checked_at: 2026-12-06`, `review_due: 2027-03-06`), and expand into a full **Cross-Platform Rejection & Enforcement Router**:
- **Table 1 — Apple App Review Rejection Code Router** (`2.1`, `2.5.19`, `3.1.1`, `4.2`, `4.3`, `4.8`, `5.1.1(v)`, `5.1.2(i)`, `1.2`, China ICP) → exact playbook links.
- **Table 2 — Google Play `"Action Required"` & Enforcement Router** (by email subject prefix / Console `Policy status` symptom) → `../../google-play/action-required-email-triage/...`, `../../google-play/common-rejection-playbooks/...`, `../../google-play/enforcement-and-appeals/...`.
- **Standardized Incident Evidence Bundle Checklist & Redaction Rules (`SECURITY.md`).**

---

## Task 3: Wave 1C — Two Flagship Cross-Platform Matrices (`docs/shared/`)

### 3.1 `docs/shared/sdk-governance/third-party-sdk-compliance-matrix.{zh-CN,en-US}.md`
```yaml
---
id: shared.sdk.compliance-matrix
platform: shared
language: zh-CN # (en-US in English file)
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [shared, sdk, privacy-manifest, data-safety, att, advertising-id, supply-chain]
source_url: https://developer.apple.com/support/third-party-SDK-requirements/
source_url_google: https://support.google.com/googleplay/android-developer/answer/12053663?hl=en
coverage_status: comparison-matrix
risk: high
owner: privacy
---
```
- **Required Matrix Sections:**
  1. **Core Architecture Comparison Table** (Apple `PrivacyInfo.xcprivacy` + Required Reason APIs + Binary Signatures + ATT `NSUserTrackingUsageDescription` ↔ Google Play SDK Index + Data Safety Disclosure + `AD_ID` permission + Manifest Permission Merge + Families Self-Certified Ads SDKs).
  2. **SDK Category Risk Matrix** (Analytics & Attribution SDKs, Ad Networks & Mediation SDKs, Crash/APM SDKs, Social Login & Share SDKs, Payment/WebView SDKs, AI/LLM Client SDKs) — listing exact dual-store declarations, permissions to audit, and child-directed restrictions.
  3. **CI / Pre-Release SDK Audit SOP** (checking `Podfile.lock` / `Package.resolved` + Xcode Privacy Report PDF on iOS; checking `./gradlew dependencies` + Merged `AndroidManifest.xml` + Play SDK Index on Android).

### 3.2 `docs/shared/ai-and-ugc/aigc-and-ugc-moderation-matrix.{zh-CN,en-US}.md`
```yaml
---
id: shared.ai-ugc.moderation-matrix
platform: shared
language: zh-CN # (en-US in English file)
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [shared, ai, aigc, ugc, moderation, child-safety, privacy]
source_url: https://developer.apple.com/app-store/review/guidelines/#safety
source_url_google: https://support.google.com/googleplay/android-developer/answer/13837418?hl=en
coverage_status: comparison-matrix
risk: high
owner: trust-safety
---
```
- **Required Matrix Sections:**
  1. **10-Dimension Apple ↔ Google Play AIGC & UGC Control Crosswalk** (User Terms/EULA, Pre/Post Content Filtering, In-App Reporting on Individual AI Outputs & Posts, User Blocking, Third-Party AI Personal Data Consent [`5.1.2(i)` vs Google User Data/Prominent Disclosure], Red-Teaming & Safety Testing Documentation, CSAM/Child Safety Zero-Tolerance & Regional Reporting, Age Ratings/IARC Questionnaire Impact, Clone/Deepfake/Impersonation Guardrails).
  2. **Product Architecture Checklist for AI Apps** (Prompt & output report UI on every message bubble, first-use AI data-sharing consent modal, server-side moderation audit log for appeal evidence).

---

## Task 4: Update `scripts/sync_indexes.py` Navigation Groups

Edit `scripts/sync_indexes.py` cleanly so the new topics surface prominently across all maps:
1. In `APPLE_GROUPS`:
   - Add a 6th group tuple before or after `workflow-news` (note: keep `workflow-news` or the last tuple as the catch-all, or explicitly place `"rejections"` in its own group):
     ```python
     (
         "rejections",
         "6. 高频拒审条款拆解与排障手册",
         "6. High-Frequency Rejection Playbooks",
         {"rejections"},
     ),
     ```
   - Update the `"5 大领域" / "5 compliance domains"` copy in `_sync_apple_maps` to `"6 大合规领域" / "6 compliance domains"` (and add row 6 in `compat_md`).
2. In `GOOGLE_GROUPS`:
   - Ensure `"action-required-email-triage"` and `"common-rejection-playbooks"` land cleanly in Group 7 (`console-ops-archive`, which is the catch-all) AND add `"Action Required" 邮件分流` + `高频拒审排障` to the `Top Fast Paths` list in `_sync_google_maps` and `_sync_root_navigation` (`knowledge-base-map.{zh-CN,en-US}.md`).
3. In `_sync_regions_and_shared`:
   - Add bullet links in `## 双端对应单平台深度专题速查` / `## Platform-Specific Deep Dives` for SDK Governance and AIGC/UGC Moderation.
4. Run:
   ```bash
   python3 scripts/normalize_github_ux.py
   python3 scripts/sync_indexes.py
   ```

---

## Task 5: Wave 1D — Upgrade `scan_app_repo.py` + Add Reusable GitHub Action

### 5.1 Extend `skills/app-store-compliance-preflight/scripts/scan_app_repo.py`
Add deterministic, zero-dependency static detectors while preserving existing CLI flags (`--repo`, `--lang`, `--format`, `--output`) and adding `--fail-on-blocker` (exits with code `2` if any `BLOCKER` finding exists, default `False` so existing tests stay compatible):
1. **Cross-Platform Framework Detection (`detected_platforms`):**
   - **Flutter (`pubspec.yaml`):** Detect `flutter`, inspect dependencies (`google_mobile_ads`, `sign_in_with_apple`, `google_sign_in`, `flutter_facebook_auth`, `webview_flutter`, `geolocator`, `permission_handler`, `openai_dart` / AI SDKs).
   - **React Native / Expo (`package.json`, `app.json`, `app.config.js`):** Detect `react-native` / `expo`, inspect `ios.infoPlist`, `android.permissions`, and third-party login / ad / WebView / AI packages (`@invertase/react-native-apple-authentication`, `@react-native-google-signin/google-signin`, `react-native-fbsdk-next`, `react-native-webview`).
   - **Unity (`ProjectSettings/ProjectSettings.asset`):** Detect `unity`, parse `iPhoneTargetOSVersion` and Android `AndroidTargetSdkVersion`.
2. **New High-Value Compliance Rules Linked to Wave 1B & 1C Docs:**
   - **Guideline 4.8 Trigger Check (`HIGH`):** If third-party social login SDKs (`GoogleSignIn`, `FBSDKLoginKit`, `WechatOpenSDK`, `google_sign_in`, `flutter_facebook_auth`, `@react-native-google-signin`) are detected in `Podfile.lock`, `Package.resolved`, `pubspec.yaml`, or `package.json` WITHOUT Apple Sign-In (`com.apple.developer.applesignin` entitlement or `sign_in_with_apple` / `apple-authentication`), emit a `HIGH` finding linking to `docs/apple-app-store/rejections/guideline-4-8-sign-in-with-apple`.
   - **Third-Party SDK Supply Chain Check (`CHECK` / `HIGH`):** If ad/attribution/analytics SDKs (`Google-Mobile-Ads-SDK`, `AppsFlyerFramework`, `Adjust`, `FirebaseAnalytics`, `FacebookCore`, `com.google.android.gms:play-services-ads`) are detected in lockfiles/gradles, emit a dual-store SDK governance finding linking to `docs/shared/sdk-governance/third-party-sdk-compliance-matrix`.
   - **Third-Party AI / LLM API Check (`HIGH`):** If OpenAI / Anthropic / Gemini client SDKs or API hostnames (`api.openai.com`, `api.anthropic.com`, `generativelanguage.googleapis.com`) are detected, emit a `HIGH` finding for Apple `5.1.2(i)` explicit data-sharing consent + `1.2` AIGC output reporting, linking to `docs/shared/ai-and-ugc/aigc-and-ugc-moderation-matrix`.

### 5.2 Create `.github/actions/compliance-preflight/action.yml`
Create a clean composite GitHub Action:
- Inputs:
  - `target-dir` (default: `.`)
  - `lang` (default: `bilingual`)
  - `fail-on-blocker` (default: `'false'`)
- Steps (`using: "composite"`):
  - Run `python3 "${{ github.action_path }}/../../../skills/app-store-compliance-preflight/scripts/scan_app_repo.py"` against `${{ inputs.target-dir }}`, write Markdown output to `$GITHUB_STEP_SUMMARY` and a report file (`compliance-preflight-report.md`), and pass `--fail-on-blocker` when `inputs.fail-on-blocker == 'true'`.
- Document CI usage in `docs/operations/preflight-skill/preflight-skill.{zh-CN,en-US}.md` and `skills/app-store-compliance-preflight/SKILL.md`.

### 5.3 Expand `tests/test_scan_app_repo.py`
Add unit tests covering:
1. Flutter `pubspec.yaml` social login without Sign in with Apple → flags `guideline-4-8-sign-in-with-apple`.
2. React Native `package.json` + AI SDK / `api.openai.com` → flags `aigc-and-ugc-moderation-matrix`.
3. Third-party Ad/Analytics SDK in `Podfile.lock` / `build.gradle.kts` → flags `third-party-sdk-compliance-matrix`.
4. `--fail-on-blocker` CLI exit code (`2` when `BLOCKER` exists, `0` when no `BLOCKER`).

---

## Task 6: Mandatory Verification Gates (Must All Pass Before Commit)

Run every command below and verify **zero errors**:

```bash
# 1. Normalize UX headers & regenerate all platform maps + subdirectory READMEs
python3 scripts/normalize_github_ux.py
python3 scripts/sync_indexes.py

# 2. Run all unit tests (existing 26 + new scanner tests)
python3 -m unittest discover -s tests -v

# 3. Validate bilingual pairs, controlled vocabularies, navigation & zero orphans
python3 scripts/validate_kb.py

# 4. Validate all Markdown links, heading anchors & cross-locale link hygiene (enabled by default)
python3 scripts/check_links.py --root .

# 5. Regenerate coverage summary sanity check
python3 scripts/build_coverage_report.py
```

Expected post-implementation counts:
- **144 paired bilingual pages** (`136` baseline + `2` Google Play rejection/triage + `4` Apple rejection playbooks + `2` Shared cross-platform matrices = `144` pairs, `0` issues).
- **All unit tests passing**, **0 broken links/anchors/cross-locale drift**, **`git status` clean after commit & push**.
