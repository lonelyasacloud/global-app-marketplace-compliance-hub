---
id: google-play.store-listing-best-practices
platform: google-play
language: en-US
authority: operational
status: current
kb_checked_at: 2026-12-06
snapshot_checked_at: 2026-10-24
review_due: 2027-03-06
effective_date: current listing guidance; metadata policy is normative; no 2027-01-27
regions: [global]
topics: [store-listing, metadata, screenshots, preview-video, best-practices]
source_url: https://support.google.com/googleplay/android-developer/answer/13393723?hl=en
source_url_zh: https://support.google.com/googleplay/android-developer/answer/13393723?hl=zh-Hans
coverage_status: detailed-summary
risk: medium
owner: platform-google
---

# Google Play Store Listing and Asset Best Practices

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](store-listing-best-practices.zh-CN.md) · 📍 **Navigate:** [Google Play Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `operational` (Official operational guidance) · **Status:** `current` · **Hub updated:** `2026-12-06` · **Snapshot checked:** `2026-10-24` · **Review due:** `2027-03-06` · **Effective:** `current listing guidance; metadata policy is normative; no 2027-01-27` · **Official source:** [Primary Source](https://support.google.com/googleplay/android-developer/answer/13393723?hl=en) · [Simplified Chinese](https://support.google.com/googleplay/android-developer/answer/13393723?hl=zh-Hans)
> This page is imported from a historical snapshot; **Hub updated** does not mean the full live official page was reread. Re-verify the live official source before making a release decision.
<!-- kb-alert-end -->

For the end-to-end checklist across store listing, reviewer access, testing, and rejection remediation, see [App publishing readiness and best practices](../app-publishing-readiness/app-publishing-readiness.en-US.md). This topic expands on listing copy, image/video assets, and device-specific specifications.

**Reviewed: 2026-10-24.** This topic summarizes Google's store-listing best-practices article and its “Add preview assets” Help page. The first gives content and policy guidance but expressly says it is not an exhaustive view of all policies; the second separates required specifications from recommendations for icons, short descriptions, feature graphics, screenshots, and video. Asset rules vary by device type and Play surface, so check the live source before publishing.

Reopened the [preview-assets Help page](https://support.google.com/googleplay/android-developer/answer/9866151?hl=en) on October 24, 2026. Uploaded assets also appear on testing tracks. Developers can turn off “External marketing” in Store settings to limit promotion across Google-owned properties. Missing a mandatory requirement can lead to app removal or suspension; “Highly recommended” items primarily affect display/promotion eligibility and do not by themselves change the store listing page. Uploading assets also grants Google the promotional license described in section 6 of the Developer Distribution Agreement, so confirm that you hold the rights needed to grant it.

## Listing copy: accurate, concise, and verifiable

- An **app title** may contain up to 30 characters. It should be distinctive and accurately describe the app. The title, developer name, and icon must not imply an authorization, affiliation, or official status that does not exist.
- A **short description** may contain up to 80 characters and should communicate the app's core purpose and value. A **full description** may contain up to 4,000 characters. Do not repeat the short description in the full one or use keyword lists, unrelated word blocks, excessive repetition, unclear formatting, or impossible feature claims.
- Focus on the app's real functionality and distinctive value. Attribute endorsements or quotations to a clear source; anonymous or unattributed testimonials and unsupported claims such as “best” or “number one” are not allowed.
- Titles, descriptions, images, and videos must not advertise prices, discounts, limited-time deals, rankings, awards, or download counts. Avoid all caps, irrelevant emoji, and repeated special characters used to attract attention. All localized listings remain subject to the Metadata and other policies and must describe what users actually get in that market.
- Store listings should be suitable for general audiences. If artwork or copy may appeal to children, the target-audience declaration must match. A low content rating does not replace Families, privacy, or age-gating obligations.

## Preview assets: required items and recommendations

Google's asset page distinguishes **requirements for publishing** from **recommendations** that can affect promotion and display eligibility. Violating requirements may lead to asset removal or app suspension; failing a recommendation generally does not remove the listing but may affect how assets appear or promotional opportunities.

| Asset | Key requirements | Recommendations and policy boundaries |
| --- | --- | --- |
| App icon | 32-bit PNG with alpha; 512 × 512 px; maximum 1,024 KB. | No ranking, price, Play category badge, or misleading symbol; follow Android/Play icon specifications. |
| Short description | Required; maximum 80 characters. | Explain the core function in simple language. Avoid keyword stuffing, repetition, price/promotional or ranking/award claims, download/install calls to action, unrelated symbols, and time-sensitive claims; localize by market. |
| Feature graphic | Required; JPEG or 24-bit PNG without alpha; 1,024 × 500 px. | Center the focal content and keep it clear of crop zones. Avoid tiny text, duplicating the app icon, unauthorized trademarks/characters, store badges, and price/ranking claims. Localize as appropriate and provide concise alt text. |
| Screenshots | Normally at least 2; JPEG or 24-bit PNG; each side 320–3,840 px; longest side no more than twice the shortest; up to 8 per device type. | Show the real app experience. Use taglines only when needed, occupying no more than 20% of the image. Avoid calls to action and ranking/award/price claims; provide alt text and localized assets. Large-screen, Wear OS, Android TV, Automotive, and XR have additional platform-specific counts, ratios, and dimensions. |
| Preview video | Optional but strongly recommended; games need one for some Play surfaces. Use a YouTube video URL. | Public or unlisted, embeddable, not private or age-restricted, with ads disabled. Show real experience in the first 10 seconds and aim for at least 80% representative footage; add captions and localization. Avoid ranking, discount, and call-to-action claims. XR video has separate formats and placements. |

Assets can appear across Play surfaces and device form factors, where they may be cropped or shown side by side. Check the actual supported surfaces—phone, tablet/Chromebook, TV, car, Wear OS, or XR—instead of reviewing only a phone preview. By submitting assets, developers grant Google publicity rights described in section 6 of the [Developer Distribution Agreement](../developer-distribution-agreement/developer-distribution-agreement.en-US.md); confirm you have the rights needed for that license.

## Related policies and child pages

| Direct child page/resource | Relationship to this topic | Review status |
| --- | --- | --- |
| [Manage your store listings Help topic](https://support.google.com/googleplay/android-developer/topic/3450987) | Parent index for store-listing/discovery settings. It lists seven destinations: category/tags, content ratings, preview assets, custom listings, this best-practices page, target audience/app content, and Play Shorts. | The index and all seven destinations were opened or cross-checked against existing body audits; descendants of those destinations remain incomplete. |
| [Metadata policy](https://support.google.com/googleplay/android-developer/answer/9898842) | Formal rules for titles, icons, descriptions, screenshots, and other metadata; prohibits misleading content, spammy keywords, anonymous testimonials, and ranking/price claims. | Body opened and summarized; cross-checked against this best-practices page. |
| [Add preview assets](https://support.google.com/googleplay/android-developer/answer/9866151) | Specifications, requirements, and recommendations for icons, short descriptions, feature graphics, device screenshots, and preview video. | Body opened and summarized by asset type; confirm device dimensions and eligibility on the live page. |
| [Categories and tags](https://support.google.com/googleplay/android-developer/answer/9859673) | The category should match the app's primary purpose. Select at most five tags, and make their relevance obvious from the listing or initial experience; do not use adjacent categories/tags to attract an audience that does not match the app. Reassess tags after significant content or functionality changes. The article also lists accessibility tags and Console steps. | Body opened; relevance, five-tag limit, significant-change review, and accessibility tags recorded. The full category catalogue and every Console step are not reproduced. |
| [Custom store listings](https://support.google.com/googleplay/android-developer/answer/9867158) | Up to 50 variants can target countries, keywords, ad traffic, or user segments. Custom listings are not auto-translated; contact details, privacy policy, and app category are shared across variants. Each variant must remain accurate and comply with metadata rules. | Reopened the English body on 2026-10-23 and attempted all 10 body-link targets; details cross-link to the [Custom Audiences topic](../custom-audiences-and-grouping-api/custom-audiences-and-grouping-api.en-US.md). |
| [Target audience and app content settings](https://support.google.com/googleplay/android-developer/answer/9867159) | Target age, audience content, and listing imagery must align; child audiences trigger additional Families duties. | Body opened; see the [Age restrictions and child safety topic](../age-restricted-child-safety/age-restricted-child-safety.en-US.md) for policy obligations. |
| [Content rating requirements](https://support.google.com/googleplay/android-developer/answer/9859655) ([bilingual topic](../content-ratings/content-ratings.en-US.md)) | Rating questionnaire, listing/ad suitability, regional ratings, and appeals; ratings do not replace age gating. | See the detailed Content Ratings topic; target audience, child ads, and local rating authorities are cross-linked there. |
| [App Promotion](https://support.google.com/googleplay/android-developer/answer/9899004) and [User Ratings, Reviews, and Installs](https://support.google.com/googleplay/android-developer/answer/9898684) ([bilingual topic](../user-ratings-reviews-installs/user-ratings-reviews-installs.en-US.md)) | Promotion cannot deceive or coerce users; developers must not reward positive reviews or manipulate installs, ratings, or ranking. | See the Ads and Promotion topic and the detailed ratings-policy topic; consult each current official policy. |
| [Deceptive Behavior](https://support.google.com/googleplay/android-developer/answer/17006354) and [Impersonation](https://support.google.com/googleplay/android-developer/answer/9888374) | Cover false functionality, improper categorization, false official status, and unauthorized affiliation claims. | Both bodies opened and summarized at entry level; they map to this page's misleading-asset rules. |
| [Intellectual Property Help topic](https://support.google.com/googleplay/android-developer/topic/9876963) → [Intellectual Property policy body](https://support.google.com/googleplay/android-developer/answer/9888072?hl=en) | This article directs developers to check IP and impersonation rules for icons, screenshots, and branded assets. The policy covers copyright, trademarks, patents, trade secrets, and other proprietary rights; it also prohibits encouraging or inducing infringement. Third-party listing assets need sufficient authorization. | Reopened both the topic index and policy body. The policy's copyright, counterfeit, trademark, and advance-notice paths are summarized in the [bilingual Intellectual Property topic](../intellectual-property/intellectual-property.en-US.md). The topic's embedded YouTube policy video (`x_kJ8Ye107k`) failed to fetch on this pass. |
| [Real-Money Gambling, Games, and Contests](https://play.google.com/about/restricted-content/gambling/) (current Help page: [answer/9877032](https://support.google.com/googleplay/android-developer/answer/9877032?hl=en)) | The article cites online gambling as a restricted-content example. This is not a general store-copy rule; the specialized policy applies when the app actually offers gambling-related products or services. | The linked legacy route redirected and was blocked by an access check on this pass. The canonical policy body was previously opened in full and all 53 direct targets were attempted; see the [Real-Money Gambling topic](../real-money-gambling/real-money-gambling.en-US.md). |
| [Google Play Policy Center](https://play.google.com/developer-content-policy/) and [Developer Distribution Agreement, section 6](../developer-distribution-agreement/developer-distribution-agreement.en-US.md) | The former indexes applicable policy; the latter governs brand features and Google's promotional use of submitted assets. | Both have separate KB summaries; this page does not replace the contract. |
| [Store Listing and Promotion policy topic](https://support.google.com/googleplay/android-developer/topic/9877064) and its [YouTube video](https://www.youtube.com/watch?v=DgZWhWBfsXc) | The policy topic indexes App Promotion, Metadata, Ratings/Reviews/Installs, Content Ratings, and News/Magazines; the video is training. | Topic page opened; the video URL is captured but automated retrieval failed. See the policy link graph (snapshot: `google-play-policy-link-graph-en.md`, not imported in this repository) for linked policy topics. |
| Play Academy: [Create a store listing](https://playacademy.exceedlms.com/student/activity/7240), [Comply with listing policies](https://playacademy.exceedlms.com/student/activity/7239), [Write app descriptions](https://playacademy.exceedlms.com/student/path/4916/activity/718278), and [Store Listing Certificate](https://playacademy.withgoogle.com/certificate) | Training covers listing elements, common policy mistakes, copywriting, user acquisition, and experiments; it is not an independent policy term. | Reopened this pass. Create a listing is a 7-minute beginner activity; the description activity is 25 minutes and lists content planning, common policy violations, and writing strategies; the certificate page says training/exam content was updated for current Play Console growth tools, and the exam is timed for five hours with no pause or backtracking. Lesson launch requires sign-in; the compliance course still returned Cache miss. |
| This article's [Help Community](https://support.google.com/googleplay/android-developer/community?help_center_link=CLu-sQYSJUJlc3QgcHJhY3RpY2VzIGZvciB5b3VyIHN0b3JlIGxpc3Rpbmc&hl=en) and [Contact us](https://support.google.com/googleplay/android-developer/gethelp) links | Support routes, not policy text and not a change to review requirements. | The community route returned Cache miss; Contact us redirected to sign-in-gated Play Console Help and Support. No request was submitted. |

### Further links from the preview-assets page

The following sources are one layer below the “Add preview assets” page. They help implement image rights, formats, device previews, and video requirements. Play Console operations and YouTube settings require account-owner verification.

| Child link | Content and relationship | Review status |
| --- | --- | --- |
| [Open, closed, or internal test tracks](https://support.google.com/googleplay/android-developer/answer/9845334) | Preview assets appear across testing tracks; explains track roles and testing distribution. | Body opened; tester groups, country targeting, and release descendants were not fully expanded. |
| Play Console [Store settings](https://play.google.com/console/developers/app/store-settings) and [Main store listing](https://play.google.com/console/developers/app/main-store-listing) | Where to upload assets and manage the external-marketing display option. | Both redirect to account sign-in; current configuration cannot be verified publicly. |
| [Google Play icon design specifications](https://developer.android.com/distribute/google-play/resources/icon-design-specifications) and [Adaptive app quality guidelines](https://developer.android.com/docs/quality-guidelines/adaptive-app-quality) | Branding/technical icon specifications and quality/adaptation for large-screen devices. | Both pages opened; the broader technical guidance is not itself Play policy. |
| [Android for Cars overview](https://developer.android.com/training/cars) and [Automotive OS emulator](https://developer.android.com/training/cars/testing/emulator) | Car form-factor adaptation and capturing generic emulator screenshots. | Pages opened; deeper automotive samples are not archived here. |
| YouTube [180°/360° video guidance](https://support.google.com/youtube/answer/6178631), [3D video guidance](https://support.google.com/youtube/answer/7278886), and [Unity Movie Recorder](https://docs.unity3d.com/Packages/com.unity.recorder@2.4/manual/RecorderMovie.html) | Formats and production tools for Android XR spatial previews. | Pages opened; their deeper production-document links are not recursively expanded as Play policy. |
| YouTube [turn off video ads](https://support.google.com/youtube/answer/6332943), [privacy settings](https://support.google.com/youtube/answer/157177), and [allow embedding](https://support.google.com/youtube/answer/6301625) | Preview videos must have ads disabled, be public/unlisted rather than private, and allow embedding on Play. | All three bodies opened and matched to the upload requirements; other YouTube Help descendants are not exhaustive. |

## Pre-release checklist

1. Compare each title, short/full description, developer identity, icon, screenshot, feature graphic, and video with the app version's real functionality.
2. Check character counts and file specifications; verify localization, crop-safe areas, asset rights, and alt text.
3. Search for language such as “free,” “discount,” “number one,” “best,” “official,” and “download” that can create promotional or misleading claims; inspect badges, logos, and implied endorsements in images.
4. Align target audience, content rating, child appeal, ads, and asset style. If children are in the audience, complete the applicable Families and data-protection work too.
5. Preview each supported device form factor, including large screens, Wear OS, TV, cars, and XR; these display and specification rules can change.

This is a bilingual paraphrase, not a verbatim full-text copy. Check current official pages and Play Console for audience, ratings, rights, and account-specific upload requirements.

<!-- kb-audit-start -->
<details>
<summary>📋 View source snapshot, import batch notes & additional metadata (Click to expand)</summary>

> **Import note (Google batch 7).** The body is the paraphrased summary from the already separated 2026-10-24 Google Play knowledge-base snapshot (`play.store-listing-best-practices`, reviewed 2026-10-24). It is not a verbatim copy of an official page. The English official source is the source of truth. `snapshot_checked_at` records the review date from the imported snapshot; `kb_checked_at` is the repository update / Hub updated date, not a full live reread; this import did not re-open the live official pages. Phrases such as “this knowledge base,” “this library,” and “local topic” describe coverage inside that snapshot, not the set of pages imported into this repository. Relative snapshot links to topics, link graphs, ledgers, or CSVs that are not in this repository are kept as text mentions. Relative links that target the Google batch 1–6 topics or these twelve batch 7 topics point at the hub files. Reviewed 2026-10-24. The English file uses `hl=en`. The Chinese source file records `hl=zh-CN` for the best-practices article, metadata, preview assets, categories, custom listings, target audience, the store-listing topic, test tracks, and several YouTube pages. The body records reopening the English preview-assets page. The snapshot does not record a line-by-line check of those `hl=zh-CN` routes or a failed fetch of the primary best-practices `hl=zh-CN` page. The Chinese hub text is an editorial paraphrase. Custom listings were reopened in English on 2026-10-23. A YouTube policy video on the intellectual-property directory failed to fetch. No 2027-01-27 date is recorded. The metadata policy is `normative`. Mandatory asset specifications are operational requirements; missing them can lead to removal or suspension. “Highly recommended” guidance and device-format instructions are implementation notes and do not by themselves remove a listing. Uploading assets grants the promotional license described in the Developer Distribution Agreement. This page is not an exhaustive policy list.

**Additional snapshot & sub-source metadata:**

- `snapshot_id`: play.store-listing-best-practices
- `snapshot_package`: GooglePlay-KnowledgeBase-2026-10-24-review.zip
- `source_url_metadata`: [https://support.google.com/googleplay/android-developer/answer/9898842?hl=en](https://support.google.com/googleplay/android-developer/answer/9898842?hl=en)
- `source_url_preview_assets`: [https://support.google.com/googleplay/android-developer/answer/9866151?hl=en](https://support.google.com/googleplay/android-developer/answer/9866151?hl=en)
- `source_url_categories`: [https://support.google.com/googleplay/android-developer/answer/9859673?hl=en](https://support.google.com/googleplay/android-developer/answer/9859673?hl=en)
- `source_url_custom_listings`: [https://support.google.com/googleplay/android-developer/answer/9867158?hl=en](https://support.google.com/googleplay/android-developer/answer/9867158?hl=en)
- `source_url_custom_audiences`: [https://support.google.com/googleplay/android-developer/answer/15854918?hl=en](https://support.google.com/googleplay/android-developer/answer/15854918?hl=en)
- `source_url_grouping_api`: [https://support.google.com/googleplay/android-developer/answer/14840298?hl=en](https://support.google.com/googleplay/android-developer/answer/14840298?hl=en)
- `source_url_grouping_integration`: [https://support.google.com/googleplay/android-developer/answer/15239759?hl=en](https://support.google.com/googleplay/android-developer/answer/15239759?hl=en)
- `source_url_premium_growth_tools`: [https://google.play/business/guides/premium-growth-tools/](https://google.play/business/guides/premium-growth-tools/)
- `source_url_promotional_content`: [https://google.play/business/programs/promotionalcontent/](https://google.play/business/programs/promotionalcontent/)
- `source_url_target_audience`: [https://support.google.com/googleplay/android-developer/answer/9867159?hl=en](https://support.google.com/googleplay/android-developer/answer/9867159?hl=en)
- `source_url_store_listing_policy_topic`: [https://support.google.com/googleplay/android-developer/topic/9877064?hl=en](https://support.google.com/googleplay/android-developer/topic/9877064?hl=en)
- `source_url_test_tracks`: [https://support.google.com/googleplay/android-developer/answer/9845334?hl=en](https://support.google.com/googleplay/android-developer/answer/9845334?hl=en)
- `source_url_icon_specifications`: [https://developer.android.com/distribute/google-play/resources/icon-design-specifications?hl=en](https://developer.android.com/distribute/google-play/resources/icon-design-specifications?hl=en)
- `source_url_adaptive_quality`: [https://developer.android.com/docs/quality-guidelines/adaptive-app-quality?hl=en](https://developer.android.com/docs/quality-guidelines/adaptive-app-quality?hl=en)
- `source_url_automotive`: [https://developer.android.com/training/cars?hl=en](https://developer.android.com/training/cars?hl=en)
- `source_url_automotive_emulator`: [https://developer.android.com/training/cars/testing/emulator?hl=en](https://developer.android.com/training/cars/testing/emulator?hl=en)
- `source_url_youtube_spatial_360`: [https://support.google.com/youtube/answer/6178631?hl=en](https://support.google.com/youtube/answer/6178631?hl=en)
- `source_url_youtube_3d`: [https://support.google.com/youtube/answer/7278886?hl=en](https://support.google.com/youtube/answer/7278886?hl=en)
- `source_url_unity_movie_recorder`: [https://docs.unity3d.com/Packages/com.unity.recorder@2.4/manual/RecorderMovie.html](https://docs.unity3d.com/Packages/com.unity.recorder@2.4/manual/RecorderMovie.html)
- `source_url_youtube_disable_ads`: [https://support.google.com/youtube/answer/6332943?hl=en](https://support.google.com/youtube/answer/6332943?hl=en)
- `source_url_youtube_privacy`: [https://support.google.com/youtube/answer/157177?hl=en](https://support.google.com/youtube/answer/157177?hl=en)
- `source_url_youtube_embed`: [https://support.google.com/youtube/answer/6301625?hl=en](https://support.google.com/youtube/answer/6301625?hl=en)
- `source_url_metadata_zh`: [https://support.google.com/googleplay/android-developer/answer/9898842?hl=zh-CN](https://support.google.com/googleplay/android-developer/answer/9898842?hl=zh-CN)
- `source_url_preview_assets_zh`: [https://support.google.com/googleplay/android-developer/answer/9866151?hl=zh-CN](https://support.google.com/googleplay/android-developer/answer/9866151?hl=zh-CN)
- `source_url_categories_zh`: [https://support.google.com/googleplay/android-developer/answer/9859673?hl=zh-CN](https://support.google.com/googleplay/android-developer/answer/9859673?hl=zh-CN)
- `source_url_custom_listings_zh`: [https://support.google.com/googleplay/android-developer/answer/9867158?hl=zh-CN](https://support.google.com/googleplay/android-developer/answer/9867158?hl=zh-CN)
- `source_url_target_audience_zh`: [https://support.google.com/googleplay/android-developer/answer/9867159?hl=zh-CN](https://support.google.com/googleplay/android-developer/answer/9867159?hl=zh-CN)
- `source_url_store_listing_policy_topic_zh`: [https://support.google.com/googleplay/android-developer/topic/9877064?hl=zh-CN](https://support.google.com/googleplay/android-developer/topic/9877064?hl=zh-CN)
- `source_url_test_tracks_zh`: [https://support.google.com/googleplay/android-developer/answer/9845334?hl=zh-CN](https://support.google.com/googleplay/android-developer/answer/9845334?hl=zh-CN)
- `source_url_icon_specifications_zh`: [https://developer.android.com/distribute/google-play/resources/icon-design-specifications?hl=zh-cn](https://developer.android.com/distribute/google-play/resources/icon-design-specifications?hl=zh-cn)
- `source_url_adaptive_quality_zh`: [https://developer.android.com/docs/quality-guidelines/adaptive-app-quality?hl=zh-cn](https://developer.android.com/docs/quality-guidelines/adaptive-app-quality?hl=zh-cn)
- `source_url_automotive_zh`: [https://developer.android.com/training/cars?hl=zh-cn](https://developer.android.com/training/cars?hl=zh-cn)
- `source_url_automotive_emulator_zh`: [https://developer.android.com/training/cars/testing/emulator?hl=zh-cn](https://developer.android.com/training/cars/testing/emulator?hl=zh-cn)
- `source_url_youtube_spatial_360_zh`: [https://support.google.com/youtube/answer/6178631?hl=zh-CN](https://support.google.com/youtube/answer/6178631?hl=zh-CN)
- `source_url_youtube_3d_zh`: [https://support.google.com/youtube/answer/7278886?hl=zh-CN](https://support.google.com/youtube/answer/7278886?hl=zh-CN)
- `source_url_youtube_disable_ads_zh`: [https://support.google.com/youtube/answer/6332943?hl=zh-CN](https://support.google.com/youtube/answer/6332943?hl=zh-CN)
- `source_url_youtube_privacy_zh`: [https://support.google.com/youtube/answer/157177?hl=zh-CN](https://support.google.com/youtube/answer/157177?hl=zh-CN)
- `source_url_youtube_embed_zh`: [https://support.google.com/youtube/answer/6301625?hl=zh-CN](https://support.google.com/youtube/answer/6301625?hl=zh-CN)

> **Date-track note.** `snapshot_checked_at` is the imported snapshot review date `2026-10-24`; `kb_checked_at` is the repository update / Hub updated date, not a full live reread; this page has no `live_checked_at` because this import did not reopen the live official pages.

</details>
<!-- kb-audit-end -->
