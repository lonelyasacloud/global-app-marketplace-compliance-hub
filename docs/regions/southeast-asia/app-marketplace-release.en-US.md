---
id: regions.sea.app-marketplace-release
platform: regional
language: en-US
authority: regulatory
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [SEA, ID, VN, SG]
topics: [regional, southeast-asia, indonesia, pse, igrs, vietnam, game-license, singapore, imda]
source_url: https://support.google.com/googleplay/android-developer/answer/11950272?hl=en
source_url_en: https://developer.apple.com/app-store/review/guidelines/
coverage_status: detailed-summary
risk: high
owner: regional
---

# Southeast Asia (Indonesia / Vietnam / Singapore) App Marketplace Release Map

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](app-marketplace-release.zh-CN.md) · 📍 **Navigate:** [Regional Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `regulatory` (Regulatory / legal source) · **Status:** `current` · **Checked:** `2026-12-06` · **Review due:** `2027-03-06` · **Official source:** [Primary Source](https://support.google.com/googleplay/android-developer/answer/11950272?hl=en) · [English Official](https://developer.apple.com/app-store/review/guidelines/)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

## 1. Jurisdiction scope and regulatory boundary

This map covers games, social products, payments, UGC, advertising, and digital goods offered in Indonesia (ID), Vietnam (VN), and Singapore (SG). Registration, game classification, cross-border data, and payment boundaries differ, so maintain product, entity, storefront, data-flow, and takedown-response evidence by country.

App stores do not replace local licensing or regulatory notices. Apple / Google may remove, restrict, or geofence an app after local authority notices, platform policy findings, or consumer-risk events. Preserve formal notices, appeals, local contacts, and fallback plans; “still downloadable” is not a legal conclusion.

| Release question | Apple App Store | Google Play | Go / No-Go evidence |
| --- | --- | --- | --- |
| Country isolation | Isolate ID/VN/SG storefront, content, payments, and privacy disclosures | Isolate country distribution, Play Console declarations, and local payment configuration | Country matrix, package flags, fallback list |
| Account entity | Commercial entity, content rights, support, and refund owner agree | Trader, verification, payment profile, and local owner agree | Entity, representative, and support file |
| Game/payment | Rating, odds, payment, and review facts agree | Game license, financial declaration, age, and distribution agree | Certificate, registration, declaration, review pack |

## 2. Apple App Store ↔ Google Play local program and billing matrix

| Control | Apple App Store | Google Play | Engineering implementation |
| --- | --- | --- | --- |
| Digital goods | Assess IAP, subscriptions, virtual currency, and external links under storefront eligibility and current terms | Assess Play Billing, alternative billing, and external-content programs by country eligibility | Server-side ID/VN/SG policy; never one SEA switch |
| Games | Apple age rating, UGC, gambling/fraud, and privacy rules still apply | IGRS, Vietnam G1-G4, content rating, and Play policy are separate checks | Archive game version, odds config, listing metadata |
| Payments/finance | Explain entity, DPT, wallet, collection, and refund paths | Separate MAS/local payment boundary from Play Financial Services/User Data declarations | Payment entity, license, PSP, refund, report chain |
| Takedown response | Prepare regional stop-sale, data export/deletion, and user notice | Predefine country withdrawal, update, support, and regulatory contacts | Drill timeline from notice to store fallback |

Starting points: [Google country distribution](../../google-play/country-specific-distribution/country-specific-distribution.en-US.md) · [Apple regional storefront terms](../../apple-app-store/regional/terms-and-storefronts.en-US.md) · [dual-store privacy labels matrix](../../shared/privacy-data-protection/privacy-labels-vs-data-safety.en-US.md).

## 3. Country statutory blockers: registration, game licensing, payments, and data

### 3.1 Indonesia (ID)

- Assess Komdigi (formerly Kominfo) `PSE Lingkup Privat` registration for foreign and domestic private electronic-system operators serving Indonesian users or transactions. Unregistered high-traffic services or services receiving a notice may face ISP blocking or store-takedown requests.
- Assess IGRS (Indonesia Game Rating System, PM Kominfo No. 2/2024) classification `3+ / 7+ / 13+ / 15+ / 18+`. Simulated or online gambling (`judi online`) requires intense review even when no cash is paid out.
- Under UU PDP, separate privacy, cross-border transfer, child, advertising, and supplier processing; registration entity and app disclosures must agree.

### 3.2 Vietnam (VN)

- Decree 147/2024/ND-CP G1/G2/G3/G4 game paths require a local enterprise, relevant decision/license or certificate, and local payment compliance. Do not treat direct cross-border distribution of an unlicensed online game in Vietnam stores as a default legal path.
- Reserve MIC / ABEI notice, regional removal, appeal, and local-owner workflows; store availability is not proof of Vietnamese licensing.
- Where Decree 13/2023/ND-CP (PDPD) triggers a personal-data impact assessment, cross-border transfer dossier, controller/processor contract, or deletion response, prepare the file before launch.

### 3.3 Singapore (SG)

- Assess the IMDA Online Safety Code for App Distribution Services for store age assurance, child-harm, scam/malicious-sideload, and platform-response duties; the app still needs its own content and reporting controls.
- Under PDPA, assess purpose limitation, notice, consent/exceptions, access/correction, retention, cross-border transfer, advertising, and profiling.
- For payment services, digital payment tokens (DPT), or promotion, assess MAS Payment Services Act and current licensing/advertising boundaries; do not hide crypto promotion inside a generic wallet description.

## 4. Age assurance, content ratings, and minor protection

1. Maintain separate ID, VN, and SG age-rating, target-audience, mature-content, probability, and child-data states; a global rating is an input, not a local gate.
2. Age assurance covers install, launch, private chat, live rooms, gacha, purchase, external links, advertising, and support re-labeling. Test guests, reinstall, family devices, and multiple accounts.
3. Use platform age signals only for age-appropriate content, features, and legal gates. Do not use them for advertising, marketing, analytics, or user profiling, and do not retain raw verification payloads long term.
4. A minor must not reach restricted features through `judi online` mechanics, push rewards, external recharge, or an adult deep link; provide a youth complaint and parent escalation SLA.
5. Record Vietnam licensing, Indonesian IGRS, and Singapore child-safety requirements separately; one “SEA age gate” state is not evidence that all countries pass.

## 5. Storefront isolation and technical architecture traps

- Country, language, currency, and PSP do not prove regulatory eligibility; server-side checks should decide product and entry points after country/license/version/age evaluation.
- Make game odds, IGRS, G1-G4 license, PSE registration, PDPA/PDPD/MAS copy, and listing metadata traceable by version; trigger country review before hot updates.
- When a regulator or store sends a regional removal notice, do more than block download: stop new purchases, handle refunds, support existing users, export/delete data, and record restoration conditions.
- Never send platform age signals, child labels, game odds, or local identity-verification results to ad or analytics SDKs; retain logs minimally.
- Prepare local support, language, time zone, legal contact, and `<Local Representative>` placeholders by country; do not put real personal information in the knowledge base.

## 6. Pre-release Go / No-Go evidence checklist and official portals

- [ ] ID: PSE registration assessment/evidence, IGRS rating, gambling-mechanic review, UU PDP data flow, and local contact are complete.
- [ ] VN: G1-G4 license/certificate, local entity/payment chain, Decree 13 data file, and regional fallback drill are complete.
- [ ] SG: IMDA online-safety, PDPA retention/transfer, and MAS payment/DPT license and promotion review are complete.
- [ ] Each country passes age, mature-content, odds, UGC, advertising, purchase, refund, and support tests.
- [ ] Country package, listing metadata, privacy copy, SDK configuration, and update/takedown response are traceable.
- [ ] Use the [Review Notes & Demo Pack template](../../operations/templates/review-notes-and-demo-pack.en-US.md), replacing `<App Name>`, `<Legal Entity>`, and `<Local Representative>` only in the real submission system.

### 6.1 Country evidence packet fields

| Country | Minimum evidence | Review owner |
| --- | --- | --- |
| Indonesia | PSE assessment, IGRS, gambling-mechanic review, UU PDP data flow, local support | ID legal + regional |
| Vietnam | G1-G4 license/certificate, local entity/payment, Decree 13 file, MIC contact | VN legal + release |
| Singapore | IMDA/PDPA assessment, MAS license/promotion decision, scam reports, age controls | SG legal + trust-safety |
| Shared | Package, storefront, SDK, privacy, age, refund, and takedown-drill version | platform owners |

### 6.2 Failure and regional-withdrawal drills

For each country, simulate missing registration, expired license, store notice, payment failure, regulatory removal, and unavailable age vendor. First block new purchases and high-risk features, then provide refunds, existing-user support, data export/deletion, and public notice; restoration requires legal approval and new evidence.

Release records should at least contain `<Country Code>`, `<Release Version>`, `<License Snapshot>`, `<Data Review Date>`, `<Local Owner>`, and `<Rollback Ticket>`. Real government numbers, personal addresses, and case details belong only in the controlled system.

### 6.3 Country scenario regression table

| Scenario | Expected result | Evidence to retain |
| --- | --- | --- |
| ID PSE/IGRS incomplete | Do not release or block high-risk game/transaction paths; escalate locally | Registration decision, rating, block |
| VN license expires | Stop new Vietnam purchases/distribution and start local notice/refund | G1-G4 status, fallback log |
| SG scam/child risk | Strengthen reporting, age, and payment-safety controls | IMDA/PDPA/MAS assessment |
| Regulatory removal notice | Stop new purchases first, then existing support, refunds, and data requests | Notice, timeline, appeal |
| Age vendor unavailable | Use strict default; do not open mature/gacha access | State machine, error, recovery |

When a law, platform, or authority page changes, update the country matrix, version, and owner before changing switches. One country’s enforcement news is not a uniform Southeast Asian conclusion.

Official portals: [Komdigi Indonesia](https://www.komdigi.go.id/) · [IGRS](https://igrs.id/) · [Vietnam MIC](https://mic.gov.vn/) · [Singapore IMDA](https://www.imda.gov.sg/) · [MAS](https://www.mas.gov.sg/) · [Google Play country distribution](https://support.google.com/googleplay/android-developer/answer/11950272?hl=en). This page is not legal advice for any Southeast Asian country.

<!-- kb-audit-start -->
<details>
<summary>📋 View source snapshot, import batch notes & additional metadata (Click to expand)</summary>

- `source_url_google`: [Google Play Country Distribution](https://support.google.com/googleplay/android-developer/answer/11950272?hl=en)
- `source_url_apple`: [Apple App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)

</details>
<!-- kb-audit-end -->
