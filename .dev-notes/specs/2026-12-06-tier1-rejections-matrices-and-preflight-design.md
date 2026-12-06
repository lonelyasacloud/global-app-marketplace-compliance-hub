# Tier-1 Compliance Expansion Design: Dual-Store Rejection Playbooks (`Action Required` & App Review), Cross-Platform Matrices, and Preflight CI

- **Date:** `2026-12-06`
- **Baseline Commit:** `6676f2a` (`main`)
- **Role Split:** Architect Design & Research Synthesis (Current Session) → Implementation & Gate Execution (Delegated Coding Agent)
- **Delivery Surface:** Native GitHub Markdown (`blob/main/docs/...`), zero static-site generator dependencies, Python 3.9+ standard library only.

---

## 1. Design Goals & Scope

This specification defines the complete **Tier-1 Expansion** of `global-app-marketplace-compliance-hub` across four coordinated waves:

1. **Wave 1A — Google Play `"Action Required"` Email Triage & High-Frequency Rejection Playbooks (`docs/google-play/`)**
   - Systematic taxonomy and response runbook for Google Play `"Action Required"` developer notifications (covering policy violations, SDK/API deadlines, account/trader verification, payment holds, and anti-phishing verification).
   - Deep-dive operational troubleshooting playbooks for top Google Play rejection triggers (all-track bundle residue, reviewer login credentials, Data Safety vs SDK traffic mismatch, prominent disclosure/permissions video, metadata/impersonation claims).
2. **Wave 1B — Apple App Store High-Frequency Rejection Playbooks (`docs/apple-app-store/rejections/`) + Cross-Platform Triage Router (`docs/operations/rejection-and-appeals/`)**
   - Dedicated bilingual playbooks for Apple's highest-friction rejection clusters:
     - Guideline `2.1` & `2.5.19` (App Completeness, Reviewer Access/Hardware Demo Video, Dormant Switch Suspicion)
     - Guideline `4.2` & `4.3` (Minimum Functionality / WebView Red Lines & Design Spam / Custom Apps Routing)
     - Guideline `4.8` & `5.1.1(v)` (Sign in with Apple Trigger/Exemptions & Account Deletion Token Revocation)
     - Guideline `1.2` & `5.1.2(i)` (UGC/AIGC Moderation Controls & Third-Party AI Data-Sharing Consent)
   - Upgrade `docs/operations/rejection-and-appeals/README.{zh-CN,en-US}.md` into a unified **Symptom / Code / Email Subject → Playbook Router**.
3. **Wave 1C — Two Flagship Cross-Platform Comparison Matrices (`docs/shared/`)**
   - `docs/shared/sdk-governance/third-party-sdk-compliance-matrix.{zh-CN,en-US}.md` (`PrivacyInfo.xcprivacy` + SDK Signatures + ATT vs Google Play SDK Index + Data Safety + AAID).
   - `docs/shared/ai-and-ugc/aigc-and-ugc-moderation-matrix.{zh-CN,en-US}.md` (Apple `1.2` + `5.1.2(i)` + Age Ratings vs Google Play AI-Generated Content + UGC + Child Safety).
4. **Wave 1D — Cross-Framework Repo Preflight Scanner (`scan_app_repo.py`) & Reusable GitHub Composite Action**
   - Extend `skills/app-store-compliance-preflight/scripts/scan_app_repo.py` to inspect Flutter (`pubspec.yaml`), React Native / Expo (`package.json`, `app.json`), Unity (`ProjectSettings/ProjectSettings.asset`), and high-risk third-party SDK lockfiles (`Podfile.lock`, `Package.resolved`, `build.gradle*`, `pubspec.lock`).
   - Ship `.github/actions/compliance-preflight/action.yml` so app teams can run compliance preflight checks directly in GitHub Actions PRs.

---

## 2. Research Findings: Google Play `"Action Required"` Emails & Dual-Store Rejections

### 2.1 Why `"Action Required"` Needs a Dedicated Taxonomy
Public developer reports and Google Play Console Help documentation show that Google uses `"Action Required:"` (or `"Action required:"`) as an umbrella prefix across **five distinct operational pipelines**, which have completely different Console locations, deadlines, and blast radii:

| Track | Generic Sanitized Email Subject Patterns (Triage Clues) | Official Console Verification Path | Typical Window & Blast Radius | Official Anchor Sources |
| --- | --- | --- | --- | --- |
| **Track 1: App Policy Violation / Warning** | `Action Required: Your app <App> (<pkg>) is not compliant with Google Play Policies`<br>`Action Required: Issue found with your app <App>`<br>`Action Required: Update <App> to comply with Account Deletion policy` | Play Console → Select App → **Policy status** & **App content** | Immediate **Rejection** (new update blocked; live app stays up) OR **Warning countdown** (commonly 7 / 14 / 30 days) → **Removal** or **Suspension** | `answer/9899234`, `answer/9842754`, `answer/2985876`, `answer/2477981` |
| **Track 2: SDK Supply Chain & Technical Deadlines** | `Action Required: Update your SDK dependencies for <App>`<br>`Action Required: Vulnerable SDK version detected in <App>`<br>`Action Required: Meet Google Play's target API level requirement` | Play Console → Select App → **Policy status** + **Release > App bundle explorer** + [Play SDK Index](https://play.google.com/sdks) | Policy deadline window (30–90+ days; Target API annual Aug 31 / Nov 1 extension) → Blocks new app updates across all tracks | `answer/11926878` (Target API), `answer/12053663` / SDK Requirements, `table/12921780` |
| **Track 3: Account Verification, Trader Status & Inactivity** | `Action Required: Verify your Google Play Developer account`<br>`Action Required: Declare your trader status on Google Play`<br>`Action Required: Your Google Play Developer account is scheduled for closure` | Play Console → **Account details** / **Developer page** / **Notifications (Bell)** | Account-wide: Trader deadline **2027-02-01** (public **2027-03-01**); Inactivity reminders at **60 / 30 / 7 days** → Restricted Developer Account, global app removal, or account closure | `answer/10788890`, `answer/17594752`, `answer/11605267` |
| **Track 4: Payments, Tax & Merchant Profile** | `Action required: Verify your payment profile`<br>`Action required: Submit tax information` | [Google Payments Center](https://pay.google.com) & Play Console → **Settings > Payments profile** | Payout hold or merchant suspension on paid apps / Play Billing | `answer/10281818` |
| **Track 5: Phishing & Impersonation Scams (Security Alert)** | Fake `Action Required: Developer Account Termination Notice` or `Urgent Policy Violation` from non-Google domains asking to click external links, send 2FA/screenshots, grant Console user roles, or join Google Chat | **NEVER click email links.** Manually open `https://play.google.com/console` → check **Notifications** & **Policy status**. If empty in Console, it is a scam. | Credential theft / hostile account takeover | `SECURITY.md` + Play Console Help security guidance |

### 2.2 Top Operational Traps Uncovered in Google Play Resubmissions
1. **Multi-Track Inactive/Paused Bundle Residue (Trap #1):** Updating only the `Production` track fails review if an older APK/AAB containing the offending permission (`READ_SMS`, `QUERY_ALL_PACKAGES`, `READ_MEDIA_IMAGES`), outdated `targetSdkVersion`, or vulnerable SDK remains active or in draft on `Open testing`, `Closed testing` (including alpha/qa tracks), or `Internal testing`. Every affected track must upload a superseding compliant bundle or deactivate the non-compliant artifact (`answer/2477981`).
2. **Persistent Warning Banner During `"In review"`:** After submitting a compliant fix before the countdown deadline, the `"Action Required"` banner remains visible on `Policy status` until review completes (`answer/9842754`). Submitting duplicate builds resets the review queue.
3. **Prominent Disclosure Sequence Error:** Showing a standard OS runtime permission prompt *before* an in-app Prominent Disclosure dialog—or burying the disclosure inside a Privacy Policy link instead of a standalone pre-prompt screen with affirmative consent—triggers immediate User Data / Sensitive Permission rejection (`answer/10144311`).
4. **Suspension vs Removal Confusion:** For a **Suspended** app, never publish a duplicate app under a new `applicationId` to "work around" suspension—official policy treats circumvention as grounds for permanent **Account Termination** (`answer/2491922`).

---

## 3. Strict Editorial, Schema & Security Guardrails

Any downstream Agent implementing this design **MUST** obey all 7 repository invariants:

1. **Sanitized Patterns Only (`SECURITY.md`):**
   - Never include real private developer names, private `applicationId` / Bundle IDs, support case numbers, screenshots of private consoles, or verbatim copyrighted private support correspondence. Use generic placeholders (`<App Name>`, `<com.example.app>`).
2. **Authority Separation (`docs/governance/source-and-editorial-policy.*.md`):**
   - Set `authority: operational` on troubleshooting & triage playbooks anchored to official Help / Guideline pages.
   - Clearly label generic email subject lines and practitioner-reported failure patterns as **Triage Signals / Community-Observed Patterns (非官方条文，仅供排障分流)**—never present email templates as binding policy text.
   - English official pages (`developer.apple.com`, `support.google.com/...?hl=en`) always control over localized convenience pages.
3. **1:1 Bilingual Pairing & Controlled Vocabulary (`scripts/kb_core.py`):**
   - Every file under `docs/` (except auto-generated compatibility `README.md` cards) MUST exist in both `.zh-CN.md` and `.en-US.md` with identical `id`, `platform`, `authority`, `status`, `risk`, `owner`, `coverage_status`, and `regions`.
   - Allowed values ONLY:
     - `platform`: `apple | google-play | shared | regional | operations`
     - `authority`: `normative | operational | implementation | editorial | regulatory | historical | implementation-note | community`
     - `status`: `current | future-dated | historical | partial | superseded`
     - `risk`: `high | medium | low`
     - `coverage_status`: `detailed-summary | partial-summary | entry-map | editorial-index | governance-doc | historical-record | comparison-matrix`
     - `owner`: `platform-apple | platform-google | privacy | payments | regional | trust-safety | release | operations | docs-ops`
4. **External `source_url` Requirement (`scripts/validate_kb.py`):**
   - Every page whose `authority != editorial` MUST include an external official `https://...` URL in `source_url` (never a `github.com/lonelyasacloud/...` self-link).
5. **Cross-Locale Link Hygiene (`scripts/check_links.py`):**
   - Inside `.zh-CN.md`, all topic links MUST point to `.zh-CN.md` targets. Inside `.en-US.md`, all topic links MUST point to `.en-US.md` targets. Only explicit language-toggle labels (`English`, `简体中文`, `en-US`, `zh-CN`) may cross locales.
6. **GitHub-Native UX Normalization (`scripts/normalize_github_ux.py` & `scripts/sync_indexes.py`):**
   - Do NOT hand-craft `<!-- kb-nav-start -->` or `<!-- kb-alert-start -->` blocks manually if unsure—running `python3 scripts/normalize_github_ux.py && python3 scripts/sync_indexes.py` deterministically injects top nav bars, metadata alert banners, categorized platform maps, and subdirectory `README.md` cards, guaranteeing **zero orphan pages**.
7. **Python 3.9+ Compatibility:**
   - System Python on macOS is `3.9`. Always include `from __future__ import annotations`, use zero third-party PyPI packages in `scripts/` and `skills/`, and never put backslashes inside `{...}` f-string expressions.

---

## 4. Architecture & File Topology Summary

### Wave 1A: Google Play Rejection & `"Action Required"` Topics (2 New Pairs = 4 Files)
- `docs/google-play/action-required-email-triage/action-required-email-triage.{zh-CN,en-US}.md`
  - `id: google-play.action-required-email-triage` | `authority: operational` | `coverage_status: detailed-summary` | `risk: high` | `owner: platform-google`
- `docs/google-play/common-rejection-playbooks/common-rejection-playbooks.{zh-CN,en-US}.md`
  - `id: google-play.common-rejection-playbooks` | `authority: operational` | `coverage_status: detailed-summary` | `risk: high` | `owner: platform-google`

### Wave 1B: Apple App Store High-Frequency Rejection Playbooks (4 New Pairs + 1 Upgraded Router Pair = 10 Files)
- `docs/apple-app-store/rejections/guideline-2-1-and-2-5-19-completeness.{zh-CN,en-US}.md`
  - `id: apple.rejections.completeness-and-hidden-features`
- `docs/apple-app-store/rejections/guideline-4-2-and-4-3-functionality-spam.{zh-CN,en-US}.md`
  - `id: apple.rejections.minimum-functionality-and-spam`
- `docs/apple-app-store/rejections/guideline-4-8-sign-in-with-apple.{zh-CN,en-US}.md`
  - `id: apple.rejections.sign-in-with-apple`
- `docs/apple-app-store/rejections/guideline-1-2-and-5-1-2-ai-ugc.{zh-CN,en-US}.md`
  - `id: apple.rejections.ai-and-ugc-moderation`
- Upgrade `docs/operations/rejection-and-appeals/README.{zh-CN,en-US}.md` (`id: navigation.operations-rejection-appeals`) into the unified cross-platform Rejection Triage Router.
- Update `APPLE_GROUPS` in `scripts/sync_indexes.py` so `"rejections"` has its own dedicated domain section (`6. 高频拒审条款拆解与申诉排障 / 6. High-Frequency Rejection Playbooks`) and update `GOOGLE_GROUPS` (`console-ops-archive` or dedicated enforcement links in fast paths).

### Wave 1C: Flagship Cross-Platform Matrices (2 New Pairs = 4 Files)
- `docs/shared/sdk-governance/third-party-sdk-compliance-matrix.{zh-CN,en-US}.md`
  - `id: shared.sdk.compliance-matrix` | `coverage_status: comparison-matrix`
- `docs/shared/ai-and-ugc/aigc-and-ugc-moderation-matrix.{zh-CN,en-US}.md`
  - `id: shared.ai-ugc.moderation-matrix` | `coverage_status: comparison-matrix`

### Wave 1D: Preflight Scanner & Reusable GitHub Action (4 Code/Doc Updates)
- Upgrade `skills/app-store-compliance-preflight/scripts/scan_app_repo.py` (Flutter, React Native/Expo, Unity, third-party SDK lockfile detection, and links to new rejection/SDK matrix docs).
- Add `.github/actions/compliance-preflight/action.yml` (composite GitHub Action writing Markdown report to `$GITHUB_STEP_SUMMARY` and optionally failing on `BLOCKER`).
- Update `docs/operations/preflight-skill/preflight-skill.{zh-CN,en-US}.md` and `skills/app-store-compliance-preflight/SKILL.md`.
- Expand `tests/test_scan_app_repo.py` with Flutter, React Native, Unity, and SDK lockfile fixtures.

Detailed file-by-file contracts, exact YAML front matter, required Markdown sections, and verification commands are specified in [`.dev-notes/plans/2026-12-06-tier1-agent-handoff-plan.md`](../plans/2026-12-06-tier1-agent-handoff-plan.md).
