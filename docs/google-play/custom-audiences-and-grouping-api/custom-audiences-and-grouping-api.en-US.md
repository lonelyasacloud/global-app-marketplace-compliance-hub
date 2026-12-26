---
id: google-play.custom-audiences-and-grouping-api
platform: google-play
language: en-US
authority: operational
status: current
kb_checked_at: 2026-12-06
snapshot_checked_at: 2026-10-23
review_due: 2027-03-06
effective_date: operational-help; no future Play policy date
regions: [global]
topics: [custom-audiences, grouping-api, store-listing, promotional-content, privacy]
source_url: https://support.google.com/googleplay/android-developer/answer/15854918?hl=en
coverage_status: detailed-summary
risk: medium
owner: platform-google
---

# Google Play Custom Audiences and Grouping API

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](custom-audiences-and-grouping-api.zh-CN.md) · 📍 **Navigate:** [Google Play Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `operational` (Official operational guidance) · **Status:** `current` · **Hub updated:** `2026-12-06` · **Snapshot checked:** `2026-10-23` · **Review due:** `2027-03-06` · **Effective:** `operational-help; no future Play policy date` · **Official source:** [Primary Source](https://support.google.com/googleplay/android-developer/answer/15854918?hl=en)
> This page is imported from a historical snapshot; **Hub updated** does not mean the full live official page was reread. Re-verify the live official source before making a release decision.
<!-- kb-alert-end -->

**Reviewed October 23, 2026.** This page summarizes Play Console Help for custom store listings and custom audiences. These documents describe growth tools and workflows for eligible developers; they are not a general policy exemption or a guarantee that every app can use the feature.

This topic uses the readable English Help bodies as its source. The corresponding `?hl=zh-CN` pages were inaccessible in this fetch, so the Chinese version is a bilingual paraphrase of the English source, not a verified Google Chinese translation.

## Distinguish the two audience sources

Custom store listings can show different copy and assets by country or region, pre-registration status, search keyword, ad traffic, or user segment; up to 50 custom listings can be created. Each listing must accurately describe the app and follow Metadata and other applicable policies. Custom listings are not automatically translated, so developers need to provide translations for target languages. Contact details, the privacy policy, and app category are shared across listings. See [Store Listing and Asset Best Practices](../store-listing-best-practices/store-listing-best-practices.en-US.md).

Play Console custom audiences have two data sources:

1. **CSV email lists:** Help requires at least 5,000 addresses in the original file. Matching usually takes about 24 hours. An audience expires after 90 days and must be refreshed with a new file containing more than 5,000 addresses. If the match count falls below the threshold or the audience expires, events using it may pause. This is a product eligibility condition; it does not give the developer a legal basis to collect, upload, or market to those email addresses.
2. **Google Play Grouping API:** Developers use tags to describe user attributes or behavior, then define audience rules in Console and target Play Store content. The documentation currently describes tag-based targeting for Promotional Content; access is limited to selected eligible partners.

## Grouping API privacy and security constraints

- On first use, Play displays a notice to the user about the data exchange. Google provides opt-out controls, which the documentation links to [My Activity](https://myactivity.google.com/myactivity). This does not mean an app can skip its own applicable disclosure, consent, or Data safety assessment.
- When an app creates a persona from its own user/profile identity, the persona must be an opaque encrypted or hashed string without sensitive or personally identifying information. User tags must also exclude sensitive or personally identifiable data such as names, passport numbers, health data, or ethnicity.
- For apps, the server must verify a generated token before it can be used to write tags. Verification is a mandatory security step. The SDK call requires the app to be in the foreground and surfaces a first-use notice. Games and ordinary apps use different token-generation flows.
- The integration guide states a 30-day token TTL and a 90-day tag TTL. It also specifies persona/tag size and tag-key limits. These values may change; check the current integration guide.
- Both email lists and Grouping API associate audience/user-tag data with Play Store targeting. Review the actual data flow against [User Data](../user-data/user-data.en-US.md) and the [Data safety form](../data-safety/data-safety.en-US.md): if the app or an included SDK collects/transmits email, user IDs, or tags, check transparency, purpose limitation, prominent disclosure/consent where applicable, and consistency with the privacy policy and Data safety declaration. Data safety lists email address as Personal info and includes advertising/marketing and personalization as purposes. Whether a developer's separate Console upload of an external CSV belongs in a specific app form cannot be inferred from this feature Help article alone; determine that from the app's actual processing and the form's definitions.

## Relationship to Promotional Content and eligibility

Promotional Content can surface offers, limited-time events, new content, and major updates on a store listing and other Play surfaces. Custom audiences can target eligible events to a specific group. See [promotional content](../promotional-content-and-best-practices/promotional-content-and-best-practices.en-US.md). This is separate from ordinary store listing assets shown without audience targeting.

The [Premium growth tools eligibility page](https://google.play/business/guides/premium-growth-tools/) lists requirements such as developer-account good standing, app category, active installs, MAU, and spend, and describes temporary access for some new games. Metrics and supported categories can change. The existence of a custom-audience Help page does not mean the feature is enabled for a particular Console account. Account permissions and audience status require authorized access.

## Direct links reviewed

| Source-page link | Relationship to this topic | Review status |
| --- | --- | --- |
| [Custom store listings](https://support.google.com/googleplay/android-developer/answer/9867158?hl=en) | Store listing variants for user/market targeting; says listings are not auto-translated, allows up to 50, and identifies fields shared across variants. | Full English body opened; all 10 body-link targets attempted. Pre-registration, ads, translation, assets, custom audiences, and eligibility targets were opened or cross-checked against existing topics; Console, community, and support routes were limited by sign-in or fetch errors. |
| [Define custom audiences](https://support.google.com/googleplay/android-developer/answer/15854918?hl=en) | CSV email lists and Grouping API are the two audience sources; includes the 5,000-address threshold, ~24-hour matching, and 90-day refresh rule. | Full English body opened; body targets attempted. Console requires sign-in, the community route returned Cache miss, and the support page redirects to account-specific support. |
| [Play Grouping API overview](https://support.google.com/googleplay/android-developer/answer/14840298?hl=en) | Explains targeting, first-use notice, My Activity opt-out, eligibility, and app/game integration differences. | Full body opened; key eligibility, privacy-control, integration, and permission destinations attempted; Console setup requires sign-in. |
| [Grouping API integration guide](https://support.google.com/googleplay/android-developer/answer/15239759?hl=en) | Details tokens, personas, server verification, tag writes, expiration, SDK, and game flows. | The 523-line body was opened. This page captures privacy/security-relevant requirements; the full tree of Cloud API, SDK, Play Games Services, code samples, and technical references has not been exhausted. The shared Drive code library and dynamic API documents are not policy obligations. |
| [Premium growth tools](https://google.play/business/guides/premium-growth-tools/) and [Promotional Content](https://google.play/business/programs/promotionalcontent/) | Confirm feature eligibility and its promotion use within Google Play. | Both public pages opened; their training, marketing, and site-navigation links are not Developer Program Policy clauses. |
| [My Activity](https://myactivity.google.com/myactivity) | User-control destination linked by the Grouping API article. | The destination opened and requires sign-in to manage personal settings; only its public purpose is recorded, not any account state. |
| Policy cross-check: [User Data](https://support.google.com/googleplay/android-developer/answer/10144311?hl=en) and [Data safety](https://support.google.com/googleplay/android-developer/answer/10787469?hl=en) | User Data requires transparency and purpose limitation for app/SDK data practices, and prominent disclosure/consent where the use is outside reasonable user expectations. Data safety lists email address under Personal info and includes Advertising or marketing and Personalization as purposes. | Both current English bodies reopened in this pass; User Data opened through the Data safety article's policy link. This cross-check does not determine which field applies to a separate external CSV upload. |

### Body links from the custom store listings article

| Direct target | Content and relationship to the parent | Review status |
| --- | --- | --- |
| [Pre-registration Help](https://support.google.com/googleplay/android-developer/answer/9859047?hl=en) | Describes pre-launch campaigns; the body says each campaign lasts at most 90 days, and up to two apps/games may be in pre-registration at a time. It also links review preparation, assets/translations, ad declarations, and billing/rewards setup. | Body opened; summary and release workflow are in the [testing and release topic](../publishing/play-release-workflow.en-US.md). Many Console and technical descendants remain incomplete. |
| [Google Ads: Create a campaign](https://support.google.com/google-ads/answer/6324971) | Explains ad objectives and campaign setup; custom listings can keep the store assets aligned with an ad campaign. This is Google Ads implementation help, not Play policy. | Body opened; the wider Google Ads help tree is outside Play policy clauses. |
| [Translate and localize](https://support.google.com/googleplay/android-developer/answer/9844778?hl=en) | Covers store listing, in-app product, and app-string translations; complements the no-automatic-translation limitation for custom listings. | Body opened; summarized in the existing app setup and release topic [app setup](../play-console-app-setup/play-console-app-setup.en-US.md). |
| Google Ads App Campaign link | Custom listings can be associated with an ad group. Clicking the link returned Internal Error without exposing a verifiable destination address. | Target unreadable; neither content nor exact URL was inferred. |
| [AdMob](https://admob.google.com/home/resources/what-is-admob/) | Advertising platform overview; the parent says ad-targeted custom listings may vary by traffic source. | Page opened; a product overview is not a Play eligibility rule. |
| [Custom audiences Help](https://support.google.com/googleplay/android-developer/answer/15854918?hl=en) and [graphic assets Help](https://support.google.com/googleplay/android-developer/answer/9866151?hl=en) | Expand audience targeting and asset specifications, respectively. The custom-listing article also links to its own create-listing and listing-group steps. | Both destinations opened; asset points are in the local store-listing topic; same-page anchors were deduplicated. |
| [Play Console](https://play.google.com/console) | Operational entry point for creating and publishing listings. | The generic route redirected to a public Google Play for business page; actual app configuration requires Console sign-in. |
| Help Community and [Contact us](https://support.google.com/googleplay/android-developer/gethelp) | Support channels, not policy sources. | Community click timed out; the support page redirects to account-specific Console Help and Support. |

### Body descendants from Custom Audiences and Grouping API

| Direct target | Relationship | Review status |
| --- | --- | --- |
| [Premium growth tools eligibility](https://google.play/business/guides/premium-growth-tools/) and [Promotional Content](https://google.play/business/programs/promotionalcontent/) | The first explains tool eligibility by account standing, app category, and active installs/MAU/spend metrics; the second describes offers, time-limited events, new content, and major updates on Play. | Both public bodies opened; thresholds, supported categories, and product pages can change and should be rechecked before action. |
| [Grouping API overview](https://support.google.com/googleplay/android-developer/answer/14840298?hl=en) and [integration guide](https://support.google.com/googleplay/android-developer/answer/15239759?hl=en) | Explain how tag-based audiences target Promotional Content and outline the app/game token, persona, server, and SDK flows. | Both Help bodies opened; privacy/security-relevant parts of the integration guide are summarized here. |
| [Play account permissions](https://support.google.com/googleplay/android-developer/answer/9844686?hl=en) and [View app statistics](https://support.google.com/googleplay/android-developer/answer/139628?hl=en) | Managing audiences requires the relevant Play Console permission; reports can show activity performance by audience. | Both bodies opened; account permissions and actual match counts require an authorized Console user. |
| [My Activity](https://myactivity.google.com/myactivity) | Opt-out control destination provided by the Grouping API documentation. | Page opened and shows a sign-in requirement; no personal settings or account state was accessible. |
| Cloud/API and game setup: [Google Cloud Console](https://console.cloud.google.com/), [API Keys overview](https://docs.cloud.google.com/api-keys/docs/overview), [Play Games Services start](https://developer.android.com/games/pgs/start), [server access](https://developer.android.com/games/pgs/android/server-access), [Recall integration](https://developer.android.com/games/pgs/recall/recall-setup), [Console setup](https://developer.android.com/games/pgs/console/setup), and [publish game changes](https://developer.android.com/games/pgs/console/publish) | These descendants cover OAuth, server login, Recall, API keys, and publishing; they do not change Play User Data rules. | Pages opened; Google Cloud Console requires sign-in. The shared Drive code example returned Internal Error; its contents were not inferred. |
| [Grouping token API reference](https://developer.android.com/games/services/web/api/rest/v1/accesstokens/generatePlayGroupingApiToken), [Recall token API reference](https://developer.android.com/games/services/web/api/rest/v1/accesstokens/generateRecallPlayGroupingApiToken), and the [Google APIs public definitions repository](https://github.com/googleapis/googleapis) | Describe game token-generation endpoints and the public API definitions repository. | API pages and GitHub repository opened; they are technical descendants and their full API/source trees are not reproduced. The Help article's shared Drive code attachment remains unreadable. |
| Play Console setup, reports, Help Community, and support | Configure project association/permissions, inspect reports, or request assistance. | Console routes require sign-in; some dynamic report links did not expose readable content; community/support fetches failed. |

**Scope boundary:** This topic covers policy-relevant body links from the reviewed pages and key privacy/security descendants of the Grouping API. It does not recursively capture shared footers, site navigation, every Google Cloud/Play Games API reference, or account-only screens. Per-URL states for existing and restricted targets are in the source-page audit (snapshot: `../source-page-audit.csv`, not imported in this repository) and recursive link graph (snapshot: `../google-play-policy-link-graph-en.md`, not imported in this repository).

<!-- kb-audit-start -->
<details>
<summary>📋 View source snapshot, import batch notes & additional metadata (Click to expand)</summary>

> **Import note (Google batch 5).** The body is the paraphrased summary from the already separated 2026-10-24 Google Play knowledge-base snapshot (`play.custom-audiences-and-grouping-api`, reviewed 2026-10-23). It is not a verbatim copy of an official page. The English official source is the source of truth. `snapshot_checked_at` records the review date from the imported snapshot; `kb_checked_at` is the repository update / Hub updated date, not a full live reread; this import did not re-open the live official pages. Phrases such as “this knowledge base,” “this library,” and “local topic” describe coverage inside that snapshot, not the set of pages imported into this repository. Relative snapshot links to topics, link graphs, ledgers, or CSVs that are not in this repository are kept as text mentions. Relative links that target the Google batch 1–4 topics or these eight batch 5 topics point at the hub files. The snapshot uses the readable English Help bodies. The corresponding `?hl=zh-CN` pages were inaccessible in that fetch. The Chinese hub text is a paraphrase of the English source, not a verified Google Chinese translation and not a checked Chinese official page. That access failure is not a policy change. No future-effective Play policy date is recorded. The 5,000-address threshold, about 24-hour matching, 90-day audience expiry, 30-day token TTL, and 90-day tag TTL are product parameters recorded in the Help articles; the integration guide says values may change. They are not Play policy effective dates, and a CSV threshold is not a legal basis to collect or upload email addresses. These pages describe growth tools for eligible developers. They are operational Console guidance, not a Developer Program Policy exemption and not a guarantee that every account can use the feature. User Data and Data safety obligations stay on their own pages and remain `normative` there.

**Additional snapshot & sub-source metadata:**

- `snapshot_id`: play.custom-audiences-and-grouping-api
- `snapshot_package`: GooglePlay-KnowledgeBase-2026-10-24-review.zip
- `source_url_custom_listings`: [https://support.google.com/googleplay/android-developer/answer/9867158?hl=en](https://support.google.com/googleplay/android-developer/answer/9867158?hl=en)
- `source_url_grouping_api`: [https://support.google.com/googleplay/android-developer/answer/14840298?hl=en](https://support.google.com/googleplay/android-developer/answer/14840298?hl=en)

> **Date-track note.** `snapshot_checked_at` is the imported snapshot review date `2026-10-23`; `kb_checked_at` is the repository update / Hub updated date, not a full live reread; this page has no `live_checked_at` because this import did not reopen the live official pages.

</details>
<!-- kb-audit-end -->
