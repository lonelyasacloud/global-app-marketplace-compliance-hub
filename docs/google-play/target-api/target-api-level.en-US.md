---
id: google-play.target-api-level
platform: google-play
language: en-US
authority: normative
status: current
kb_checked_at: 2026-12-09
snapshot_checked_at: 2026-10-24
review_due: 2027-03-09
regions: [global]
topics: [target-api, target-sdk, android-migration, release-deadline]
source_url: https://support.google.com/googleplay/android-developer/answer/11926878?hl=en
source_url_en: https://developer.android.com/blog/posts/google-play-adaptive-quality-standards
source_url_zh: https://support.google.com/googleplay/android-developer/answer/11926878?hl=zh-Hans
coverage_status: detailed-summary
risk: medium
owner: platform-google
---

# Google Play target API requirements and Android migration

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](target-api-level.zh-CN.md) · 📍 **Navigate:** [Google Play Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `normative` (Official normative rule) · **Status:** `current` · **Hub updated:** `2026-12-09` · **Snapshot checked:** `2026-10-24` · **Review due:** `2027-03-09` · **Official source:** [Primary Source](https://support.google.com/googleplay/android-developer/answer/11926878?hl=en) · [English Official](https://developer.android.com/blog/posts/google-play-adaptive-quality-standards) · [Simplified Chinese](https://support.google.com/googleplay/android-developer/answer/11926878?hl=zh-Hans)
> This page is imported from a historical snapshot; **Hub updated** does not mean the full live official page was reread. Re-verify the live official source before making a release decision.
<!-- kb-alert-end -->

**Reviewed October 24, 2026.** Google Play uses target API requirements to move new apps and updates to recent Android versions. The rule has two distinct outcomes: a new app or update may be blocked from submission, while an existing app may become unavailable to new users on newer Android devices. Thresholds vary by form factor, so do not reduce the rule to a single “API 36” requirement.

**Bilingual source recheck (October 24, 2026):** Reopened the current Target API Help and opened the Google Play Shorts guide through its trailing link. The API thresholds, existing-app discoverability rule, and November 1, 2026 extension endpoint showed no substantive change. The `?hl=zh-CN` Play Help view remains inaccessible, so the Chinese Play-rule summary is still based on the readable English body. The English and Simplified Chinese Android migration-guide views remain aligned; their footers show October 16 and “Last updated (UTC): October 17,” with no corresponding policy-content difference. The Target API Help navigation is explicitly numbered 1–30, including Help Center home and the current article; item 30 is [Version codes](../app-version-codes-and-apk-distribution/app-version-codes-and-apk-distribution.en-US.md). A separate unnumbered Shorts guide link follows the numbered list. That Shorts page was opened and is summarized in the [Google Play Shorts](../google-play-shorts-creative-guidelines/google-play-shorts-creative-guidelines.en-US.md) topic; it is feature-specific creative/review guidance, not a Target API requirement. The extension form remains available only to impacted noncompliant apps through their Console warning/issue notice; verify access in the account.

## Current requirements

### Submission requirements for new apps and updates

Starting **August 31, 2026**, new apps and updates must meet the following target API levels to be submitted. Use Google's current date table for the latest requirements.

| App type | Required target API | Effective date |
| --- | ---: | --- |
| Phones, tablets, and Android Auto | Android 16 / API 36 or higher | August 31, 2026 |
| Wear OS | Android 15 / API 35 or higher | August 31, 2026 |
| Android Automotive OS | Android 15 / API 35 or higher | August 31, 2026 |
| Android TV | Android 14 / API 34 or higher | August 31, 2025 |
| Android XR | Android 14 / API 34 or higher | August 31, 2026 |

### Discoverability requirements for existing apps

This is a separate rule. An existing app below its target threshold is not available to new users on Android versions higher than the app's target API. Existing users are not thereby prevented from using, rediscovering, or reinstalling the app, subject to the Android versions the app supports.

| App type | Minimum target API for existing apps | Effect below the threshold |
| --- | ---: | --- |
| Phones, tablets, and Android Auto | Android 15 / API 35 | Not discoverable to new users on devices running a newer Android version than the app target |
| Wear OS | Android 14 / API 34 | Same |
| Android TV | Android 13 / API 33 | Same |
| Android XR | Android 14 / API 34 | Same |
| Android Automotive OS | Android 12L / API 32 | Same |

New users whose device OS is at or below the app's target API may still see an outdated app. When a user follows a Play Store deep link from a newer device, Google Play may say the app was built for an older Android version and cannot be installed on that device.

## Extensions, eligibility, and leaving distribution

- An impacted, noncompliant app could previously request continued broad distribution through **November 1, 2026** (**as of the 2026-12-06 live check, that extension endpoint has passed**). Google says only apps that are not compliant receive a Play Console warning/notification; the form is linked from the relevant warning or issue details on the Policy status page. It is not a public form available to every developer.
- Public Help pages cannot confirm whether a particular account or package received the form, qualifies, or was approved. Check the app's Play Console notification and Policy status page.
- Existing users are not affected by the restriction: Google says they can still discover, reinstall, and use the app on Android versions it supports.
- If the app should no longer be offered to new users, it can be unpublished in Console. Existing users can continue to use it and receive updates; new users will not find or download it on Google Play. The Console workflow and account status require sign-in.
- The stated exception is for **permanently private apps restricted to users in a specific organization and intended only for internal distribution**. Calling an app an “enterprise app” or requiring sign-in does not by itself establish eligibility.

## Target API versus minimum OS version

`targetSdkVersion` (configured in Gradle or the manifest) declares which Android behavior rules the app is prepared to follow. It differs from `minSdkVersion`: raising the target does not by itself prevent the app from running on older Android releases; actual minimum compatibility is determined by `minSdkVersion` and related configuration. Check the final build artifact and merged manifest, not only the source tree, to verify what is submitted to Play.

### Separate Google Play compatibility release gate: 16 KB memory pages

This is a release requirement separate from the API 36 date matrix: apps distributed on Google Play and targeting Android 15 / API 35 or higher must support 16 KB memory pages on 64-bit devices. Starting **February 1, 2027**, updates that do not support 16 KB pages cannot be released. Android 16's 4 KB compatibility mode is a device-side compatibility/testing aid, not a long-term substitute for this Play release requirement.

Google says apps using only Java/Kotlin (including all libraries and SDKs) already support 16 KB. If the app, a third-party SDK, or an app builder includes native `.so` libraries, check and update each one. Verify ZIP/ELF alignment in the AAB and Play-generated package, then test in a 16 KB environment. Google recommends AGP 8.5.1+, NDK r28+, and compatible prebuilt dependencies. See [Support 16 KB page sizes](https://developer.android.com/guide/practices/page-sizes). This is an independent Play compatibility gate with its own deadline; it is not the same as meeting the API 36 target requirement.

### Direct tools and engine guidance for 16 KB migration

These are implementation/testing references; they do not change Play's February 1, 2027 release gate. The Android guidance emphasizes checking **every native library and ABI in the final package**, not only source code or a vendor's general compatibility claim:

- **Packaging and ELF alignment:** For uncompressed `.so` files, Google recommends AGP 8.5.1+. It warns that builds using AGP 8.3–8.5 may appear to work locally while the APK generated by `bundletool` for Play may remain ZIP-unaligned and fail to install. NDK r28+ uses 16 KB ELF alignment by default; NDK r27 and earlier need linker flags from the guide. Each prebuilt `.so` must also be replaced with a compatible build or rebuilt; check vendor SDKs per ABI. Compressed `.so` files are an older-AGP fallback, but increase installed size and can raise install-failure risk on low-storage devices.
- **Verification:** Test with an Android 15 SDK or newer emulator/device. On the AAB, run `bundletool dump config --bundle=<app.aab> | grep alignment` and confirm `PAGE_ALIGNMENT_16K`; then check the final APK with `zipalign -c -P 16 -v 4 app.apk`. Inspect every 64-bit native library and every ELF `LOAD` segment rather than relying only on the bundle setting or one library. Search code for hard-coded 4096 or fixed page-size assumptions; use `sysconf(_SC_PAGESIZE)` or `getpagesize()` for the runtime size. Play Console's App Bundle Explorer is another compatibility signal, not a replacement for runtime testing in a 16 KB environment.
- **RELRO and runtime crashes:** A `.so` built with NDK r27 or lower can segfault at runtime if its RELRO segment is not compatible with 16 KB pages. Google recommends inspecting `GNU_RELRO` with `llvm-readelf -Wl`. When RELRO shares a `LOAD` segment with subsequent writable data, check `(VirtAddr + MemSz) % 0x4000 == 0`. When RELRO occupies its own `LOAD` segment, also consider the boundary of the next writable segment; do not apply the same modulo result mechanically. ELF inspection supplements runtime testing.
- **Game engines:** The Android Developers [Unity guide](https://developer.android.com/games/engines/unity/unity-on-android), updated February 26, 2026, lists Unity 2021, 2022, and Unity 6 support. The [Unity 6000.0 Android manual](https://docs.unity3d.com/6000.0/Documentation/Manual/android-requirements-and-compatibility.html) recommends 6000.0.38f1 or later, updating native plugins, and checking Unity Editor build warnings for unaligned `.so` files. Unity's official platform post lists older LTS patch versions subject to support-channel/version updates; recheck current Unity release notes before using them. The Android Developers [Unreal on Android](https://developer.android.com/games/engines/unreal/unreal-on-android) page, updated October 7, 2026, says Unreal 5.6+ supports 16 KB. Its linked Epic 5.6 release notes timed out in this fetch, so no further claim is inferred from them.
- **Build upgrades:** The [Android Gradle Plugin Upgrade Assistant](https://developer.android.com/build/agp-upgrade-assistant) can help upgrade AGP and compatible Gradle/third-party plugins. Back up first, review required and recommended steps, then sync, build, and test. It helps with the toolchain upgrade; it does not verify 16 KB compatibility of the AAB/APK.
- **Related references and script limits:** The [NDK prebuilt-libraries guide](https://developer.android.com/ndk/guides/prebuilts) explains selecting prebuilt libraries by ABI. The [zipalign documentation](https://developer.android.com/tools/zipalign) explains `-P 16` and APK-signing order. The Android guide's `check_elf_alignment.sh` link was not readable in Code Search, but its source was opened in the [current AOSP Gitiles branch](https://android.googlesource.com/platform/system/extras/+/refs/heads/main/tools/check_elf_alignment.sh). The current implementation uses `head -1` to take only the first `LOAD` alignment value for each ELF, so an `ALIGNED` result alone does not prove that every other `LOAD` segment meets the requirement; inspect each `objdump -p` line as Google's guide directs. The script's Build Tools `35.0.0-rc3` install hint may be stale; the current Android guide requires Build Tools 35.0.0 or higher. The source may change, so follow the current Android guide.

For custom memory allocators (not Android's standard `scudo` allocator), adjust release thresholds to the runtime page size, fill existing pages densely, align pools to page-size multiples, and release large cached pages promptly. See the Android 16 KB guide for details. Ordinary Java/Kotlin apps do not need to copy these native allocator optimizations, though regression testing in a 16 KB environment is still useful.

## August 2027 Official Blog Preview: Target API 37 (Android 17)

The [Android Developers official blog preview for adaptive app quality](https://developer.android.com/blog/posts/google-play-adaptive-quality-standards) states that new and updated apps must target **API 37 (Android 17)** from **August 2027**. This remains an official blog preview and should be tracked separately from the formal [Google Play Policy Deadlines table](https://support.google.com/googleplay/android-developer/table/12921780?hl=en); only the month is published, so no exact-day countdown should be generated.

Engineering plans should also test Android 17 orientation and resizability restrictions on large screens and preserve state through fold/unfold transitions. The General Apps April 2027 Tier 3 and `2 + 3` foldable-screenshot cards are separate calendar items and cannot be satisfied by reaching API 37 alone.

## Android 16 behavior-change register (official pages updated October 16, 2026)

Raising the target API enables some platform behavior changes tied to `targetSdkVersion`; other changes affect every app running on Android 16. The sections below keep those groups separate. Most entries are platform compatibility and implementation matters; the Android 16 behavior lists do not themselves add Play obligations, but 16 KB page support has a separate Play release gate (see above). For health, photo, or network permissions, also check Play permission, privacy, and Data safety requirements. The migration guide recommends starting at least three months early and reviewing each major-version change.

### Changes for apps targeting API 36 or higher

| Area | Change and migration check |
| --- | --- |
| System UI and edge-to-edge | On Android 16, API 36 apps can no longer opt out of edge-to-edge; the opt-out still works on Android 15. Check status/navigation bars, cutouts, keyboard insets, and tappable areas. See [Compose window insets](https://developer.android.com/develop/ui/compose/system/insets) and [Views edge-to-edge](https://developer.android.com/develop/ui/views/layout/edge-to-edge). |
| Back navigation and fonts | Predictive Back animations are enabled by default; `onBackPressed` is no longer called and `KEYCODE_BACK` is no longer dispatched. Migrate to supported APIs and treat opt-out as temporary. `elegantTextHeight` is ignored at target API 36; check text layouts for Arabic, Lao, Myanmar, Tamil, and other listed scripts. See the [Predictive Back migration guide](https://developer.android.com/guide/navigation/custom-back/predictive-back-gesture). |
| Large-screen adaptation | On large displays with smallest width of at least 600dp, orientation, resizability, and aspect-ratio restrictions are ignored in full-screen and multi-window modes. Exceptions include games, users explicitly selecting the old behavior in system settings, and screens below `sw600dp`. Test folding, rotation, multi-window, and state preservation. The compatibility opt-out is temporary and does not continue at API 37. See [Adaptive Apps](https://developer.android.com/adaptive-apps). |
| Fixed-rate work | If `scheduleAtFixedRate` misses multiple executions due to process lifecycle limits, at most one missed execution runs immediately when the app returns. Check timer/synchronization logic that assumes all missed executions are replayed. |
| Health permissions | For relevant APIs in API 36-targeting apps, `BODY_SENSORS` / `BODY_SENSORS_BACKGROUND` are replaced by granular `android.permission.health` permissions such as `READ_HEART_RATE` and `READ_HEALTH_DATA_IN_BACKGROUND`. Mobile apps also need an Activity to display the privacy policy and an adequate permission rationale. Reconcile this with the [Health Connect guide](https://developer.android.com/health-and-fitness/health-connect) and Play health-data declarations. |
| Local network privacy | Android 16 describes a staged, developer opt-in protection test; this is not an API 36 Play declaration deadline. Protected local TCP/UDP, multicast/broadcast, and `.local` discovery traffic may require Nearby devices permission. Test casting/device discovery under denial and revocation, and follow the platform's later permission design. |
| Photo and video selection | On Android 16, the system photo picker preselects app-owned media when an app targeting SDK 36+ requests photo/video access. Users can deselect those items, which revokes access. Do not treat preselection as permanent authorization; handle the actual URI grant. |
| Bluetooth and security | The page adds bond-loss/encryption-change broadcasts and a public API to remove a bond for an associated device; OEM broadcast behavior may vary, so retain fallback handling. `MediaStore#getVersion()` becomes unique per app and must not be used to infer device data. Safer Intents strict matching is an explicit opt-in in API 36. Mali GPU IOCTL filtering is specific to certain Pixel/Mali devices and is not a general Play review rule. |

### Changes affecting all apps running on Android 16

| Area | Change and migration check |
| --- | --- |
| Background job quotas | JobScheduler quotas depend on standby bucket, whether a job started while the app was foregrounded, and concurrent foreground services. WorkManager, JobScheduler, and DownloadManager can be affected. Inspect stop reasons; assess [User-Initiated Data Transfer jobs](https://developer.android.com/develop/background-work/background-tasks/uidt) for user-initiated transfers instead of using a generic foreground service to bypass quotas. Google also recommends `getPendingJobReasonsHistory` for diagnosis. |
| Job lifecycle | Abandoned jobs that lose a strong `JobParameters` reference can receive `STOP_REASON_TIMEOUT_ABANDONED`; frequent occurrences may reduce scheduling frequency. WorkManager, AsyncTask, and DownloadManager manage their job lifecycle and are not affected by this specific issue. `setImportantWhileForeground()` is ineffective and `isImportantWhileForeground()` returns `false`. |
| Broadcast order and ART | Broadcast priority is no longer globally ordered across processes and is constrained within system-defined bounds; use explicit coordination for cross-process work. Avoid non-SDK/ART internals because ART modules can also update through Google Play system updates on older Android versions. See [non-SDK interface restrictions](https://developer.android.com/guide/app-compatibility/restrictions-non-sdk-interfaces). |
| 16 KB memory pages (platform behavior) | Android 16 offers compatibility mode and a prompt for some 4 KB-aligned apps; this only describes device-side compatibility. A separate Google Play release gate blocks updates from February 1, 2027 for apps targeting API 35+ that do not support 16 KB pages. See the section above and the [official guide](https://developer.android.com/guide/practices/page-sizes). |
| Accessibility and navigation | `announceForAccessibility` / `TYPE_ANNOUNCEMENT` are deprecated. Choose pane titles, Live Regions, or error semantics according to the UI change. For apps already migrated to Predictive Back, long-pressing Back in three-button navigation can preview the transition. |
| Icons and projected displays | Beginning with Android 16 QPR 2, the system can theme app icons that lack a monochrome layer. Virtual device owners can override orientation/aspect-ratio/resizability on managed virtual devices; test projected use on car displays and Chromebooks. |
| Intent and pairing privacy | Intent redirection protections are hardened by default; disable them only for a confirmed legitimate compatibility need. Companion-device pairing no longer directly notifies an app of discovery timeout: the system first shows a user dialog, then sends `RESULT_USER_REJECTED` after dismissal. |
| Bluetooth bond loss | If reconnection authentication fails, the system disconnects the link, retains local bond information, and prompts the user to pair again. Use this alongside the target-specific broadcast changes, accounting for OEM variation. |

These two checklists do not replace the migration chain. Review every Android major version between the app's current target and API 36, plus the SDKs/APIs the app actually uses. Cross-check permission changes against [Sensitive permissions](../sensitive-permissions/sensitive-permissions.en-US.md), Health apps and Health Connect ([Health apps, health data, and Health Connect](../health-apps-and-health-connect/health-apps-and-health-connect.en-US.md)), [Photo/Video permissions](../photo-video-permissions/photo-video-permissions.en-US.md), [Background location](../background-location/background-location.en-US.md), and [Permissions declaration review](../permissions-declaration/permissions-declaration.en-US.md).

An API migration can also touch separate Play requirements or declarations for permissions, health data, location, photos/videos, and foreground services. Passing the target API submission check does not automatically pass sensitive-permission review, Data safety, or Console declarations. See [Sensitive permissions and APIs](../sensitive-permissions/sensitive-permissions.en-US.md), [Photo/Video permissions](../photo-video-permissions/photo-video-permissions.en-US.md), [Background location](../background-location/background-location.en-US.md), and [Permissions declaration review](../permissions-declaration/permissions-declaration.en-US.md).

## Suggested migration sequence

1. Confirm the app category, form factors, active packages and tracks in Play Console/artifacts; record current `targetSdkVersion`, `minSdkVersion`, and each applicable threshold.
2. Follow the Android migration guide through each major version between the current and target API. Do not skip directly to the API 36 page.
3. Update Android Gradle Plugin, build tools, SDKs, and libraries; check third-party SDK compatibility and permissions in the merged manifest.
4. Define test scenarios for edge-to-edge, back navigation, large/foldable screens, background work, Intent security, local network, and health/photo permission denial. Verify on Android 16 devices/emulators and supported earlier versions.
5. Reconcile Play policy forms, sensitive-permission declarations, privacy disclosures, and health/photo/location permissions with the target API changes.
6. Verify the final AAB target API, version, and all form-factor tracks before release; retain test results and Console records.

## Direct links in the official Help article bodies (October 24, 2026)

This inventory counts links inside the article bodies only. It excludes the top account notice, feedback controls, community/contact controls, illustrations, and Help Center recommendation navigation. As of October 24, the Simplified Chinese Play Help URLs (`?hl=zh-CN`) remain unreadable, so the Chinese Play-rule summary is based on the readable English articles and does not claim sentence-by-sentence Help-page parity. The Android migration guide's [Simplified Chinese view](https://developer.android.com/google/play/requirements/target-sdk?hl=zh-cn) is readable and agrees on current thresholds and the extension; its footer is dated October 17 UTC, one day after the English footer.

| Source and body anchor | Occurrences / unique targets | Destination review and relationship to this policy |
| --- | ---: | --- |
| [Target API requirements](https://support.google.com/googleplay/android-developer/answer/11926878?hl=en) → “Permanently private apps” (exception paragraph and FAQ) | 2 / 1 | The [permanently private apps article](https://support.google.com/googleplay/work/answer/9563481?hl=en) was opened. It limits the exception to apps restricted to a specific organization and intended only for internal distribution. Its direct child links—the Android Enterprise [Developer guide](https://developer.android.com/work/guide), [Publish private apps](https://support.google.com/work/android/topic/9496238?hl=en), [Distribute private apps](https://support.google.com/work/android/answer/9495634?hl=en), and [App hosting for private apps](https://support.google.com/work/android/topic/9495939?hl=en)—were opened. Distribution guidance allows up to 1,000 organizations and says a public version needs a different package name. Only work-profile, managed-configuration, dedicated-device, and SSO sections of the Developer guide were reviewed; its general Android technical descendants were not recursively exhausted. See the private-app link-status section below for publishing methods and best-practice descendants. |
| Same page → “migration guide” | 1 / 1 | The legacy Help link redirects to the [Android target SDK migration guide](https://developer.android.com/google/play/requirements/target-sdk). It provides upgrade guidance and does not change Play's dates. |
| Same page → FAQ links “unpublish your app” and “this Help Center article” | 2 / 1 | Both anchors point to the same [unpublish instructions](https://support.google.com/googleplay/android-developer/answer/9859350?hl=en). The page was opened: unpublishing prevents new users from finding/downloading the app; target-API noncompliance instead affects new users on devices newer than the app's target API. One body-link click hit Google's anti-automation page, but the canonical target had previously been opened directly. |
| Same page → “Policy status” | 1 / 1 | [Play Console Policy status](https://play.google.com/console/developers/app/policy-centre) redirects to sign-in. The FAQ says only noncompliant apps receive a notice and the extension form is available from that warning/issue detail; public pages cannot confirm package eligibility or approval. |
| [Target API Level Policy](https://support.google.com/googleplay/android-developer/answer/16561298?hl=en) → “Help Center article” | 2 / 1 | Both anchors point to the current date/form-factor requirements article above, mapping the general one-year/two-year rule to exact dates and exceptions. |
| Same page → “migration guide” | 1 / 1 | Points to the same [Android target SDK migration guide](https://developer.android.com/google/play/requirements/target-sdk). |
| Same page → “2-minute survey” | 1 / 1 | The click to the [policy feedback survey](https://google.qualtrics.com/jfe/form/SV_9YPSYrwjw03d7cG/?Source=11917020) returned a cache-miss error. This is a feedback tool, not a compliance requirement or policy exception. |

**Body-link counts:** `answer/11926878` has 6 body-anchor occurrences and 4 unique destinations; `answer/16561298` has 4 occurrences and 3 unique destinations (the two Help Center anchors share one target). Help navigation is reviewed separately and is not counted as policy-body links. The Target API page has 30 numbered navigation entries, including the [Help Center home](https://support.google.com/googleplay/android-developer?hl=en) and current article; item 30 is [Version codes](https://support.google.com/googleplay/android-developer/answer/17367361). The other 27 peer articles and Version codes are listed in the App review preparation topic [app review preparation](../app-review-preparation/app-review-preparation.en-US.md). After the 30 numbered entries, a separate unnumbered [Developer Guide: Getting Started with Google Play Shorts](https://support.google.com/googleplay/android-developer/answer/18611720?hl=en) link appears. It was opened and is covered in the bilingual Shorts topic [Google Play Shorts](../google-play-shorts-creative-guidelines/google-play-shorts-creative-guidelines.en-US.md); it provides feature-specific creative/review guidance and does not change Target API requirements. The first “Create and set up your app” click timed out, but its canonical URL then opened in full; “Google Play game services” opened only to a Help directory, whose service articles were not traversed individually.

The Target API policy overview page `answer/16561298` also has a seven-item sidebar, including the current page. It was checked separately as policy navigation, not as additional body clauses:

| Policy sidebar target | Relationship to this topic / review status |
| --- | --- |
| [Privacy, Deception and Device Abuse](https://support.google.com/googleplay/android-developer/topic/9877467?hl=en) | Opened as a policy-category index. Its User Data, Sensitive Permissions, Device and Network Abuse, Deceptive Behavior, Misrepresentation, and Target API entries map to the topics below. One click on the legacy Device and Network Abuse route returned an error, but the current canonical target has a full-body audit and topic. |
| [User Data](https://support.google.com/googleplay/android-developer/answer/10144311?hl=en) | Opened; see [User Data](../user-data/user-data.en-US.md). Its connection to target API changes is data collection, disclosure, and permissions migration, not the API deadline itself. |
| [Permissions and APIs that Access Sensitive Information](https://support.google.com/googleplay/android-developer/answer/16558241?hl=en) | Current consolidated article opened; see [Sensitive Permissions](../sensitive-permissions/sensitive-permissions.en-US.md). Platform permission behavior and Play eligibility/declarations are assessed separately from target API dates. |
| [Device and Network Abuse](https://support.google.com/googleplay/android-developer/answer/16559646?hl=en) | Current canonical page has a full-body audit; see Device and Network Abuse ([Device and Network Abuse, foreground services, and secure environments](../device-and-network-abuse/device-and-network-abuse.en-US.md)). The failed sidebar click does not mean the target was unaudited. |
| [Deceptive Behavior](https://support.google.com/googleplay/android-developer/answer/17006354?hl=en) | Opened; see Deceptive Behavior ([Google Play Deceptive Behavior Policy](../deceptive-behavior/deceptive-behavior.en-US.md)). Its relevance is application behavior, compatibility, and user-facing claims, not the same policy rule. |
| [Misrepresentation](https://support.google.com/googleplay/android-developer/answer/9888689?hl=en) | Opened; see Misrepresentation ([Google Play Misrepresentation policy](../misrepresentation/misrepresentation.en-US.md)). Relevant to consistency between store listing claims and actual app behavior. |
| Current Target API page | The current article itself; opened in full and inventoried above for body links. |

The extension date is November 1, 2026. The general article text still says the form will be available “later this year,” while its FAQ gives the more specific route through a warning for impacted apps. Check the actual account notice/form. Descendants of these sidebar pages remain governed by their per-URL audit states; this is not a claim of recursive closure.

## Link scope and review status for this topic

| Parent/child | Key destination | Relationship and status |
| --- | --- | --- |
| Play target API Help | [Target API level requirements](https://support.google.com/googleplay/android-developer/answer/11926878?hl=en) | Opened and checked submission thresholds, form-factor matrix, existing-app discoverability, extension route, user impact, and permanently private app exception. |
| Play target API Help | [Target API Level Policy](https://support.google.com/googleplay/android-developer/answer/16561298?hl=en) | Opened. The policy states the general rule: new apps/updates within one year of the latest major Android release, and unupdated existing apps within two years. Use the Help article's date table for exact dates and form-factor exceptions. Starting at least three months early is official guidance. |
| Play target API Help/policy | [Android target SDK migration guide (English)](https://developer.android.com/google/play/requirements/target-sdk); [Simplified Chinese view](https://developer.android.com/google/play/requirements/target-sdk?hl=zh-cn) | Both language views were opened October 23, 2026. The English footer says last updated October 16; the Chinese footer says last updated (UTC) October 17. Current form-factor thresholds, the November 1 extension, and `targetSdkVersion` guidance align; Android 13–16 behavior changes are linked. The one-day footer difference did not reflect a policy-content difference. Only migration-relevant technical branches are expanded. |
| Android migration guide | [Android 16 target behavior changes](https://developer.android.com/about/versions/16/behavior-changes-16); [Android 16 all-app behavior changes](https://developer.android.com/about/versions/16/behavior-changes-all); [Android 15 behavior changes](https://developer.android.com/about/versions/15/behavior-changes-15) | Opened and key distinctions checked. API 36-specific and all-app Android 16 changes are recorded separately; Android 15 is one link in the version-by-version migration path. |
| Both Android 16 behavior pages | [Compose Insets](https://developer.android.com/develop/ui/compose/system/insets), [Views edge-to-edge](https://developer.android.com/develop/ui/views/layout/edge-to-edge), [Predictive Back](https://developer.android.com/guide/navigation/custom-back/predictive-back-gesture), [Adaptive Apps](https://developer.android.com/adaptive-apps), [Health Connect](https://developer.android.com/health-and-fitness/health-connect), [User-Initiated Data Transfer](https://developer.android.com/develop/background-work/background-tasks/uidt), [Power management resource limits](https://developer.android.com/topic/performance/power/power-details), [Optimize battery use](https://developer.android.com/develop/background-work/background-tasks/optimize-battery), [Non-SDK interface restrictions](https://developer.android.com/guide/app-compatibility/restrictions-non-sdk-interfaces), [16 KB page sizes](https://developer.android.com/guide/practices/page-sizes) | Both behavior-page bodies were opened October 22, 2026; the high-relevance descendants above were opened through their direct links and summarized. The full 16 KB guide was opened and confirms the separate Play gate: API 35+ apps must support 16 KB on 64-bit devices, with incompatible updates blocked starting February 1, 2027. This expands only migration-relevant branches, not API references, code examples, navigation, or every technical descendant. |
| Direct 16 KB guide pages and tools | [AGP Upgrade Assistant](https://developer.android.com/build/agp-upgrade-assistant), [Unity on Android](https://developer.android.com/games/engines/unity/unity-on-android), [Unreal on Android](https://developer.android.com/games/engines/unreal/unreal-on-android), [NDK prebuilt libraries](https://developer.android.com/ndk/guides/prebuilts), [zipalign](https://developer.android.com/tools/zipalign), [Unity 6000.0 Android requirements](https://docs.unity3d.com/6000.0/Documentation/Manual/android-requirements-and-compatibility.html), [Unity 16 KB support post](https://discussions.unity.com/t/android-unity-engine-support-for-16-kb-memory-page-sizes-android-15/1589588), [Epic Unreal 5.6 release notes](https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-engine-5-6-release-notes?application_version=5.6), [check_elf_alignment.sh](https://cs.android.com/android/platform/superproject/main/%2B/main%3Asystem/extras/tools/check_elf_alignment.sh) | Android/Unity/NDK/zipalign targets were opened and summarized for their 16 KB relevance. Epic's 5.6 page timed out; the Android source browser did not expose the alignment script. Unity's post and versioned manual are engine guidance, not Play policy. Other engine/tool APIs, examples, and grandchildren remain partly unexpanded. |
| Target API extension | [Play Console Policy status](https://play.google.com/console/developers/app/policy-centre) | Requires developer account sign-in. Public pages cannot verify package-level eligibility, form availability, or approval. |
| Permanently private app exception | [Permanently private apps](https://support.google.com/googleplay/work/answer/9563481?hl=en) | English body opened: private apps are visible only to specified organizations and are not listed in the public Play Store. Publishing, distribution, hosting, and best-practice descendants were reviewed. The target API exception for internal-only apps does not equal an Android developer-verification exemption on unmanaged devices; see the developer-verification topic [Android developer verification](../android-developer-verification/android-developer-verification.en-US.md). |
| Leaving distribution | [Update or unpublish your app](https://support.google.com/googleplay/android-developer/answer/9859350?hl=en) | Opened. Existing users can keep using the app and receiving updates after unpublishing; new users cannot find or download it. |

This topic covers target API rules and the technical descendants directly related to migration. It is not a recursive mirror of every link on Android Developers. Google can change deadlines and platform behavior; recheck official pages and account notices before release.

## Sources and related knowledge pages

- [Google Play: Target API level requirements](https://support.google.com/googleplay/android-developer/answer/11926878?hl=en)
- [Google Play: Target API Level Policy](https://support.google.com/googleplay/android-developer/answer/16561298?hl=en)
- [Android Developers: Meet target API requirements](https://developer.android.com/google/play/requirements/target-sdk)
- [Android Developers: Meet target API requirements (Simplified Chinese)](https://developer.android.com/google/play/requirements/target-sdk?hl=zh-cn)
- [Android 16: Behavior changes for apps targeting API 36+](https://developer.android.com/about/versions/16/behavior-changes-16)
- [Android 16: Behavior changes affecting all apps](https://developer.android.com/about/versions/16/behavior-changes-all)
- [Google Play: Unpublish an app](https://support.google.com/googleplay/android-developer/answer/9859350?hl=en)

Related knowledge pages: [Sensitive permissions and APIs](../sensitive-permissions/sensitive-permissions.en-US.md), [Permissions declaration and review](../permissions-declaration/permissions-declaration.en-US.md), Contacts and foreground location ([Contacts and foreground location: minimum scope and alternatives](../contacts-location-permissions/contacts-location-permissions.en-US.md)), [Photo/Video permissions](../photo-video-permissions/photo-video-permissions.en-US.md), and [Background location](../background-location/background-location.en-US.md). This is a bilingual structured summary, not a verbatim policy copy; account-specific status must be checked in Console.

<!-- kb-audit-start -->
<details>
<summary>📋 View source snapshot, import batch notes & additional metadata (Click to expand)</summary>

> **Import note (Google batch 2).** The body is the paraphrased summary from the already separated 2026-10-24 Google Play knowledge-base snapshot (`play.target-api-level`, reviewed 2026-10-24). It is not a verbatim copy of a Google page. The English official page is the source of truth. `snapshot_checked_at` records the review date from the imported snapshot; `kb_checked_at` is the repository update / Hub updated date, not a full live reread; this import did not re-open the live official pages. Phrases such as “this knowledge base,” “this library,” and “local topic” describe coverage inside that snapshot, not the set of pages imported into this repository. Relative snapshot links to topics, link graphs, ledgers, or CSVs that are not in this repository are kept as text mentions. Relative links that target the Google batch 1 topics or these seven batch 2 topics point at the hub files. The snapshot records that the `?hl=zh-CN` Play Help view remained inaccessible, so the Chinese summary of the Play rules is based on the readable English body. That fetch failure is not a policy change. The English and Simplified Chinese Android migration-guide views were both read and remained aligned; their footers show October 16 and “Last updated (UTC): October 17,” with no corresponding policy-content difference recorded. Play submission and discoverability requirements on this page are `normative`. Android migration and behavior-change guides are implementation notes and do not by themselves establish Play eligibility. Form-factor thresholds stay separate; this page does not reduce the rule to a single API level.

**Additional snapshot & sub-source metadata:**

- `snapshot_id`: play.target-api-level
- `snapshot_package`: GooglePlay-KnowledgeBase-2026-10-24-review.zip

> **Date-track note.** `snapshot_checked_at` is the imported snapshot review date `2026-10-24`; `kb_checked_at` is the repository update / Hub updated date, not a full live reread; this page has no `live_checked_at` because this import did not reopen the live official pages.

</details>
<!-- kb-audit-end -->
