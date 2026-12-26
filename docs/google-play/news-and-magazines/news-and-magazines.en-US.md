---
id: google-play.news-and-magazines
platform: google-play
language: en-US
authority: normative
status: current
kb_checked_at: 2026-12-06
snapshot_checked_at: 2026-10-22
review_due: 2027-03-06
effective_date: declaration required since 2025-08-27; that start date has passed; no future effective date
regions: [global]
topics: [news, magazines, declaration, content-freshness, publishing]
source_url: https://support.google.com/googleplay/android-developer/answer/9935326?hl=en
source_url_zh: https://support.google.com/googleplay/android-developer/answer/9935326?hl=zh-Hans
coverage_status: detailed-summary
risk: medium
owner: platform-google
---

# Google Play News and Magazine Apps

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](news-and-magazines.zh-CN.md) · 📍 **Navigate:** [Google Play Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `normative` (Official normative rule) · **Status:** `current` · **Hub updated:** `2026-12-06` · **Snapshot checked:** `2026-10-22` · **Review due:** `2027-03-06` · **Effective:** `declaration required since 2025-08-27; that start date has passed; no future effective date` · **Official source:** [Primary Source](https://support.google.com/googleplay/android-developer/answer/9935326?hl=en) · [Simplified Chinese](https://support.google.com/googleplay/android-developer/answer/9935326?hl=zh-Hans)
> This page is imported from a historical snapshot; **Hub updated** does not mean the full live official page was reread. Re-verify the live official source before making a release decision.
<!-- kb-alert-end -->

## Scope and declaration

Primary sources are the official [News & Magazines policy](https://support.google.com/googleplay/android-developer/answer/9935326) and the [requirements guide for news and magazine apps](https://support.google.com/googleplay/android-developer/answer/10523915), reviewed October 22, 2026. The policy defines scope as an app declaring itself News/Magazine in Play Console, or one both listed in Play's News and Magazine category and describing itself as news/magazine in its title, icon, developer name, or description. The implementation guide separately lists prior declaration, category, and self-description characteristics, and says Console may prompt apps with any or all of them; the two pages' boundary wording is not identical. The conservative approach is to follow the live Console prompt and ask official support when uncertain. Complete a separate declaration for each in-scope app and update it when information changes.

Examples include news, newspaper, magazine, breaking-news, local-news, and news/magazine aggregator apps, including AI-assisted aggregators. Examples the guide lists as out of scope include general media aggregators, media-streaming apps, apps primarily containing user-generated content such as social media, and apps primarily selling goods or services; media-streaming apps that offer programs including news are also listed as out of scope. Because category, naming, and functionality interact, use the live Console prompt and official guide when the boundary is unclear.

The declaration has been required since **August 27, 2025**. The guide says developers unable to meet the Console-specified time may request an extension through their Console profile; eligibility and the actual deadline must be checked in the account. Answers must describe the app and parent news/magazine entity and must be kept current by the developer.

### Separate declaration article: fields and relationships

The official [How to declare a news and magazine app](https://support.google.com/googleplay/android-developer/answer/16189314?hl=en) article says the declaration may request contact details, the parent entity and its type, and may ask about the app's focus, affiliations, editorial guidelines, and awards. The listed entity types are public/government, commercial/private, community/not-for-profit, and other. If the app serves another news entity, declare that legal entity as appropriate. Editorial standards, memberships, and awards are possible background questions, not universal eligibility prerequisites.

The article describes an aggregator as an app whose all or majority of content comes from third parties, including AI news aggregators; these apps should clearly identify third-party sources. The contact URL must be accessible and current, easy to find in the app, and provide at least email or phone contact. Social links alone do not comply. Make a separate declaration for each app and update it after changes to the entity, content, or contact details.

The declaration article also links back to the [News & Magazines policy](https://support.google.com/googleplay/android-developer/answer/9935326?hl=en), its [requirements guide](https://support.google.com/googleplay/android-developer/answer/10523915?hl=en), and [Play Console Requirements](https://support.google.com/googleplay/android-developer/answer/10788890?hl=en). The Console declaration route and a UNESCO classification link did not resolve to reviewable target URLs in this reader pass; their form fields/classification details are not claimed as publicly verified. The Console Requirements topic covers developer-account identity duties and does not replace the news declaration.

## Content, transparency, and monetization

| Area | Requirement |
| --- | --- |
| Article sources | Identify each article's source, including at least the original publisher or author. Where individual bylines are not customary, list the app as the original publisher. Aggregators must also explain third-party publishing sources. |
| Freshness | Do not provide static content. Apps providing current events/news are expected to update regularly and keep content no more than 30 days old. Other news/magazine apps should update regularly and keep content no more than three months old to remain in the category. Show each article's last-published date. |
| Contact | Provide clear, easy-to-find, current contact information in-app through a URL, using the same URL entered in Console. Provide at least an email or phone number; social links alone do not comply. |
| Paid content | If membership or a subscription is required, show an in-app preview before purchase. |
| Monetization | Ads and other marketing can be used, but affiliate marketing or ad revenue must not be the app's primary purpose. The primary purpose must not be to sell products/services or generate ad revenue. |
| Play declaration | Each in-scope app must complete and maintain its declaration. Information about the app and entity may be consistent with store-listing metadata. |

## Direct links and relationships

| Target | Role on the source page | Review status |
| --- | --- | --- |
| [Requirements for news and magazine apps](https://support.google.com/googleplay/android-developer/answer/10523915) | The policy page's detailed scope, declaration timeline, and implementation guidance. | Full body opened and used as the second primary source; high-value descendants are listed below. |
| [How to declare a news and magazine app](https://support.google.com/googleplay/android-developer/answer/16189314) | Declaration fields, parent-entity types, aggregator identification, contact details, and per-app maintenance. | Full body opened and integrated here; its signed-in Console route did not resolve publicly. |
| [Play Console declaration entry](https://play.google.com/console/developers/app/app-content) | Submit or edit the app declaration. | Requires developer-account sign-in; form fields and account state cannot be verified publicly. |
| [Google Play Terms of Service (consumer terms)](https://play.google.com/about/play-terms/) | This URL opens consumer terms for using Google Play (the page is dated July 29, 2026 and previews a November 17, 2026 update), not the Developer Distribution Agreement. | For the developer contract, use the separate [bilingual Developer Distribution Agreement topic](../developer-distribution-agreement/developer-distribution-agreement.en-US.md); do not treat consumer terms as the developer agreement. |
| [Journalism Trust Initiative (JTI)](https://journalismtrustinitiative.org/) | Third-party industry/regulatory context cited by the news declaration guide; the home page describes JTI as an initiative promoting media transparency and reducing misinformation. | Home page opened; this does not show that Play requires a news app to obtain JTI certification. |
| [JTI standard in detail](https://journalismtrustinitiative.org/jti-the-standard/) | Describes JTI principles and clauses around journalism ethics, governance, editorial independence, organization identity/ownership/management, revenue transparency, and public accountability. | Opened; a third-party standard/certification framework, not Google Play policy or an eligibility condition. |
| [CEN-CENELEC CWA 17493:2019](https://www.cencenelec.eu/media/CEN-CENELEC/CWAs/ICT/cwa17493.pdf) | The JTI standards page links to this 55-page Workshop Agreement on ethical journalism and organizational transparency/governance. The PDF expressly says it is not an official standard developed by CEN and its members. | PDF opened and disclaimer checked; paraphrased here without reproducing the full standard or exhaustively tracing its citations. |
| [India Ministry of Information and Broadcasting](https://mib.gov.in/) | The guide's note says publishers of news and current-affairs content may have to provide Google Play account details under Rule 18 of India's 2021 Intermediary and Digital Media Rules. | The government portal timed out in this review; its context remains attributed to the Play guide and is not legal advice. |

The news policy branch links to the JTI home page, whose standards page links onward to CWA 17493. This external chain supplies journalism-industry transparency context but adds no separate Google Play certification obligation. JTI enrollment navigation and the CWA’s general citations are not Play policy text and are not expanded without limit. The India government portal timed out; the Rule 18 note remains attributed only to Google’s own guide. Help Center community, support, survey, and image elements on the policy page are not independently verifiable policy text. Console and form fields still require account access. Both public article bodies were read; every item in their related-content sidebars has not yet been archived.

## Release checklist

- [ ] Review app title, icon, developer name, description, store category, and existing Console answers to determine whether each app triggers a separate declaration.
- [ ] Complete a separate declaration per in-scope app; update it after changes to content, entity, or contact details.
- [ ] Show each article's original source/byline and publication date; identify third-party publishers in aggregated content.
- [ ] Keep current-news content within 30 days and other news/magazine content within three months, with a regular update plan.
- [ ] Make in-app contact information easy to find and consistent with the Console URL; provide a preview before a paywall.
- [ ] Review ads, affiliate revenue, and the app's primary purpose to ensure advertising is not its main business purpose.

## Related topics

- [Store listing and asset best practices](../store-listing-best-practices/store-listing-best-practices.en-US.md)
- [Ads and promotion](../ads-and-advertising/ads-and-advertising.en-US.md)
- [Play Console Requirements](../play-console-requirements/play-console-requirements.en-US.md)

<!-- kb-audit-start -->
<details>
<summary>📋 View source snapshot, import batch notes & additional metadata (Click to expand)</summary>

> **Import note (Google batch 6).** The body is the paraphrased summary from the already separated 2026-10-24 Google Play knowledge-base snapshot (`play.news-and-magazines`, reviewed 2026-10-22). It is not a verbatim copy of an official page. The English official source is the source of truth. `snapshot_checked_at` records the review date from the imported snapshot; `kb_checked_at` is the repository update / Hub updated date, not a full live reread; this import did not re-open the live official pages. Phrases such as “this knowledge base,” “this library,” and “local topic” describe coverage inside that snapshot, not the set of pages imported into this repository. Relative snapshot links to topics, link graphs, ledgers, or CSVs that are not in this repository are kept as text mentions. Relative links that target the Google batch 1–5 topics or these nine batch 6 topics point at the hub files. Reviewed 2026-10-22. The Chinese source file records `hl=zh-CN` URLs for the policy, the requirements guide, and the declaration article, and the Chinese body cites those routes. The English file uses `hl=en`. The snapshot does not record a failed `hl=zh-CN` fetch and does not record a line-by-line Chinese-versus-English check. The Chinese hub text is the snapshot’s editorial paraphrase. The declaration has been required since 2025-08-27. That start date has passed and is current. No future effective date and no 2027-01-27 date are recorded. The India MIB portal timed out. Rule 18 context stays attributed to the Play guide and is not legal advice. The Console declaration route and the UNESCO classification link did not resolve to a publicly checkable destination. The News policy is `normative`. Declaration steps are operational. JTI and CWA 17493 are industry context, not a Play certification requirement. The CWA PDF says it is not an official CEN standard.**

**Additional snapshot & sub-source metadata:**

- `snapshot_id`: play.news-and-magazines
- `snapshot_package`: GooglePlay-KnowledgeBase-2026-10-24-review.zip
- `source_url_requirements`: [https://support.google.com/googleplay/android-developer/answer/10523915?hl=en](https://support.google.com/googleplay/android-developer/answer/10523915?hl=en)
- `source_url_declaration`: [https://support.google.com/googleplay/android-developer/answer/16189314?hl=en](https://support.google.com/googleplay/android-developer/answer/16189314?hl=en)
- `source_url_jti`: [https://journalismtrustinitiative.org/](https://journalismtrustinitiative.org/)
- `source_url_jti_standard`: [https://journalismtrustinitiative.org/jti-the-standard/](https://journalismtrustinitiative.org/jti-the-standard/)
- `source_url_jti_cwa`: [https://www.cencenelec.eu/media/CEN-CENELEC/CWAs/ICT/cwa17493.pdf](https://www.cencenelec.eu/media/CEN-CENELEC/CWAs/ICT/cwa17493.pdf)
- `source_url_india_mib`: [https://mib.gov.in/](https://mib.gov.in/)
- `source_url_requirements_zh`: [https://support.google.com/googleplay/android-developer/answer/10523915?hl=zh-CN](https://support.google.com/googleplay/android-developer/answer/10523915?hl=zh-CN)
- `source_url_declaration_zh`: [https://support.google.com/googleplay/android-developer/answer/16189314?hl=zh-CN](https://support.google.com/googleplay/android-developer/answer/16189314?hl=zh-CN)

> **Date-track note.** `snapshot_checked_at` is the imported snapshot review date `2026-10-22`; `kb_checked_at` is the repository update / Hub updated date, not a full live reread; this page has no `live_checked_at` because this import did not reopen the live official pages.

</details>
<!-- kb-audit-end -->
