---
id: google-play.mobile-unwanted-software
platform: google-play
language: en-US
authority: normative
status: current
kb_checked_at: 2026-12-06
snapshot_checked_at: 2026-10-22
review_due: 2027-03-06
effective_date: current-policy
regions: [global]
topics: [muws, ad-fraud, hostile-downloader, social-engineering, invalid-traffic]
source_url: https://support.google.com/googleplay/android-developer/answer/9970222?hl=en
coverage_status: detailed-summary
risk: medium
owner: platform-google
---

# Mobile Unwanted Software (MUwS), ad fraud, and deceptive behavior

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](mobile-unwanted-software.zh-CN.md) · 📍 **Navigate:** [Google Play Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `normative` (Official normative rule) · **Status:** `current` · **Hub updated:** `2026-12-06` · **Snapshot checked:** `2026-10-22` · **Review due:** `2027-03-06` · **Official source:** [Primary Source](https://support.google.com/googleplay/android-developer/answer/9970222?hl=en)
> This page is imported from a historical snapshot; **Hub updated** does not mean the full live official page was reread. Re-verify the live official source before making a release decision.
<!-- kb-alert-end -->

**Reviewed October 22, 2026.** Google's Mobile Unwanted Software (MUwS) policy applies its unwanted-software principles to the Android/Google Play ecosystem. It covers apps, binary code, framework modifications, and included SDKs. Software need not be a conventional virus: deception, stealth installation, hidden core functionality, insecure data handling, unexpected system effects, ad fraud, or interference with the user experience can also raise policy concerns.

## General MUwS baseline

- **Deliver what was promised and explain behavior.** Apps should provide the functionality presented to users. Clearly disclose core purposes, bundled software, significant installation options, and system-setting changes; let users review and approve them.
- **Do not falsify device state or identity.** Do not use fake virus, system-failure, or security alerts to induce actions; impersonate another app/developer/entity; or make ads look like OS notifications.
- **Protect user data.** Disclose access, collection, use, and sharing; keep handling within reasonably expected, policy-compliant functionality; and secure the data. The app developer remains responsible for third-party SDK/code behavior.
- **Do not disrupt the device or other apps.** Do not interfere with normal device functions, redirect network traffic, suppress other apps' or OS security alerts, evade Play Protect, or weaken protections without the user's explicit informed direction.
- **Keep ads identifiable, dismissible, and based on genuine user intent.** Unexpected pop-ups, overlays, false close buttons, system-notification imitation, out-of-app ads, and other layouts that interrupt use or cause accidental clicks are prohibited or high risk.
- **Keep install, update, and removal user-controlled.** Do not silently download/install extra software, hide behavior, or conceal bundles. Uninstall should be clear and straightforward; do not deter removal with scare messages, fees, or a “hide instead of remove” default.

Google's general [Unwanted Software Policy](https://www.google.com/about/unwanted-software-policy.html) and [Software Principles](https://www.google.com/about/software-principles.html) provide background principles. The Google Play MUwS page is the direct source for Play distribution decisions. The linked Android.com MUwS page returned a cache miss in this review; its unread contents are not treated as additional Play requirements.

## Five Play policy branches

### 1. Hostile Downloaders

Code may be treated as a hostile downloader even if it is not itself unwanted software when it spreads other MUwS. The Help article lists two signals: reason to believe the code was made to spread MUwS and it has downloaded MUwS or contains code that could download/install apps; or at least **5%** of observed app downloads are MUwS, with a minimum sample of **500 observed downloads** (at least 25 MUwS downloads). The narrow browser/file-sharing clarification applies only when the app does not drive downloads and each software download is initiated by a consenting user.

### 2. Ad Fraud

Do not generate ad interactions that trick an ad network into believing traffic reflects genuine user interest. Examples include hidden/invisible ads, automatic or non-human clicks, fake install attribution, ads popping up outside the app interface, and false claims about device type, package name, or ad inventory. Integrating an ad SDK does not remove the developer's responsibility for implementation, actual traffic, and app-identity signals.

### 3. Unauthorized Use or Imitation of System Functionality

Apps and ads must not mimic or interfere with operating-system notifications or warnings. System-level notifications may be used only for integral app features and should clearly identify their source. Do not use OS notifications to promote unrelated apps or third-party services, or make alerts appear to come from the operating system.

### 4. Social Engineering

Apps must not pretend to be another app in order to deceive users into performing actions they intended for the original trusted app. The Help entry provides only this concise rule, without detailed examples. As a release review, inspect names, icons, interface, notifications, deep links, and key action flows for cases where a user's expected destination is replaced by another app.

### 5. Interactions with other Play policies

The MUwS article explicitly requires compliance with [User Data](https://support.google.com/googleplay/android-developer/answer/10144311?hl=en), [Sensitive Permissions and APIs](https://support.google.com/googleplay/android-developer/answer/16558241?hl=en), [Spyware](https://support.google.com/googleplay/android-developer/answer/14745000?hl=en), and [SDK Requirements](https://support.google.com/googleplay/android-developer/answer/13323374?hl=en). Ads also fall under the [Ads policy](https://support.google.com/googleplay/android-developer/answer/9857753?hl=en). See this library's [User Data](../user-data/user-data.en-US.md), [Sensitive Permissions](../sensitive-permissions/sensitive-permissions.en-US.md), [Spyware](../spyware-and-data-exfiltration/spyware-and-data-exfiltration.en-US.md), third-party SDK ([Google Play third-party SDK requirements and safe integration](../sdk-requirements/sdk-requirements.en-US.md)), and [Ads](../ads-and-advertising/ads-and-advertising.en-US.md) topics.

## Ad Fraud: invalid traffic and implementation best practices

Play's [Ad Fraud policy](https://support.google.com/googleplay/android-developer/answer/9969955?hl=en) defines fraud as ad interactions that trick a network into believing traffic reflects genuine user interest. Examples include hidden ads, automatic/bot clicks, fake install attribution, out-of-app pop-ups, and false app identity. Its linked AdMob [Invalid traffic](https://support.google.com/admob/answer/3342054?hl=en) guidance covers deliberate and accidental clicks/impressions, including publishers clicking live ads, repeated or encouraged clicks, deceptive/accidental placements, and bot traffic. Publishers remain responsible even when a third party generates invalid traffic without their knowledge; high invalid traffic may limit ad serving, suspend, or disable an AdMob account. AdMob monetization-account actions differ from Play app-distribution enforcement.

The opened [How you can prevent invalid activity](https://support.google.com/admob/answer/3342099?hl=en) article recommends:

1. Use Google test ads or test devices in development; never click live ads in your own app. The current [Android test ads guide](https://developers.google.com/admob/android/next-gen/test-ads) and [iOS test ads guide](https://developers.google.com/admob/ios/test-ads) cover demo units, test devices, and mediation testing. The Android page reports an October 20, 2026 update; iOS simulators are automatically test devices.
2. Segment traffic reports by app, ad unit, and country; monitor source and user-behavior changes and investigate anomalies.
3. Avoid low-quality ad networks or app-promotion partners that may introduce invalid traffic.
4. Follow AdMob's [Implementation guidance](https://support.google.com/admob/answer/2936217?hl=en), [Banner ad guidance](https://support.google.com/admob/answer/6128877?hl=en), and [Interstitial ad guidance](https://support.google.com/admob/answer/6066980?hl=en): use natural transition points, reserve stable ad space, avoid placing ads next to interactive controls/content, prevent induced or accidental clicks, and choose the right format/placement for the device.
5. Google's [Ad Traffic Quality Resource Center](https://www.google.com/ads/adtrafficquality/) describes invalid-traffic detection and defenses. It and the AdMob implementation articles are ecosystem best practices, not a separate Play Console declaration form.

Test-ad and traffic-quality guidance helps implement the policy. AdMob invalid-traffic account action and Play app-policy enforcement are related but distinct processes.

### AdMob account actions and direct descendants

The body of AdMob's [Invalid traffic](https://support.google.com/admob/answer/3342054?hl=en) article links to invalid-activity defenses, AdMob/AdSense publisher rules, account suspension and disablement, finalized earnings, and reporting. These are AdMob monetization resources, not Google Play app-distribution policy. The page also has a YouTube link titled “Encouraging accidental clicks | Google Publisher Policies,” but the browser did not return its destination URL, so its address and video contents are not inferred.

| Target | Summary, relationship, and access |
| --- | --- |
| [How Google prevents invalid activity](https://support.google.com/admob/answer/3342135?hl=en) | Describes automated filtering and human review without disclosing account-level detection details. This concerns AdMob traffic review, not Play app review. |
| [How you can prevent invalid activity](https://support.google.com/admob/answer/3342099?hl=en) | The direct child gives operational advice on test ads, traffic-source monitoring, reputable partners, and preventing accidental clicks. Its Android/iOS test ads, Firebase Analytics, and placement-guide links are inventoried below. |
| [AdMob behavioral policies](https://support.google.com/admob/answer/2753860) | Places publisher participation, bans on self-clicking/artificially inflated clicks, placement, and account closure under AdSense/AdMob publisher terms; page lists an August 16, 2024 update. It is not Google Play Developer Program Policy. |
| [Account suspended for invalid activity](https://support.google.com/admob/answer/6213019) | Describes a suspension period for investigating traffic sources, blocking suspicious traffic, and correcting implementation. The page says this type of suspension is not appealable; continued issues can lead to limited serving or account disablement. |
| [Account disabled for invalid activity](https://support.google.com/admob/answer/6197403) | The page allows an appeal through the original account but gives no guarantee of reinstatement; publishers disabled for invalid activity may not open another account. It links to the public [invalid-traffic appeal form](https://support.google.com/adsense/contact/appeal_form_adsense_admob), which asks for publisher identity/ID, active app or site, traffic acquisition and promotion, policy issues, suspected invalid-traffic causes, corrective steps, and traffic logs. Reviews usually take 72 business hours but may take a week or longer; reinstatement is not guaranteed and further appeals may not be considered. |
| [Estimated vs finalized earnings](https://support.google.com/admob/answer/6147072) | Month-end finalized earnings adjust for invalid clicks/impressions and may refund advertisers; reporting time zones may also cause small differences. This explains AdMob settlement, not Play app removal. |
| [Report invalid traffic form](https://support.google.com/admob/contact/invalid_activity) | A separate form for reporting suspected third-party invalid traffic; it redirects to Google sign-in, so fields are not publicly readable. Do not confuse it with the account-disablement appeal form in the row above. |
| [Invalid-traffic appeal form](https://support.google.com/adsense/contact/appeal_form_adsense_admob) | Used to appeal account-disablement decisions by the Ad Traffic Quality team. Visible fields ask for publisher identity/ID, active app or site, purchased traffic and promotion, policy issues, suspected causes, corrective measures, and traffic logs. The page says review usually takes 72 business hours but may take a week or more; restoration is not guaranteed and further appeals may not be considered. |

### Further descendants of the appeal form

| Target | Summary, relationship, and scope |
| --- | --- |
| [Find your publisher ID](https://support.google.com/adsense/answer/105516) | The publisher ID requested by the appeal form can be found in the AdSense account, Help Center account page, official email, or ad code. This is form-filling help, not Play policy. |
| [AdSense account closed by Google for invalid traffic](https://support.google.com/adsense/answer/57153) | The general AdSense account-action page explains appeals, no new account after a denied invalid-traffic closure, and a 30-day final-payment calculation hold where applicable; ad serving may take up to 48 hours to resume after reinstatement. These payment terms are stated for AdSense and do not automatically apply to AdMob or Play. |
| [Top invalid traffic and policy violations that lead to account closure](https://support.google.com/adsense/answer/2660562) | Lists common but non-exhaustive AdSense/publisher causes such as self/repeated clicks, bot or purchased traffic, incentivized traffic, ad-serving manipulation, accidental-click placement, and improper app embedding; it also includes website-content rules. Treat it as monetization risk guidance, not Google Play policy text. |

### Direct descendants of the prevention guide

| Target | Summary, relationship, and access |
| --- | --- |
| [Android test ads](https://developers.google.com/admob/android/next-gen/test-ads) · [iOS test ads](https://developers.google.com/admob/ios/test-ads) | Use Google demo ad units or test-device mode during development instead of clicking live ads; replace demo IDs before release. Android and iOS simulators/devices have different test setup, and mediated networks need their own test configuration. This is AdMob account-safety guidance, not a Play Console declaration. |
| [About Firebase and AdMob](https://support.google.com/admob/answer/3508177?hl=en) | Explains that linking an app to Firebase and integrating Analytics can share AdMob revenue/user metrics and enable reporting. This is an optional product workflow, not a policy requirement. |
| [Android Analytics SDK route](https://developers.google.com/analytics/devguides/collection/firebase/android/start) and [iOS Analytics SDK route](https://developers.google.com/analytics/devguides/collection/firebase/ios/start) → current [Firebase Analytics getting started](https://firebase.google.com/docs/analytics/get-started) | Both platform routes redirect to the current unified guide. It has many platform/API descendants; this topic records its traffic-investigation relationship but does not claim a complete technical subtree. |
| [Ad Traffic Quality Resource Center](https://www.google.com/ads/adtrafficquality/) | Provides background on traffic quality and invalid activity; it is not a Play Console declaration. |
| [Implementation](https://support.google.com/admob/answer/2936217?hl=en) · [Banner](https://support.google.com/admob/answer/6128877?hl=en) · [Interstitial](https://support.google.com/admob/answer/6066980?hl=en) | The prevention article directly recommends these three placement guides; the eight related Help Center implementation pages are inventoried below. These are AdMob implementation guidance, distinct from Play app policy. |

### Ad placement guidance: distinguish policy from implementation advice

AdMob's implementation Help Center lists eight related guides: [Implementation](https://support.google.com/admob/answer/2936217?hl=en), [Banner](https://support.google.com/admob/answer/6128877?hl=en), [Discouraged banner implementations](https://support.google.com/admob/answer/6275345?hl=en&ref_topic=2936214), [Recommended banner implementations](https://support.google.com/admob/answer/6275335?hl=en&ref_topic=2936214), [300x250 banner](https://support.google.com/admob/answer/6293636?hl=en&ref_topic=2936214), [Interstitial](https://support.google.com/admob/answer/6066980?hl=en), [Disallowed interstitial implementations](https://support.google.com/admob/answer/6201362), and [Recommended interstitial implementations](https://support.google.com/admob/answer/6201350). All eight bodies have now been opened. The [recommended interstitial guide](https://support.google.com/admob/answer/6201350) recommends placing interstitials at natural breaks, preferably before a break page rather than after a user taps Continue; it also suggests a short pause after high-frequency tapping and accounting for ad latency/preloading. Its direct Android/iOS SDK guides were also opened and summarized; SDK samples/API descendants remain selectively followed. This is AdMob placement guidance, not an additional Play Ads rule.

- **Banner ads:** Recommendations include clear separation from interactive controls/content, a non-clickable border, reserving a fixed ad area so late loading does not shift app content, and adaptive banners for different screen sizes. AdMob identifies proximity to controls as a high accidental-click risk. Floating over content or scrolling over a menu is explicitly labeled against AdMob policy. The 300x250 guide also prohibits ads that imitate or cover app content, appear on dead-end screens, or sit beside navigation, chats, galleries, gameplay controls, or custom close buttons. It distinguishes discouraged examples from those expressly against policy; discouraged placement can still cause invalid traffic or limited ad serving.
- **Interstitial ads:** Do not show interstitials at app launch or exit; place them at natural breaks between content. AdMob also says to show at most one interstitial after every two in-app user actions, not after every click/swipe or immediately after another interstitial, and not to block core content or navigation. [App open ads](https://support.google.com/admob/answer/9620632) are a separate format designed for app launch/return, not a general exception to interstitial rules. Check applicable AdMob and Play policies; apps that comply with the Families Policy are not eligible to use app open ads.
- **Technical implementation:** The [Android banner SDK guide](https://developers.google.com/admob/android/banner) and [Android](https://developers.google.com/admob/android/interstitial)/[iOS](https://developers.google.com/admob/ios/interstitial) interstitial SDK guides were opened; they cover test ads, load timing, and ad-format implementation. These technical documents include many SDK/API references, code samples, platform branches, and navigation links. This topic does not reproduce code or claim that technical grandchildren are exhaustive; consult official documentation for the SDK version being shipped.
- **Videos and unread targets:** Links to [banner best practices](https://www.youtube.com/watch?v=yTnqcz6RJ-4), [interstitial best practices](https://www.youtube.com/watch?v=Ccrj8D0m1KA), [the banner-overlap violation explanation](https://www.youtube.com/watch?v=KsPhOYShSPw), and [the unexpected-interstitial violation explanation](https://www.youtube.com/watch?v=C5FW0lRAT3k) are recorded, but automated retrieval failed. The invalid-traffic article's “Encouraging accidental clicks” video link did not return a destination URL when opened; the Android.com MUwS page returned a cache miss. The recommended-interstitial implementation page is now open, not blocked.

## Direct-link and page-relationship audit

| Parent / target | Review and relationship |
| --- | --- |
| [MUwS policy](https://support.google.com/googleplay/android-developer/answer/9970222?hl=en) | Full English body opened; summarizes transparency, data protection, user experience, Play Protect, ads, and SDK responsibility. The Chinese URL returned a cache miss, so the Chinese summary is paraphrased from English. |
| [MUwS Help Center directory](https://support.google.com/googleplay/android-developer/topic/9969691?hl=en&ref_topic=9858052) | Directory opened; lists MUwS, Hostile Downloaders, Ad Fraud, system-function imitation, and Social Engineering. It also links the official [training video](https://www.youtube.com/watch?v=MUhH5h8YgL4) (automated fetch failed) and the [Android.com policy page](https://www.android.com/mobile-unwanted-software-policy/) (cache miss). |
| [Hostile Downloaders](https://support.google.com/googleplay/android-developer/answer/11189134?hl=en) | Full English body opened; includes the 5% threshold, minimum observed sample of 500, and user-initiated-download condition for browsers/file-sharing apps. Chinese page could not be retrieved. |
| [Ad Fraud](https://support.google.com/googleplay/android-developer/answer/9969955?hl=en) | Full English body opened; examples include hidden ads, automatic clicks, fake install attribution, out-of-app pop-ups, and false package/device identity. Chinese URL returned a cache miss. |
| [Unauthorized Use or Imitation of System Functionality](https://support.google.com/googleplay/android-developer/answer/9969861?hl=en) | Full English body opened; restricts imitation of notifications/warnings and allows system notifications for integral app features with clear attribution. Chinese URL returned a cache miss. |
| [Social Engineering](https://support.google.com/googleplay/android-developer/answer/10148323?hl=en) | English body opened; it contains one concise rule against impersonating another app to deceive users into actions meant for the trusted app. Chinese URL was inaccessible. |
| Google's [Unwanted Software Policy](https://www.google.com/about/unwanted-software-policy.html) and [Software Principles](https://www.google.com/about/software-principles.html) | Both full bodies opened. They provide background on transparent installation, removal, behavior, data disclosure, and bundles; their scope is broader than Play MUwS and they are not treated as additional Play procedures. |
| [User Data](https://support.google.com/googleplay/android-developer/answer/10144311?hl=en), [Sensitive Permissions](https://support.google.com/googleplay/android-developer/answer/16558241?hl=en), [Malware](https://support.google.com/googleplay/android-developer/answer/9888380?hl=en), [Spyware](https://support.google.com/googleplay/android-developer/answer/14745000?hl=en), [SDK Requirements](https://support.google.com/googleplay/android-developer/answer/13323374?hl=en) | Directly referenced targets have readable bodies or local topic summaries. The older permissions link redirects to current `answer/16558241`. Their full contents are tracked in their own topics rather than copied here. |
| [Ads policy](https://support.google.com/googleplay/android-developer/answer/9857753?hl=en) | Full English body opened; includes deceptive/disruptive ads, ad fraud, content-rating fit, Families, and location-based advertising; see the local [Ads topic](../ads-and-advertising/ads-and-advertising.en-US.md). |
| Ad Fraud → [Invalid traffic](https://support.google.com/admob/answer/3342054?hl=en) → [How you can prevent invalid activity](https://support.google.com/admob/answer/3342099?hl=en) | The Play policy, invalid-traffic article, and prevention guide were opened. Direct descendants include test ads, Android/iOS Analytics routes, Firebase/AdMob reporting, account actions, and placement guidance. All eight format/placement guide bodies are now open after retrying the recommended-interstitial page; deeper Analytics/API descendants remain partial. |
| [How Google prevents invalid activity](https://support.google.com/admob/answer/3342135?hl=en) and [Ad Traffic Quality Resource Center](https://www.google.com/ads/adtrafficquality/) | Both opened. The first summarizes automated filtering and human review without exposing detection details; the Resource Center describes traffic-quality work and is not a developer declaration requirement. |
| AdMob [Implementation](https://support.google.com/admob/answer/2936217?hl=en), [Banner](https://support.google.com/admob/answer/6128877?hl=en), [Discouraged banner](https://support.google.com/admob/answer/6275345?hl=en&ref_topic=2936214), [Recommended banner](https://support.google.com/admob/answer/6275335?hl=en&ref_topic=2936214), [Banner 300x250](https://support.google.com/admob/answer/6293636?hl=en&ref_topic=2936214), [Interstitial](https://support.google.com/admob/answer/6066980?hl=en), [Disallowed interstitial](https://support.google.com/admob/answer/6201362), and [Recommended interstitial](https://support.google.com/admob/answer/6201350) | All eight side-directory implementation guides are inventoried and all eight bodies have now been opened; banner-overlap and unexpected-interstitial video links remain unread. AdMob's [policies and restrictions](https://support.google.com/admob/answer/6128543) describes the separate monetization-program rules. Android banner and Android/iOS interstitial SDK guides opened; their code samples and deeper technical links remain incomplete. |

## Release checklist

1. Inventory app code, SDKs, remote code, downloaders/updaters, ad partners, and backend flows for silent installs, bundles, or unexpected actions.
2. Inspect names, icons, notifications, OS prompts, loading and exit flows for deception, fake system alerts, fake virus warnings, and impersonation of trusted apps.
3. Reconcile user-data/permission purposes, disclosure/consent, SDK behavior, privacy-policy content, and Data safety; never induce users to disable Play Protect.
4. Ensure ads are visible, in-app, dismissible, and not placed for accidental clicks; all clicks and install attributions should result from genuine user intent.
5. Use test ads during development; monitor traffic by source, country, and ad unit; review downloader and ad-SDK supply chains.

**Coverage boundary:** The MUwS and four sub-policy English bodies were opened. Most Simplified Chinese targets returned cache misses, so Chinese text is paraphrased from the English official sources. Related User Data, permissions, SDK, Spyware, and Ads pages are covered in other topics. The invalid-traffic branch includes AdMob invalid-traffic/prevention/enforcement guidance, the Google Resource Center, Android/iOS test ads, Firebase/Analytics references, all eight ad-format Help Center guides, and several Android/iOS SDK implementation pages; the recommended interstitial guide is now open. The invalid-traffic article's accidental-click video target URL was not returned by the browser; banner-overlap, unexpected-interstitial, and MUwS-training videos also remain unread. Analytics platform docs, iOS banner, SDK samples, and third-party technical descendants remain incomplete. This is not a claim of recursive closure.

<!-- kb-audit-start -->
<details>
<summary>📋 View source snapshot, import batch notes & additional metadata (Click to expand)</summary>

> **Import note (Google batch 4).** The body is the paraphrased summary from the already separated 2026-10-24 Google Play knowledge-base snapshot (`play.mobile-unwanted-software`, reviewed 2026-10-22). It is not a verbatim copy of an official page. The English official source is the source of truth. `snapshot_checked_at` records the review date from the imported snapshot; `kb_checked_at` is the repository update / Hub updated date, not a full live reread; this import did not re-open the live official pages. Phrases such as “this knowledge base,” “this library,” and “local topic” describe coverage inside that snapshot, not the set of pages imported into this repository. Relative snapshot links to topics, link graphs, ledgers, or CSVs that are not in this repository are kept as text mentions. Relative links that target the Google batch 1–3 topics or these twelve batch 4 topics point at the hub files. The snapshot says the English MUwS body was opened and the Chinese URL returned a cache miss, so the Chinese summary is paraphrased from English. The Chinese Hostile Downloaders page could not be fetched. The Chinese URLs for Ad Fraud and system-functionality imitation returned cache misses. The Chinese Social Engineering URL was inaccessible. Those failed fetches are not a policy change. The Chinese hub text is the snapshot’s editorial paraphrase, not Google’s published Chinese page text. No future-effective date is recorded for this policy. The Android test-ads documentation is labeled updated 2026-10-20, and the AdMob behavioral-policy page is labeled 2024-08-16. Those are source-page dates, not new Play deadlines. Play’s MUwS and ad-fraud rules are `normative`. AdMob invalid traffic, placement guides, test ads, and account suspension or disablement are operational or implementation notes for a separate monetization-account system. They are not Play app removal or suspension. Google’s general Unwanted Software Policy and Software Principles are background principles, not an extra Play-specific procedure.

**Additional snapshot & sub-source metadata:**

- `snapshot_id`: play.mobile-unwanted-software
- `snapshot_package`: GooglePlay-KnowledgeBase-2026-10-24-review.zip

> **Date-track note.** `snapshot_checked_at` is the imported snapshot review date `2026-10-22`; `kb_checked_at` is the repository update / Hub updated date, not a full live reread; this page has no `live_checked_at` because this import did not reopen the live official pages.

</details>
<!-- kb-audit-end -->
