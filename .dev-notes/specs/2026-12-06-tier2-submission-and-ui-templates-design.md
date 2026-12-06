# Tier-2 Compliance Expansion Design: Copy-Paste Submission, Appeal, Video Storyboard & In-App Compliance UI Template Library

- **Date:** `2026-12-06`
- **Baseline Commit:** `98a1a4e` (`main`, 144 bilingual pairs, 34 unit tests passing)
- **Role Split:** Architect Design & Official Rule Mapping (Current Session) → Implementation & Gate Execution (Delegated Coding Agent)
- **Delivery Surface:** Native GitHub Markdown (`blob/main/docs/operations/templates/...`) leveraging GitHub's native 1-click Copy button on fenced code blocks.

---

## 1. Problem Statement & Product UX Vision

Across Tier-1, the hub established **what** Apple App Store and Google Play require and **how** to triage rejections (`Action Required` emails, Guideline `2.1 / 4.2 / 4.3 / 4.8 / 1.2 / 5.1.2(i)`). In day-to-day release operations, however, engineers, PMs, and release managers still lose hours—or trigger secondary rejections—when drafting the actual **artifacts submitted to reviewers or shown to users**:

1. **App Store `Review Notes` & Google Play `App access` Instructions:** Too vague, missing non-OTP static credentials, or failing to explain where IAPs / hardware flows live.
2. **Permission & Hardware Demo Videos (YouTube Unlisted / Attachment):** Rejected on Google Play (`Permissions Declaration`) or Apple (`2.1`) because the video cuts out the Prominent Disclosure dialog, hides the package/bundle identity, uses an emulator instead of a physical device (for hardware), or lacks English captions/steps.
3. **Resolution Center Replies & Formal Appeals:** Emotional or speculative arguments instead of structured, evidence-backed engineering responses, or accidentally uploading a new binary when a metadata reply was appropriate (and vice versa).
4. **In-App Compliance Modals (`Prominent Disclosure`, `iOS Info.plist`, `5.1.2(i) AI Consent`, `1.2 UGC Report`, `Account Deletion`):**
   - Google Play rejects Prominent Disclosures that combine disclosure with the Privacy Policy link, auto-trigger OS runtime prompts without affirmative consent, or dismiss on outside tap (`answer/10144311`).
   - Apple rejects vague `NS*UsageDescription` strings (`5.1.1(ii)`), Privacy-Policy-only third-party LLM disclosures lacking pre-transmission consent (`5.1.2(i)`), and account deletion flows that fail to warn active subscribers that deleting an app account does NOT automatically cancel App Store / Google Play billing (`5.1.1(v)`).

### GitHub-Native UX Principle: Fenced Copy Blocks + Anti-Pattern Pairings
Every template in `docs/operations/templates/` MUST be rendered inside a **fenced ` ```text ` (or ` ```xml `) block** so GitHub automatically renders a **1-click Copy icon** in the top-right corner:
- All variable slots MUST use angle-bracket placeholders (`<App Name>`, `<com.example.app>`, `<Demo Username>`, `<Named AI Provider, e.g., OpenAI API>`)—never real PII, credentials, or private case IDs (`SECURITY.md`).
- In **both** `.zh-CN.md` and `.en-US.md`, templates submitted to global platform reviewers (`App Store Review Notes`, `Resolution Center`, `Play Console Appeal`) should provide the **ready-to-send English reviewer text** alongside clear localized field-by-field guidance (since global App Review / Play review queues fastest-path English technical notes, while China/local storefront specifics note when bilingual notes help).
- Every template group MUST include a **`❌ 高频踩坑反例（切勿照抄） / ❌ Instant-Rejection Anti-Patterns`** callout showing the exact phrasing or UI interaction that causes reviewers to reject.

---

## 2. Editorial & Legal Guardrails

1. **Not Legal Advice / No Guaranteed Approval (`authority: operational`):**
   - Every template page MUST set `authority: operational` (except the hub index `README.{zh-CN,en-US}.md`, which uses `authority: editorial`, `coverage_status: editorial-index`).
   - Include a clear disclaimer that templates are operational starting points grounded in current official guidelines; teams must customize placeholders truthfully to match actual app code and runtime network behavior. **Never submit false declarations.**
2. **Strict `SECURITY.md` Placeholder Hygiene:**
   - Dummy test credentials in templates must look unmistakably synthetic (e.g., `reviewer-demo@example.invalid` / `<STATIC_DEMO_PASSWORD_NO_OTP>`), never real domains or live passwords.
3. **1:1 Bilingual Pairing & Zero Orphan Architecture:**
   - Creating `docs/operations/templates/` adds **5 new bilingual pairs** (`1` hub index pair + `4` template pack pairs = `10` localized Markdown files + `1` compatibility `README.md`), bringing the repository from **144 → 149 bilingual pairs**.
   - Because `docs/operations/` is indexed manually via `scripts/sync_indexes.py`, `scripts/sync_indexes.py` MUST be updated so `docs/operations/templates/README.{zh-CN,en-US}.md` is linked from `docs/navigation/knowledge-base-map.{zh-CN,en-US}.md` and `docs/README.{zh-CN,en-US}.md`, and `docs/operations/templates/README.{zh-CN,en-US}.md` links to all 4 child template pairs.

---

## 3. File Topology & Module Architecture

### Module A — Template Library Hub (`docs/operations/templates/`)
1. **`docs/operations/templates/README.{zh-CN,en-US}.md`** (`id: navigation.operations-templates`, `authority: editorial`, `coverage_status: editorial-index`)
   - Scenario-based quick-jump table + placeholder sanitization rules + index of all 4 template packs.
2. **`docs/operations/templates/review-notes-and-demo-pack.{zh-CN,en-US}.md`** (`id: operations.templates.review-notes-and-demo-pack`)
   - Copy-paste templates for **App Store Connect `App Review Information > Notes`** & **Google Play Console `App content > App access`**:
     - Template 1: Standard Account-Based App (Static non-OTP credentials, multi-role buyer/seller accounts, pre-seeded test data path).
     - Template 2: Hardware / BLE / IoT Companion App (Physical device pairing explanation + Simulator/Mock Demo Mode toggle instructions + Demo Video link).
     - Template 3: Background Location / VoIP / Background Audio Justification Note.
     - Template 4: In-App Purchase / Subscription & Restore Purchases Navigation Guide.
     - Template 5: Guideline `4.8` First-Party / Enterprise Login Exemption Note.
     - **60–90s Shot-by-Shot Demo Video Storyboard** (comparing Apple `2.1` physical-device hardware demo requirements vs Google Play `Permissions Declaration` YouTube Unlisted video requirements—showing package/app identity, Prominent Disclosure screen, OS runtime permission grant, and core feature execution).
3. **`docs/operations/templates/rejection-reply-and-appeal-templates.{zh-CN,en-US}.md`** (`id: operations.templates.rejection-reply-and-appeals`)
   - Structured factual response & appeal templates:
     - Template 1: Apple Resolution Center Reply — `Guideline 2.1 (Information Needed / Hidden Feature Clarification & Reviewer Access Fix)` (metadata-only reply when no binary bug exists).
     - Template 2: Apple Resolution Center Reply — `Guideline 4.2 / 4.3` (Documenting genuine native iOS capabilities, target audience differentiation, or transition plan to Apple Business Manager Custom Apps).
     - Template 3: Apple App Review Board Formal Appeal (`developer.apple.com/contact/app-store/?topic=appeal`) — 4-part structure (Cited Guideline → Objective Technical Fact → Guideline Text Alignment → Attached Evidence).
     - Template 4: Google Play Console Policy Remediation Submission Note & All-Track Bundle Audit Table (`Production`, `Open testing`, `Closed testing`, `Internal testing` active `versionCode` clean-slate proof).
     - Template 5: Google Play Formal Enforcement / Suspension Appeal (`answer/9899142` / `answer/16659089`).
4. **`docs/operations/templates/prominent-disclosure-and-permission-modals.{zh-CN,en-US}.md`** (`id: operations.templates.prominent-disclosure-modals`)
   - Ready-to-use UI modal copy + state-machine rules:
     - Google Play **Prominent Disclosure** 4-element rule (`answer/10144311`) + UI copy templates (both English & Simplified Chinese UI strings!) for:
       1. `ACCESS_BACKGROUND_LOCATION` (explicit `"collects location data to enable <feature> even when the app is closed or not in use"` phrasing required by Google!)
       2. Contacts / Phone / Read Media (when broad access is justified vs migrating to system Picker)
       3. `AccessibilityService` API (explicit non-data-exfiltration + core accessibility/automation disclosure)
       4. `VpnService` (tunnel encryption, traffic handling & core VPN purpose disclosure)
     - Apple iOS **`Info.plist` `NS*UsageDescription` Concrete Copy Templates** (`NSCameraUsageDescription`, `NSPhotoLibraryUsageDescription`, `NSLocationWhenInUseUsageDescription`, `NSLocationAlwaysAndWhenInUseUsageDescription`, `NSMicrophoneUsageDescription`, `NSUserTrackingUsageDescription`) with concrete example-driven wording vs rejected vague one-liners.
5. **`docs/operations/templates/ai-consent-ugc-and-account-deletion-copy.{zh-CN,en-US}.md`** (`id: operations.templates.ai-consent-ugc-and-deletion`)
   - Ready-to-use UI modal & web-page copy templates (English & Simplified Chinese UI strings):
     - Template 1: Apple `Guideline 5.1.2(i)` **Third-Party AI Data-Sharing Pre-Transmission Consent Modal** (naming exact AI provider(s), exact input fields transmitted, exact purpose, link to provider privacy terms, and hard `Decline` / `Allow` gate before first API call).
     - Template 2: Apple `Guideline 1.2` & Google Play **UGC / AIGC First-Use Terms Gate + Per-Output Report & Block Action Sheet** (exact report reason taxonomy + 24h moderation SLA notice + AI hallucination/safety disclaimer).
     - Template 3: **Dual-Store In-App Account Deletion Confirmation Modal** (`5.1.1(v)` & Google Play Account Deletion: permanent vs grace-period schedule, explicit active-subscription billing warning with deep link to App Store / Google Play subscription management, and `Sign in with Apple` token revocation step).
     - Template 4: **Google Play External Web Account & Partial-Data Deletion Page Copy Template** (for `Data safety` external URL requirement—identity verification steps, deleted vs retained data table, retention period).

### Module B — Cross-Links & Preflight Scanner Enhancement
- **Cross-link integration:** Add concise "📋 Copy-Paste Templates / 可复制模板" callout links in `docs/operations/rejection-and-appeals/README.*`, `docs/operations/pre-submission/quick-check.*`, and root `README.{md,zh-CN,en-US.md}`.
- **Preflight Scanner Rule (`vague-ios-usage-description`):** Extend `skills/app-store-compliance-preflight/scripts/scan_app_repo.py` to parse iOS `Info.plist` `NS*UsageDescription` keys and flag empty, placeholder (`TODO`/`TBD`), or overly generic/short strings (`< 12` chars in English or `< 6` chars in CJK, or generic phrases like `"App needs camera"`, `"For app use"`, `"需要相机权限"`), linking directly to `docs/operations/templates/prominent-disclosure-and-permission-modals`!
