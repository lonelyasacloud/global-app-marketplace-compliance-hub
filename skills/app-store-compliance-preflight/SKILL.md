---
name: app-store-compliance-preflight
description: Run a read-only pre-submission compliance preflight audit on an iOS (Apple App Store) or Android (Google Play) codebase, mapping build targets, manifests, entitlements, permissions, and SDKs to source-backed bilingual rules and upcoming deadlines.
---

# App Store & Google Play Compliance Preflight Skill / 双端提审合规预检技能

Use this skill when a user asks to audit an iOS, Android, Flutter, React Native, or Unity/Unreal mobile app repository for **Apple App Store** or **Google Play** review readiness, privacy compliance, permission declarations, or upcoming SDK/OS deadlines.

当用户希望针对 iOS、Android 或跨端移动应用代码仓执行**上架前合规预检、隐私清单核查、敏感权限排查或新规排期评估**时启用本技能。

## Safety & Scope Rules / 安全与边界原则

1. **Read-only & Sanitized / 只读与脱敏**：Only inspect build configurations, manifests, plist/xcprivacy files, entitlements, and dependency lockfiles. Never output API keys, signing certificates, passwords, or private endpoints.
2. **Operational Guidance, Not Legal Advice / 运营预检而非审批承诺**：Always state clearly that static code findings are pre-submission engineering checks—not legal advice or a guarantee of App Review / Google Play approval—and link both the hub topic and the primary official source.
3. **Separate Current Rules from Future Gates / 区分现行红线与未来预告**：Clearly separate active blockers (e.g., iOS 13 / Android API 36 today) from upcoming gates (e.g., Google Play Trader Status `2027-02-01`, Apple `iOS 15 + 27 SDK` `2027-04`, Google Play Game Foldables `2027-04` / `2027-08`).

## Workflow / 执行步骤

### Step 1: Run the Deterministic Static Scanner / 运行零依赖静态扫描脚本

Execute the bundled Python 3 stdlib scanner against the target mobile project root:

```bash
python3 skills/app-store-compliance-preflight/scripts/scan_app_repo.py --repo /path/to/mobile-app-repo --lang bilingual --format markdown
```

- Pass `--lang zh-CN` for Simplified Chinese output, `--lang en-US` for English output, or `--lang both` for bilingual output.
- Pass `--repo PATH` as the named target form, `--format markdown|json`, and `--output FILE` for CI artifacts.
- Pass `--fail-on-blocker` to return exit code `2` when a `BLOCKER` finding exists; the default remains non-failing for local compatibility.
- `--lang bilingual` is an alias for `--lang both` and is the default used by the reusable Action.
- Pass `--json` if you need structured findings for deeper code inspection.

The scanner emits `detected_platforms` and framework signals for Flutter (`pubspec.yaml`), React Native/Expo (`package.json`, `app.json`, `app.config.*`), and Unity (`ProjectSettings/ProjectSettings.asset`). It inspects `Podfile.lock`, `Package.resolved`, Gradle files, `pubspec.lock`, and Node/package configuration for third-party login, ad/attribution/analytics, and AI/LLM indicators.

For iOS `Info.plist` files, rule `ios-vague-usage-description` flags empty, placeholder, or overly generic `NS*UsageDescription` strings and links the finding to the copy-paste permission-modal templates. It parses standard plist XML and falls back to XML/regex extraction for Xcode build-setting variants. The rule supports the same `.compliance-preflight.json` `ignore_rules` and `ignore_topics` controls described below.

The scanner also emits three high-value review signals. `ios-external-payment-sdk` matches checkout SDKs in iOS or cross-platform dependency/configuration files and links to [`Guideline 3.1.x monetization and steering`](../../docs/apple-app-store/rejections/guideline-3-1-x-monetization-and-steering.en-US.md); it is a manual classification signal for eligible 3.1.3(d)/(e) services or enrolled regional entitlements, not an automatic violation. `ios-vpn-or-healthkit-entitlement` matches HealthKit or VPN Network Extension entitlements and links to the [`VPN, utility, and health-hardware guide`](../../docs/shared/verticals/vpn-utility-and-health-hardware.en-US.md) for the Apple 5.4 hard gate that VPN apps may only be offered by developers enrolled as an Organization, plus privacy, least-privilege, hardware-evidence, account, and storefront checks. `age-signals-api-governance` matches Apple `DeclaredAgeRange` or Google Play `Age Signals` tokens in non-document source/configuration files and links to the [`US State Age Assurance & Age Signal API map`](../../docs/regions/us/state-age-assurance-and-apis.en-US.md); it reminds teams to prohibit advertising/marketing/profiling/analytics reuse, minimize raw verification artifacts, pair Android signals with Play Integrity, handle parental revocations, and declare Significant Changes. All three findings support the same repository-local suppression controls, but suppressions must record a reviewed exception.

扫描器还提供三个高价值人工复核信号。`ios-external-payment-sdk` 会在 iOS 或跨端依赖/配置中发现外部收款 SDK，并链接到 [Apple 3.1.x 商业化与引流拆解](../../docs/apple-app-store/rejections/guideline-3-1-x-monetization-and-steering.zh-CN.md)；它只提示复核 3.1.3(d)/(e) 服务或已获批地区 entitlement，不自动判定违规。`ios-vpn-or-healthkit-entitlement` 会发现 HealthKit 或 VPN Network Extension entitlement，并链接到 [VPN、工具与健康硬件一页通](../../docs/shared/verticals/vpn-utility-and-health-hardware.zh-CN.md)，首先复核 **Apple 5.4 的 Organization 账号硬门槛（VPN 只能由组织账号开发者提供）**，再复核隐私、最小权限、硬件证据、账号和商店资格。`age-signals-api-governance` 会发现 Apple `DeclaredAgeRange` 或 Google Play `Age Signals` 源码/配置，并链接到 [美国州级年龄验证与 Age Signal API](../../docs/regions/us/state-age-assurance-and-apis.zh-CN.md)，提醒禁止复用于广告、营销、画像或分析，最小化原始验证材料，Android 配对 Play Integrity、处理家长撤回并声明 Significant Change。三条规则都支持同一套项目级忽略配置，但忽略必须留存已审核的豁免理由。

### Optional Repository-Local Suppressions / 可选的项目级忽略配置

If a target repository has a documented, reviewed exception, place `.compliance-preflight.json` at its root:

```json
{
  "ignore_topics": [
    "docs/apple-app-store/rejections/guideline-4-8-sign-in-with-apple"
  ],
  "ignore_rules": ["guideline-4-8-sign-in-with-apple"],
  "exemption_reason": "Android-only release; Apple login is not shipped."
}
```

`ignore_topics` matches a knowledge-base topic stem; `ignore_rules` matches a scanner rule ID. The report keeps active findings separate, shows the ignored count, and prints the exemption reason. Use suppressions only for a reviewed exception—they do not remove the underlying policy obligation. The Apple Guideline 4.8 social-login check is emitted only when iOS or a cross-platform target (Flutter, React Native, Expo, or Unity) is detected; a pure native Android repository will not trigger it.

`ignore_topics` 匹配知识库专题 stem，`ignore_rules` 匹配扫描器规则 ID。报告会将已忽略项与当前命中项分开，并显示忽略数量和豁免原因。忽略配置只适用于已审核的明确例外，不会消除潜在政策义务。Apple Guideline 4.8 社交登录检查仅在检测到 iOS 或 Flutter、React Native、Expo、Unity 等跨端目标时触发；纯 Android 原生仓库不会触发该项。

### Step 2: Inspect Triggered Code Surfaces / 复核命中的代码与配置上下文

For each finding emitted by `scan_app_repo.py`, verify the surrounding implementation in the app codebase:

- **iOS (`*.pbxproj`, `Info.plist`, `PrivacyInfo.xcprivacy`, `*.entitlements`, `Podfile.lock`, `Package.resolved`)**:
  - Verify `IPHONEOS_DEPLOYMENT_TARGET` across app targets (check both current `13.0` floor and April 2027 `15.0` gate).
  - Check that `PrivacyInfo.xcprivacy` exists and covers Required Reason APIs used by first-party code and third-party SDKs.
  - If `com.apple.developer.applesignin` is enabled, verify that an in-app account deletion UI exists AND backend deletion revokes Apple tokens (`appleid.apple.com/auth/revoke`).
  - If tracking/ad SDKs or `ATTrackingManager` are present, verify ATT prompt timing and App Privacy Details alignment.
  - If `ios-external-payment-sdk` fires, classify every checkout flow as an allowed 3.1.3(d)/(e) service, an enrolled regional exception, or a prohibited digital-goods/coin/subscription path; review visible storefront copy and remove steering.
  - If `ios-vpn-or-healthkit-entitlement` fires, verify the Apple 5.4 Organization-account gate for VPN apps, HealthKit zero-ad/data-broker use, minimum requested data, VPN `NEVPNManager` disclosure and scope, medical claims/citations, hardware pairing evidence, and account/storefront eligibility.
- **Age-signal governance (`age-signals-api-governance`):** If Apple `DeclaredAgeRange`, `AgeRangeService`, Google `com.google.android.play:age-signals`, or `AgeSignalsManager` appears in a non-document source/configuration file, verify that age bands are never reused for ads, marketing, profiling, or analytics; raw verification artifacts are minimized; Android pairs Age Signals with Play Integrity API; parental approval revocations are handled; and material minor-data/safety changes are declared as Significant Changes in Play Console. Cross-reference the [US State Age Assurance & Age Signal API map](../../docs/regions/us/state-age-assurance-and-apis.en-US.md).
- **Android (`AndroidManifest.xml`, `build.gradle*`, `libs.versions.toml`)**:
  - Verify `targetSdk` / `targetSdkVersion` (`>= 36` for phone/tablet submissions).
  - For each flagged `<uses-permission>` (`ACCESS_BACKGROUND_LOCATION`, `READ_SMS`, `READ_CALL_LOG`, `READ_CONTACTS`, `ACCESS_FINE_LOCATION`, `READ_MEDIA_IMAGES`, `READ_MEDIA_VIDEO`, `QUERY_ALL_PACKAGES`, `BIND_VPN_SERVICE`, `FOREGROUND_SERVICE_*`), verify whether a system picker / narrower API can replace the permission, or whether prominent in-app disclosure + Play Console declaration video is prepared.
  - If account creation exists, verify **both** in-app deletion and an external web deletion URL for Play Console.
  - Remind the team to verify **Google Play Trader Status Declaration** (`2027-02-01` deadline; personal Trader phone/address public globally `2027-03-01`).

### Reusable GitHub Composite Action

The repository ships `.github/actions/compliance-preflight/action.yml` for pull-request workflows:

```yaml
steps:
  - uses: actions/checkout@v4
  - uses: lonelyasacloud/global-app-marketplace-compliance-hub/.github/actions/compliance-preflight@main
    with:
      target-dir: .
      lang: bilingual
      fail-on-blocker: 'true'
```

The Action writes `compliance-preflight-report.md`, appends it to `$GITHUB_STEP_SUMMARY` when available, and preserves the scanner's exit code.

### Step 3: Cross-Reference Hub Topics & Produce Report / 对照知识库输出预检报告

Read the linked `.zh-CN.md` or `.en-US.md` topic files under `docs/` in this repository to enrich your report with exact checklists and official URLs. Present findings grouped by:
1. 🔴 **Immediate Submission Blockers / 当前提审阻断项**
2. 🟠 **High-Risk Policy & Upcoming Deadlines / 高风险合规项与近期新规排期**
3. 🟡 **Console & Metadata Verification Items / 商店后台与隐私申报核对项**
