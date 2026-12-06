# Tier-2 Implementation Handoff Plan: Submission, Appeal & In-App Compliance UI Template Library

> **Instructions for the Executing Agent:**
> Read [`.dev-notes/specs/2026-12-06-tier2-submission-and-ui-templates-design.md`](../specs/2026-12-06-tier2-submission-and-ui-templates-design.md) first. Execute Tasks 1 through 6 in order. Obey every schema, locale-link, Python 3.9, and `SECURITY.md` rule below. Run all verification commands in Task 6 until 100% green before committing and pushing to `main`.

---

## Global Invariants (Zero Exceptions)

1. **Controlled Vocabulary (`scripts/kb_core.py`):**
   - `platform`: `apple | google-play | shared | regional | operations`
   - `authority`: `normative | operational | implementation | editorial | regulatory | historical | implementation-note | community`
   - `status`: `current | future-dated | historical | partial | superseded`
   - `coverage_status`: `detailed-summary | partial-summary | entry-map | editorial-index | governance-doc | historical-record | comparison-matrix`
   - `risk`: `high | medium | low`
   - `owner`: `platform-apple | platform-google | privacy | payments | regional | trust-safety | release | operations | docs-ops`
2. **External `source_url` Rule:** Every page where `authority != editorial` MUST have an external `https://...` official URL in `source_url`.
3. **Strict Same-Locale Linking (`scripts/check_links.py`):**
   - Inside `*.zh-CN.md`, all topic links MUST point to `*.zh-CN.md` (unless the link label is literally `English` / `en-US`).
   - Inside `*.en-US.md`, all topic links MUST point to `*.en-US.md` (unless the link label is literally `简体中文` / `zh-CN`).
4. **No Internal Engineering Jargon in Reader Docs:** Never write `"交接单"`, `"handoff plan"`, `"spec"`, or `"wave"` in any `docs/` or `README*` file.
5. **1-Click Copy UX & Sanitization (`SECURITY.md`):**
   - Put every copy-pasteable template inside a fenced ` ```text ` or ` ```xml ` code block so GitHub shows its native Copy button.
   - Use synthetic placeholders ONLY (`<App Name>`, `<com.example.app>`, `reviewer-demo@example.invalid`, `<STATIC_DEMO_PASSWORD_NO_OTP>`, `<Named AI Provider, e.g., OpenAI API>`).
6. **Python 3.9 Stdlib Only:** `from __future__ import annotations`, no third-party packages, no backslashes inside `{...}` f-strings.

---

## Task 1: Create Template Hub Index (`docs/operations/templates/README.{zh-CN,en-US}.md`)

Create `docs/operations/templates/README.zh-CN.md` and `docs/operations/templates/README.en-US.md`:

```yaml
---
id: navigation.operations-templates
platform: operations
language: zh-CN # (en-US in English file)
authority: editorial
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [operations, templates, review-notes, appeals, prominent-disclosure, ai-consent, account-deletion]
coverage_status: editorial-index
risk: high
owner: release
---
```

**Required Sections:**
1. Title: `# 提审备注、申诉信与合规弹窗可复制模板库` / `# Copy-Paste Submission, Appeal & In-App Compliance UI Template Library`
2. Usage & Honesty Boundary Banner: Explain that every template uses GitHub fenced code blocks for 1-click copying, placeholders `<...>` must be replaced with truthful app facts before submission, and fabricated declarations violate developer agreements.
3. **4-Pack Scenario Routing Table** linking to all 4 paired topics in the same locale (plus `[English]` / `[简体中文]` column if desired, using exact `English` / `简体中文` link text!):
   - `review-notes-and-demo-pack.{lang}.md`
   - `rejection-reply-and-appeal-templates.{lang}.md`
   - `prominent-disclosure-and-permission-modals.{lang}.md`
   - `ai-consent-ugc-and-account-deletion-copy.{lang}.md`
4. **Placeholder Sanitization Checklist** referencing `../../../SECURITY.md`.

---

## Task 2: Author the 4 Paired Bilingual Template Packs (`8` Files, ~150–220 Lines Each)

### 2.1 `docs/operations/templates/review-notes-and-demo-pack.{zh-CN,en-US}.md`
```yaml
---
id: operations.templates.review-notes-and-demo-pack
platform: operations
language: zh-CN # (en-US in English file)
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [templates, review-notes, app-access, demo-video, hardware, permissions, iap]
source_url: https://developer.apple.com/help/app-review/before-submitting-for-review/complete-review/
coverage_status: detailed-summary
risk: high
owner: release
---
```
**Must include fenced copy-paste templates + `❌ Anti-Patterns` for:**
1. **Standard Account-Gated App (`App Store Review Notes` & `Google Play App access`):** Static non-OTP demo account (`reviewer-demo@example.invalid`), multi-role accounts (e.g., Standard User + Creator/Admin), exact tap-by-tap navigation path, confirmation of no geo-IP/VPN block.
2. **Hardware / BLE / IoT Companion App (`Guideline 2.1`):** Explanation of physical hardware requirement, Reviewer Demo/Simulation Mode entry path (not a hidden backdoor—explicitly documented for review!), and link to unedited physical-device demo video.
3. **Background Location / Audio / VoIP Justification Note:** Exact user-initiated trigger, visible indicator, and why foreground-only APIs cannot fulfill the core feature.
4. **In-App Purchase / Subscription & Restore Purchases Locator:** Exact menu path to paywall, Sandbox testing notes, and `Restore Purchases` button location.
5. **Guideline `4.8` Login Exemption Declaration Note:** Structured note when claiming first-party-only or enterprise/education login exemption (`../../apple-app-store/rejections/guideline-4-8-sign-in-with-apple.{lang}.md`).
6. **60–90 Second Demo Video Shot-by-Shot Storyboard Table + Narration Script:**
   - Side-by-side checkpoints for **Apple Hardware/Feature Demo Video** (physical iOS device in frame interacting with real hardware, no heavy post-editing) vs **Google Play Sensitive Permission YouTube Unlisted Video** (`00:00–00:10` app icon + package identity; `00:10–00:25` navigating to feature & showing standalone Prominent Disclosure modal in full; `00:25–00:40` user tapping affirmative consent → OS runtime permission prompt; `00:40–00:75` core feature working end-to-end; public/unlisted YouTube settings check—never private/expired).

### 2.2 `docs/operations/templates/rejection-reply-and-appeal-templates.{zh-CN,en-US}.md`
```yaml
---
id: operations.templates.rejection-reply-and-appeals
platform: operations
language: zh-CN # (en-US in English file)
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [templates, rejection, appeals, resolution-center, play-console, testing-tracks]
source_url: https://support.google.com/googleplay/android-developer/answer/9899142?hl=en
coverage_status: detailed-summary
risk: high
owner: release
---
```
**Must include fenced copy-paste templates + decision rules (Reply vs New Binary) + `❌ Anti-Patterns` for:**
1. **Apple Resolution Center Factual Reply — `Guideline 2.1 (Information Needed / Access / Dormant Feature Clarification)`:** Structured 4-block reply (Root Cause of Reviewer Block → Updated Static Credentials/Path → Confirmation of Zero Undocumented/Hidden Switches → Verification Attachment List).
2. **Apple Resolution Center Reply — `Guideline 4.2 / 4.3`:** Structured feature-value inventory (native OS APIs used, offline/device capabilities, user workflow difference vs mobile web) OR formal migration notice to **Apple Business Manager / Custom Apps**.
3. **Apple App Review Board Formal Appeal (`topic=appeal`):** Concise, non-emotional 4-section brief when the team genuinely believes a rule was misapplied after Resolution Center exhaustion (`../../apple-app-store/review-workflow/review-workflow.{lang}.md`).
4. **Google Play Resubmission Note + All-Track Clean-Slate Audit Table:** Copy-paste summary proving every release track (`Production`, `Open testing`, `Closed testing - <track>`, `Internal testing`) has superseded or deactivated the offending `versionCode` (`../../google-play/common-rejection-playbooks/common-rejection-playbooks.{lang}.md`).
5. **Google Play Policy Enforcement / Suspension Appeal (`answer/9899142` & 180-day `answer/16659089`):** Factual appeal template separating erroneous-flag evidence from corrective engineering commits.

### 2.3 `docs/operations/templates/prominent-disclosure-and-permission-modals.{zh-CN,en-US}.md`
```yaml
---
id: operations.templates.prominent-disclosure-modals
platform: operations
language: zh-CN # (en-US in English file)
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [templates, prominent-disclosure, permissions, info-plist, background-location, accessibility, vpn]
source_url: https://support.google.com/googleplay/android-developer/answer/10144311?hl=en
coverage_status: detailed-summary
risk: high
owner: privacy
---
```
**Must include UI Interaction Spec + Bilingual UI Copy (both English & Simplified Chinese UI strings inside fenced blocks!) + `❌ Anti-Patterns` for:**
1. **Google Play Prominent Disclosure 5 Golden UI Rules (`answer/10144311`):**
   - Must appear **in-app before** the Android OS runtime permission dialog;
   - Must NOT be buried inside Privacy Policy / Terms of Service;
   - Must name the exact data/permission, exact feature purpose, and any third-party sharing;
   - Must require **affirmative user action** (`Continue` / `Allow` vs `Not now`—tapping outside or pressing Back must treat as decline, NEVER trigger OS prompt);
   - Must match `Data safety` and Privacy Policy.
2. **4 Ready-to-Use Google Play Prominent Disclosure Modal Copy Pairs (EN + ZH UI Copy):**
   - `ACCESS_BACKGROUND_LOCATION` (preserving Google's required explicit concept: collects location data to enable `<feature>` **even when the app is closed or not in use**).
   - Contacts / Media / Microphone or Sensitive User Data upload (when synced to server).
   - `AccessibilityService` API (explicitly stating what screen elements/actions are read, core assistive purpose, and whether any personal data leaves the device).
   - `VpnService` (local/remote tunnel endpoint, encryption, traffic routing scope, and core VPN functionality).
3. **iOS `Info.plist` `NS*UsageDescription` Copy Pack (`xml` snippet + EN/ZH strings):**
   - Concrete user-benefit + example-driven strings (`NSCameraUsageDescription`, `NSPhotoLibraryUsageDescription`, `NSPhotoLibraryAddUsageDescription`, `NSLocationWhenInUseUsageDescription`, `NSLocationAlwaysAndWhenInUseUsageDescription`, `NSMicrophoneUsageDescription`, `NSContactsUsageDescription`, `NSUserTrackingUsageDescription`) contrasted directly against rejected one-line anti-patterns (`"App needs camera"`, `"Used for features"`).

### 2.4 `docs/operations/templates/ai-consent-ugc-and-account-deletion-copy.{zh-CN,en-US}.md`
```yaml
---
id: operations.templates.ai-consent-ugc-and-deletion
platform: operations
language: zh-CN # (en-US in English file)
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [templates, ai-consent, guideline-5-1-2, ugc, account-deletion, modals]
source_url: https://developer.apple.com/app-store/review/guidelines/#data-collection-and-storage
coverage_status: detailed-summary
risk: high
owner: privacy
---
```
**Must include Product State-Machine Rules + Bilingual UI Copy (EN + ZH UI strings) + `❌ Anti-Patterns` for:**
1. **Apple `Guideline 5.1.2(i)` Third-Party AI Data-Sharing Consent Modal:**
   - Trigger timing: First time user invokes an AI feature (before any HTTP request leaves device/backend to third-party LLM), or again when switching/adding a new third-party provider.
   - Required elements in modal copy: Named third-party provider(s) (`<e.g., OpenAI, L.L.C. / Anthropic PBC / Google Gemini API>`), exact data fields sent (`<user prompts, uploaded images, conversation context>`), exact purpose + retention/training boundary, Settings opt-out toggle path, and `Cancel` / `Agree & Continue` buttons.
2. **Dual-Store UGC & AIGC Moderation UI Copy Pack (`Apple 1.2` + `Google Play AI-Generated Content / UGC`):**
   - First-use Community & AI Safety Terms modal;
   - Per-message / per-post `Report` bottom-sheet reason categories (`Sexual/Explicit`, `Hate/Harassment`, `Self-Harm`, `Violence/Illegal`, `Harmful/Inaccurate AI Output`, `Spam/Impersonation`) + immediate `Block User / Hide Content` confirmation toast + moderation SLA notice.
3. **Dual-Store In-App Account Deletion Flow Copy (`Apple 5.1.1(v)` + `Google Play Account Deletion`):**
   - Step 1 Warning Modal: What data is permanently deleted vs legally retained (e.g., tax/transaction invoices), cooldown window (if any, e.g., `<0 / 7 / 30>` days), **mandatory Active Subscription Warning** explaining that deleting the app account does NOT cancel App Store / Google Play auto-renewing subscriptions (with button/link to `Manage Subscriptions`), and note that `Sign in with Apple` tokens will be revoked via Apple's REST API.
4. **Google Play External Web Account & Data Deletion Page Copy Template (`Markdown/HTML text`):**
   - Ready-to-host public web page template satisfying `App content > Data safety > Account deletion URL` (App & Developer name clearly shown in header, non-app-install verification method, full account deletion vs partial data deletion options, deleted vs retained data table with exact retention days).

---

## Task 3: Wire Indexes & Cross-Links (`scripts/sync_indexes.py` + Entry Docs)

1. **Update `scripts/sync_indexes.py`:**
   - In `_sync_root_navigation`:
     - Add `[提审与弹窗模板库](../operations/templates/README.zh-CN.md)` / `[Submission & UI Templates](../operations/templates/README.en-US.md)` to Section 1 of `knowledge-base-map.{zh-CN,en-US}.md`.
     - Add `[可复制模板库](operations/templates/README.zh-CN.md)` / `[Templates](operations/templates/README.en-US.md)` to the `operations/` row in `docs/README.{zh-CN,en-US}.md` and update `5 组 / 5 sets` → `6 组 / 6 sets` (also add to `docs_compat`).
   - In `_sync_subdirectory_readmes`:
     - Add `("operations/templates", "提审备注、申诉与合规弹窗模板库", "Submission, Appeal & UI Copy Templates")` to the curated `operations/*` compatibility card list (or render a bilingual compatibility `README.md` linking to `README.zh-CN.md`, `README.en-US.md`, and the 4 template packs).
2. **Add High-Signal Cross-Links in Existing Docs:**
   - `docs/operations/rejection-and-appeals/README.{zh-CN,en-US}.md`: Link to `../templates/rejection-reply-and-appeal-templates.{lang}.md` and `../templates/review-notes-and-demo-pack.{lang}.md`.
   - `docs/operations/pre-submission/quick-check.{zh-CN,en-US}.md`: Link to `../templates/README.{lang}.md`.
   - Root `README.md`, `README.zh-CN.md`, `README.en-US.md`: Add a concise bullet/row pointing to the new **Copy-Paste Submission, Appeal & Compliance Modal Template Library (`docs/operations/templates/`)**.
3. Run:
   ```bash
   python3 scripts/normalize_github_ux.py
   python3 scripts/sync_indexes.py
   ```

---

## Task 4: Upgrade `scan_app_repo.py` with Vague iOS `NS*UsageDescription` Detection

Extend `skills/app-store-compliance-preflight/scripts/scan_app_repo.py` (using stdlib `plistlib` with XML/regex fallback for Xcode `$(PRODUCT_NAME)` build-setting variables!):
1. Inspect `Info.plist` files for privacy usage keys matching `^NS[A-Za-z0-9]+UsageDescription$`.
2. Emit a `HIGH` finding (`rule_id`: `ios-vague-usage-description`, `platform`: `apple`, `topic_stem`: `docs/operations/templates/prominent-disclosure-and-permission-modals`) when any `NS*UsageDescription` value is:
   - Empty / whitespace-only, OR
   - Contains placeholder tokens (`todo`, `tbd`, `fixme`, `placeholder`, `description here`), OR
   - Overly terse/generic: stripped length `< 12` ASCII chars (when no CJK characters present) or `< 6` chars (when CJK characters present), or matches common rejected boilerplate (`^(need|require|allow|enable|access|use)\s+[a-z\s]{1,15}$` or `^(需要|允许访问|获取|使用).{0,6}权限$`).
3. Ensure `.compliance-preflight.json` `ignore_rules` (`ios-vague-usage-description`) and `ignore_topics` work seamlessly with this new rule, and update `docs/operations/preflight-skill/preflight-skill.{zh-CN,en-US}.md` + `skills/app-store-compliance-preflight/SKILL.md` to list the new rule ID.

---

## Task 5: Expand Unit Tests (`tests/test_scan_app_repo.py` & `tests/test_sync_indexes.py`)

Add unit tests verifying:
1. `Info.plist` with empty or vague `<key>NSCameraUsageDescription</key><string>Need camera</string>` triggers `ios-vague-usage-description` (`HIGH`) linking to `docs/operations/templates/prominent-disclosure-and-permission-modals`.
2. `Info.plist` with concrete, detailed `NSCameraUsageDescription` (`"Scan QR codes on your smart device to pair it over Bluetooth."`) does **NOT** trigger `ios-vague-usage-description`.
3. `sync_indexes.py` links `operations/templates/README.{zh-CN,en-US}.md` cleanly.

---

## Task 6: Mandatory Verification Gates (Must All Pass Zero-Error Before Commit)

```bash
# 1. Normalize GitHub UX headers & sync all maps/READMEs
python3 scripts/normalize_github_ux.py
python3 scripts/sync_indexes.py

# 2. Run full unit test suite
python3 -m unittest discover -s tests -v

# 3. Validate bilingual pairs (expect 149 English, 149 Chinese, 149 pairs, 0 orphans)
python3 scripts/validate_kb.py

# 4. Check all local links, anchors, and same-locale link consistency
python3 scripts/check_links.py --root .

# 5. Check that zero internal handoff/spec words leaked into docs/
python3 -c '
from pathlib import Path
import re, sys
bad = []
for p in sorted(Path("docs").rglob("*.md")):
    for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
        if re.search(r"交接单|handoff plan|handoff spec", line, re.I):
            bad.append(f"{p}:{i}: {line}")
if bad:
    print("\n".join(bad))
    sys.exit(1)
print("Clean prose check passed.")
'

# 6. Build coverage report sanity check
python3 scripts/build_coverage_report.py --docs docs --output-dir build/coverage
```
