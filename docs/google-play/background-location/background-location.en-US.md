---
id: google-play.background-location
platform: google-play
language: en-US
authority: normative
status: current
kb_checked_at: 2026-12-06
snapshot_checked_at: 2026-10-23
review_due: 2027-03-06
regions: [global]
topics: [background-location, location-permission, disclosure, permissions-declaration, foreground-service]
source_url: https://support.google.com/googleplay/android-developer/answer/9799150?hl=en
source_url_zh: https://support.google.com/googleplay/android-developer/answer/9799150?hl=zh-Hans
coverage_status: detailed-summary
risk: medium
owner: platform-google
---

# Background location access and declarations

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](background-location.zh-CN.md) · 📍 **Navigate:** [Google Play Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `normative` (Official normative rule) · **Status:** `current` · **Hub updated:** `2026-12-06` · **Snapshot checked:** `2026-10-23` · **Review due:** `2027-03-06` · **Official source:** [Primary Source](https://support.google.com/googleplay/android-developer/answer/9799150?hl=en) · [Simplified Chinese](https://support.google.com/googleplay/android-developer/answer/9799150?hl=zh-Hans)
> This page is imported from a historical snapshot; **Hub updated** does not mean the full live official page was reread. Re-verify the live official source before making a release decision.
<!-- kb-alert-end -->

**Reviewed October 23, 2026.** Google Play treats device location as personal and sensitive data. Background access is limited to use cases that deliver a significant user benefit and are directly relevant to core functionality. It requires a Play Console permissions declaration and review. Android runtime permission and Google Play policy approval are separate layers: a system grant does not establish Play policy approval.

## Decide whether background access is necessary

- The core feature must be prominent in the app and store listing. Without it, the app's main purpose should be impaired or unusable. Background access must provide clear, significant user value and match reasonable user expectations.
- Prefer a narrower alternative when foreground, approximate location, or the Android Location Button can support the feature. Nearby-friend suggestions only while the app is open, local-content personalization, regional content restrictions, user-side delivery/service status, and foreground-only navigation may often work with foreground location. These examples do not automatically mean an app will be rejected; if they are the only reasons for background access, redesign rather than requesting broad access.
- Location may not be requested solely for advertising or analytics. Stop access when it is no longer needed for current functionality. Do not sell location data; the app is responsible for location use by third-party SDKs as well.
- Apps directed at children must comply with Families requirements; child-targeted apps may not request device-location permissions. Mixed-audience apps must also control data access and SDK behavior for children and unknown-age users.

Continuous family location sharing or a safety alert when a child crosses a geofence may provide a more direct safety benefit, but each app must still establish core-functionality need, user expectation, minimum scope, and clear disclosure. Examples are not pre-approved use cases.

### How Play weighs user benefit

The article lists physical safety, perceived safety, and health/fitness as significant user benefits. Ads or offers, analytics, personalization, entertainment, and convenience are examples of minimal benefits. Review also considers whether the feature is core to the app's purpose, whether users expect background access, whether foreground location can deliver the same experience, and whether the privacy policy appears in Console and in the app. The following foreground-capable examples do not automatically fail an app; if they are the only justification for background access, they are a reason to redesign the scope:

- nearby-friend/player suggestions only while the user is in the app;
- local-content personalization only while the app is open, without a closed-app alert or feature;
- regional digital-rights restrictions;
- customer-side delivery/service tracking (not driver tracking);
- turn-by-turn navigation conducted in the app, excluding passive route/step tracking or detecting when driving starts/stops after leaving the app; and
- aggregating location to show traffic congestion or nearby network speeds.

Google Play evaluates each app against its declared core functionality; appearing in an example is neither automatic approval nor automatic rejection.

## Play Console declaration and review materials

Complete the declaration in Play Console under **App content → Sensitive app permissions → Location permissions**. Complete any prerequisite App access or Authority declaration forms that Console requests. Select **one** location feature that best represents the app's core purpose, explain why it needs background location and why a narrower alternative cannot meet the need, and describe the user benefit. Declaring multiple background-location features may lead to rejection. Approval is a review of the app's permission use, not only that single feature.

Prepare at least:

1. **Permissions declaration:** explain the app's main purpose, the single selected background-location feature, necessity, and why alternatives are insufficient.
2. **Demonstration video:** aim for 30 seconds or less. Show the feature in the Android app, its background effect, the prominent disclosure, and the following system runtime prompt. If there is no visible UI while it runs, demonstrate its impact or notification. Do not submit iOS behavior as a substitute for Android behavior.
3. **Prominent in-app disclosure:** show it in the normal user flow before the location runtime prompt. It cannot live only in a privacy policy, terms, or settings menu, and should not be bundled with unrelated disclosures. Play's article says a separate “I agree” button is not required for this disclosure; the following system permission prompt handles consent.
4. **Privacy policy and store disclosure:** provide a privacy policy both in the app and on its store listing. Use an active, non-PDF, non-editable URL. Clearly identify it as the app/developer's privacy policy and describe location access, collection, use, recipients, and purposes.
5. **All-track review:** review applies to all active app bundles/APKs, including production, open testing, and closed testing. If background access is no longer justified, remove the permission and related code from every version and track, not only production.

## Required prominent-disclosure content

Clearly explain background-location use in the app and user-facing store materials. The in-app disclosure must appear directly in the normal usage flow, explain what location data is accessed/collected and how it is used/shared, and:

- include the word “location”;
- state that location is accessed in the background, while the app is closed, or when it is not in use;
- list every feature that uses background location; and
- if the actual use includes ads, accurately say that it supports advertising and follow the separate location-for-ads policy.

A useful structure is: “This app collects location data to enable [specific feature] even when the app is closed or not in use.” Treat this as a writing pattern, not a compliance guarantee; align it with actual feature and SDK behavior.

## Android runtime permission and code audit

| Check | What to verify |
| --- | --- |
| Manifest | On Android 10/API 29+, check `ACCESS_BACKGROUND_LOCATION` if background access is truly needed; also verify whether `ACCESS_COARSE_LOCATION` and `ACCESS_FINE_LOCATION` are necessary. |
| Code paths | Search Fused Location Provider, Geofencing API, and `LocationManager` use in background services, `WorkManager`, `JobScheduler`, `AlarmManager`, `JobIntentService`, and PendingIntent/app-widget flows. |
| Schedulers and widgets | Check the [App widgets](https://developer.android.com/develop/ui/views/appwidgets), [AlarmManager API](https://developer.android.com/reference/android/app/AlarmManager), [Schedule alarms](https://developer.android.com/develop/background-work/services/alarms), [JobScheduler API](https://developer.android.com/reference/android/app/job/JobScheduler), and [Android 12 behavior changes](https://developer.android.com/about/versions/12/behavior-changes-12) documentation and code. Review provider/host components, system broadcasts, periodic updates, PendingIntent, and scheduler trigger paths for indirect location starts. The alarm guide recommends inexact alarms for most deferrable tasks and WorkManager/JobScheduler for longer background work. |
| SDKs/libraries | Location use by an SDK counts as app use. Review transitive dependencies, ad/analytics SDK documentation, and the merged manifest. |
| Android 10/API 29 | The system permission flow can offer “Allow all the time”; Play still requires separate Console review and disclosure. |
| Android 11/API 30+ | The system dialog no longer directly offers “Allow all the time”; users must grant access in Settings. Explain the purpose first, show the localized Settings label, and allow users to decline while retaining features that do not depend on the permission. |
| Accuracy | If users grant approximate foreground location, background access is approximate too. The app should keep working with approximate location where possible. |
| Background updates | Android 8/API 26+ limits background location frequency; the Android guidance says an app in the background may receive updates only a few times per hour. Do not design policy-critical behavior around frequent polling. |

Android's audit checklist starts with the manifest and location APIs, then checks background services, job schedulers, alarms, component PendingIntents, and SDKs. Google Play also states that every active track is reviewable.

### AlarmManager and background location are separate permission questions

`AlarmManager` schedules when an operation runs. Exact-alarm access does not grant location access or create a Google Play background-location eligibility or exemption. If an alarm triggers a receiver or service while the app is not running, that component still needs the applicable Android location authorization and must satisfy background-location restrictions and Play policy. Android has an exception to foreground-service background-start limits for an exact alarm completing a user-requested action; this exception concerns starting the foreground service and does not replace location permission or background-location review. On Android 14 and higher, a location foreground service that needs a while-in-use location permission is still subject to separate service-creation restrictions when the app is in the background, unless another exception for that permission applies.

Choose `SCHEDULE_EXACT_ALARM` or `USE_EXACT_ALARM` according to Android version and target SDK. Their Android grant behavior and Play eligibility/declaration requirements are summarized in [Sensitive permissions and APIs](../sensitive-permissions/sensitive-permissions.en-US.md). Triggering a location task with an alarm, WorkManager, or JobScheduler does not itself make background location eligible.

## Foreground services are related but distinct

A location foreground service must continue an in-app, user-initiated action and stop as soon as that requested task is complete. For Android 14+, each foreground service needs a valid declared type and matching permission, with Console declarations as required. If location through an FGS is functionally equivalent to background location, the background-location core-function, disclosure, and review requirements still apply; the permission name or service type is not a bypass. Play will remove geofencing as an approved FGS use case on January 27, 2027; see the foreground services and geofencing topic ([Foreground services and geofencing migration](../foreground-services-and-geofencing/foreground-services-and-geofencing.en-US.md)) for migration, best practices, and boundaries around the Android Geofence API.

Android 17/API 37 minimum-scope requirements for foreground precise location are covered separately in Contacts and foreground location ([Contacts and foreground location: minimum scope and alternatives](../contacts-location-permissions/contacts-location-permissions.en-US.md)): use the Location Button for session-only precise location; assess background location under this page's stricter criteria. Check the [Policy Deadlines](https://support.google.com/googleplay/android-developer/table/12921780?hl=en) page for the January 27, 2027 geofencing-related foreground-service transition to the Geofence API.

## Pre-release checklist

1. Search every feature, manifest, source tree, merged manifest, and SDK dependency for background location; record trigger, accuracy, frequency, recipients, and affected tracks.
2. Keep background access only when it is demonstrably essential to core functionality and significantly benefits users. Remove broad access when foreground, approximate location, or Location Button can serve the use case.
3. If applying, declare one core location feature in Console and align the declaration, in-app flow, store listing, privacy policy, video, and SDK behavior.
4. Show prominent disclosure before the runtime prompt; retain reasonable functionality after denial and guide users to Settings accurately without misleading them.
5. Check production and testing tracks, third-party SDKs, child/mixed-audience implications, and retain declaration and review-change records.

## Directly linked child pages

This table focuses on policy, declaration, and implementation targets in the body of *Understanding location in the background permissions*. In-page navigation anchors, illustrative images, and Help Center footer links are not separate policy pages. Where a target already has a topic, this page cross-links to it instead of recasting Android implementation guidance as a Google Play approval rule.

| Child-page group | Targets linked from the source page | Relationship and access state |
| --- | --- | --- |
| Foreground minimum scope and Android privacy best practices | [Location Permissions](https://support.google.com/googleplay/android-developer/answer/16558241?hl=en#location-permissions), [Minimum Scope / Location Button](https://support.google.com/googleplay/android-developer/answer/17033915?hl=en), [Minimize your use of location](https://developer.android.com/privacy-and-security/about), [Access location in the background checklist](https://developer.android.com/develop/sensors-and-location/location/background), [Android privacy checklist](https://developer.android.com/privacy-and-security/about) | Play policy determines eligibility, disclosure, and review; Android sources cover permission minimization, Manifest/SDK/scheduler audits, and graceful degradation. Bodies are open; see Contacts and foreground location ([Contacts and foreground location: minimum scope and alternatives](../contacts-location-permissions/contacts-location-permissions.en-US.md)) and Android Privacy Checklist ([Android Privacy Checklist, Permission Minimization, and Data Protection](../android-privacy-checklist/android-privacy-checklist.en-US.md)). Android best practices do not guarantee Play approval. |
| Declaration, review, and user disclosure | [Permissions Declaration Help](https://support.google.com/googleplay/android-developer/answer/9214102?hl=en), [Prepare your app for review](https://support.google.com/googleplay/android-developer/answer/9859455?hl=en), [Prominent disclosure and consent](https://support.google.com/googleplay/android-developer/answer/11150561?hl=en), [Sensitive Permissions](https://support.google.com/googleplay/android-developer/answer/16558241?hl=en), [User Data](https://support.google.com/googleplay/android-developer/answer/10144311?hl=en) | Existing body summaries were cross-checked: declare one core location feature, provide verifiable video, show prominent disclosure before the runtime prompt, and supply privacy/review materials. The source also links legacy User Data route `answer/9888076` and a legacy Policy Center user-data URL; both route to the current User Data rules, and the old paths are recorded as redirects. The actual Console form is account-gated; see [Permissions declaration](../permissions-declaration/permissions-declaration.en-US.md), [User Data](../user-data/user-data.en-US.md), and [Sensitive Permissions](../sensitive-permissions/sensitive-permissions.en-US.md). |
| Families policy and training | [Google Play Families Policies](https://support.google.com/googleplay/android-developer/answer/9893335?hl=en), [Families Academy course catalog](https://playacademy.exceedlms.com/student/catalog/list?category_ids=2558), [Declare your use of device location data](https://playacademy.exceedlms.com/student/path/64266/activity/88785) | The Families policy body is readable and summarized in Age restrictions and child safety ([Age restrictions, anonymous chat, and child safety](../age-restricted-child-safety/age-restricted-child-safety.en-US.md)). The location course catalog shows an 11-minute course outline with activities on minimizing location, background-location review, and declaration/disclosure; the login-gated lesson and linked activities returned Cache miss, so their content is not inferred. |
| Location implementation and adjacent policies | [Build location-aware apps](https://developer.android.com/develop/sensors-and-location/location), [Permissions on Android](https://developer.android.com/guide/topics/permissions/overview), [Foreground Services policy](https://support.google.com/googleplay/android-developer/answer/16559646?hl=en#foreground-services), [Ads policy](https://support.google.com/googleplay/android-developer/answer/9857753?hl=en) | Android location/permission pages provide system APIs, power, and implementation entry points; Play FGS, location, and ads requirements remain separate obligations. The Ads page also links to Families ads, Restricted Content, and content ratings; see Ads and advertising ([Google Play Ads and Promotion](../ads-and-advertising/ads-and-advertising.en-US.md)). See Foreground services and geofencing ([Foreground services and geofencing migration](../foreground-services-and-geofencing/foreground-services-and-geofencing.en-US.md)) for the FGS relationship. |
| Permission removal and release-track remediation | Play Console App content and App bundle explorer, plus [Prepare and roll out a release](https://support.google.com/googleplay/android-developer/answer/9859348?hl=en) and [Release app updates with staged rollouts](https://support.google.com/googleplay/android-developer/answer/6346149?hl=en) | Console routes require account access; both public release references are open and summarized in [Release workflow](../publishing/play-release-workflow.en-US.md). Background-permission removal requires checking every active track; staged rollout guidance says percentages do not increase automatically, and staged rollout is not a substitute for removing a noncompliant APK. |
| Console and support routes | [Play Console homepage route](https://play.google.com/apps/publish/), [declaration form route](https://play.google.com/console/developers/app/app-content/permission-declarations); App content and App bundle explorer appear as account-side actions | The linked legacy Console homepage redirects to [Google Play for Business](https://google.play/business/), not to a readable Console action page; the declaration form route requires sign-in. Clicks for App content/App bundle explorer did not return a readable body or stable target URL. The Academy for App Success, Help Community, and Contact us controls likewise did not expose public target content that could be verified. |
| Video and code sample | [YouTube short link](https://youtu.be/b0I1Xq_iSK4), [same video using the standard watch URL](https://www.youtube.com/watch?v=b0I1Xq_iSK4), [Android background-location sample directory](https://github.com/android/platform-samples/tree/main/samples/location/src/main/java/com/example/platform/location/bglocationaccess) | Both video links open the same player, but the fetch returned only a YouTube shell, with no verifiable transcript; the sample directory is accessible but its Kotlin files were not read individually. These are supporting materials, not substitutes for policy text. |

### October 23, 2026 direct-link review

The current English article opened as 407 lines. I attempted all 38 body link references (IDs 17–54), including duplicates, images, and support controls. Contents references 3–15 are in-page anchors, not separate pages; introductory video reference 16 and body video reference 46 resolve to the same YouTube video; Help sidebar reference 55 is tracked separately. Ten clicks returned fetch errors: the declaration form redirected to sign-in; one legacy User Data route exposed its redirect to the current User Data article but the error page itself was unreadable; two Console destinations and the Academy/community/contact controls did not expose readable public bodies; the video had no retrievable transcript; and two images were not policy text. Redirects and inaccessible routes are logged individually below and in the source-page audit (snapshot: `../source-page-audit.csv`, not imported in this repository). Error responses are not used to infer URLs that were not exposed.

| Legacy route or short link in the source body | Observed destination | Status and relationship |
| --- | --- | --- |
| [Legacy Location Permissions URL](https://support.google.com/googleplay/android-developer/answer/9888170) | [Current Sensitive Permissions](https://support.google.com/googleplay/android-developer/answer/16558241?hl=en) | Redirect confirmed; do not treat the legacy ID as a separate current policy. |
| [Legacy Prepare for review URL](https://support.google.com/googleplay/android-developer/answer/9815348) | [Current Prepare your app for review](https://support.google.com/googleplay/android-developer/answer/9859455?hl=en) | Redirect confirmed; the current Help article is also linked directly elsewhere in the source. |
| [Legacy User Data Help URL](https://support.google.com/googleplay/android-developer/answer/9888076); [legacy Policy Center route](https://play.google.com/about/privacy-security-deception/user-data/) | [Current User Data](https://support.google.com/googleplay/android-developer/answer/10144311?hl=en) | Both old routes lead to current User Data rules; the Policy Center route's redirect appeared in a fetch error and the current article was opened separately. |
| [Legacy Android Foreground Services guide](https://developer.android.com/guide/components/foreground-services) | [Current FGS overview](https://developer.android.com/develop/background-work/services/fgs) | Redirect confirmed; Android service-start/type rules do not establish Play background-location eligibility. |
| [Legacy Android background-location checklist](https://developer.android.com/training/location/background) | [Current background-location checklist](https://developer.android.com/develop/sensors-and-location/location/background) | Redirect confirmed; implementation practices do not guarantee Play approval. |
| [Legacy Android location overview](https://developer.android.com/training/location) | [Current location-development overview](https://developer.android.com/develop/sensors-and-location/location) | Redirect confirmed; deeper technical descendants remain partial. |
| [Legacy Android permissions overview](https://developer.android.com/training/basics/permissions) | [Current Permissions on Android](https://developer.android.com/guide/topics/permissions/overview) | Redirect confirmed; system permission behavior and Play eligibility are separate. |
| [Legacy Android privacy checklist](https://developer.android.com/privacy/best-practices) | [Current Privacy checklist](https://developer.android.com/privacy-and-security/about) | Redirect confirmed; the location branch is summarized below; other API/PDF/video and site navigation are not exhaustively traversed. |
| [Legacy Play Console homepage route](https://play.google.com/apps/publish/) | [Google Play for Business landing page](https://google.play/business/) | Observed redirect opens a public marketing page, not a readable Console operation; the actual declaration form still requires developer-account sign-in. |
| [YouTube short link](https://youtu.be/b0I1Xq_iSK4) | [Same video using the standard watch URL](https://www.youtube.com/watch?v=b0I1Xq_iSK4) | Short link opened and destination confirmed, but no transcript or video body was available. |

### Android Privacy checklist descendants: the background-location branch

On October 23, 2026, reopened the [Android Privacy checklist](https://developer.android.com/privacy-and-security/about) and followed its location-minimization links into the direct targets and key implementation descendants below. This selection covers permission scope, request timing, denial handling, and the Play-review boundary; it is not a mirror of Android site navigation, every API member, or every code sample.

| Path | Target page | Relationship to background location | Review status and boundary |
| --- | --- | --- | --- |
| Privacy checklist → background-location access checklist | [Access location in the background](https://developer.android.com/develop/sensors-and-location/location/background) | Audit Manifest permissions for coarse, fine, and background location; search for Fused Location Provider, Geofencing, and LocationManager use in services, JobIntentService, WorkManager/JobScheduler, AlarmManager, app widgets, and SDKs. Remove background access if it is not needed for core functionality; refactor to visible-activity access where possible. | Body opened. Android implementation practices do not guarantee Google Play approval. |
| Privacy checklist → request runtime permissions → location permissions | [Request runtime permissions](https://developer.android.com/training/permissions/requesting) → [Request location permissions](https://developer.android.com/develop/sensors-and-location/location/permissions) | Request in the context of a user-started feature, recheck permission before every operation, and degrade gracefully after denial or revocation. The location guide distinguishes foreground/background and approximate/precise access; use the Location Button for one-time or session-limited access. For Android 17 / API 37+ targets whose only location features are session-based, Play policy separately requires the button. | Both bodies opened. Android treats location during a running foreground service as foreground access, while Play still evaluates whether the actual use is equivalent to background access. See Contacts and foreground location ([Contacts and foreground location: minimum scope and alternatives](../contacts-location-permissions/contacts-location-permissions.en-US.md)). |
| Privacy checklist → app permissions best practices | [App permissions best practices](https://developer.android.com/training/permissions/usage-notes) | Request permissions when the feature needs them, not all at app startup; explain denial impacts, handle revocation in Settings, and audit libraries for unnecessary location permissions. The page also links to SMS/call default-handler requirements, an adjacent sensitive-permission branch. | Body opened. Deeper API/testing links are tracked in Android Privacy Checklist ([Android Privacy Checklist, Permission Minimization, and Data Protection](../android-privacy-checklist/android-privacy-checklist.en-US.md)); the Android documentation tree is not marked closed. |
| Privacy checklist → nearby-device alternative | [Companion device pairing](https://developer.android.com/develop/connectivity/bluetooth/companion-device-pairing) | On Android 8 / API 26+, pairing can scan for nearby Bluetooth or Wi-Fi devices on the app's behalf without `ACCESS_FINE_LOCATION` for initial setup; Location Services must still be enabled, and pairing does not provide continuous scanning or create the connection. Applicable only when the feature is initial companion-device setup. | Body opened; individual device-filter and API examples were not reproduced. |
| Privacy checklist → start a foreground service | [Services overview](https://developer.android.com/develop/background-work/services) | A foreground service must display an ongoing notification. Use in-app work while the user is interacting; evaluate WorkManager for many scheduled background tasks. This Android page does not decide Play FGS types, start conditions, or location eligibility. | Body opened; Play constraints are in Foreground Services and Geofencing Migration ([Foreground services and geofencing migration](../foreground-services-and-geofencing/foreground-services-and-geofencing.en-US.md)). |

**Policy boundary:** Android guidance explains system permission behavior and recommended implementations. Play separately evaluates core functionality, user benefit, reasonable expectation, minimum scope, prominent disclosure, Console declarations, and all active release tracks. Using a foreground service or a platform API does not alone establish compliance. The background-location short link still returned HTTP 429 and the All files short link still returned Cache miss in this review; neither canonical destination was inferred from its slug.

## Sources, descendants, and related pages

- [Google Play: Understanding location in the background permissions](https://support.google.com/googleplay/android-developer/answer/9799150?hl=en)
- [Current consolidated policy: Location Permissions](https://support.google.com/googleplay/android-developer/answer/16558241?hl=en#location-permissions)
- [Android: Access location in the background (code audit checklist)](https://developer.android.com/develop/sensors-and-location/location/background)
- [Android: Request background location (system permission behavior)](https://developer.android.com/develop/sensors-and-location/location/permissions/background)
  - [Official Android background-location sample](https://github.com/android/platform-samples/tree/main/samples/location/src/main/java/com/example/platform/location/bglocationaccess) (directory accessible; Kotlin sample files not individually reviewed)
  - [Video on finding possible background-location usage](https://www.youtube.com/watch?v=xTVeFJZQ28c) (video fetch failed; no transcript content verified)
- [Android: Request location permissions](https://developer.android.com/develop/sensors-and-location/location/permissions)
- [Android: Schedule alarms (platform behavior)](https://developer.android.com/develop/background-work/services/alarms) · [Android 14: Schedule exact alarms are denied by default](https://developer.android.com/about/versions/14/changes/schedule-exact-alarms)
- [Google Play: Exact Alarm Permission (current eligibility and declaration rules)](https://support.google.com/googleplay/android-developer/answer/16558241?hl=en#exact-alarm-permission)
- [Google Play: Foreground Services policy](https://support.google.com/googleplay/android-developer/answer/16559646?hl=en#foreground-services)
- [Google Play: Minimum Scope / Location Button](https://support.google.com/googleplay/android-developer/answer/17033915?hl=en)
- [Google Play Console (declaration is account-gated)](https://play.google.com/console/)
- [Policy Deadlines](https://support.google.com/googleplay/android-developer/table/12921780?hl=en)

Related KB pages: [Sensitive permissions and APIs](../sensitive-permissions/sensitive-permissions.en-US.md), [Permissions declaration and review](../permissions-declaration/permissions-declaration.en-US.md), Contacts and foreground location ([Contacts and foreground location: minimum scope and alternatives](../contacts-location-permissions/contacts-location-permissions.en-US.md)), [User Data](../user-data/user-data.en-US.md), and Age restrictions and child safety ([Age restrictions, anonymous chat, and child safety](../age-restricted-child-safety/age-restricted-child-safety.en-US.md)). This is a reviewed structured paraphrase, not the full policy text. Account-specific Console state and local law require separate verification.

### Android location-development overview: direct links and implementation boundary (October 23, 2026)

The legacy Android location URL linked from User Data redirects to the current [Build location-aware apps](https://developer.android.com/develop/sensors-and-location/location) overview. It points to permission requests, location updates, power optimization, maps/places, an Android 10 location codelab, and six location samples; the overview says it was last updated July 1, 2024. This section inventories those direct targets so the old User Data branch remains navigable. They are Android implementation references, not Play policy approval.

| Direct target | Relationship and review result |
| --- | --- |
| [Request location permissions](https://developer.android.com/develop/sensors-and-location/location/permissions) | Reopened. It distinguishes foreground/background and approximate/precise access. For Android 17 / API 37+ apps whose location features are session-based only, a separate Play Location Button requirement applies. Code/API descendants remain partial; see the contacts and location topic ([Contacts and foreground location: minimum scope and alternatives](../contacts-location-permissions/contacts-location-permissions.en-US.md)) for current policy scope. |
| [Request location updates](https://developer.android.com/develop/sensors-and-location/location/request-updates) and [Get the last known location](https://developer.android.com/develop/sensors-and-location/location/retrieve-current) | Both pages opened. The first covers the Fused Location Provider, request parameters, stopping updates with lifecycle changes, and restoring state. The second notes that `getLastLocation()` can return `null` or a stale cached value and describes `getCurrentLocation()` for a one-shot request. Both link to many Play services API references; member-level descendants are not exhaustive. |
| [About background location and battery life](https://developer.android.com/develop/sensors-and-location/location/battery) | Android 8.0 introduced background-location throttling, with slower geofence responsiveness. Accuracy, frequency, and latency all affect battery use. Prefer the lowest-power accuracy, longest interval, and acceptable batching delay for the feature; these are platform optimization recommendations and do not change Play eligibility for background access. The linked “Recommendations” and “Use cases” pages were not fully reviewed. |
| [Maps and places](https://developer.android.com/develop/sensors-and-location/location/maps-and-places) | Describes Maps SDK, markers/camera/Street View, and Places SDK. Rendering a map, searching for places, and reading the device’s location are related but distinct operations; when a feature needs the user’s location, assess its permission and Play-policy basis separately. SDK/API references and service terms remain open. |
| [Receive location updates in Android with Kotlin](https://codelabs.developers.google.com/codelabs/while-in-use-location/) | Key flow reviewed: the Android 10/11, API 29/30 example covers foreground location, a location foreground service and notification when the user leaves the UI, and subscribing/unsubscribing. It retains old target-SDK and code patterns, so it is not current platform-version advice or current Play policy. The sample repository and code files were not reviewed individually. |
| [Android Platform Samples repository](https://github.com/android/platform-samples) → [Location module README](https://github.com/android/platform-samples/tree/main/samples/location) | The repository README says samples isolate specific features, may simplify the code, and are not production-ready. The Location README lists six independent examples: permissions, current location, updates, background access, geofencing, and activity recognition. The repository’s `main` branch is mutable. |
| Six sample directories: [permissions](https://github.com/android/platform-samples/tree/main/samples/location/src/main/java/com/example/platform/location/permission), [current location](https://github.com/android/platform-samples/tree/main/samples/location/src/main/java/com/example/platform/location/currentLocation), [updates](https://github.com/android/platform-samples/tree/main/samples/location/src/main/java/com/example/platform/location/locationupdates), [background access](https://github.com/android/platform-samples/tree/main/samples/location/src/main/java/com/example/platform/location/bglocationaccess), [geofencing](https://github.com/android/platform-samples/tree/main/samples/location/src/main/java/com/example/platform/location/geofencing), and [activity recognition](https://github.com/android/platform-samples/tree/main/samples/location/src/main/java/com/example/platform/location/useractivityrecog) | All six directories were attempted. The geofencing directory and all three Kotlin files are covered in link graph §4.37 (snapshot: `../google-play-policy-link-graph-en.md`, not imported in this repository); the background directory was visible, but its Kotlin files were not read individually. The permissions, current-location, updates, and activity-recognition directories returned GitHub loading errors; no filenames or code behavior were inferred. See the per-URL ledger for exact access results. |

This expands the direct descendants of the Android location overview; it does not close every API, Maps/Places service document, codelab source, repository README/license/issue, or dynamic GitHub tree. Android implementation examples help audit a real permission flow; Google Play’s core-function necessity, minimum scope, disclosure, declaration, and review still come from current Play policy text.

<!-- kb-audit-start -->
<details>
<summary>📋 View source snapshot, import batch notes & additional metadata (Click to expand)</summary>

> **Import note (Google batch 2).** The body is the paraphrased summary from the already separated 2026-10-24 Google Play knowledge-base snapshot (`play.background-location`, reviewed 2026-10-23). It is not a verbatim copy of a Google page. The English official page is the source of truth. `snapshot_checked_at` records the review date from the imported snapshot; `kb_checked_at` is the repository update / Hub updated date, not a full live reread; this import did not re-open the live official pages. Phrases such as “this knowledge base,” “this library,” and “local topic” describe coverage inside that snapshot, not the set of pages imported into this repository. Relative snapshot links to topics, link graphs, ledgers, or CSVs that are not in this repository are kept as text mentions. Relative links that target the Google batch 1 topics or these seven batch 2 topics point at the hub files. The snapshot records that the current English article was opened. It does not record a failed `hl=zh-CN` fetch, or a Chinese-versus-English lag, for this primary Help article. The Chinese hub text is the snapshot’s structured paraphrase. Fetch errors on descendant routes, including a legacy User Data URL, are access limits recorded in the body and are not policy changes. Play’s removal of geofencing as an approved foreground-service use case is dated January 27, 2027 in the body and is not folded into the current background-location rules. Play location rules on this page are `normative`. Android location, foreground-service, and alarm material is an implementation note and does not by itself establish Play eligibility. A system permission grant is not Play policy approval.

**Additional snapshot & sub-source metadata:**

- `snapshot_id`: play.background-location
- `snapshot_package`: GooglePlay-KnowledgeBase-2026-10-24-review.zip

> **Date-track note.** `snapshot_checked_at` is the imported snapshot review date `2026-10-23`; `kb_checked_at` is the repository update / Hub updated date, not a full live reread; this page has no `live_checked_at` because this import did not reopen the live official pages.

</details>
<!-- kb-audit-end -->
