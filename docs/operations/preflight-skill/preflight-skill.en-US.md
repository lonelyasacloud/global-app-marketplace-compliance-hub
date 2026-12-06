---
id: operations.preflight-skill.guide
platform: operations
language: en-US
authority: implementation-note
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [preflight, agent-skill, static-scan, ios, android, automation]
source_url: https://developer.apple.com/app-store/submitting/
source_url_google: https://play.google.com/about/developer-content-policy/
coverage_status: detailed-summary
risk: medium
owner: operations
---

# Mobile Repo Compliance Preflight Skill & Static Scanner

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](preflight-skill.zh-CN.md) · 📍 **Navigate:** [Docs Index](../../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `implementation-note` (Technical implementation note) · **Status:** `current` · **Checked:** `2026-12-06` · **Review due:** `2027-03-06` · **Official source:** [Primary Source](https://developer.apple.com/app-store/submitting/)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

To turn this knowledge base directly into a developer workflow tool, the repository ships a zero-dependency **read-only static compliance scanner and AI Agent Skill** under [`skills/app-store-compliance-preflight/`](../../../skills/app-store-compliance-preflight/README.md), plus a reusable GitHub Composite Action.

## 1. What Does It Detect Automatically?

| Platform | Inspected Project Files | Detected Blockers & Upcoming Gates |
| --- | --- | --- |
| **iOS / Apple** | `project.pbxproj`, `Info.plist`, `PrivacyInfo.xcprivacy`, `*.entitlements`, `Podfile*`, `Package.resolved` | • `IPHONEOS_DEPLOYMENT_TARGET` below today's `iOS 13` floor or **April 2027 `iOS 15` gate**<br>• Missing `PrivacyInfo.xcprivacy` bundle manifest<br>• `Sign in with Apple` entitlement → in-app deletion + server-side token revocation check<br>• `NSUserTrackingUsageDescription` → ATT & App Privacy Details alignment<br>• `ios-vague-usage-description`: empty, placeholder, or overly generic `NS*UsageDescription` copy, linked to the [copy-paste permission templates](../templates/prominent-disclosure-and-permission-modals.en-US.md)<br>• `ios-external-payment-sdk`: external payment SDKs in Pod, Flutter, Node, or cross-platform configuration files, routed to manual 3.1.x exception and digital-goods review<br>• `ios-vpn-or-healthkit-entitlement`: HealthKit / VPN Network Extension entitlements, routed to manual data, permission, hardware-demo, and storefront-eligibility review |
| **Android / Google Play** | `AndroidManifest.xml`, `build.gradle`, `build.gradle.kts`, `libs.versions.toml` | • `targetSdk` below phone/tablet `API 36` submission requirement<br>• 9 restricted/sensitive permission families (`ACCESS_BACKGROUND_LOCATION`, SMS/Call Log, `QUERY_ALL_PACKAGES`, Photo/Video Picker, Contacts/Location `2027-01-27` preview, `VpnService` Organization account, FGS, AAID, Health Connect)<br>• Game projects → **Apr 2027 foldable screenshots** & **Aug 2027 Tier 3 Ready** roadmap<br>• **Feb 1, 2027 Trader Status Declaration** reminder |
| **Flutter / React Native / Expo / Unity** | `pubspec.yaml`, `pubspec.lock`, `package.json`, `app.json`, `app.config.*`, `ProjectSettings/ProjectSettings.asset` | • Emits `detected_platforms` and framework dependency signals<br>• Detects third-party login without Apple Sign in with Apple and links the 4.8 playbook<br>• Detects ad/attribution/analytics lockfile signals and links the dual-store SDK matrix<br>• Detects OpenAI, Anthropic, Gemini SDKs or API hosts and links the AIGC/UGC matrix<br>• Detects Apple `DeclaredAgeRange` / Google Play `Age Signals` dependency and source signals<br>• Reads Unity iOS and Android targets without replacing native build verification |

When `ios-external-payment-sdk` fires, the scanner provides a review signal rather than declaring the SDK itself non-compliant. Use the [Apple 3.1.x monetization and steering playbook](../../apple-app-store/rejections/guideline-3-1-x-monetization-and-steering.en-US.md) to classify eligible live one-to-one human services, physical/offline services, or enrolled regional entitlements; digital goods, virtual currency, and subscriptions still require the applicable store billing path. For `ios-vpn-or-healthkit-entitlement`, use the [VPN, utility, and health-hardware vertical guide](../../shared/verticals/vpn-utility-and-health-hardware.en-US.md) to verify the **Apple Guideline 5.4 Organization-account gate (a VPN may only be offered by a developer enrolled as an Organization)**, least privilege, privacy disclosure, data use, hardware evidence, and regional restrictions.

When `age-signals-api-governance` fires, read the [US State Age Assurance & Apple DeclaredAgeRange / Google Play Age Signals crosswalk](../../regions/us/state-age-assurance-and-apis.en-US.md): age signals are only for the necessary age gate and must never be repurposed for advertising, marketing, profiling, or analytics; minimize raw verification artifacts; on Android, pair Age Signals with Play Integrity API, handle parental approval revocations, and declare Significant Changes when minor-data or safety practices materially change. The rule scans `.entitlements`, `Podfile*`, `Package.resolved`, Gradle, Flutter/Node configuration, and Swift/Kotlin/Dart/TypeScript source while excluding Markdown and `.compliance-preflight.json`.

## 2. Option A: Run Standalone via CLI (Offline, Zero Dependencies)

Run on any developer machine or CI runner with Python 3.9+:

```bash
# Generate bilingual Markdown preflight report
python3 skills/app-store-compliance-preflight/scripts/scan_app_repo.py --repo /path/to/your-app-repo --lang bilingual --format markdown

# English-only / Chinese-only / structured JSON output
python3 skills/app-store-compliance-preflight/scripts/scan_app_repo.py /path/to/your-app-repo --lang en-US
python3 skills/app-store-compliance-preflight/scripts/scan_app_repo.py /path/to/your-app-repo --json

# Write a CI report and return 2 when a BLOCKER is found
python3 skills/app-store-compliance-preflight/scripts/scan_app_repo.py \
  --repo /path/to/your-app-repo --lang bilingual --format markdown \
  --output compliance-preflight-report.md --fail-on-blocker
```

### Optional: Repository-Local Suppressions

If the app has a reviewed and documented exception, place `.compliance-preflight.json` at the root of the target repository:

```json
{
  "ignore_topics": [
    "docs/apple-app-store/rejections/guideline-4-8-sign-in-with-apple"
  ],
  "ignore_rules": ["guideline-4-8-sign-in-with-apple"],
  "exemption_reason": "Android-only release; Apple login is not shipped."
}
```

`ignore_topics` matches a knowledge-base topic stem, while `ignore_rules` matches a scanner rule ID. The report shows the ignored-check count, matched rules, and exemption reason; malformed configuration remains visible as a warning and does not silently broaden the suppression. Suppressions are for reviewed exceptions only and do not waive the underlying policy. The Apple Guideline 4.8 social-login check runs only when iOS or a cross-platform target (Flutter, React Native, Expo, or Unity) is detected, so a pure native Android repository will not be flagged for Google/WeChat-style login.

## 3. Option B: Reuse the GitHub Composite Action

Call the Action from a workflow in a mobile app repository. It writes `compliance-preflight-report.md` and appends the Markdown report to the GitHub Job Summary. Set `fail-on-blocker: 'true'` to return exit code 2 when a `BLOCKER` finding is present.

```yaml
steps:
  - uses: actions/checkout@v4
  - name: Marketplace compliance preflight
    uses: lonelyasacloud/global-app-marketplace-compliance-hub/.github/actions/compliance-preflight@main
    with:
      target-dir: .
      lang: bilingual
      fail-on-blocker: 'true'
```

## 4. Option C: Install as an AI Coding Agent Skill

Symlink or copy [`skills/app-store-compliance-preflight`](../../../skills/app-store-compliance-preflight/SKILL.md) into your coding agent's skills directory (for example `.agents/skills/` or `.claude/skills/`):

```bash
mkdir -p ~/.agents/skills
ln -s "$(pwd)/skills/app-store-compliance-preflight" ~/.agents/skills/app-store-compliance-preflight
```

Then ask your coding agent inside any mobile app repo:
> "Run `app-store-compliance-preflight` on this project and list submission blockers, required Console declarations, and upcoming 2027 gates."

## 5. Safety & Operational Boundaries

- The scanner is strictly **read-only and offline**—it never reads private keys/secrets or uploads source code anywhere.
- Static checks catch manifest and build-setting gaps early, but do not replace runtime network/SDK testing, the [Pre-Submission Quick Check](../pre-submission/quick-check.en-US.md), or live official policy verification.
