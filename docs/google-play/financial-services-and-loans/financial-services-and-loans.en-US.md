---
id: google-play.financial-services-and-loans
platform: google-play
language: en-US
authority: normative
status: current
kb_checked_at: 2026-12-06
snapshot_checked_at: 2026-10-23
review_due: 2027-03-06
effective_date: current policy; Thailand existing-app date 2026-03-04 has passed; no 2027-01-27 on this page
regions: [global]
topics: [financial-services, personal-loans, earned-wage-access, financial-features-declaration, sensitive-permissions]
source_url: https://support.google.com/googleplay/android-developer/answer/9876821?hl=en
source_url_zh: https://support.google.com/googleplay/android-developer/answer/9876821?hl=zh-Hans
coverage_status: detailed-summary
risk: medium
owner: platform-google
---

# Financial features declaration, personal loans, and earned wage access

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](financial-services-and-loans.zh-CN.md) · 📍 **Navigate:** [Google Play Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `normative` (Official normative rule) · **Status:** `current` · **Hub updated:** `2026-12-06` · **Snapshot checked:** `2026-10-23` · **Review due:** `2027-03-06` · **Effective:** `current policy; Thailand existing-app date 2026-03-04 has passed; no 2027-01-27 on this page` · **Official source:** [Primary Source](https://support.google.com/googleplay/android-developer/answer/9876821?hl=en) · [Simplified Chinese](https://support.google.com/googleplay/android-developer/answer/9876821?hl=zh-Hans)
> This page is imported from a historical snapshot; **Hub updated** does not mean the full live official page was reread. Re-verify the live official source before making a release decision.
<!-- kb-alert-end -->

**Reviewed October 22, 2026.** Google Play's Financial Services policy covers financial products tied to managing or investing money and crypto assets, personalized financial advice, and lending. Every app with financial features must complete the Financial features declaration in Play Console. Personal-loan, loan-facilitation, and Earned Wage Access (EWA) apps also face store-listing, licensing, sensitive-permission, and target-market requirements. A Play declaration is not a local financial license and does not prove Google has approved operation in every market.

## Financial features declaration for every app

Developers with published Google Play apps must accurately complete **App content → Financial features**. Apps with no financial feature must still select the “My app doesn’t provide any financial features” response. The requirement covers closed, open, and production tracks, as well as preloaded apps updated through Play. The Help article names qualifying system services and private apps as exceptions; an app is not exempt merely because it is preloaded or enterprise-branded.

The form's listed categories include:

| Category | Examples to declare |
| --- | --- |
| Banking and loans | Direct personal lender, loan facilitator, payday loan, banking, line of credit, earned wage access, microfinance |
| Payments and transfers | Mobile payments/digital wallets, money transfers and wire services |
| Purchase agreements | Rewards, points, miles and similar incentives; buy now, pay later (BNPL) |
| Trading and funds | Crypto wallet/exchange, NFT sales/trading/rewards, stock trading/portfolio management, crowdfunding/chit funds |
| Support services | Credit monitoring/reporting, financial advice, insurance, other |

All loan-related declarations must reflect whether the app lends directly, generates leads/facilitates, or connects users with third-party lenders. Personal-loan apps must also provide the lenders they work with and how each relates to the developer. If a target market requires additional documents, upload the valid license or evidence requested for that market. Keep declarations, store information, lender names, and actual app behavior aligned.

## Personal loans and lines of credit

Google Play defines a personal loan as a non-recurring loan from a person or entity to an individual consumer, not financing for a fixed asset or education. Help-page examples include personal, payday, peer-to-peer, and title loans; mortgages, car loans, and revolving credit lines such as credit cards and personal lines are excluded from that definition's examples. An April 2025 announcement extended the Personal Loans policy to line-of-credit apps. Current general requirements expressly include apps primarily facilitating personal loans or lines of credit in the sensitive-data restrictions. Classify the actual product and policy scope; do not decide based only on marketing terminology.

Apps that provide personal loans directly, generate leads, or connect users to third-party lenders must:

- Set the Play Store app category to **Finance**.
- Disclose the minimum/maximum repayment period, maximum APR, a representative total-cost example including principal and all applicable fees, and a privacy policy that comprehensively describes personal/sensitive-data access, collection, use, and sharing.
- Calculate APR to include interest, fees, and other annual costs, or use the comparable rate consistently with local law.
- Hold required licenses in every target market and be able to substantiate the link between the license holder and Play developer account/partners.

In general, Google Play does not allow personal loans that require full repayment **60 days or less** after issuance. A July 2025 update says only Pakistan may have a limited exception when short-term loans are explicitly required by local law/regulation. This is not a general exemption; Pakistan SECP approval and local requirements still apply.

**United States:** personal-loan apps with APR of **36% or higher** are not allowed. The maximum APR must be disclosed and calculated consistently with the Truth in Lending Act (TILA). This applies to direct lenders, lead generators, and apps connecting users to third-party lenders.

## Earned Wage Access (EWA)

The current policy describes EWA as allowing a user to access part of wages already earned in the current pay period but not yet paid. Typical policy characteristics include: access limited to wages already earned; repayment through payroll deduction or automatic bank payment, with no additional interest, penalty, or fee if the debit fails; typically no interest, with a low flat or transaction fee instead; and transactions typically not reported to credit bureaus, avoiding credit-score impact or long-term debt. The Help page gives $1–$5 per transaction or 1–5% of the advance as an illustrative range. These are policy descriptions of typical EWA products, not a legal cap or cross-market safe harbor; verify local law and fee transparency.

Direct EWA providers, lead generators, and third-party connectors must also set the Finance category and disclose repayment terms, all fees (including subscription and transaction fees), a representative total-cost example, and a comprehensive privacy policy. A July 2026 announcement reiterates that EWA must meet the same standards of transparency and privacy protection as other financial services.

## Sensitive-data and permission restrictions for loan apps

Personal-loan apps, apps primarily facilitating personal loans or lines of credit, accessory loan/credit apps such as calculators and guides, and EWA apps must not access the sensitive data covered by this rule or declare these permissions:

`READ_EXTERNAL_STORAGE`, `READ_MEDIA_IMAGES`, `READ_CONTACTS`, `ACCESS_FINE_LOCATION`, `READ_PHONE_NUMBERS`, `READ_MEDIA_VIDEO`, `QUERY_ALL_PACKAGES`, and `WRITE_EXTERNAL_STORAGE`.

This sector-specific rule applies alongside the general Sensitive Permissions, User Data, privacy-policy, and Data safety requirements. A permission not named in this list is not automatically permitted; SMS/Call Log use, for example, is separately restricted by handler and use-case rules. For files or contacts a user deliberately provides, consider the [system Photo Picker](../photo-video-permissions/photo-video-permissions.en-US.md), Contact Picker, or another minimum-scope alternative, then apply all other relevant policies.

## Country and region documentation listed in the current Help article

The following summarizes the markets named in Google Play's Financial Services article as of this review date. It is not a complete statement of local law, and regulator requirements change.

| Market | Google Play requirement summary |
| --- | --- |
| United States | Personal-loan APR must be below 36%; disclose the maximum APR calculated under TILA. |
| India | Hold the relevant RBI license and be listed in the Reserve Bank of India's “DLAs deployed by Regulated Entities” directory. New apps have needed to be listed since October 30, 2025; existing apps had until January 28, 2026, a date that has passed. Facilitators must report their role and prominently list partner NBFC/bank names in the store description. RBI says regulated entities submit the directory data directly and report additions/deletions; directory inclusion and the valid license separately required by Play are distinct checks, so directory inclusion alone does not replace license verification. |
| Indonesia | Submit a valid license for businesses under the OJK internet-based money-lending framework. |
| Philippines | Online lending companies need SEC registration and a Certificate of Authority; disclose company/business name, registration number, and authority in the listing. Lending-based crowdfunding transactions must use SEC-registered intermediaries. |
| Nigeria | Digital Money Lenders must follow the FCCPC framework and provide verifiable approval; loan aggregators must provide supporting evidence and contact details for each partner DML. |
| Kenya | Digital Credit Providers need CBK licenses; facilitators must supply partner licenses. Play currently accepts declarations/licenses only for entities in the CBK's official directory. |
| Pakistan | Submit SECP approval to lend/facilitate digital lending. Each NBFC may publish only one Digital Lending App; violations can risk termination of developer and associated accounts. Short-term loans are generally prohibited, with a narrow exception only where local law explicitly requires it. |
| Thailand | Personal loans with interest at or above 15% need relevant BoT/MoF licenses and evidence. Every personal-loan listing must show the lender/service provider, developer legal entity, maximum interest rate, and all fees. Below 15%, also include “This is a non-regulated loan provider under the BoT/FPO.” The March 4, 2026 compliance date for existing apps has passed. |

The India Help article adds details on the RBI DLA list. Before distribution, confirm actual licenses, local market eligibility, and current regulatory registration with the regulator and Play Console.

## Crypto assets, other financial features, and developer account type

The declaration also covers digital wallets, transfers, BNPL, crypto wallets/exchanges, NFTs, stock trading, crowdfunding, insurance, and more. The Financial Services policy prohibits binary-options trading. Crypto exchanges and software wallets are additionally covered by the Blockchain-based Content/crypto policy; on-device crypto mining is disallowed, while remote mining management may be considered under its separate rules; tokenized-asset sales/rewards require declaration. These are separate policy branches, not exemptions from loan rules, and require their own jurisdiction/licensing review. Real-money prediction markets have a separate, time-limited Google Play pilot; distinguish that pilot from the base Financial Services declaration and the real-money gambling route. The [Prediction Market Pilot topic](../prediction-market-pilot/prediction-market-pilot.en-US.md) covers eligibility, U.S. license scope, Organization accounts, 18+ controls, AO/IARC rating, responsible-use controls, and the passed June 1, 2026 deadline for existing apps.

Play Console requires Organization developer accounts for businesses providing financial services, among others. Match the developer's legal identity, public profile, and licensed business entity; see [Play Console Requirements](../play-console-requirements/play-console-requirements.en-US.md).

## Child links and policy relationships

| Source page | Destination | Relationship and review status |
| --- | --- | --- |
| Financial-features declaration Help (operational reference in this topic; not a body URL from `answer/9876821`) | [Financial features declaration Help](https://support.google.com/googleplay/android-developer/answer/13849271?hl=en) | Full body opened on October 22, 2026: every published app—including closed/open testing, production, and preloaded apps updated through Play—must declare; apps with no financial features must say so. Personal-loan apps must identify lender relationships and upload applicable-market licenses. The August 31, 2023 and later January 15, 2024 transition deadlines have passed; maintain an accurate current declaration. |
| Financial features declaration Help | [System services](https://support.google.com/googleplay/android-developer/answer/12085265?hl=en), [App content](https://play.google.com/console/app/app-content/summary), [Financial features form](https://play.google.com/console/) | System services page reviewed: only preinstalled/bundled software supporting core system functions qualifies; carriers, chipset vendors, and OEMs must confirm status through Partner Center. The form, Partner Center, private-app exception, and app status require sign-in; public pages cannot prove an account submitted or received approval. |
| Legacy permissions link from the Financial Services policy body | [Original target](https://support.google.com/googleplay/android-developer/answer/9888170) → [current Sensitive Permissions and APIs](https://support.google.com/googleplay/android-developer/answer/16558241?hl=en) | Verified that the old entry redirects to the consolidated policy. Sector-specific prohibited permissions supplement general permissions rules; see the list above and this library's [SMS/Call Log](../sms-call-log/sms-call-log.en-US.md) topic. |
| India loan branch | [Personal Loans in India](https://support.google.com/googleplay/android-developer/answer/16604194?hl=en), [Reserve Bank of India](https://www.rbi.org.in/), [RBI DLA directory entry](https://data.rbi.org.in/BOE/OpenDocument/opendoc/custom.jsp?iDocID=ARfEgy.WNSVIvFfvSIVmBCw&sIDType=CUID), [RBI repository statement (August 8, 2024)](https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=58449) | Reopened the Play article on October 23: new apps needed listing from October 30, 2025; existing apps had until January 28, 2026 (passed); facilitators must accurately declare and disclose partner NBFC/bank names. RBI's 2024 statement says regulated entities submit directory data directly and the directory updates when they report additions/deletions. The current RBI homepage shows the Citizen's Corner directory link; the data portal again returned a tokenized interactive shell with no readable rows. Play separately requires a valid license, so a directory entry does not replace license verification. |
| Prohibited-product examples | [Prohibited pharmaceuticals and supplements](https://support.google.com/googleplay/android-developer/answer/9217430?hl=en) | Opened in full through the Health policy's direct link on October 22, 2026; the dynamic index groups examples under unapproved pharmaceuticals/supplements, weight loss, ephedra, and anabolic steroids. The long list is not copied; check the live index before release. See the [health apps topic](../health-apps-and-health-connect/health-apps-and-health-connect.en-US.md). |
| US rate calculation | [Truth in Lending Act, Regulation Z](https://www.ecfr.gov/current/title-12/chapter-X/part-1026?toc=1) | Official eCFR entry opened. Verify the exact APR calculation against current regulation and product structure with legal/compliance reviewers. |
| April 10, 2025 announcement | [Policy announcement: April 10, 2025](https://support.google.com/googleplay/android-developer/answer/15899442?hl=en) | Read: Personal Loans policy extended to line-of-credit apps; compared with the financial policy's permission restrictions. |
| July 10, 2025 announcement | [Policy announcement: July 10, 2025](https://support.google.com/googleplay/android-developer/answer/16296680?hl=en) | Read: Pakistan-only potential short-term loan exception where local regulation explicitly requires it. The same announcement's crypto country requirements are a separate topic. |
| January 28, 2026 Thailand announcement | [Policy announcement: January 28, 2026](https://support.google.com/googleplay/android-developer/answer/16797260?hl=en), [Financial Services — Thailand requirements](https://support.google.com/googleplay/android-developer/answer/9876821?hl=en#country-specific-requirements) | Read: disclose loan provider, maximum rate, and all fees; the March 4, 2026 deadline for existing apps has passed. |
| July 15, 2026 EWA announcement | [Policy announcement: July 15, 2026](https://support.google.com/googleplay/android-developer/answer/17134731?hl=en), [Personal Loans/EWA](https://support.google.com/googleplay/android-developer/answer/9876821?hl=en#earned-wage-access) | Read: EWA transparency and privacy aligned with other financial-services requirements; the announcement says this clarification did not change enforcement standards. |
| Adjacent crypto branch | [Cryptocurrency Exchanges and Software Wallets](https://support.google.com/googleplay/android-developer/answer/16329703?hl=en), [Blockchain-based Content](https://support.google.com/googleplay/android-developer/answer/13607354?hl=en) | Read and expanded in the separate [crypto assets/NFT topic](../crypto-assets-and-nfts/crypto-assets-and-nfts.en-US.md), including market credentials, Financial features declarations, product labeling, NFT gameplay, and pilot descendants. Local rules and the country-distribution Help body still need verification. |

### Financial Services body links and India descendants

Reopened the current [Financial Services policy](https://support.google.com/googleplay/android-developer/answer/9876821?hl=en) on October 23, 2026. Its body links to the financial-features declaration, the permissions policy, TILA regulation, and the India-specific loan article. The inventory below separates body links from same-page survey controls and Help Center navigation; account-only forms and sidebar items are not policy requirements by themselves.

| Source and destination | Relationship | Access/coverage status |
| --- | --- | --- |
| Financial Services body → [Financial features Console form](https://play.google.com/console/app/app-content/financial-features) | Apps with financial features must complete a declaration; the specific app fields and submission status are account-specific. | Redirects to a sign-in-gated Console route; no account state inferred. |
| Financial Services body → [original Permissions policy URL](https://support.google.com/googleplay/android-developer/answer/9888170) → [current consolidated policy](https://support.google.com/googleplay/android-developer/answer/16558241) | Loan/EWA-specific prohibited permissions supplement the general sensitive-permissions rules. | Verified the legacy URL redirect to the current consolidated page; its body is open and summarized in the [Sensitive Permissions topic](../sensitive-permissions/sensitive-permissions.en-US.md). |
| Financial Services body → [TILA / Regulation Z](https://www.ecfr.gov/current/title-12/chapter-X/part-1026?toc=1) | The U.S. APR rule cites legal text; calculations depend on product structure and current regulation. | Official eCFR entry opened. The legal text is not duplicated as Play policy. |
| Financial Services body → [Personal Loans in India](https://support.google.com/googleplay/android-developer/answer/16604194?hl=en) | Indian personal loans face RBI licensing and public DLA-list requirements in addition to global Financial Services rules. | Full body reopened and cross-checked. The October 30, 2025 new-app date and January 28, 2026 existing-app deadline have both passed. |
| Financial Services body → [two-minute policy survey](https://google.qualtrics.com/jfe/form/SV_9YPSYrwjw03d7cG/?Source=9876821) | Collects feedback about the policy page; it is not an eligibility or review step. | Redirects to a blank JavaScript-dependent survey page; not used as a policy source. |
| Financial Services body / India article → [Financial declaration Console route](https://play.google.com/console/app/app-content/finance-declaration) | Loan facilitators must accurately declare their role in the financial declaration. | Redirects to sign-in; the form contents and specific app state are not publicly accessible. |

Direct links and reachable grandchildren from the India article:

| Source and destination | Relationship | Access/coverage status |
| --- | --- | --- |
| [Personal Loans in India](https://support.google.com/googleplay/android-developer/answer/16604194?hl=en) → [global Financial Services policy](https://support.google.com/googleplay/android-developer/answer/9876821?hl=en) | Makes clear that India-specific requirements supplement the global loan policy. | Opened and cross-checked; see the global country table and permission list above. |
| [Personal Loans in India](https://support.google.com/googleplay/android-developer/answer/16604194?hl=en) → [Reserve Bank of India (original linked URL)](https://website.rbi.org.in/en/web/rbi) → [DLA deployed by Regulated Entities directory](https://data.rbi.org.in/BOE/OpenDocument/opendoc/custom.jsp?iDocID=ARfEgy.WNSVIvFfvSIVmBCw&sIDType=CUID) | The RBI homepage's Citizen's Corner links the dynamic list used to check apps deployed by regulated entities. | Reopened on October 23: the original RBI URL still redirects to the readable `www.rbi.org.in` homepage and its directory link still redirects to a tokenized interactive `openDocument` shell with no readable rows. RBI's 2024 statement says regulated entities submit the directory data and report additions/deletions. Play separately requires a valid license, so a directory entry does not replace license verification. |
| RBI official release (regulatory context, not a Play policy-body link) → [Public Repository of Digital Lending Apps](https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=58449) | Explains the data source and update model for the RBI DLA repository. | RBI said on August 8, 2024 that regulated entities submit the data directly without RBI intervention in that submission; additions/deletions are reflected as entities report them. This bounds what directory evidence means; it does not establish a specific app's listing or license status. |
| RBI official release (May 8, 2025; regulatory context, not a Play policy-body link) → [Digital Lending Directions, 2025 release](https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=60403) | Explains the DLA directory rollout and initial reporting timeline. | RBI said regulated entities report through CIMS; initial data was due June 15, 2025, and the public directory was expected by July 1, 2025. Submitted data is published as-is without separate RBI validation and updates automatically when entities report additions/deletions. Both dates have passed. This release is RBI regulatory context, not a Google Play policy clause. |
| RBI [Digital Lending Directions, 2025](https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12848&Mode=0) → paragraph 17 and same-page Annex I | Sets regulated entities' duties to report their own and LSP-operated DLAs to CIMS, keep the list current, and certify its accuracy; Annex I lists fields such as DLA name, owner/LSP, store/site link, and grievance officer contacts. | Full body and Annex I opened. Paragraph 17 took effect June 15, 2025. A designated compliance officer certifies accuracy/compliance; RBI publishes CIMS data automatically without validating or endorsing a listed app. Inclusion is not RBI registration, authorization, or endorsement. This summary is limited to the directory branch; it does not import all RBI digital-lending rules into Google Play policy. |
| [Personal Loans in India](https://support.google.com/googleplay/android-developer/answer/16604194?hl=en) → [Financial declaration Console route](https://play.google.com/console/app/app-content/finance-declaration) | Facilitators must declare their role and prominently identify all partner NBFCs/banks in the store description. | Console route requires sign-in; no specific app submission or approval can be verified. |

The India article's Help Community link returned Cache miss, and Contact us led to account-only support. The page also has a 10-item Help Center sidebar and one separate AI-declaration link. Each navigation destination below was opened this pass and cross-checked against existing bilingual topics and URL records. These are Help navigation, not extra India-loan obligations by themselves:

| Sidebar/navigation destination | Relationship and descendant coverage |
| --- | --- |
| [Play Console Help home](https://support.google.com/googleplay/android-developer?hl=en) | General Help directory with many account, publishing, and policy resources; not a Financial Services policy page. Its full catalog was not recursively expanded here. |
| [Manage policy violations](https://support.google.com/googleplay/android-developer/topic/3453554?hl=en&ref_topic=2364761) | All 11 destinations in the violation-handling index were individually attempted; see [Enforcement and Appeals](../enforcement-and-appeals/enforcement-and-appeals.en-US.md). Contact steps remain partly account-gated. |
| [App management](https://support.google.com/googleplay/android-developer/topic/12796572?hl=en&ref_topic=2364761) | General app-management Help index. Its content supports publishing/management, not loan policy; target access states remain in the source ledger. |
| [Use of app permissions and APIs](https://support.google.com/googleplay/android-developer/topic/12798286?hl=en&ref_topic=2364761) | All 12 permission Help destinations were opened or cross-checked; see [Sensitive Permissions](../sensitive-permissions/sensitive-permissions.en-US.md). Deeper API/technical descendants remain partly covered. |
| [Policy education and app requirements](https://support.google.com/googleplay/android-developer/topic/12798386?hl=en&ref_topic=2364761) | Thirty-one Help articles and one preview destination were attempted. Financial declaration, country distribution, Data safety, and other existing topics are cross-linked; this shared directory is not one policy, and descendants have mixed access states. |
| [Google Play programs](https://support.google.com/googleplay/android-developer/topic/12796472?hl=en&ref_topic=2364761) | The index lists five programs: [Online Crane Games](https://support.google.com/googleplay/android-developer/answer/12002615?hl=en&ref_topic=12796472) (body now readable; Japan’s pilot ended July 11, 2023, but global distribution still requires an accepted [separate declaration](https://support.google.com/googleplay/android-developer/contact/ocgform); age verification, spending limits, entertainment-only payment, prize-value/resale limits, fairness, and advertising commitments are summarized in the [Real-Money Gambling topic](../real-money-gambling/real-money-gambling.en-US.md)); [real-money gaming pilot overview](https://support.google.com/googleplay/android-developer/answer/12918670?hl=en&ref_topic=12796472) (effective June 4, 2026; now says there are no active pilots. India DFS/Rummy grace ended January 22, 2026, and Mexico DFS ended June 4, 2026. Its body links to the current gambling policy, OCG, and [country allowances](https://support.google.com/googleplay/android-developer/answer/12256011?hl=en); Mexico lists online casino, sports betting, and lotteries subject to licensing and local law); [Strike Removal](https://support.google.com/googleplay/android-developer/answer/12186827?hl=en&ref_topic=12796472), [Prediction Markets pilot](https://support.google.com/googleplay/android-developer/answer/16902027?hl=en&ref_topic=12796472), and [Apps Experience / Level Up](https://support.google.com/googleplay/android-developer/answer/18018581?hl=en&ref_topic=12796472). This pass resolved prior fetch failures for OCG and the pilot overview; all five targets now have audit records. These are separate programs/operational routes, not loan-policy clauses. |
| [Data safety and prominent disclosure](https://support.google.com/googleplay/android-developer/topic/12797379?hl=en&ref_topic=2364761) | The three index destinations have separate Data safety, Families, and User Data coverage; see [User Data](../user-data/user-data.en-US.md) for prominent disclosure and consent. |
| [Google Play Policy Insights in Android Studio](https://support.google.com/googleplay/android-developer/answer/16297427?hl=en&ref_topic=2364761) | Its Help article says it covers only some policies and does not make review decisions; its initial Ads/permissions list is not a complete policy catalog. Treat it as coding-time guidance, not a replacement for full policy review or Play review. |
| [Understanding Your Tax Responsibilities on Google Play](https://support.google.com/googleplay/android-developer/answer/16408159?hl=en&ref_topic=2364761) → [Tax rates and VAT by country](https://support.google.com/googleplay/android-developer/answer/138000?hl=en&ref_topic=15819563) | Transaction-tax/product-tax-category operations, not a personal-loan approval clause. The country matrix is dynamic and links to many Console/billing routes; this pass read only part of the country sections and did not reproduce every market. Recheck by buyer location, developer location, and billing path. |
| [Personal Loans in India](https://support.google.com/googleplay/android-developer/answer/16604194?hl=en&ref_topic=2364761) | The current India policy child itself; its body links and RBI grandchild states are recorded above. |
| Separate link: [Declaring AI-generated content in Play Console](https://support.google.com/googleplay/android-developer/answer/17262077?hl=en&ref_topic=2364761) | Applies to submitted store-listing/promotional assets and their AI labels, not loan eligibility; see [AI-Generated Content](../ai-generated-content/ai-generated-content.en-US.md). |

RBI rules and other local laws remain external country-law scope and require market-specific review; the Play Help article does not link to every applicable law.

## Pre-release checklist

1. Declare every actual payment, credit, advice, trading, wallet, insurance, and reward feature; do not classify by app name or store category alone.
2. For loan/EWA/facilitation apps, verify Finance category, all partners, licenses, store terms/fee disclosures, and privacy policy.
3. Search manifests, merged manifests, SDKs, build variants, and release tracks for prohibited lending permissions; also inspect SDK/server data collection.
4. Create a market-by-market license/disclosure matrix and verify regulator, directory, legal entity, expiry dates, and Console documentation.
5. Reconcile Financial features, Privacy policy, Data safety, store listing, App content, target markets, and the current distributed build.
6. Sign in to confirm the current declaration, review feedback, and policy status. Public Help pages cannot establish a specific app's approval or local-law compliance.

This is a policy summary snapshot based on official pages available on October 23, 2026. Country tables, regulations, and Console forms change; recheck official sources and obtain appropriate local legal/compliance review before distribution.

<!-- kb-audit-start -->
<details>
<summary>📋 View source snapshot, import batch notes & additional metadata (Click to expand)</summary>

> **Import note (Google batch 6).** The body is the paraphrased summary from the already separated 2026-10-24 Google Play knowledge-base snapshot (`play.financial-services`, reviewed 2026-10-23). It is not a verbatim copy of an official page. The English official source is the source of truth. `snapshot_checked_at` records the review date from the imported snapshot; `kb_checked_at` is the repository update / Hub updated date, not a full live reread; this import did not re-open the live official pages. Phrases such as “this knowledge base,” “this library,” and “local topic” describe coverage inside that snapshot, not the set of pages imported into this repository. Relative snapshot links to topics, link graphs, ledgers, or CSVs that are not in this repository are kept as text mentions. Relative links that target the Google batch 1–5 topics or these nine batch 6 topics point at the hub files. The snapshot YAML `reviewed_on` is 2026-10-23. The opening line says reviewed October 22, 2026. Those snapshot dates are not a policy change. The Chinese source file records `hl=zh-CN` Help URLs. The English source file and the link tables use `hl=en`. The snapshot does not record a failed `hl=zh-CN` fetch and does not record a line-by-line check of a Chinese official Financial Services page. The Chinese hub text is the snapshot’s editorial paraphrase. The Thailand compliance date of 2026-03-04 for existing apps has passed. RBI directory dates are regulatory context, not Play effective dates. The prediction-market 2026-06-01 deadline has passed and stays on that topic. No 2027-01-27 date is recorded on this page. The Financial Services policy is `normative`. The declaration Help article and Console steps are operational. A Play declaration is not a local financial license. Personal-loan permission limits stay separate from the general finance-security exception on the sensitive-permissions page.**

**Additional snapshot & sub-source metadata:**

- `snapshot_id`: play.financial-services
- `snapshot_package`: GooglePlay-KnowledgeBase-2026-10-24-review.zip
- `source_url_declaration`: [https://support.google.com/googleplay/android-developer/answer/13849271?hl=en](https://support.google.com/googleplay/android-developer/answer/13849271?hl=en)
- `source_url_india`: [https://support.google.com/googleplay/android-developer/answer/16604194?hl=en](https://support.google.com/googleplay/android-developer/answer/16604194?hl=en)
- `source_url_update_line_of_credit`: [https://support.google.com/googleplay/android-developer/answer/15899442?hl=en](https://support.google.com/googleplay/android-developer/answer/15899442?hl=en)
- `source_url_update_short_term_loans`: [https://support.google.com/googleplay/android-developer/answer/16296680?hl=en](https://support.google.com/googleplay/android-developer/answer/16296680?hl=en)
- `source_url_update_thailand`: [https://support.google.com/googleplay/android-developer/answer/16797260?hl=en](https://support.google.com/googleplay/android-developer/answer/16797260?hl=en)
- `source_url_update_ewa`: [https://support.google.com/googleplay/android-developer/answer/17134731?hl=en](https://support.google.com/googleplay/android-developer/answer/17134731?hl=en)

> **Date-track note.** `snapshot_checked_at` is the imported snapshot review date `2026-10-23`; `kb_checked_at` is the repository update / Hub updated date, not a full live reread; this page has no `live_checked_at` because this import did not reopen the live official pages.

</details>
<!-- kb-audit-end -->
