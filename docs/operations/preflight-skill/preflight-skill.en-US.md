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

To turn this knowledge base directly into a developer workflow tool, the repository ships a zero-dependency **read-only static compliance scanner and AI Agent Skill** under [`skills/app-store-compliance-preflight/`](../../../skills/app-store-compliance-preflight/README.md).

## 1. What Does It Detect Automatically?

| Platform | Inspected Project Files | Detected Blockers & Upcoming Gates |
| --- | --- | --- |
| **iOS / Apple** | `project.pbxproj`, `Info.plist`, `PrivacyInfo.xcprivacy`, `*.entitlements`, `Podfile*`, `Package.resolved` | • `IPHONEOS_DEPLOYMENT_TARGET` below today's `iOS 13` floor or **April 2027 `iOS 15` gate**<br>• Missing `PrivacyInfo.xcprivacy` bundle manifest<br>• `Sign in with Apple` entitlement → in-app deletion + server-side token revocation check<br>• `NSUserTrackingUsageDescription` → ATT & App Privacy Details alignment |
| **Android / Google Play** | `AndroidManifest.xml`, `build.gradle`, `build.gradle.kts`, `libs.versions.toml` | • `targetSdk` below phone/tablet `API 36` submission requirement<br>• 9 restricted/sensitive permission families (`ACCESS_BACKGROUND_LOCATION`, SMS/Call Log, `QUERY_ALL_PACKAGES`, Photo/Video Picker, Contacts/Location `2027-01-27` preview, `VpnService` Organization account, FGS, AAID, Health Connect)<br>• Game projects → **Apr 2027 foldable screenshots** & **Aug 2027 Tier 3 Ready** roadmap<br>• **Feb 1, 2027 Trader Status Declaration** reminder |

## 2. Option A: Run Standalone via CLI (Offline, Zero Dependencies)

Run on any developer machine or CI runner with Python 3.10+:

```bash
# Generate bilingual Markdown preflight report
python3 skills/app-store-compliance-preflight/scripts/scan_app_repo.py /path/to/your-app-repo --lang both

# English-only / Chinese-only / structured JSON output
python3 skills/app-store-compliance-preflight/scripts/scan_app_repo.py /path/to/your-app-repo --lang en-US
python3 skills/app-store-compliance-preflight/scripts/scan_app_repo.py /path/to/your-app-repo --json
```

## 3. Option B: Install as an AI Coding Agent Skill

Symlink or copy [`skills/app-store-compliance-preflight`](../../../skills/app-store-compliance-preflight/SKILL.md) into your coding agent's skills directory (for example `.agents/skills/` or `.claude/skills/`):

```bash
mkdir -p ~/.agents/skills
ln -s "$(pwd)/skills/app-store-compliance-preflight" ~/.agents/skills/app-store-compliance-preflight
```

Then ask your coding agent inside any mobile app repo:
> "Run `app-store-compliance-preflight` on this project and list submission blockers, required Console declarations, and upcoming 2027 gates."

## 4. Safety & Operational Boundaries

- The scanner is strictly **read-only and offline**—it never reads private keys/secrets or uploads source code anywhere.
- Static checks catch manifest and build-setting gaps early, but do not replace runtime network/SDK testing, the [Pre-Submission Quick Check](../pre-submission/quick-check.en-US.md), or live official policy verification.
