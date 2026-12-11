---
id: google-play.device-and-network-abuse
platform: google-play
language: en-US
authority: normative
status: current
kb_checked_at: 2026-12-06
snapshot_checked_at: 2026-10-24
review_due: 2027-03-06
effective_date: current-policy; geofencing FGS preview 2027-01-27 kept separate
regions: [global]
topics: [device-network-abuse, executable-code, foreground-service, uidt, flag-secure, require-secure-env]
source_url: https://support.google.com/googleplay/android-developer/answer/16559646?hl=en
coverage_status: detailed-summary
risk: medium
owner: platform-google
---

# Device and Network Abuse, foreground services, and secure environments

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](device-and-network-abuse.zh-CN.md) · 📍 **Navigate:** [Google Play Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `normative` (Official normative rule) · **Status:** `current` · **Hub updated:** `2026-12-06` · **Snapshot checked:** `2026-10-24` · **Review due:** `2027-03-06` · **Effective:** `current-policy; geofencing FGS preview 2027-01-27 kept separate` · **Official source:** [Primary Source](https://support.google.com/googleplay/android-developer/answer/16559646?hl=en)
> This page is imported from a historical snapshot; **Hub updated** does not mean the full live official page was reread. Re-verify the live official source before making a release decision.
<!-- kb-alert-end -->

**Reviewed October 24, 2026.** Google's current [Device and Network Abuse](https://support.google.com/googleplay/android-developer/answer/16559646?hl=en) page puts several topics in one Help article: device/network/API abuse, foreground-service permissions, user-initiated data transfer jobs, `FLAG_SECURE`, and on-device Android containers. The legacy [answer/9888379](https://support.google.com/googleplay/android-developer/answer/9888379?hl=en) URL is confirmed to redirect to the current page. The page says its summaries and key considerations are overviews; the full policy controls if there is a conflict.

## Core prohibitions

The policy does not allow an app or its third-party SDKs to access, interfere with, disrupt, damage, or modify without authorization a user's device, other devices, servers, networks, APIs, services, other apps on the device, Google services, or an authorized carrier network. Key risks include:

- Modifying, replacing, or updating an app outside Google Play's update mechanism; downloading executable code (such as DEX, JAR, or `.so`) from outside Play. The policy preserves an exception for code running in a virtual machine or interpreter that indirectly accesses Android APIs; however, runtime-loaded interpreted code must not enable Play policy violations.
- Exploiting security vulnerabilities, facilitating hacking, making game cheats that affect other apps, or using an API/service in a way that violates its terms.
- Blocking another app's ads, installing other apps without prior user consent, facilitating malware distribution, or bypassing Android power management without eligibility.
- Providing proxy services to third parties unless the proxy itself is the app's primary user-facing core purpose.
- Loading untrusted pages or unverified URLs in a WebView with a JavaScript Interface; or using `FULL_SCREEN_INTENT` to force interaction with disruptive ads or notifications.
- Circumventing the Android sandbox to derive user activity or identity from other apps.

Android system optimization requirements should be read with [Core App Quality](https://developer.android.com/docs/quality-guidelines/core-app-quality) and platform power-management documentation. Remote content, interpreters, and SDKs are not automatically violations, but they must not introduce executable-code abuse, undisclosed behavior, vulnerabilities, or other policy violations. Developers remain responsible for code and SDK behavior included in their apps.

## Foreground services (FGS)

Apps targeting Android 14/API 34 or higher must declare the accurate manifest service type and matching permission for each FGS, and declare the actual use case in Play Console. An FGS use must support a user-beneficial feature related to the app's core functionality, be user-initiated or continuously perceptible, be stoppable by the user, be unsuitable for safe deferral/interruption, and run only as long as needed. The Play page lists `systemExempted`, `shortService`, and `dataSync` only when used for Play Asset Delivery as exceptions. This is not a blanket exemption for every service of those types.

The declaration must describe the feature, user impact if it is delayed/interrupted, and the use case, with a video showing how the user triggers it. Android type/permission/start rules and Play review are separate layers; a manifest declaration does not equal Play approval. See the bilingual FGS and geofencing topic ([Foreground services and geofencing migration](../foreground-services-and-geofencing/foreground-services-and-geofencing.en-US.md)) for the full workflow. Geofencing has a separate upcoming change effective January 27, 2027; check that topic and the policy deadline register (snapshot: `../google-play-policy-link-graph-en.md`, not imported in this repository).

## User-initiated data transfer (UIDT)

UIDT is a long-running network-transfer job type provided by `JobScheduler` starting in Android 14/API 34. It is not a Play permission or compliance exemption. All three substantive conditions should hold: the user explicitly initiated the transfer, the work actually uploads or downloads data over a network, and the user needs visible progress such that safe deferral or interruption would harm the experience. Automatic backup/sync, non-network work, short interruptible transfers, and persistent work whose purpose is merely to keep a process alive should not use UIDT to gain higher priority. Play's Device and Network Abuse and FGS rules remain separate; UIDT does not exempt downloads of executable code from outside Play or other policy restrictions.

### Choose an API and implementation checks

| Work characteristics | Prefer | Boundary |
| --- | --- | --- |
| Deferrable, short, interruptible, or automatically initiated sync | [WorkManager](https://developer.android.com/develop/background-work/background-tasks/persistent) | Better suited to constraints, retries, and scheduling that persists across restarts; consider expedited work only when prompt execution is needed. Long-running workers remain subject to FGS and system limits. |
| Long network upload/download explicitly started by the user, with visible progress required and harmful interruption | [UIDT `JobScheduler` job](https://developer.android.com/develop/background-work/background-tasks/uidt) | Android 14/API 34+; the app must be visible or satisfy an allowed background-launch condition when scheduling. That condition is not the same as an FGS background-start exemption. |
| Short, critical work expected to finish in about three minutes, when other scheduling APIs do not fit | FGS `shortService` or a suitable specific API | Android service-type/start rules and Play FGS declaration, user-benefit, stoppability, and review requirements must all be met separately; a visible notification alone is not sufficient. |
| A dedicated device or use-case API exists | Specific API | Prefer a purpose-built API with better system integration, such as a Companion Device route for local-device transfer; do not choose a generic background API solely because data is moving. |

Key UIDT implementation checks:

- Register a `JobService` protected by `android.permission.BIND_JOB_SERVICE`; declare `android.permission.RUN_USER_INITIATED_JOBS`; and call API-34 `setUserInitiated(true)` when building `JobInfo`. Handle `RESULT_FAILURE`, including when foreground/allowed scheduling conditions are not met.
- Provide the most accurate upload/download byte estimate possible with `setEstimatedNetworkBytes()`, and set network, charging, battery, and storage constraints as needed. Update estimates when they become known or change. Constraints help select an appropriate execution window, but system-health limits can still stop a job.
- Run the transfer asynchronously from `onStartJob()`, keep the user informed through `JobService.setNotification()`, and call `jobFinished()` promptly after either success or failure. Implement `onStopJob()` for system stops and recoverable state. Do not use `getStopReason()` for critical business logic; it is primarily for diagnostics and logging.
- A Task Manager stop immediately kills the entire app process, does not call `onStopJob()`, and prevents that user-visible job from being rescheduled. Provide appropriate stop/resume controls in the notification and persist resumable transfer checkpoints/state so a later app launch can safely restore progress.
- As of the UIDT guide's October 16, 2026 update, no Jetpack library supports UIDT. For API levels below 34, select a compatible alternative. If falling back to WorkManager's foreground-service implementation, Android FGS start rules and Play policy declaration still apply.

Google Maps' official case study reports a greater-than-10% improvement in offline-download failure rate after migrating from FGS to UIDT. This is one product's retrospective experiment, not a guaranteed result for every app and not Play approval of a particular use case.

The recursive link graph section 4.69 (snapshot: `../google-play-policy-link-graph-en.md#469-uidt-android-implementation-guide-api-choices-and-play-policy-boundaries`, not imported in this repository) and section 4.70 (snapshot: `../google-play-policy-link-graph-en.md#470-background-data-transfer-work-and-fcm-guidance`, not imported in this repository) records the implementation entry points, API references, and descendant review. This pass checked **21 relevant link occurrences** in the Android UIDT guide: 20 external occurrences deduplicated to 15 direct targets, plus one same-page allowed-condition anchor. It also checked 25 body-link occurrences in the data-transfer options page (7 same-page anchors, 18 external occurrences, 14 unique external targets) and 12 body-link occurrences across 7 unique targets in the linked FCM article. The old WorkManager and background-activity entries are recorded with their redirects and current destinations. WorkManager retries/constraints, Doze testing, notification handling, and the FCM v1/v2 migration note are summarized in section 4.70. Large API references, general navigation, and deeper example descendants remain incomplete; Android/FCM implementation advice is not Play-policy approval.

## `FLAG_SECURE`

Apps must respect other apps' `FLAG_SECURE` declarations for sensitive UI and must not provide workarounds to capture protected content. An Accessibility Tool may use the stated exception only if it does not transmit, save, or cache protected content outside the device. The Android API reference is [WindowManager.LayoutParams](https://developer.android.com/reference/android/view/WindowManager.LayoutParams); the full rule and exception are in the Play policy above.

## On-device Android containers and `REQUIRE_SECURE_ENV`

An on-device Android container may load third-party APKs into its own app space and intercept or proxy APIs so that they appear to run in a normal Android environment. An app may declare `REQUIRE_SECURE_ENV` in its manifest to signal that it should not run inside such a container. The flag does not technically block loading; Play policy requires container apps distributed on Play to inspect the target manifest, not load apps with the flag, not proxy their calls, and not bypass the flag by loading an older version.

The Help FAQ clarifies that enterprise apps creating a separate work profile and requiring device-admin permissions are not treated as containers under this definition. Whether to declare the flag is up to the app developer's security and privacy needs. For container implementation, see [Limit loading in on-device Android containers](https://developer.android.com/training/basics/intents/limit-play-loading); this is technical guidance, not a substitute for Play policy.

The Android guide (last updated March 5, 2026) shows the flag under `<application>`:

```xml
<application>
    <property android:name="REQUIRE_SECURE_ENV" android:value="1" />
</application>
```

The use-case guide explicitly says the flag can be used regardless of the Android version on which the app runs. The generic [Manifest `<property>` reference](https://developer.android.com/guide/topics/manifest/property-element) labels this general element as introduced in API 31 and distinguishes an ordinary `android:value` from a resource ID in `android:resource`; it says the two should not both be set on one `<property>`. These statements address different layers. Do not turn the generic API-level label into a new Play minimum-version requirement for this flag, or describe the flag as an operating-system-enforced container block. It is a declaration by the app publisher that container operators must inspect and respect under Play policy.

This review followed the guide's direct targets and the relevant Manifest-reference descendants. See recursive graph section 4.84 (snapshot: `../google-play-policy-link-graph-en.md#484-requiresecureenv-android-container-guide-and-manifest-property-descendants`, not imported in this repository) for targets, link counts, and the inaccessible `WindowProperties` reference.

## Battery-optimization exemption: policy and implementation boundary

Play prohibits apps that are not eligible for allowlisting from bypassing system power management. The Android Doze guide further says apps on Android 6.0+ must not directly request to ignore battery optimizations when their core function would not be adversely affected. “Background work is important” alone does not establish eligibility. First check whether FCM `RemoteNotification`, deferrable/resumable work, or a purpose-built API can satisfy the core scenario. Only then document a real technical dependency that prevents FCM use or concrete damage to the core function from Doze/App Standby. Safety apps, core task-automation apps, and companion apps maintaining a persistent connection to provide internet access to a peripheral are listed as acceptable categories; periodic sync, standard Bluetooth-headphone use, and messaging scenarios that can use FCM are listed as not acceptable. These categories are not pre-approval of an individual app; see recursive graph section 4.71 for the full matrix and `Settings`/`PowerManager` explanation.

`ACTION_IGNORE_BATTERY_OPTIMIZATION_SETTINGS` opens system settings. `ACTION_REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` directly asks to add the app to the power allowlist and requires the corresponding manifest permission. `isIgnoringBatteryOptimizations()` only checks system allowlist state; it does not prove Play eligibility. An FGS is not a general way to keep a process alive or avoid idle classification.

On October 23, 2026, retried the Doze page's wake-lock and FCM links. The relevant [`PowerManager.WakeLock`](https://developer.android.com/reference/android/os/PowerManager.WakeLock) acquire/release guidance and the [AndroidConfigV2 migration guide](https://firebase.google.com/docs/cloud-messaging/send/v2-api) are now open; the latter is labeled Preview/Pre-GA. Its 20-second notification callback and 25% background-suppression threshold may change before GA and are not stable Play requirements. The legacy payload link returned 404; an official Firebase documentation search separately surfaced the [message-type guide](https://firebase.google.com/docs/cloud-messaging/customize-messages/set-message-type), with no redirect verified. See recursive link graph section 4.71 (snapshot: `../google-play-policy-link-graph-en.md#471-doze-and-app-standby-exemptions-use-case-matrix-and-play-boundary`, not imported in this repository) for the parent/child links and remaining cache/sign-in limits. FCM implementation choices do not change User Data or Data safety obligations for personal/sensitive data.

## Direct body links and audit status

The table deduplicates destination pages; the source ledger retains repeated link occurrences. Generic Help footer controls, survey widgets, and image assets are not policy obligations. Where a short-link target could not be recovered, it is marked unresolved.

| Direct target | Relationship and audit status |
| --- | --- |
| [Core App Quality guidelines](https://developer.android.com/docs/quality-guidelines/core-app-quality) | Quality/system-optimization guide referenced by Play. On October 23, 2026, the privacy/permission subset's eight body anchors/seven targets was checked, then the Common intents → contact-selection and Security checklist → storage/logging branches were followed. The full test catalog and Android API/example descendants remain untraversed; see the app quality topic [App quality and form-factor guidelines](../app-quality-and-form-factor-guidelines/app-quality-and-form-factor-guidelines.en-US.md). |
| [App Security Improvement Program](https://developer.android.com/privacy-and-security/googleplay-asi) | Android security-remediation program; already has a separate summary. Historical vulnerability-campaign dates are not new current Play deadlines. |
| [Doze and App Standby / system power management](https://developer.android.com/training/monitoring-device-state/doze-standby.html) and [current no-`.html` route](https://developer.android.com/training/monitoring-device-state/doze-standby) | Android guidance says Doze suspends network access and defers jobs; the current page (updated October 22, 2026) adds FCM AndroidConfigV2 message-type guidance, Doze/App Standby testing, and states that ineligible apps must not directly request to ignore battery optimization. It reinforces the Play rule above against ineligible power-management workarounds. See recursive graph section 4.71 (snapshot: `../google-play-policy-link-graph-en.md#471-doze-and-app-standby-exemptions-use-case-matrix-and-play-boundary`, not imported in this repository) for exemption cases, FCM alternatives, Intent/API details, and direct-child audits. Deeper technical descendants remain partial. |
| [Android 14 behavior changes](https://developer.android.com/about/versions/14/behavior-changes-14) | Android-version guidance related to `FULL_SCREEN_INTENT` and platform behavior; opened as a technical reference. This topic does not recast platform compatibility details as additional Play rules. |
| [Android Application Sandbox](https://source.android.com/docs/security/app-sandbox) ([Simplified Chinese](https://source.android.com/docs/security/app-sandbox?hl=zh-cn)) | Reopened both language bodies on October 24, 2026; the AOSP page says it was updated September 30. It explains per-app UIDs, kernel isolation, and defense in depth such as SELinux/seccomp. The corresponding explicit Play duty is not to circumvent sandbox protections to derive activity or identity from other apps. The body has 10 link occurrences to nine unique targets; file/media/permission descendants were triaged by policy relevance. Android storage APIs are implementation context and do not themselves create Play eligibility or additional policy duties. See recursive link graph §4.141 (snapshot: `../google-play-policy-link-graph-en.md#4141-device-and-network-abuse-android-application-sandbox-file-sharing-descendants-october-24-2026`, not imported in this repository). |
| [`WindowManager.LayoutParams`](https://developer.android.com/reference/android/view/WindowManager.LayoutParams) | `FLAG_SECURE` API reference. This large API page was opened for the cited symbol; unrelated members were not expanded. |
| [Limit loading in on-device Android containers](https://developer.android.com/training/basics/intents/limit-play-loading) | The Android guide, updated March 5, 2026, specifies `REQUIRE_SECURE_ENV` under `<application>` and says it can be used for any Android app version. All four policy/manifest body targets were opened. Its `<property>` reference led to 21 link occurrences and 11 normalized targets (including a self-link); `WindowProperties` was inaccessible. See recursive graph section 4.84 (snapshot: `../google-play-policy-link-graph-en.md#484-requiresecureenv-android-container-guide-and-manifest-property-descendants`, not imported in this repository). |
| [Manifest `<property>` element](https://developer.android.com/guide/topics/manifest/property-element) and [`<application>` element](https://developer.android.com/guide/topics/manifest/application-element) | Generic Android references explain the property element and its parent. The use-case-specific guide names `<application>` for this Play flag. The generic API 31 label and the guide's “any Android version” statement are recorded together; neither makes this a technical loading block. |
| [Other manifest component references: `<activity>`](https://developer.android.com/guide/topics/manifest/activity-element), [`<activity-alias>`](https://developer.android.com/guide/topics/manifest/activity-alias-element), [`<provider>`](https://developer.android.com/guide/topics/manifest/provider-element), [`<receiver>`](https://developer.android.com/guide/topics/manifest/receiver-element), and [`<service>`](https://developer.android.com/guide/topics/manifest/service-element) | The generic `<property>` syntax page lists these as components that can contain property children; they are not the use-case guide's specified placement for `REQUIRE_SECURE_ENV`. The relevant manifest entries were opened; their generic component/API descendants were not traversed. |
| [User-initiated data transfer](https://developer.android.com/develop/background-work/background-tasks/uidt) | The page says it was updated October 16, 2026. Its 21 relevant link occurrences comprise 20 external occurrences deduplicated to 15 targets, plus one same-page allowed-condition anchor. See recursive graph section 4.69 (snapshot: `../google-play-policy-link-graph-en.md#469-uidt-android-implementation-guide-api-choices-and-play-policy-boundaries`, not imported in this repository) and section 4.70 (snapshot: `../google-play-policy-link-graph-en.md#470-background-data-transfer-work-and-fcm-guidance`, not imported in this repository) for target roles and audit boundaries. Large JobScheduler/JobService API references were checked only for relevant methods; non-policy technical descendants remain partial. |
| [Foreground Services policy](https://support.google.com/googleplay/android-developer/answer/13392821?hl=en) | Parallel Play Help article for the same FGS section; it has a separate bilingual topic and full audit. Reopening this link from the consolidated policy timed out in this pass. |
| [`Manifest.permission`](https://developer.android.com/reference/android/Manifest.permission) and [Foreground service types are required](https://developer.android.com/about/versions/14/changes/fgs-types-required) | Android references for FGS permission constants and Android 14 service-type declarations. The large API catalog and version-specific examples were checked selectively; other technical descendants remain partial. |
| [Play Asset Delivery](https://developer.android.com/guide/playcore/asset-delivery) | Technical scope of the narrow PAD `dataSync` exception; do not extend it to ordinary sync/downloads. The overview, Java/native/Unity integrations, and direct children are in the bilingual PAD topic [Play Asset Delivery](../play-asset-delivery/play-asset-delivery.en-US.md) and recursive graph §4.137 (snapshot: `../google-play-policy-link-graph-en.md#4137-play-asset-delivery-policy-boundary-implementation-guides-and-direct-children-october-24-2026`, not imported in this repository); API grandchildren remain partial. |
| [AccessibilityService policy](https://support.google.com/googleplay/android-developer/answer/10964491?hl=en) | Relevant to the `FLAG_SECURE` exception; already has a separate full audit. Accessibility tools still may not transmit, save, or cache protected content outside the device. |
| [Android security features](https://source.android.com/docs/security/features) | Android security architecture background; opened and classified as technical context, not an independent Play approval or exemption. |
| [On-device Android container apps and `REQUIRE_SECURE_ENV`](https://support.google.com/googleplay/android-developer/answer/13609005?hl=en) | Play FAQ opened in full: container definition, flag purpose, enterprise work-profile exclusion, lack of technical blocking, and operator duty to inspect/respect the flag. Its 32-item Help sidebar is outside this policy-body closure. |
| [Play Console FGS declaration short link](https://goo.gle/play-permission-decl-form) → [Permissions declaration Help answer/9214102](https://support.google.com/googleplay/android-developer/answer/9214102?hl=en) | The current consolidated policy makes FGS declaration a Console step for Android 14+ target apps; this short link routes to general permissions-declaration Help. Verify FGS-specific fields and eligibility in the app’s actual Console flow. See the FGS topic ([Foreground services and geofencing migration](../foreground-services-and-geofencing/foreground-services-and-geofencing.en-US.md)). Review status: the short link returned Internal Error, but exposed the canonical destination; `answer/9214102` was opened separately. The account-side form was not read and no fields were inferred. |

## Related policy navigation (Help sidebar)

- [User Data](../user-data/user-data.en-US.md) and [Sensitive permissions](../sensitive-permissions/sensitive-permissions.en-US.md): data purpose, disclosure/consent, and restricted-permission boundaries.
- [Deceptive Behavior](../deceptive-behavior/deceptive-behavior.en-US.md) and [Misrepresentation](../misrepresentation/misrepresentation.en-US.md): coordinated deception, identity/function misrepresentation, and related device-abuse risks.
- [Target API requirements](../target-api/target-api-level.en-US.md): Android compatibility and Play distribution; a parallel policy topic, not the same as device/network abuse.
- [Permissions policy preview](https://support.google.com/googleplay/android-developer/answer/16909972?hl=en): preview of future contacts/location requirements; distinguish its dates from current consolidated policy text.

## Cross-checks

| Scenario | Check separately |
| --- | --- |
| Third-party SDK downloads/executes code | Device and Network Abuse, SDK requirements ([Google Play third-party SDK requirements and safe integration](../sdk-requirements/sdk-requirements.en-US.md)), Malware/MUwS. The developer cannot transfer responsibility to the SDK vendor merely because a downloader is bundled. |
| Long background tasks or location | Android FGS start/type rules, Play FGS declaration, and [background-location policy](../background-location/background-location.en-US.md). Technical eligibility does not guarantee Play approval. |
| Upload/download after a user action | UIDT user trigger, network-transfer purpose, and duration limits; this does not make automatic backup/sync automatically eligible. |
| Screen capture, recording, or containers/multi-instance apps | `FLAG_SECURE` and `REQUIRE_SECURE_ENV` protect different things: sensitive UI content versus operation inside containers that may lack full Android security features. |

This topic is a bilingual paraphrase and destination map, not a verbatim copy. General Android documents and code samples change over time; check the current official policy and account-specific Play Console form when preparing a review.

<!-- kb-audit-start -->
<details>
<summary>📋 View source snapshot, import batch notes & additional metadata (Click to expand)</summary>

> **Import note (Google batch 4).** The body is the paraphrased summary from the already separated 2026-10-24 Google Play knowledge-base snapshot (`play.device-network-abuse`, reviewed 2026-10-24). It is not a verbatim copy of an official page. The English official source is the source of truth. `snapshot_checked_at` records the review date from the imported snapshot; `kb_checked_at` is the repository update / Hub updated date, not a full live reread; this import did not re-open the live official pages. Phrases such as “this knowledge base,” “this library,” and “local topic” describe coverage inside that snapshot, not the set of pages imported into this repository. Relative snapshot links to topics, link graphs, ledgers, or CSVs that are not in this repository are kept as text mentions. Relative links that target the Google batch 1–3 topics or these twelve batch 4 topics point at the hub files. The Device and Network Abuse article recorded in the snapshot is the English Help page. The snapshot does not record a checked Chinese official Device and Network Abuse Help page. The Chinese hub text is the snapshot’s editorial paraphrase, not Google’s published Chinese page text. The exception is the Android Application Sandbox: on 2026-10-24 the snapshot reopened both the English and Simplified Chinese AOSP bodies, and the page says it was updated 2026-09-30. That AOSP page is implementation context and does not itself create Play eligibility. Current device and network abuse rules stay separate from later dates. Geofencing as a foreground-service use case has a separate upcoming change effective 2027-01-27. That change belongs to the snapshot’s foreground-services topic, not to the current text of this policy. That foreground-services topic is not imported in this repository. The permissions-policy preview linked at the bottom is a future contacts/location preview, and its dates must stay distinct from the current consolidated policy. This page does not restate that preview’s effective date. The imported sensitive-permissions and deceptive-behavior topics record the preview as effective 2027-01-27. The FCM `AndroidConfigV2` migration guide is labeled Preview/Pre-GA. Its 20-second notification callback and 25% background-suppression threshold may change before GA and are not stable Play requirements. The legacy payload link returned 404, and the snapshot does not record that as a verified redirect. Those access limits are not a Play policy change. The `REQUIRE_SECURE_ENV` use-case guide, labeled 2026-03-05, says the flag can be used on any Android version. The API 31 label on the generic Manifest `<property>` reference is not a new Play minimum for this flag. The flag does not technically block loading. Device and network abuse, foreground-service use-case limits, and the sandbox rule are `normative`. Doze, UIDT, foreground-service types, JobScheduler, and the container-loading guide are Android implementation notes. A manifest declaration or a technical condition is not Play approval.

**Additional snapshot & sub-source metadata:**

- `snapshot_id`: play.device-network-abuse
- `snapshot_package`: GooglePlay-KnowledgeBase-2026-10-24-review.zip

> **Date-track note.** `snapshot_checked_at` is the imported snapshot review date `2026-10-24`; `kb_checked_at` is the repository update / Hub updated date, not a full live reread; this page has no `live_checked_at` because this import did not reopen the live official pages.

</details>
<!-- kb-audit-end -->
