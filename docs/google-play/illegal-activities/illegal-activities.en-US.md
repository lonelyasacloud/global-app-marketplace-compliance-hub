---
id: google-play.illegal-activities
platform: google-play
language: en-US
authority: normative
status: current
kb_checked_at: 2026-12-06
snapshot_checked_at: 2026-10-22
review_due: 2027-03-06
effective_date: current-policy
regions: [global]
topics: [restricted-content, illegal-activity, drugs, alcohol, tobacco, local-law]
source_url: https://support.google.com/googleplay/android-developer/answer/9878877?hl=en
coverage_status: detailed-summary
risk: medium
owner: platform-google
---

# Google Play Illegal Activities policy

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](illegal-activities.zh-CN.md) · 📍 **Navigate:** [Google Play Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `normative` (Official normative rule) · **Status:** `current` · **Hub updated:** `2026-12-06` · **Snapshot checked:** `2026-10-22` · **Review due:** `2027-03-06` · **Official source:** [Primary Source](https://support.google.com/googleplay/android-developer/answer/9878877?hl=en)
> This page is imported from a historical snapshot; **Hub updated** does not mean the full live official page was reread. Re-verify the live official source before making a release decision.
<!-- kb-alert-end -->

**Reviewed October 22, 2026.** The official rule is short and broad: Google Play does not allow apps that facilitate or promote illegal activities. The page gives three common examples:

- Facilitating the sale or purchase of illegal drugs.
- Depicting or encouraging minors to use or sell drugs, alcohol, or tobacco.
- Instructions for growing or manufacturing illegal drugs.

These are examples, not an exhaustive list. Review app functionality, content, catalogs, ads, and transaction flows for facilitation of unlawful activity, and confirm applicable law in every target market. The absence of an activity from these three examples does not establish permission, and legality in one region does not create worldwide permission. This article does not define a complete catalog of illegal conduct, regional exceptions, or a general declaration workflow.

## Implementation review

1. Inspect search, catalog, cart, booking, payment, delivery/pickup, and external-store links for actual assistance with illegal transactions.
2. For drug-, alcohol-, and tobacco-related content, verify age controls, target markets, and presentation/advertising context; also apply the [Inappropriate Content policy](../inappropriate-content/inappropriate-content.en-US.md).
3. Separately review gambling, financial, health, and crypto features under their specific Play policies and local regulators; this short article does not replace those rules.
4. Where the applicable rule or law is unclear, record the market, feature, and source evidence, then obtain local legal and Play Console support guidance before release.

## Page links and navigation

The Illegal Activities article body contains no outbound policy-resource links. Its Help Center navigation rail lists the Restricted Content index and nine sibling articles. These are category/sidebar navigation, not links in the policy body. The index target `https://support.google.com/googleplay/android-developer/topic/9877466?hl=en&ref_topic=9858052` returned HTTP 429 in this review. The following relevant sibling links are recorded here; the remaining sibling entries are listed in the [Inappropriate Content topic](../inappropriate-content/inappropriate-content.en-US.md).

| Sibling navigation target | Relationship |
| --- | --- |
| [Inappropriate Content](https://support.google.com/googleplay/android-developer/answer/9878810?hl=en) | English and Chinese bodies were opened; the local [bilingual topic](../inappropriate-content/inappropriate-content.en-US.md) covers drug, tobacco/alcohol, and dangerous-product overlap. |
| [Financial Services](https://support.google.com/googleplay/android-developer/answer/9876821?hl=en) | Illegal activity can overlap with regulated financial products/lending; see [Financial services and loans](../financial-services-and-loans/financial-services-and-loans.en-US.md). |
| [Real-Money Gambling, Games, and Contests](https://support.google.com/googleplay/android-developer/answer/9877032?hl=en) | Check licensing, market restrictions, and real-money game rules separately; see [Real-Money Gambling](../real-money-gambling/real-money-gambling.en-US.md). |
| [User Generated Content](https://support.google.com/googleplay/android-developer/answer/9876937?hl=en) | Users may post illegal trading offers or instructions; see [UGC moderation](../user-generated-content/user-generated-content.en-US.md). |
| [Health Content and Services](https://support.google.com/googleplay/android-developer/answer/16679511?hl=en) | Drug, cessation, and treatment claims may also implicate health rules; see Health apps ([Health apps, health data, and Health Connect](../health-apps-and-health-connect/health-apps-and-health-connect.en-US.md)). |
| [Blockchain-based Content](https://support.google.com/googleplay/android-developer/answer/13607354?hl=en) | See [Crypto assets and NFTs](../crypto-assets-and-nfts/crypto-assets-and-nfts.en-US.md) for tokenized/transactional features. |
| [Age-Restricted Content and Functionality](https://support.google.com/googleplay/android-developer/answer/16302250?hl=en) | Apply age restrictions in parallel when content involves minors and alcohol/tobacco. |

## Related topics

- [Inappropriate Content](../inappropriate-content/inappropriate-content.en-US.md) · [Real-Money Gambling](../real-money-gambling/real-money-gambling.en-US.md) · [Financial services and loans](../financial-services-and-loans/financial-services-and-loans.en-US.md)
- [Country and region distribution](../country-specific-distribution/country-specific-distribution.en-US.md) · [UGC moderation](../user-generated-content/user-generated-content.en-US.md)

**Coverage boundary:** The English body was opened in full. The Chinese URL returned a cache miss, so the Chinese summary is paraphrased from the official English body and retains the Chinese source URL for later review. The policy body has no child links; its bottom Restricted Content sidebar is inventoried here. This does not establish recursive coverage of each sidebar destination or its descendants.

<!-- kb-audit-start -->
<details>
<summary>📋 View source snapshot, import batch notes & additional metadata (Click to expand)</summary>

> **Import note (Google batch 4).** The body is the paraphrased summary from the already separated 2026-10-24 Google Play knowledge-base snapshot (`play.illegal-activities`, reviewed 2026-10-22). It is not a verbatim copy of an official page. The English official source is the source of truth. `snapshot_checked_at` records the review date from the imported snapshot; `kb_checked_at` is the repository update / Hub updated date, not a full live reread; this import did not re-open the live official pages. Phrases such as “this knowledge base,” “this library,” and “local topic” describe coverage inside that snapshot, not the set of pages imported into this repository. Relative snapshot links to topics, link graphs, ledgers, or CSVs that are not in this repository are kept as text mentions. Relative links that target the Google batch 1–3 topics or these twelve batch 4 topics point at the hub files. The snapshot says the English body was opened in full and the Chinese URL returned a cache miss, so the Chinese summary is paraphrased from the official English body and keeps the Chinese source URL for later review. That failed fetch is not a policy change. The Chinese hub text is the snapshot’s editorial paraphrase, not Google’s published Chinese page text. No future-effective date is recorded. The Restricted Content index returned HTTP 429 in that review. That retrieval limit is not a policy change. The three common examples are not an exhaustive list. Legality in one place is not worldwide Play permission. This page is `normative`. It does not replace the specific inappropriate-content, gambling, financial, health, or crypto rules, and it is not legal advice.

**Additional snapshot & sub-source metadata:**

- `snapshot_id`: play.illegal-activities
- `snapshot_package`: GooglePlay-KnowledgeBase-2026-10-24-review.zip

> **Date-track note.** `snapshot_checked_at` is the imported snapshot review date `2026-10-22`; `kb_checked_at` is the repository update / Hub updated date, not a full live reread; this page has no `live_checked_at` because this import did not reopen the live official pages.

</details>
<!-- kb-audit-end -->
