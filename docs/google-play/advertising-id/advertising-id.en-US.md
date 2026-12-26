---
id: google-play.advertising-id
platform: google-play
language: en-US
authority: normative
status: current
kb_checked_at: 2026-12-06
snapshot_checked_at: 2026-10-23
review_due: 2027-03-06
effective_date: consolidated-policy-2026-09-30-current; Help 2021/2022 timeline is historical
regions: [global]
topics: [advertising-id, aaid, app-set-id, identifiers, privacy, ads]
source_url: https://support.google.com/googleplay/android-developer/answer/6048248?hl=en
coverage_status: detailed-summary
risk: medium
owner: platform-google
---

# Google Play Advertising ID (AAID) and device identifiers

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](advertising-id.zh-CN.md) · 📍 **Navigate:** [Google Play Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `normative` (Official normative rule) · **Status:** `current` · **Hub updated:** `2026-12-06` · **Snapshot checked:** `2026-10-23` · **Review due:** `2027-03-06` · **Effective:** `consolidated-policy-2026-09-30-current; Help 2021/2022 timeline is historical` · **Official source:** [Primary Source](https://support.google.com/googleplay/android-developer/answer/6048248?hl=en)
> This page is imported from a historical snapshot; **Hub updated** does not mean the full live official page was reread. Re-verify the live official source before making a release decision.
<!-- kb-alert-end -->

**Reviewed October 22, 2026.** This page separates Play's AAID rules from Android implementation guidance. The current rules are in the [consolidated Developer Program Policy effective September 30, 2026](https://support.google.com/googleplay/android-developer/answer/18258653?hl=en). The [Advertising ID Help page](https://support.google.com/googleplay/android-developer/answer/6048248?hl=en) still contains its 2021/2022 rollout timeline; those dates are historical, not upcoming deadlines.

## Choose the right identifier

| Use case | Preferred option / limit | Boundary |
| --- | --- | --- |
| Ad delivery, attribution, and ad-fraud checks | Use AAID when the device provides it; do not substitute IMEI, SSAID, MAC, or another device identifier for advertising | Respect ad-personalization choices, reset/deletion behavior, and disclosure requirements |
| Analytics or fraud prevention unrelated to ads | Android guidance suggests considering App Set ID, Firebase Installation ID, or an app-private GUID | App Set ID cannot be used for ads personalization or measurement; FID/GUID have narrower scope |
| Device authenticity / abuse prevention | Consider Play Integrity API | It is not a cross-app advertising identifier and does not remove disclosure duties |

## Current Play requirements for AAID

- **Purpose limitation:** AAID is only for advertising and user analytics. Check the user's interest-based-advertising or ads-personalization opt-out setting every time the ID is accessed.
- **Analytics association limits:** Do not connect AAID to personally identifiable information or persistent device identifiers for analytics purposes.
- **Advertising association limits:** Do not connect AAID to persistent device identifiers for advertising. Connecting it to personally identifiable information for advertising requires the user's explicit consent.
- **Respect resets:** After a reset, do not connect a new AAID to an earlier AAID or data derived from it without explicit user consent.
- **Respect opt-out and deletion:** After opt-out, do not use AAID to build advertising profiles or target personalized ads. Contextual ads, frequency capping, conversion tracking, reporting, and security/fraud detection remain listed as allowed activities. On newer devices, deletion returns zeros; do not reconnect a device without an AAID to data linked to or derived from the previous AAID.
- **Disclosure and SDKs:** Disclose collection and use in a legally adequate privacy notification. The developer remains responsible for SDKs and business partners that receive AAID. Keep Data safety, the privacy policy, and actual SDK data flows consistent.
- **Use the advertising identifier for ads:** When AAID is available, apps on Google Play must use it instead of other device identifiers for advertising purposes.

## Children and mixed audiences

Check Families restrictions separately: child-only apps must not transmit children's identifiers; child-only apps targeting API 33 or higher must not request AD_ID. Mixed-audience apps must not transmit identifiers from children or users of unknown age. Review audience routing, third-party SDKs, ad mediation, and actual data flows. A “standard advertising ID” does not override Families or User Data requirements. See [Age restrictions and child safety](../age-restricted-child-safety/age-restricted-child-safety.en-US.md) and the [Families policy](https://support.google.com/googleplay/android-developer/answer/9893335?hl=en).

## Android implementation checks

- Apps targeting Android 13/API 33 or higher and using AAID through Google Play services need the normal permission **com.google.android.gms.permission.AD_ID** in the final merged manifest. An ads SDK may contribute it through its library manifest; inspect Android Studio's Merged Manifest.
- Without AD_ID, the relevant API returns zeros. It is a normal install-time permission, not a runtime dangerous permission.
- **AdvertisingIdClient.getAdvertisingIdInfo(Context)** must not be called on the main thread. Handle missing Play services, connection failures, and recoverable errors. When reading **Info.getId()**, also check **Info.isLimitAdTrackingEnabled()** and honor the user's setting.
- Retrieve the identifier when needed instead of caching it. Define behavior for no Play services, no ID, opt-out, reset, and deletion.
- Use App Set ID only for essential non-ad analytics/fraud prevention. Play-installed apps may share a developer-scoped ID; non-Play installs, an unknown developer account, or no Play services result in app scope. The ID may reset after more than 13 months without access, uninstalling the last associated app, or a factory reset. Retrieve it through the SDK when needed; do not rely on a cached value.

## Direct body links from the Help page: targets and relationships

The [Advertising ID Help page](https://support.google.com/googleplay/android-developer/answer/6048248?hl=en) has 13 body-link occurrences (including one repeated policy entry) that reduce to 11 distinct URL targets. The table records what each target covers, its relationship to AAID, and the observed redirect. The Help page's “Contact us” control did not expose a stable public destination URL. General navigation, unrelated APIs, and every downstream page are not claimed as infinitely closed.

| Body-link target | Relationship to AAID and review |
| --- | --- |
| [Best practices for unique identifiers](https://developer.android.com/identity/user-data-ids) (the old linked route redirects here) | Android implementation guidance: choose the most restrictive identifier for the use case; use Advertising ID only for ads/profiling, respect opt-outs, do not bridge resets, and consider App Set ID/FID for non-ad analytics/fraud work. It is not a Play approval. The Play Integrity API topic [Play Integrity API](../play-integrity-api/play-integrity-api.en-US.md) adds the Terms prohibition on fingerprinting/tracking people or devices and covers request data, Device Recall, and server-side verification boundaries. The full current body, use-case matrix, and 31 body links were reviewed separately below. |
| [App Set ID guide](https://developer.android.com/identity/app-set-id) (the old linked route redirects here) | Documents developer/app scope, reset conditions, asynchronous retrieval, and why not to cache. Read alongside current Play policy: use it only for essential non-ad purposes and follow disclosure/association limits. |
| [Manage manifest files](https://developer.android.com/build/manage-manifests) (the old linked route redirects here) | Explains app, build-variant, and SDK manifest priority and merge conflicts; use it to inspect whether an ads SDK contributes AD_ID. It does not decide whether an app is eligible to use the permission. |
| [AdvertisingIdClient.Info API](https://developers.google.com/android/reference/com/google/android/gms/ads/identifier/AdvertisingIdClient.Info) | Records getId() and isLimitAdTrackingEnabled(); the ID is zeroed when the applicable AD_ID declaration is missing or tracking is limited. Page lists an update on January 27, 2026. |
| [AdvertisingIdClient API](https://developers.google.com/android/reference/com/google/android/gms/ads/identifier/AdvertisingIdClient) (the old Android Developers API route redirects here) | getAdvertisingIdInfo() cannot be called on the main thread and may throw when Play services is missing or cannot connect. Only AAID-related members were reviewed; the whole Google API directory is not a policy subtree. |
| [Original legacy route for unique-identifier practices](https://developer.android.com/training/articles/user-data-ids) | Same page as the current guide above; the old route redirects to /identity/user-data-ids. |
| [Legacy Developer Program Policy entry](https://play.google.com/about/monetization.html) and the [current consolidated policy](https://support.google.com/googleplay/android-developer/answer/18258653?hl=en) | The old entry redirects to the Help Center policy directory rather than the AAID clause. Use “Usage of Android Advertising ID” in the current consolidated policy. |
| [Ads policy](https://support.google.com/googleplay/android-developer/answer/9857753?hl=en) | Covers adjacent requirements such as location-data disclosure for ads and not requesting location solely for advertising; it does not replace the AAID clauses. |
| [Prepare your app for review: privacy-policy link](https://support.google.com/googleplay/android-developer/answer/9859455) | The Help page's privacy-policy link resolves to App content/review-preparation instructions, including where to provide the privacy policy in Console; it is not a standalone privacy-policy template. |
| [Create and set up your app: privacy-policy link](https://support.google.com/googleplay/android-developer/answer/9859152) | A second privacy-policy link resolves to app-setup instructions; it is operational Console navigation. |
| [Developer Distribution Agreement](https://play.google.com/developer-distribution-agreement.html) | Contract context for data handling and legal obligations; keep the agreement distinct from Developer Program Policy. |
| [Advertising ID troubleshooter](https://support.google.com/googleplay/android-developer/troubleshooter/6070997) | Dynamic form for SDK-warning, technical-help, and appeal paths. It is not a new policy clause; account-specific handling requires sign-in. |

### Android unique-identifier guide: use-case matrix and direct descendants

On October 22, 2026, I reopened the full current [Android Developers best-practices guide for unique identifiers](https://developer.android.com/identity/user-data-ids). The page was last updated **October 16, 2026**. I attempted all **31 body-link anchors** (IDs 15–45); repeated policy/API destinations were grouped by their actual targets. One Universal Analytics `Tracker.html` method link returned a cache miss. The footer's [Android Developers Content License](https://developer.android.com/license) was opened separately. This is Android implementation guidance; it does not expand Play policy or establish review approval or a policy exemption.

The core advice is to choose the **narrowest-scope, most resettable** identifier that meets the product need and avoid non-resettable hardware IDs. Use AAID for advertising, honor user opt-outs, and never bridge a reset. For most non-ad uses, use an app-instance FID or a private GUID. Evaluate scope, persistence/reset behavior, uniqueness, and spoofing/non-repudiation together rather than optimizing only for uniqueness. Since Android 10, access to IMEI/serial is restricted to device/profile owners, carrier-privileged apps, or privileged permission holders. Third-party apps cannot read the device MAC on Android 6+; Android 11 Passpoint MACs are randomized per configuration, and network-information needs should prefer higher-level APIs such as `ConnectivityManager`.

| Use case | Guide recommendation / platform reference | Relationship to Play policy |
| --- | --- | --- |
| Carrier telephony or SMS features | IMEI/IMSI/Line1 may be relevant when genuinely required for carrier functionality; ordinary apps should prefer a user sign-in and retrieving carrier details server-side, and gracefully handle permission denial. | Android implementation advice. Play User Data and Sensitive Permissions apply separately; carrier exceptions must still satisfy platform access conditions. |
| SIM/subscription status | Use `SubscriptionInfo` / Subscription ID; `READ_PHONE_STATE` is one access requirement. | The guide recommends migrating from ICCID, a globally unique, non-resettable identifier whose access is restricted on newer Android versions. Check the API reference for device/API compatibility. |
| Single sign-on | Use an account-manager-compatible account link and request only the OAuth scopes needed. | Account linking is an authentication identity, not an advertising ID, and does not grant Play permission to access sensitive data. The linked desktop OAuth guide treats local clients as public clients that cannot keep secrets and recommends PKCE. |
| Ad targeting, ad measurement, conversion, remarketing, and ad-fraud checks | Use resettable AAID; for measurement/conversion, Play Install Referrer APIs may also be relevant. | Play's Advertising ID policy says not to substitute a non-resettable hardware ID for advertising use. Declare ads purposes in Data safety. |
| Non-ad analytics across apps from one developer | Consider App Set ID if it is not used for advertising; use FID for app-instance-level analytics. | App Set ID cannot be used for ads personalization/measurement. FID/GUID are Android/Firebase implementation suggestions and still require disclosure and SDK review. |
| Crash reporting, performance, testing, cross-device app installations, and preferences | FID or App Set ID for crash reporting/testing; Firebase Performance Monitoring for performance; FID/GUID for app-install identity across devices; FID/GUID for signed-out preferences, avoiding persistence across reinstalls. | Scenario-matched engineering guidance, not a required Play SDK list. Resetting preferences on reinstall may match user expectations. |
| Backend abuse detection and DRM | Use a Play Integrity token for integrity signals and DRM APIs for content protection. | Integrity and DRM are specialized APIs, not cross-app advertising IDs, and do not replace User Data/Data safety disclosures. |

#### Direct links from the unique-identifier guide

This table inventories the guide's direct targets and where they lead. API/reference pages were inspected for the members relevant to the use cases above; their entire API catalogs are not treated as Play policy.

| Direct target | Relationship and access review |
| --- | --- |
| [Android permissions overview](https://developer.android.com/guide/topics/permissions/overview) and [App permissions best practices](https://developer.android.com/training/permissions/usage-notes) | The overview's legacy route redirects to the current permission page. Best practices advise requesting permissions only when a feature needs them, explaining denials, handling refusal/revocation, auditing SDK-added permissions, and testing multiple grant combinations. SMS/call-log permissions require the applicable default-handler flow first. Both pages opened; the default-handler child is tracked in the SMS/permissions topic. |
| [Device/profile owner apps](https://source.android.com/docs/devices/admin/managed-profiles) and [UICC carrier privileges](https://source.android.com/docs/core/connect/uicc) | AOSP technical pages explain the system context of device/profile-owner and carrier-privileged access for narrow hardware-ID exceptions; these are not ordinary runtime permissions for general apps. Pages opened; detailed carrier configuration is outside this Play-policy summary. |
| [AdvertisingIdClient](https://developers.google.com/android/reference/com/google/android/gms/ads/identifier/AdvertisingIdClient) and [AdvertisingIdClient.Info](https://developers.google.com/android/reference/com/google/android/gms/ads/identifier/AdvertisingIdClient.Info.html) | API references for obtaining AAID and reading the user's personalization-limitation state. Both opened; only relevant AAID members are connected to the policy checks above. |
| [Ads policy](https://support.google.com/googleplay/android-developer/answer/9857753) and [Prominent disclosure and consent best practices](https://support.google.com/googleplay/android-developer/answer/11150561) | The guide's old Ads route redirects to current Ads policy. The disclosure article gives UI/consent best practices but does not replace binding AAID/User Data clauses. Both full bodies opened. |
| Two legacy [Developer Policy Center routes](https://play.google.com/developer-content-policy/): [without extension](https://play.google.com/about/developer-content-policy) and [with `.html`](https://play.google.com/about/developer-content-policy.html) | Both body links redirect to the current policy center. Read the current DPP's Android Advertising ID clause; these are not two different current policies. |
| [Advertising ID Help](https://support.google.com/googleplay/android-developer/answer/6048248) and [Data safety form Help](https://support.google.com/googleplay/android-developer/answer/10787469) | The first explains AAID/Manifest and user settings; its 2021/2022 dates are historical rollout information. The second requires Data safety to reflect ad purposes and SDK data flows. Both current Help bodies have local topics and were opened. |
| [Android DRM API](https://source.android.com/docs/core/media/drm) and [Play Integrity API overview](https://developer.android.com/google/play/integrity/overview) | Support content protection and integrity/abuse checks, respectively; neither is a substitute advertising identifier. Both opened; deeper API members remain partial. |
| Google Analytics [`enableAdvertisingIdCollection()` target](https://developers.google.com/android/reference/com/google/android/gms/analytics/Tracker.html) and [Analytics SDK policy](https://developers.google.com/analytics/devguides/collection/android/v4/policy) | The method target returned a cache miss. The policy page is for legacy Universal Analytics and says UA was sunset on July 1, 2024. Do not treat these as current GA4 API/policy guidance. |
| [Firebase Installations Android API](https://firebase.google.com/docs/reference/android/com/google/firebase/installations/package-summary) and [Manage Firebase installations and IDs](https://firebase.google.com/docs/projects/manage-installations) | FID is per app installation. The Firebase guide describes service usage, retrieval, and deletion: linked live/backup data may take up to 180 days to be removed; FIS may issue a new ID within days; deleting FID **does not delete Google Analytics for Firebase data**, which needs a separate Analytics deletion flow. Opened; review the actual SDK/product descendants used by the app. |
| [Android data and file storage overview](https://developer.android.com/training/data-storage) | Describes app-private internal storage, shared storage, preferences, and databases. Keep a private GUID in app-private storage to avoid sharing it across apps. Body opened; storage API examples are not exhaustive here. |
| Linux [`getifaddrs()`](https://android.googlesource.com/platform/bionic/+/master/libc/include/ifaddrs.h), [NetworkInterface](https://developer.android.com/reference/java/net/NetworkInterface), [ConnectivityManager](https://developer.android.com/reference/android/net/ConnectivityManager), and [LinkProperties](https://developer.android.com/reference/android/net/LinkProperties) | Technical context for MAC restrictions. Targets opened; for route/network information, prefer ConnectivityManager/network callbacks and LinkProperties. These APIs do not make restricted hardware MAC readable. |
| [SubscriptionInfo](https://developer.android.com/reference/android/telephony/SubscriptionInfo) subscription/ICCID links and [Manifest.permission](https://developer.android.com/reference/android/Manifest.permission) | Reference pages for Subscription ID, ICCID, and `READ_PHONE_STATE`; the SubscriptionInfo class is linked more than once. Large references opened, but every member/version was not audited. |
| [Google Account Linking](https://developers.google.com/identity/account-linking) and [OAuth 2.0 for native/desktop apps](https://developers.google.com/identity/protocols/oauth2/native-app) | Account linking supports user-controlled linking/unlinking; OAuth guidance covers scope minimization, public clients, and PKCE. They explain authentication/authorization, not exemptions from Play User Data disclosure/deletion requirements. Both opened. |
| [Firebase Performance Monitoring](https://firebase.google.com/products/performance) | Product destination for the performance-reporting use case; product page opened. Verify the actual SDK's collection/sharing and Data safety behavior separately. |
| [Android Developers Content License](https://developer.android.com/license) (guide footer) | Android documentation licensing is divided between documentation and other site content; linked content does not automatically inherit the documentation license. This is Android Developers' site-specific licensing information and does not establish redistribution rights for Play Help or Developer Policy. |

#### App Set ID guide → API and asynchronous retrieval descendants

On October 23, 2026, the [App Set ID guide](https://developer.android.com/identity/app-set-id) was reopened (the page lists an October 21, 2026 update), and its API, asynchronous-task, Google Play services, UUID, and licensing links were followed. Android implementation advice explains retrieval and technical scope; it does not independently grant Play data-collection eligibility.

| Parent → direct target | Content and relationship to Play/AAID | Review status |
| --- | --- | --- |
| App Set ID guide → [Google Play services](https://developers.google.com/android) | Product landing page describing Android API capabilities; it is not an App Set ID-specific rule page or Play developer policy. | Landing page opened; the general product/API catalog and its descendants were not exhausted. |
| App Set ID guide code sample → [`AppSet` API and `getClient(Context)`](https://developers.google.com/android/reference/com/google/android/gms/appset/AppSet) | `AppSet` is the API entry point; its static `getClient(Context)` method returns an `AppSetIdClient`. This is an implementation call path, not Play permission to collect user data. | Class body, sole public method, and `AppSetIdClient`/`Context` type destinations reviewed; shared API-catalog navigation was not exhausted. |
| `AppSet.getClient()` → [`AppSetIdClient`](https://developers.google.com/android/reference/com/google/android/gms/appset/AppSetIdClient) | The client exposes `getAppSetIdInfo()`, which asynchronously returns `Task<AppSetIdInfo>`; read the ID and scope from the result. Follow the Tasks guidance for failures/lifecycle and avoid blocking the UI thread. | Method signature and direct type links reviewed; the general `Task` type's complete member/descendant tree remains in the separate Tasks branch. |
| App Set ID guide → [`AppSetIdInfo` API](https://developers.google.com/android/reference/com/google/android/gms/appset/AppSetIdInfo) (including `getScope()`) | `getScope()` returns `SCOPE_APP` (value `1`) or `SCOPE_DEVELOPER` (value `2`); `getId()` returns the ID for the current scope. Play-installed apps whose developer account can be identified may use developer scope, which can be shared across that developer's apps on the same device; other install sources, an unidentified account, or no Play services use app scope. Scope and return values are implementation details and do not change Play rules for children or users of unknown age. | Large API reference opened; the class and relevant members were reviewed, not every member, version, or API-catalog page. |
| `AppSetIdInfo.getScope()` → [`AppSetIdInfo.Scope` annotation](https://developers.google.com/android/reference/com/google/android/gms/appset/AppSetIdInfo.Scope) | `Scope` allows only `SCOPE_APP` and `SCOPE_DEVELOPER`, representing app scope and app-store developer-account scope; it adds no Play policy exception or separate purpose authorization. | Annotation reference and constants opened; inherited Java `Annotation` methods are generic type background, and the full inheritance tree was not followed. |
| App Set ID guide → [Google Play services Tasks](https://developers.google.com/android/guides/tasks) | App Set ID is retrieved through an asynchronous `Task`. The guide covers success/failure/completion listeners, default callbacks on the main/UI thread, Activity-scoped listeners, waiting on a background thread, and Kotlin-coroutine interop. Handle failures/service unavailability and do not block the main thread. | Relevant async-result, callback-thread, lifecycle, and coroutine sections reviewed; general examples, the full Tasks guide, and its descendants remain partial. |
| App Set ID guide → [UUID reference](https://en.wikipedia.org/wiki/Universally_unique_identifier) | Third-party format background, not official Android/Google Play policy and not a basis for App Set ID eligibility. | Relevant material opened for context only; not used as a rule source, and descendants were not audited. |
| App Set ID guide → [Android Developers Content License](https://developer.android.com/license) | Android documentation and other site content may use different licenses; linked pages do not automatically inherit the Android documentation license. This does not establish that Play Help or Developer Policy may be republished in full. | Body reopened; this library keeps paraphrased summaries and official links and does not claim redistribution rights to full Play-source text. |

**Play-policy boundary:** App Set ID's developer scope, reset behavior, or Android API sample is not Play approval for a particular data flow. Do not use App Set ID for advertising. Child or unknown-age audiences also require compliance with current Families, User Data, Data safety, and SDK rules, including review of what the actual SDK transmits. Retrieve the ID through the SDK when needed and handle resets; do not use a local cache to bypass reset/deletion behavior.

Recursive boundary: This section now follows the relevant call path from Families data practices → App Set ID guide → `AppSet` → `AppSetIdClient` → `AppSetIdInfo`/`Scope` through the readable API members and records the generic type relationships. The general Google Play services catalog, all API members, Tasks examples/descendants, and Firebase SDK-vendor branches remain open and are followed by target type; this is not infinite closure. The Android guide's own content license is documented at [Content License](https://developer.android.com/license); judge reuse under that page's terms. Policy material remains paraphrased with official links.

## Pre-release checks

1. Inspect the AAB, dependency tree, and final merged manifest for AAID SDKs, AD_ID, and variant differences.
2. Test SDK behavior for opt-out, reset, deletion, no ID, no Play services, and child/unknown-age audiences.
3. Verify data pipelines do not create prohibited AAID-to-PII/persistent-ID joins, and that old ID-derived data cannot be recovered across a reset or deletion.
4. Reconcile the privacy policy, in-app disclosure, Data safety, and actual SDK/ad-mediation network behavior.
5. Retain SDK versions, permission results, consent states, test evidence, and Play Console notices for review or appeal.

Related topics: [Ads and promotion](../ads-and-advertising/ads-and-advertising.en-US.md) · [User Data](../user-data/user-data.en-US.md) · Android privacy checklist ([Android Privacy Checklist, Permission Minimization, and Data Protection](../android-privacy-checklist/android-privacy-checklist.en-US.md)) · [Age restrictions and child safety](../age-restricted-child-safety/age-restricted-child-safety.en-US.md) · Third-party SDKs ([Google Play third-party SDK requirements and safe integration](../sdk-requirements/sdk-requirements.en-US.md))

<!-- kb-audit-start -->
<details>
<summary>📋 View source snapshot, import batch notes & additional metadata (Click to expand)</summary>

> **Import note (Google batch 4).** The body is the paraphrased summary from the already separated 2026-10-24 Google Play knowledge-base snapshot (`play.advertising-id`). YAML `reviewed_on` is 2026-10-23; the opening line says reviewed 2026-10-22. Those snapshot dates are not a policy change. It is not a verbatim copy of an official page. The English official source is the source of truth. `snapshot_checked_at` records the review date from the imported snapshot YAML; `kb_checked_at` is the repository update / Hub updated date, not a full live reread; this import did not re-open the live official pages. Phrases such as “this knowledge base,” “this library,” and “local topic” describe coverage inside that snapshot, not the set of pages imported into this repository. Relative snapshot links to topics, link graphs, ledgers, or CSVs that are not in this repository are kept as text mentions. Relative links that target the Google batch 1–3 topics or these twelve batch 4 topics point at the hub files. The Chinese source file’s Advertising ID Help URL is `hl=zh-Hans`. The snapshot does not record a failed `hl=zh-CN` fetch of that primary Help article, and it does not record a checked difference between a Chinese official page and the English page. The Chinese hub text is the snapshot’s editorial paraphrase, not Google’s published Chinese page text. Current Play rules in the snapshot are the consolidated Developer Program Policy effective 2026-09-30. That date has passed and is the current text. The 2021/2022 rollout timeline on the Help page is historical, not an upcoming deadline. The Android unique-identifier guide lists a last update of 2026-10-16, the App Set ID guide lists 2026-10-21, and `AdvertisingIdClient.Info` lists an update on 2026-01-27. Those are Android or API-reference page dates, not future Play effective dates. No future Play AAID deadline is recorded. Play’s purpose, association, reset, opt-out, and disclosure rules for AAID are `normative`. AdvertisingIdClient, manifest merge, App Set ID, Firebase, and Play Integrity API material is an implementation note. It does not by itself establish Play eligibility or review approval.

**Additional snapshot & sub-source metadata:**

- `snapshot_id`: play.advertising-id
- `snapshot_package`: GooglePlay-KnowledgeBase-2026-10-24-review.zip

> **Date-track note.** `snapshot_checked_at` is the imported snapshot review date `2026-10-23`; `kb_checked_at` is the repository update / Hub updated date, not a full live reread; this page has no `live_checked_at` because this import did not reopen the live official pages.

</details>
<!-- kb-audit-end -->
