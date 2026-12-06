---
id: shared.sdk.compliance-matrix
platform: shared
language: en-US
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

# Third-Party SDK Compliance Governance Matrix

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](third-party-sdk-compliance-matrix.zh-CN.md) · 📍 **Navigate:** [Shared Controls](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `operational` (Official operational guidance) · **Status:** `current` · **Checked:** `2026-12-06` · **Review due:** `2027-03-06` · **Official source:** [Primary Source](https://developer.apple.com/support/third-party-SDK-requirements/)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

> [!NOTE]
> This is a cross-platform `operational` comparison. Apple guidelines and SDK requirements, Google Play SDK Index, Data Safety, and final-binary behavior control; an SDK vendor's marketing page does not replace platform sources.

## Scope

The same SDK can enter through CocoaPods, Swift Package Manager, Gradle, Flutter, React Native, or Unity.

The governed object is not a dependency declaration alone; it is the combination of lockfiles, transitive dependencies, merged permissions, privacy manifests, runtime traffic, and store declarations.

| Governance question | Apple surface | Google Play surface |
| --- | --- | --- |
| SDK identity | Binary signature, bundle, `PrivacyInfo.xcprivacy` | SDK name/version, AAR signature, Play SDK Index |
| Data declaration | App Privacy, Privacy Manifest, Required Reason API | Data Safety, User Data, privacy policy |
| Advertising tracking | ATT, `NSUserTrackingUsageDescription`, IDFA | `AD_ID`, AAID purpose, self-certified ad SDK |
| Permission origin | Info.plist, entitlements, runtime permission | Manifest merge, runtime permission, foreground service |
| Supply chain | Pod/SwiftPM lock, Xcode Privacy Report | Gradle/version catalog/locks, dependency tree |
| Children/families | Age rating, child data, ads, tracking | Families, target audience, child-directed ads |

## Core architecture comparison

| Lifecycle | Apple deliverable | Google Play deliverable | Minimum gate |
| --- | --- | --- | --- |
| Identify SDKs | `Podfile.lock`, `Package.resolved`, binary signatures | `build.gradle*`, `pubspec.lock`, AAR/SDK names | Every direct/transitive SDK has an owner and version |
| Privacy declaration | `PrivacyInfo.xcprivacy`, Required Reason API, App Privacy | SDK Index, Data Safety, User Data | Declaration comes from the final package, not development config |
| Advertising ID | ATT timing, `NSUserTrackingUsageDescription`, IDFA use | `com.google.android.gms.permission.AD_ID`, AAID purpose | No read or sharing before consent |
| Permission merge | Entitlements, Info.plist, system permissions | Final `AndroidManifest.xml`, Manifest merge | Remove unused SDK permissions and verify Release |
| Binary behavior | Xcode Privacy Report, traffic, Required Reason API | `./gradlew dependencies`, merged manifest, traffic | Code, SDK, and declaration agree |
| Family audience | Child age rating, tracking limits, ad content | Families self-certified ad SDK, rating, audience | Review the ad supply chain separately |

## SDK category risk matrix

| Category | Apple declaration/audit | Google Play declaration/audit | Permission and child risk |
| --- | --- | --- | --- |
| Analytics / attribution | Privacy Manifest data types, Required Reason API, App Privacy; ATT for tracking | Data Safety device ID/diagnostics, SDK Index, `AD_ID` | Cross-app attribution, precise location, and child identifiers need minimization |
| Ads / mediation | IDFA, ATT, Privacy Manifest, ad-vendor inventory | `AD_ID`, Data Safety, SDK Index, Families self-certification | Child creatives, personalized ads, and cross-app tracking are constrained |
| Crash / APM | Crash, diagnostic, device data in Privacy Manifest and App Privacy | Diagnostic/device ID, Data Safety, third-party sharing | Logs must not contain prompts, child content, or tokens |
| Social login / share | Sign in with Apple trigger, relay email, App Privacy | Login SDK data sharing, permissions, Data Safety | A third-party identity must not become an undeclared child-profiling path |
| Payment / WebView | Payment data, web tracking, IAP boundary, Privacy Manifest | Billing, WebView data flow, payments profile, Data Safety | Do not send payment/identity data to an ad SDK |
| AI / LLM client | 5.1.2(i) provider disclosure, pre-send consent, UGC moderation | User Data, Prominent Disclosure, AI content and child safety | Separate prompts, attachments, child data, and training purpose |

## Analytics and attribution

Inventory event name, field, sender, recipient, purpose, retention, and whether it is cross-app tracking.

On Apple, inspect Privacy Manifest data types and Required Reason APIs; if IDFA or tracking is involved, test ATT pre-consent and refusal behavior.

On Google Play, inspect Data Safety, `AD_ID`, and Play SDK Index. Do not let a transitive dependency hide a version warning.

For children and families, disable unnecessary attribution, precise location, and personalized advertising and keep configuration evidence.

## Ads and mediation

Maintain a complete inventory of ad networks, mediation adapters, bidding/waterfall configuration, creative filters, and server-side settings.

For each network, confirm ATT needs, advertising-ID declaration, Families self-certification, and regional vendor switching.

Do not infer “no data collection” from “no ad was displayed”; SDK initialization, prefetch, and crash telemetry can still send data.

## Crash and APM

Check whether stacks, breadcrumbs, device properties, URLs, or logs contain personal data, prompts, tokens, or child content.

Audit Debug and Release initialization separately. Release must disable debug endpoints, and sample rate and retention should be recorded in the console configuration evidence.

## Social login, payment, WebView, and AI

Audit third-party login with the [Apple 4.8 playbook](../../apple-app-store/rejections/guideline-4-8-sign-in-with-apple.en-US.md). A payment SDK must not send IAP, card, or identity data to an ad provider.

For WebView, record external domains, cookies, tracking scripts, and exit paths. For AI/LLM SDKs, check explicit 5.1.2(i) consent before transmission and reporting on every output.

## CI and pre-release SDK audit SOP

### iOS

1. Lock `Podfile.lock` and `Package.resolved` in a clean environment.
2. Create a Release archive and collect embedded frameworks, binary signatures, and `PrivacyInfo.xcprivacy`.
3. Export and read the Xcode Privacy Report PDF, mapping each SDK to data type and Required Reason API.
4. Observe device traffic before and after ATT and confirm refusal stops IDFA/tracking transmission.
5. Diff App Privacy, store privacy answers, and final traffic.

### Android, Flutter, React Native, and Unity

1. Run `./gradlew dependencies` and save the Release dependency tree.
2. Read the final merged `AndroidManifest.xml` and flag SDK-provided permissions and providers.
3. Include `pubspec.lock`, Node lockfiles, Unity plugin versions, and Gradle versions in the audit bundle.
4. Check Play SDK Index for SDK version, vulnerability, deadline, and fixed version.
5. Reconcile Data Safety and the privacy policy with runtime traffic and advertising-ID behavior.

## Change triggers

- Add, replace, or upgrade an SDK.
- Change ad, attribution, login, payment, WebView, or AI providers.
- Add a permission, Required Reason API, advertising identifier, or remote configuration.
- Change target audience, age rating, region, or Families participation.
- Apple SDK requirements, Play SDK Index status, or vendor data behavior changes.

## Delivery record

```text
Release/build: <sanitized version>
Direct and transitive SDKs: <locked inventory>
Apple evidence: <Privacy Manifest / Privacy Report / ATT>
Google evidence: <SDK Index / merged Manifest / Data Safety>
Runtime data changes: <fields, recipients, purpose, retention>
Owner and next review: <team, date>
```

Official sources: [Apple third-party SDK requirements](https://developer.apple.com/support/third-party-SDK-requirements/), [Google Play SDK Index](https://play.google.com/sdks), and [Google SDK requirements](https://support.google.com/googleplay/android-developer/answer/12053663?hl=en).
