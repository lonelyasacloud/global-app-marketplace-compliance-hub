---
id: google-play.data-safety.form
platform: google-play
language: en-US
authority: operational
status: partial
kb_checked_at: 2026-12-06
snapshot_checked_at: 2026-10-24
review_due: 2027-03-06
effective_date: current-form
regions: [global]
topics: [data-safety, privacy, disclosure, sdk, play-console]
source_url: https://support.google.com/googleplay/android-developer/answer/10787469?hl=en
source_url_zh: https://support.google.com/googleplay/android-developer/answer/10787469?hl=zh-Hans
coverage_status: detailed-summary
risk: medium
owner: platform-google
---

# Google Play Data safety form

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](data-safety.zh-CN.md) · 📍 **Navigate:** [Google Play Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `operational` (Official operational guidance) · **Status:** `partial` · **Hub updated:** `2026-12-06` · **Snapshot checked:** `2026-10-24` · **Review due:** `2027-03-06` · **Effective:** `current-form` · **Official source:** [Primary Source](https://support.google.com/googleplay/android-developer/answer/10787469?hl=en) · [Simplified Chinese](https://support.google.com/googleplay/android-developer/answer/10787469?hl=zh-Hans)
> This page is imported from a historical snapshot; **Hub updated** does not mean the full live official page was reread. Re-verify the live official source before making a release decision.
<!-- kb-alert-end -->

**Reviewed: 2026-10-24.** The full official English Help article was reviewed, including applicability, data definitions, disclosure categories, form workflow, FAQs, and change log; its direct body links were also checked. The Simplified Chinese endpoint's final `zh-Hans` page was also opened in full. On October 24, both locales were rechecked specifically for the general ephemeral-processing rule and the narrower FAQ; their form wording still leaves a field-level boundary unexplained. This is a bilingual structured paraphrase, not a verbatim copy. Technical/API descendants, signed-in Console pages, media, and Academy course content still have access limits.

## Purpose and applicability

The Data safety section helps users understand before installation whether an app collects or shares user data and what security practices it uses. Developers complete the form under App content in Play Console. Google reviews it as part of app review, and the resulting information appears on the Google Play listing.

Every developer with an app published on Google Play must complete a form for each app package, including apps on closed, open, and production tracks. Apps active only on internal testing may be exempt. System services and private apps do not need the form. Apps that collect no data still need to complete the form and provide a privacy-policy link. Some legacy target-SDK artifacts may be excluded under the conditions in the Help article.

The developer alone is responsible for accurate and complete declarations. Google does not determine data practices on the developer’s behalf. A mismatch between behavior and disclosures can lead to required remediation, blocked updates, or removal. Data collected or shared by SDKs and libraries must be included; developers need to verify the technical details with providers.

## How to classify collection and sharing

### Collection

Collection generally means transmitting user data off the user’s device. Consider:

- SDKs and libraries, whether data goes to the developer’s server or a third-party server.
- A WebView whose code or behavior is controlled by the app. Open-web browsing by the user is generally outside this WebView rule.
- Pseudonymous data that can reasonably be associated with a user.

Data processed only on the device and never transmitted is not collected for this purpose. Data sent off-device using end-to-end encryption can also qualify for an exception when neither the developer nor an intermediary can read it and only the sender and recipient hold the necessary keys.

The general rule says off-device data processed ephemerally still needs to be included in the developer's form response, although it will not appear in the Play listing when it meets the definition. The consumer-facing Help article also says ephemeral-only data need not be disclosed as “collected” in the public Data safety section, which describes the same display outcome and does not waive the form response. A specific FAQ on later server logging says the qualifying transient use need not be included in the form response. The wording tension within the developer article remains; see below. Any use beyond ephemeral processing must still be declared.

### Sharing

Sharing means transferring data collected from the app to a third party. It includes server-to-server transfers, on-device transfers to another app, direct SDK transfers, and transfers through an app-controlled WebView.

Under qualifying conditions, the official article excludes from “sharing” certain transfers to a service provider acting on the developer’s instructions, transfers for specific legal purposes, user-initiated transfers the user reasonably expects, transfers following compliant prominent disclosure and consent, and fully anonymized data that cannot be linked to a person. Classification should not be based only on who owns the server.

The “first party” is the organization primarily responsible for processing app data, usually the publisher named on the Play listing. A service provider processes data on its behalf. Other organizations are generally third parties.

## Data categories in the form

Choose categories based on the data itself, how the app uses it, and SDK behavior. Current categories include:

| Category | Official data types and classification cues (paraphrased) |
| --- | --- |
| Location | **Approximate location:** user/device location over an area of at least 3 km², such as city-level location or data from Android `ACCESS_COARSE_LOCATION`. **Precise location:** location within an area under 3 km², such as data from `ACCESS_FINE_LOCATION`. Inferred location from an IP address or access-point information is also classified here according to its precision. |
| Personal info | **Name** (first/last name or nickname); **email address**; **user IDs** (account IDs, numbers, or names tied to an identifiable person); **address**; **phone number**; **race and ethnicity**; **political or religious beliefs**; **sexual orientation**; **other info** (such as date of birth, gender identity, or veteran status). |
| Financial info | **User payment info** (financial-account details such as a credit-card number); **purchase history** (purchases or transactions); **credit score**; **other financial info** (such as salary or debts). |
| Health and fitness | **Health info** (such as medical records or symptoms); **fitness info** (such as exercise or other physical activity). |
| Messages | **Emails** (which may include subject, sender, recipients, and content); **SMS/MMS** (sender, recipients, and message content); **other in-app messages** (such as instant messages or chat content). |
| Photos and videos | **Photos**; **videos**. |
| Audio files | **Voice or sound recordings** (such as voicemail); **music files**; **other user-created or user-provided audio files**. |
| Files and docs | **Files and docs**, including related information such as file names. |
| Calendar | **Calendar events**, including event details, notes, and attendees. |
| Contacts | **Contacts**, including names, message history, social-graph details (such as usernames, contact recency/frequency, and interaction duration), and call history. |
| App activity | **App interactions** (page-visit counts, screenshots, or sections tapped); **in-app search history**; **installed apps**; **other user-generated content** (such as bios, notes, or open-ended responses not listed elsewhere); **other actions** (such as gameplay, likes, or dialog options not listed elsewhere). |
| Web browsing | **Web browsing history**, meaning websites a user has visited. |
| App info and performance | **Crash logs** (crash counts, stack traces, and directly related data); **diagnostics** (such as battery life, loading time, latency, frame rate, or other technical diagnostics); **other app performance data**. |
| Device or other IDs | **Device or other IDs:** identifiers tied to an individual device, browser, or app, such as IMEI, MAC address, Widevine Device ID, Firebase installation ID, or advertising identifier. |

**Source and limits of the Widevine example:** Android's [data-use declaration guide](https://developer.android.com/privacy-and-security/declare-data-use) lists Widevine Device ID as one example under “Device or other IDs.” This is a non-exhaustive implementation signal; it does not by itself determine what a particular app must declare. We reopened the guide on October 23, 2026 (471 lines; page says last updated March 6, 2026). Its [legacy vendor-extensions destination](https://developers.google.com/widevine/drm/client/android/vendor-extensions) returned 404 on an earlier exact-URL open; an earlier parent click returned Cache miss, while a fresh parent click again returned 404. The destination body and descendants remain unverified. The separately read [Widevine DRM overview](https://developers.google.com/widevine/drm/overview) covers the product, platforms, and license flow, but does not explain Device ID and cannot replace the missing destination. These sources do not establish how the ID is obtained, whether it is persistent, or which API accesses it; assess actual app/SDK data flows under Play's User Data and Data safety definitions.

For each data type actually collected or shared, answer whether it is collected, shared, processed only ephemerally, required/optional, and why it is used. Official purpose choices and definitions are:

| Purpose | When it applies (summary of the official definition) |
| --- | --- |
| App functionality | Supports features available in the app, such as enabling a feature or authenticating users. |
| Analytics | Measures app use or performance, such as feature usage, app health, diagnosing/fixing bugs, or future performance improvements. |
| Developer communications | Sends news about the app or developer, such as a security update or new-feature notification. |
| Advertising or marketing | Shows/targets ads or marketing communications, or measures ad performance; examples include in-app ads, promotional push messages, or sharing data with ad partners. |
| Fraud prevention, security, and compliance | Prevents fraud, protects security, or meets legal requirements, such as monitoring failed logins for possible fraud. |
| Personalization | Customizes app content or recommendations, such as playlists based on listening habits or local news based on location. |
| Account management | Creates, signs in, verifies, or manages a user account and information provided by the developer. |

Declare data as optional only if all users, across devices and regions, can choose whether to provide it or can opt in/out. If any currently distributed version requires the data, the overall declaration must say it is required; do not classify solely by the newest version.

## Security practices and optional badges

- Developers may declare encryption in transit. This can be claimed for the app only when all user data transmitted off-device by the app and its SDKs/libraries is encrypted in transit.
- State whether users can request deletion of their data; answer accurately in the form.
- Apps for child audiences that have reviewed compliance with Families requirements may opt in to the Families commitment badge.
- Developers may pay an authorized Google lab to assess an app under MASA/OWASP MASVS and then opt in to an independent security-review badge. The assessment may not verify the accuracy or completeness of Data safety disclosures; the developer remains responsible.
- Apps using India’s UPI transfer system may be eligible to declare the UPI badge.

## Completing and maintaining the form

1. Inventory data flows across the app, all versions, SDKs/libraries, servers, WebViews, permissions, and APIs.
2. Prepare a privacy policy; review the Data safety requirements and User Data policy.
3. In Play Console → App content → Data safety, answer collection/sharing, purpose, optionality, and security questions for each data type.
4. CSV export can help with review or backup. Importing a CSV overwrites answers already in the form, so preserve the current state first.
5. After submission, monitor review messages and Policy status. Update the form when features, data flows, SDKs, purposes, or recipients change, and keep it consistent with the privacy policy.

## Key interpretations and common mistakes

- A permission in the manifest does not by itself establish collection for Data safety; determine whether data leaves the device and how it is processed. The permission policy applies separately.
- If the app intentionally derives or collects another attribute from a data type (for example, inferring race/ethnicity from photos), declare the derived category too.
- Account information can be declared for account management; declare other app-specific purposes when the app uses the information for them.
- If a user uploads directly to their own external cloud storage and the app never collects or accesses the content, the app may not need to declare that collection; verify the implementation.
- There is no single required mechanism for deletion requests, but it should be easy to discover and use. Account deletion must also meet the in-app and external requirements in the [User Data policy](../user-data/user-data.en-US.md).
- Data safety is distinct from the system-generated permissions list: one describes data collection/sharing; the other reflects install-time permissions in the manifest.
- An optional security-review badge does not certify the accuracy of every privacy declaration.

## FAQ, review, and boundary questions

### Submission, review, and listing updates

- The FAQ's 2022 grace-period answer is historical and is not a current extension rule. Inaccurate declarations can require remediation; failure to comply may block updates or lead to removal. Google review does not verify every data flow on a developer's behalf and does not replace review under other Developer Program policies.
- Review time varies. Some apps receive expanded review, which may take up to seven days or longer in exceptional cases. If a listing has not changed, check Publishing overview for a pending review, then check whether Managed publishing requires a manual release. Refresh the listing after publication; device delivery may take several days and sometimes up to seven days.
- Google Play's data taxonomy may differ materially from iOS privacy frameworks, so an iOS disclosure cannot simply be copied over. Data safety helps users decide whether to install; it does not by itself decide whether a data practice is appropriate. User Data, permissions, and other policies still govern access and use. Update the form when practices change; prior approval is not permanent protection from later enforcement.

### Form scope, consent, and classification

- Each package name has one global form. It represents data practices across all versions, regions, and age groups currently distributed on Google Play. If any currently distributed version collects or uses a data type, the global form must reflect it; if any version requires that data, do not mark collection optional. Version-specific notes can go in “About this app.”
- The listing's Data safety section does not add a new disclosure or consent prompt to installation. In-app prominent disclosure and consent required by the existing User Data policy remain separate obligations.
- A manifest permission alone does not establish actual collection; declare data only when it is collected or shared, while still complying separately with sensitive-permission rules. If the app purposefully derives one data type from another, disclose both. Pseudonymous data remains in scope when it can reasonably be linked back to a user.
- Classify IP addresses, account names, advertising IDs, and event IDs by their actual use and whether they relate to an identifiable user. Account details commonly relate to account management; add specific purposes such as app notifications or personalization when the app itself uses the data that way.

### Deletion, providers, and security practices

- The form requires an answer about whether users can request deletion, but there is no prescribed implementation. The Help article recommends an easily found channel such as an in-app feature, contact form, or dedicated email address. The badge may be selected when users can request deletion or when deletion/anonymization is automatically initiated within 90 days of collection. Legitimate retention for legal compliance or abuse prevention does not necessarily prevent selecting it. This badge does not replace the separate account-deletion policy.
- The global-form FAQ reiterates that practices across all regions and versions must be represented, but it does not give a more specific answer for a deletion mechanism unavailable to some regions. This page does not infer a Console answer; check the current form or ask Play support based on actual regional coverage.
- A service provider may qualify for the sharing exception only when it processes data on the developer's behalf and instructions. An SDK that builds advertising profiles across customers is not acting solely as the developer's service provider and should be assessed as sharing. Server ownership alone does not determine the result.
- A payment provider may collect card details without the app declaring that collection if it obtains them directly under its own terms and the app never accesses them. Still inventory purchase history, fraud signals, and other financial data received by the app. A direct upload to a user's own cloud drive may also fall outside app collection when the app never accesses the content and the upload is governed by the storage provider's terms.
- Use current industry-standard encryption in transit such as TLS/HTTPS. Anonymization depends on the use case and should be assessed with privacy/security experts; Google's differential-privacy page is an example, not a Play-mandated technique.
- **Anonymization example branch (bilingual recheck, October 24, 2026):** Google's [anonymization explainer](https://policies.google.com/technologies/anonymization?hl=en) describes generalization (including k-anonymity and l-diversity) and adding mathematical noise through differential privacy; it notes that noise can reduce data utility. These are examples of Google's methods, not a Play-prescribed algorithm, threshold, or validation standard. The Play FAQ's outcome test remains whether data is fully anonymized and cannot be associated with an individual; naming a technique does not prove an app's data meets that result. The embedded video returned Cache miss when clicked; Google/Privacy/Terms footer links are generic site navigation, not Play rules. In the account-deletion branch, the 90-day automatic deletion/anonymization condition affects the Data safety badge answer only; it does not exempt an account-creating app from the in-app and external account-deletion paths.
- System services are preinstalled software supporting core system functions and may apply for a form exemption. Do not assume every preinstalled app is automatically exempt.

### Ephemeral processing: scope of the general rule and the specific FAQ

The official English Help article's general rule says off-device data meeting the ephemeral definition must be included in the **form response**, although it will not appear in the Play listing's Data safety section. The FAQ asks about a narrower lifecycle: data first serves a real-time page/client request and is only later written to server logs and used for other purposes. It says the earlier transient servicing use need not be included, but all later uses of the data, including purposes for logged data, must still be declared.

**Scope reading (the stages can be partly reconciled; Console field encoding still needs confirmation):** The FAQ's “this use” can be read as excluding only the earlier real-time servicing purpose, not the later logging, analytics, profiling, or other non-ephemeral uses. It is not a general exception for every data type that was briefly processed. A pure ephemeral case with no later retention differs from the FAQ's example of data that is subsequently logged/used: the general rule still says qualifying off-device ephemeral processing is included in the form response but hidden from the public listing. **CSV workflow clarification (October 24, 2026):** The Help article says to select the data types an app collects or shares first, then answer usage/handling questions for each selected type. Its rendered Name example places `PSL_DATA_USAGE_EPHEMERAL` in that per-type question group, with sample response `TRUE` and requirement `MAYBE_REQUIRED`. This confirms that the question belongs to a conditional, per-data-type workflow rather than a global form field. The article still does not name which previous answer triggers this field's `MAYBE_REQUIRED` condition (for example, selecting the type, choosing collected/shared, or another condition), whether a purely ephemeral type must be selected, or how to answer when the same type is transiently served and later retained. **The exact field trigger remains unpublished**; do not treat the example as a universal answer or this workflow inference as Console instructions.

| Data lifecycle | What the official text supports | Form boundary to verify |
| --- | --- | --- |
| Processed only on-device and never transmitted | Outside the article's off-device “collection” definition. | If an SDK/server path also transmits the data, classify that actual flow separately. |
| Transmitted off-device and used only for one real-time request, held only in memory, then deleted | Under the definition, the general rule says include it in the form response but omit it from the listing. | The workflow only says to answer processing questions for each data type declared as collected/shared; it does not say whether purely ephemeral data must first be selected as a type. |
| Used transiently for a real-time request, then logged or used for another purpose | The FAQ excludes the earlier transient servicing use but requires reporting later uses and the purposes for logged data. | The field appears in the per-type question group, but the article does not say which collected/shared answer or other prior answer makes it mandatory. |
| Used for profiling, ad analytics, or retention/analysis after the request | Cannot be treated as ephemeral alone; disclose based on the actual data type, collection/sharing path, and purpose. | If advertising is involved, also check the Ads policy and other applicable restrictions. |

On October 24, 2026, both full bodies were reopened: English (789 lines) and Simplified Chinese `zh-Hans` (853 lines). They still contain the same substantive wording difference: the Chinese general rule is at lines 93–95 and its FAQ at lines 650–652; the English FAQ is at lines 605–606, alongside the general rule and definition near the beginning. Both pages' latest dated change-log entry remains December 5, 2023; no new 2026/2027 form rule was visible. The Help workflow says to select the data types the app collects or shares, then answer usage/handling questions for each selected type; the rendered Name example places `PSL_DATA_USAGE_EPHEMERAL` in that per-type group, with sample response `TRUE` and requirement `MAYBE_REQUIRED`. This clarifies the question's place in the workflow but not the precise prior-answer condition that makes this row mandatory, or whether purely ephemeral data must be selected. The February 24, 2022 change log says the definition and new FAQ were updated/added together without specifying precedence. The Simplified Chinese `zh-Hans` page repeats the wording and warns that its AI translation may be inaccurate; English remains the primary source. Clicking the standalone CSV link from the Chinese page again returned HTTP 400 / `application/octet-stream`, which the browser could not preview; this topic describes only the schema example shown in the Help article, not the downloaded file.

**Best practice:** For each data type, map off-device transmission, real-time in-memory handling, post-request retention, server logs, SDK/service-provider processing, recipients, and every later purpose. Keep evidence of SDK data flows and a current Console-form preview. If it is unclear whether to select a purely ephemeral type or how to answer for mixed transient-and-retained processing, send Play Support the lifecycle diagram and exact form fields and request a written answer. Do not present undocumented UI behavior as policy.

### Cross-check against Android app metadata (platform representation, not a ruling on Play form fields)

Android's official [app metadata overview in English](https://developer.android.com/about/versions/14/features/app-metadata?hl=en) and [Simplified Chinese version](https://developer.android.com/about/versions/14/features/app-metadata?hl=zh-cn) say that apps distributed through Google Play enter this information through the Play Console Data safety form. The app metadata bundle is the Android installer/platform-readable representation of data safety information that can be shown to users. It is separate from legal transparency and disclosure obligations in the developer's operating jurisdictions.

The [English schema reference](https://developer.android.com/about/versions/14/features/app-metadata-schema) and [Simplified Chinese route](https://developer.android.com/about/versions/14/features/app-metadata-schema?hl=zh-cn) define `ephemeral` as a Boolean field for server-side processing that stays in memory, is not written to disk, and is retained no longer than necessary for the specific request. The schema explicitly limits this field to `data_category` bundles representing **data collection**, not data sharing. The Android metadata overview repeats the narrower “real-time request, then later logged” case: the transient servicing stage can be omitted from the metadata bundle, while later logged-data uses and purposes still need to be declared.

**Boundary with the Play form:** These pages add the Android platform representation and the field's scope, and confirm that Play-distributed apps use Play Console to enter their information. They do not specify a one-to-one mapping between the Android schema's `ephemeral` Boolean and the Play form's `PSL_DATA_USAGE_EPHEMERAL` response, and they do not resolve the Play Help article's tension between its general rule and FAQ about inclusion in the form response. Keep the Play form response, platform metadata representation, and consumer-facing listing distinct; do not treat the schema field as a Console instruction.

Access review: the English metadata overview's links to Play Console Help and the schema were both opened. The Simplified Chinese overview and schema route were opened; clicking the Play Console Help link from the Chinese overview returned Internal Error, but the destination Help article was independently checked in English and `zh-Hans`. Most field descriptions on the Chinese schema route remain in English. See graph section 4.80 and the source-page audit.

### Cross-check against the consumer-facing Data safety explanation (not a direct child of the developer article)

The consumer-facing [English explanation](https://support.google.com/googleplay/answer/11416267?hl=en) and [Simplified Chinese explanation](https://support.google.com/googleplay/answer/11416267?hl=zh-Hans) both say data sent off device but processed only ephemerally need not be disclosed as “collected” in the public Data safety section. This matches the developer Help article's statement that qualifying ephemeral processing will not appear on the store listing. It explains the user-visible label; it does not waive the developer's form-response instruction. The English consumer article was reopened on October 24, 2026; its Simplified Chinese body was last opened October 23. The consumer page does not clarify the developer FAQ's form-field wording, so the general-rule/FAQ tension remains for confirmation in the current Console flow or through written support. The Chinese page warns that content may be AI translated; use the English body as the primary source.

### Direct links from the consumer explanation: policy, technical, and user-help destinations

On October 23, 2026, reopened the English and `zh-Hans` bodies and checked their direct links. After deduplicating verified legacy routes, the page exposed **14 readable direct destinations**. The link labeled “account deletion requirement” actually redirects to User Data, not to an account-deletion article. Two footer support links did not reveal readable targets, and the video fetches failed. The table distinguishes policy text, Android implementation guidance, and consumer help; consumer resources and Android recommendations are not additional Play developer clauses.

| Direct destination from the consumer page | Destination content and relationship to Data safety | Review state / boundary |
| --- | --- | --- |
| [User Data policy](https://support.google.com/googleplay/android-developer/answer/10144311); the same page also has a legacy [account-deletion requirement link](https://support.google.com/googleplay/android-developer/answer/13316080) | User Data contains developer duties for prominent disclosure, consent, and data handling. The link labeled as account deletion redirects to the same User Data body; do not infer an account-deletion clause from its label. See the separate Account deletion topic. | Both routes and the current body have URL records; the legacy redirect was verified. |
| [Improve your app's security](https://developer.android.com/privacy-and-security/security-best-practices) | Android technical guidance on inter-app communication, TLS/network configuration, WebView, permission delegation, URI grants, storage, and dependency updates. It can improve data protection but is not Play approval or proof of Data safety accuracy. | Full 646-line body opened; core content and policy relationships are in the Android Privacy Checklist. Some API/code descendants remain unexpanded. |
| [MASA program overview](https://appdefensealliance.dev/masa) and [AL2 lab-assessment process](https://appdefensealliance.dev/masa/masa-al2) | These are linked from the “independent security review” and VPN Verified badge sections. AL2 describes a human assessment of the public Play build, developer remediation feedback, and a validation report sent to Google; it assesses security against a standard, not the completeness or accuracy of Data safety answers. | Both pages opened. The AL2 page lists September 26, 2024 as its update date; its typical 2–3 weeks is a process estimate, not a Play policy deadline. |
| [NPCI/UPI product overview](https://www.npci.org.in/what-we-do/upi/product-overview) | The consumer article says the badge is limited to India and that developers indicate NPCI verified their UPI implementation; the NPCI link is a product/context resource. | Only title-level content was returned, so eligibility, steps, and timing could not be independently checked. No detailed NPCI requirements are inferred. |
| [Privacy policies for third-party Android apps](https://support.google.com/googleplay/answer/2666094) | Says developers can include a privacy-policy link on the listing; the developer authors the policy and Google does not evaluate its content, and not every app has a link. | Full body opened; its own community/contact links and navigation descendants remain open. |
| [Contact an Android app's developer](https://support.google.com/googleplay/answer/113418) | Gives users a path for app support, purchase issues, and privacy questions. It says users should expect a response within three business days for purchase inquiries; this consumer-help statement should not be generalized into a universal SLA for every developer request. | Full body opened; refund and other Help descendants need their own review. |
| [Android permissions settings Help](https://support.google.com/android/answer/9431959) and [Google Play Help permissions variant](https://support.google.com/googleplay/answer/9431959?hl=en-GB) | Show users how to review, grant, deny, or revoke permissions and pause unused apps. They explain the user-control layer; they do not decide whether an app's permission use is Play-compliant. | Both routes opened; similar permission-management bodies are retained under their separate exact URLs. |
| [Delete apps on Android](https://support.google.com/android/answer/13627402) | Explains consumer uninstall steps. Uninstalling is not the same as submitting an account and associated-data deletion request to a developer. | Full body opened; device-help descendants remain partial. |
| [Choose a developer account type](https://support.google.com/googleplay/android-developer/answer/13634885), [Play target API requirements](https://support.google.com/googleplay/android-developer/answer/11926878), and [developer Data safety Help](https://support.google.com/googleplay/android-developer/answer/10787469) | These correspond to the consumer page's VPN-badge criteria for an organization account, target API level, and developer form declaration. The complete criteria still belong to their own developer Help pages and current Console flow. | All three have separate body audits and bilingual topics; public pages cannot verify account-specific Console state. |
| [Google Play Protect Help](https://support.google.com/googleplay/answer/2812853) | Describes Play Protect scans, risk warnings, harmful-app handling, and permission resets for some older Android versions. For flagged apps it links developers to Policy Center, Unwanted Software, and appeal routes. | Full body opened; developer appeals depend on the current account notice. The consumer feature description is not a new policy clause. |

Same-page anchors for data types, ephemeral processing, and sharing are not new pages. Two YouTube links failed to fetch and yielded no transcript. Footer Contact us and Community clicks returned Internal Error without verifiable destination URLs. The page has eight other consumer-help recommendations in its sidebar (excluding its self-link): refunds, refund status, comment policy, app/review reporting, app removal, and France/Korea consumer information. Five bodies were readable; three targets were blocked by anti-bot or an unreadable redirect. These navigational resources are tracked separately from Data safety clauses; see recursive link graph §4.104 and the URL ledger. Their own descendants are not considered closed by this review.

## Direct body-link audit

The table checks policy-, declaration-, and implementation-relevant direct links in the official English article as of October 23, 2026. Links to anchors within this article are not separate pages; navigation recommendations, example images, and videos do not create new policy clauses.

### Simplified Chinese locale cross-check

On October 23, 2026, the [Simplified Chinese URL](https://support.google.com/googleplay/android-developer/answer/10787469?hl=zh-CN) redirected to `?hl=zh-Hans`. Its readable body covers form eligibility, the 14 data categories/38 data types, seven purposes, form/import-export instructions, the full FAQ, and change log; it reproduces the ephemeral-processing body/FAQ wording divergence described below. The latest dated change-log entry is December 5, 2023, and the body showed no new 2026/2027 declaration deadline. Google warns that the page may contain AI-translated content that may be inaccurate; use the [English article](https://support.google.com/googleplay/android-developer/answer/10787469?hl=en) and current Play Console form to resolve legal or field-label ambiguity.

The Chinese page's “Other resources” section links to the [Academy for App Success interactive guide](https://playacademy.exceedlms.com/student/path/337023?utm_campaign=consolehc&utm_content=datasafetylabel&utm_medium=referral&utm_source=google). A click from each locale returned Cache miss. The course body and descendants are unknown; no policy requirements are inferred from training. The Chinese “Contact us” link routes to account-specific Console support and is not publicly readable.

| Direct destination | Review outcome and relationship to Data safety |
| --- | --- |
| [Google Play SDK Index](https://developer.android.com/distribute/sdk-index) and [SDK Index Help article](https://support.google.com/googleplay/android-developer/answer/12034434) | Both opened. The first is a dynamic catalog of commercial SDKs; the Help article describes provider details, Maven artifacts, guidance links, version adoption, permission signals, and retention signals. Listing thresholds and underlying samples have scale limits, and permission detection may be incomplete. It is an inventory aid, not a substitute for checking each SDK or declaring its data. See the third-party SDK topic. |
| [Review how your app collects and shares data](https://developer.android.com/privacy-and-security/declare-data-use) | Reopened the 471-line body on October 23, 2026; the page says it was last updated March 6, 2026. Its permission/API/SDK signals for 14 data categories, non-exhaustive-scope statement, and developer responsibility for accurate reporting are now in the Android privacy checklist. Direct body links were attempted; the legacy Widevine Device ID target returned 404 on an earlier exact-URL open, Cache miss on an earlier parent click, and 404 on a fresh parent click. A separately read Widevine overview does not explain the ID and is not a substitute. Large API references were not summarized member by member. This is Android implementation guidance, not a replacement for Play Data safety/User Data definitions. |
| [User Data policy](https://support.google.com/googleplay/android-developer/answer/10144311) and [Sensitive permissions policy](https://support.google.com/googleplay/android-developer/answer/16558241) | Both bodies are open and have separate bilingual topics. User Data governs prominent disclosure/consent and related duties; Sensitive permissions governs access to restricted data. The Data safety form does not replace either policy. |
| [Review preparation and privacy-policy entry point](https://support.google.com/googleplay/android-developer/answer/9859455) | Body opened and summarized in App content and review preparation. A privacy policy is a prerequisite for the form and listing; the review-preparation article also covers other submission materials. |
| [Testing-track setup](https://support.google.com/googleplay/android-developer/answer/9845334) | Body opened in this review. It distinguishes internal, closed, and open testing and confirms the exemption for apps active only on internal testing. Other testing instructions have many descendants that are not specific to Data safety. |
| [System services](https://support.google.com/googleplay/android-developer/answer/12085265) | Body opened and summarized in the system-services topic. Qualifying system services may apply for an exemption. Its further Partner Center guide returned a cache miss and requires partner access, so eligibility details were not inferred. |
| [Private-apps guidance](https://support.google.com/a/answer/2494992) | Reopened on October 23, 2026: the old URL redirects to the current [Google Workspace private Android apps guide](https://knowledge.workspace.google.com/admin/devices/manage-private-android-apps-in-google-play?hl=en), whose body is readable. It explains organization-restricted distribution; see the section below and recursive link graph §4.112 for the Data safety relationship and descendant boundaries. |
| [Android `<uses-sdk>` reference](https://developer.android.com/guide/topics/manifest/uses-sdk-element) | Technical Android reference opened. It provides context for the legacy target-SDK artifact exception; the Data safety Help article controls the Play form conditions. |
| [Families policy](https://support.google.com/googleplay/android-developer/answer/9893335) | Body opened and summarized in the child-safety topic. The Families badge is an optional commitment display, not a substitute for checking child-audience policy compliance. |
| [MASA](https://appdefensealliance.dev/masa) and [OWASP Mobile Application Security](https://owasp.org/projects/mobile-application-security) | MASA was opened; the old OWASP destination redirects to its current project page. These explain the optional independent-review path, not certification of Data safety accuracy. |
| [Security-assessor enrollment form](https://docs.google.com/forms/d/1vvnbgJ1RqdBSHXAyrxd0hkCRTcykPhznHVhbk812gW4/viewform?ts=6168803d&edit_requested=true) | The form is readable, but applying does not guarantee selection. It is for companies seeking to become assessors, not an app developer's Data safety declaration. |
| [NPCI/UPI product overview](https://www.npci.org.in/what-we-do/upi/product-overview) | The browser returned title-level content only. Play Help says the UPI badge is visible only to users in India and requires NPCI accreditation eligibility; confirm accreditation with NPCI. |
| [Data safety CSV sample](https://storage.googleapis.com/support-kms-prod/b5v9It2EgwrgyY1gPFVB3jPUypc5lL3oNg2G) | The direct download returned HTTP 400 / `application/octet-stream` on October 24, which the browser could not preview; the file itself was not read. The parent Help article renders a Name example where `PSL_DATA_USAGE_EPHEMERAL` has sample value `TRUE` and requirement `MAYBE_REQUIRED`. The legend defines this class as required only under some conditions, e.g. based on a prior answer, but does not identify the specific trigger for this field. The sample value is not a universal answer. The Help article also says CSV import overwrites existing answers; preserve a backup before importing. |
| Play Console [App content](https://play.google.com/console/developers/app/app-content/summary), [Policy status](https://play.google.com/console/developers/app/policy-center), [Publishing overview](https://play.google.com/console/developers/app/publishing), and Help [Contact us](https://support.google.com/googleplay/android-developer/gethelp) | These are account-specific routes; Contact us redirects to Play Console account help. Public access cannot verify an app's answers, review, publication, or support-case state. |
| Help footer → [Developer Help Community route in the Data safety context](https://support.google.com/googleplay/android-developer/community?help_center_link=CI21kgUSOVByb3ZpZGUgaW5mb3JtYXRpb24gZm9yIEdvb2dsZSBQbGF5J3MgRGF0YSBzYWZldHkgc2VjdGlvbg&hl=en) | This contextual route returned Cache miss. The general community is a dynamic discussion channel, not a policy interpretation or app-review decision; posts may be outdated and should be checked against formal policy and account notices. |
| [Legacy Developer Program policies destination](https://support.google.com/googleplay/android-developer/answer/11498144) | This target redirected to the generic Help homepage and is no longer usable. See the current [consolidated Developer Program Policy topic](../developer-program-policy/developer-program-policy.en-US.md). |
| [Managed publishing Help](https://support.google.com/googleplay/android-developer/answer/9859654) | Body opened and summarized in both languages. It explains when approved changes still require manual publication, which is relevant when a reviewed form is not yet reflected on the listing. |
| [Google's anonymization methods](https://policies.google.com/technologies/anonymization?hl=en) | Reopened the full English (112 lines) and Simplified Chinese (113 lines) bodies on October 24, 2026. They describe generalization, k-anonymity, l-diversity, and differential privacy, noting that noise can reduce utility. These are Google's examples, not a Play-mandated algorithm or threshold; a method's name alone does not prove that app data meets the outcome test of being fully anonymized and no longer associable with an individual. The embedded YouTube video returned Cache miss; generic footer navigation is outside Play policy. This page is the anonymization example linked from the Data safety FAQ; see the account-deletion boundary above. |
| [PolicyBytes video](https://www.youtube.com/watch?v=4rfF3y4xchU) and the [Academy for App Success interactive guide](https://playacademy.exceedlms.com/student/path/337023?utm_campaign=consolehc&utm_content=datasafetylabel&utm_medium=referral&utm_source=google) | YouTube returned only minimal metadata and no usable transcript. A click on the Academy target from both English and Chinese article bodies returned Cache miss. The course body and descendants are unavailable; neither media item is treated as policy text. |

### Private-app exemption: definition, distribution descendants, and scope

On October 23, 2026, we retraced the private-app exemption link in the Data safety article. The old [support.google.com/a/answer/2494992](https://support.google.com/a/answer/2494992) URL now redirects to [Manage private Android apps in Google Play](https://knowledge.workspace.google.com/admin/devices/manage-private-android-apps-in-google-play?hl=en), last updated October 20, 2026; its current body is readable. It describes a private app as an internal-work Android app restricted to a specified organization and explains Admin console / Play Console publishing, organization-unit or group access, and device-management prerequisites. It also says an app cannot be both a private app and a public Play app at the same time, and private apps do not support billing. Adding a public app to an organization's Managed Play app list does not make it private.

| Descendant page | Page content and relationship to Data safety |
| --- | --- |
| [Managed Google Play: private apps overview](https://support.google.com/googleplay/work/answer/9563481?hl=en) | Defines private apps as internal apps available only to users in specified organizations; they can be installed from Managed Play or remotely installed by an administrator. This explains distribution scope, not the full legal definition of the Data safety exemption. |
| [Publish private apps](https://support.google.com/work/android/topic/9496238?hl=en) → [Best practices for private apps](https://support.google.com/googleplay/work/answer/9496237) | Publishing paths include the Managed Play iframe, Play Console, and Custom App Publishing API. The best-practices page calls for a globally unique Google Play package name, proper APK/AAB signing, and contacting Play review for permission before using trademarks or third-party intellectual property. These are publishing/IP/engineering guidance; they do not expand the Data safety exemption. |
| [Distribute private apps](https://support.google.com/work/android/answer/9495634?hl=en) | A private app can be distributed to up to 1,000 organizations; once restricted to organizations, it remains private, and a public release generally needs a new app package name. The page also covers EMM bindings, test tracks, and version selection. |
| [App hosting for private apps](https://support.google.com/work/android/topic/9495939?hl=en) → [Google-hosted](https://support.google.com/work/android/answer/6145197) / [Externally hosted](https://support.google.com/work/android/answer/6145182) | Google Play hosting provides Play downloads and malware scanning. The external-hosting route is marked deprecated and has publishing, work-profile installation, and safety-scanning limits. Hosting location does not by itself determine whether the Data safety form applies. |
| [Android developer verification for private apps](https://support.google.com/googleplay/work/answer/17266330?hl=en) | Since **September 30, 2026**, private apps installed on unmanaged, Play Protect-certified Android devices must be associated with a verified developer identity to remain installable and receive updates. Fully managed devices and Work Profiles are exempt. The page says Play Console does not require separate package-name registration; the Android Developer Console path requires identity verification and package registration. Developer verification is a device-side install rule and does **not** expand the Data safety form exemption. |
| [Android Enterprise developer guide](https://developer.android.com/work/guide) | Explains work profiles, cross-profile file sharing, managed configurations, and enterprise-device testing. This is Android implementation guidance, not Play policy or a basis for the Data safety exemption; its full site/API link tree remains open. |

**Scope boundary:** The Data safety Help article lists private apps as a specific form exemption; these operations guides help identify organization-restricted distribution. They do not establish that every Managed Google Play app, enterprise-managed public app, or device is exempt from Data safety, the Developer Program Policy, User Data, the DDA, or Android developer verification. Private distribution, form eligibility, Play review, and device-side developer verification are separate checks. Per-URL access states are in the source audit ledger; account-only Admin/EMM steps and the full Android Enterprise API tree remain partial.

The article also contains same-page anchors to definitions/FAQs, example screenshots, and Help Center navigation. Those are not separate policy pages; screenshots are examples subject to change, and Help sidebar suggestions are tracked separately from direct policy links.

## Help sidebar link audit

The Data safety Help sidebar lists nine related entries, one of which is this article itself. The other eight are navigation suggestions rather than Data safety clauses. Their policy/release relationships are mapped below; per-URL access states remain in the source ledger.

| Sidebar destination | Relationship to Data safety and review |
| --- | --- |
| [Manage your app’s orders and issue refunds](https://support.google.com/googleplay/android-developer/answer/2741495) | Full body and a standalone summary are available; this is order/refund operations. Developer refund/subscription duties are in [Payments and subscriptions](../payments/payments-and-subscriptions.en-US.md) and do not change Data safety definitions. |
| [Create and set up your app](https://support.google.com/googleplay/android-developer/answer/9859152) | The body and identifiable direct links were audited in Play Console app setup. It covers declarations, listing, and release preparation, not Data safety policy. |
| [Get started with Play Console](https://support.google.com/googleplay/android-developer/answer/6112435?hl=en) | Opened from the sidebar. It summarizes account creation, the Developer Distribution Agreement, account types, identity verification, personal-account testing/device verification, and publishing resources; DDA, account information/type, testing, and device-verification targets have separate topics/audits. Its “early 2024” device-verification rollout wording is historical; use Developer verification, Play Console account requirements, and current Console notices. Signup is login-gated; other Android, feature, and support descendants were not all traversed. |
| [Pre-review checks](https://support.google.com/googleplay/android-developer/answer/14807773?hl=en) | The Simplified Chinese sidebar-parameter route returned Cache miss; the canonical English target has a full-body review and a pre-review workflow summary. It helps surface issues early but does not guarantee a review outcome or replace policy text. |
| [Required information to create a developer account](https://support.google.com/googleplay/android-developer/answer/13628312) and [Choose a developer account type](https://support.google.com/googleplay/android-developer/answer/13634885) | Both bodies have independent audits. Organization identity details/D-U-N-S and account-type routing for finance, health, VPN, and government apps connect to the account-verification and relevant policy topics. |
| [Set up an open, closed, or internal test](https://support.google.com/googleplay/android-developer/answer/9845334) | Body reviewed. It explains test-track operations; Data safety exempts apps active only on internal testing, while other apps must assess form eligibility under the article’s rules. |
| [Add preview assets to showcase your app](https://support.google.com/googleplay/android-developer/answer/9866151) | Body and device-specific descendants were audited and connected to Store listing best practices. Listing assets and data declarations are separate control areas. |

The Play Academy, Help Community, and Contact us links clicked from the English/Chinese articles are separately recorded as training, community, or account-support routes; none replaces policy text.

## FAQ change log

- **December 5, 2023:** Added the UPI badge section.
- **March 31, 2023:** Updated the internal-testing scope, removed launch-era timeline text, and expanded “App interactions” to include screenshots taken.
- **August 24 and July 20, 2022:** Recorded the internal-testing exemption and launch-era review warnings/independent-review availability. These are historical rollout notes, not current deadlines.
- **June 28 and April 26, 2022:** Added the SDK Index, PolicyBytes video, SDK-provider guidance, System services, and troubleshooting for listing updates that do not appear.
- **April 8, 2022; February 24, 2022; December 14, 2021:** Updated the Photos and videos label, several data-type/purpose names, the ephemeral-processing definition and FAQs; separated sexual orientation from gender identity and moved gender identity into the other-personal-information example.

The log describes Help-article revisions and the 2022 launch. The article later removed most launch-timeline dates; do not treat old rollout milestones as current declaration deadlines.

## Related pages and sources

- [User Data policy](../user-data/user-data.en-US.md)
- Sensitive permissions and APIs
- Health apps, health data, and Health Connect
- Third-party SDK requirements and safe integration
- Official: [SDK Requirements](https://support.google.com/googleplay/android-developer/answer/13323374?hl=en)
- [Account deletion requirements](https://support.google.com/googleplay/android-developer/answer/13327111?hl=en)
- Official: [Data safety form (English; body reviewed)](https://support.google.com/googleplay/android-developer/answer/10787469?hl=en) · [Simplified Chinese page (redirects to zh-Hans; body reviewed; AI-translation notice shown)](https://support.google.com/googleplay/android-developer/answer/10787469?hl=zh-CN)

## Coverage status

The official English body, FAQs, and change log were reviewed on October 22, 2026. The Simplified Chinese `zh-Hans` body was reviewed on October 23, 2026, including key definitions and form fields. Both locales preserve the ephemeral-processing wording divergence; the CSV example's conditional field was checked but does not establish that the conflict is resolved. Policy- and implementation-relevant direct links were opened or have their access limits recorded and are connected to local topics. Remaining work is deeper technical/API, legal, sidebar, course, and account-only descendants. Infinite recursion is not claimed as complete. On refresh, prioritize newly added FAQs, change-log entries, and current Console-form guidance.

<!-- kb-audit-start -->
<details>
<summary>📋 View source snapshot, import batch notes & additional metadata (Click to expand)</summary>

> **Import note (Google batch 1).** The body is the paraphrased summary from the already separated 2026-10-24 Google Play knowledge-base snapshot. It is not a verbatim copy of a Google page. The English official page is the source of truth. `snapshot_checked_at` records the review date from the imported snapshot; `kb_checked_at` is the repository update / Hub updated date, not a full live reread; this import did not re-open the live official pages. Phrases such as “this knowledge base,” “this library,” and “local topic” describe coverage inside that snapshot, not the set of pages imported into this repository. Relative snapshot links to topics, link graphs, ledgers, or CSVs that are not in this repository are kept as text mentions. Relative links that target the six topics in this batch now point at the hub files. This is an operational summary of the Play Console form Help article. It does not replace the User Data policy, the Developer Distribution Agreement, or the Developer Program Policy. The snapshot records that `hl=zh-CN` redirects to `hl=zh-Hans`, and that the Chinese Help page warns content may be AI-translated. Use the English article and the current Console form where field labels are ambiguous. Both locales still leave an unexplained form-field boundary between the general ephemeral-processing rule and a narrower FAQ. Technical, course, media, and signed-in Console descendants remain partial, so `status` is `partial`. The Phase 1 baseline in this directory uses a different check date (2026-11-26): [Data Safety baseline](data-safety-baseline.en-US.md). Evidence level: `operational`.

**Additional snapshot & sub-source metadata:**

- `snapshot_id`: play.data-safety
- `snapshot_package`: GooglePlay-KnowledgeBase-2026-10-24-review.zip

> **Date-track note.** `snapshot_checked_at` is the imported snapshot review date `2026-10-24`; `kb_checked_at` is the repository update / Hub updated date, not a full live reread; this page has no `live_checked_at` because this import did not reopen the live official pages.

</details>
<!-- kb-audit-end -->
