---
id: regions.kr.app-marketplace-release
platform: regional
language: en-US
authority: regulatory
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [KR]
topics: [regional, south-korea, alternative-billing, grac, probability-items, pipa]
source_url: https://developer.apple.com/support/storekit-external-entitlement-kr/
source_url_google: https://support.google.com/googleplay/android-developer/answer/12564438?hl=en
coverage_status: detailed-summary
risk: high
owner: regional
---

# South Korea App Marketplace Release Map

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](app-marketplace-release.zh-CN.md) · 📍 **Navigate:** [Regional Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `regulatory` (Regulatory / legal source) · **Status:** `current` · **Checked:** `2026-12-06` · **Review due:** `2027-03-06` · **Official source:** [Primary Source](https://developer.apple.com/support/storekit-external-entitlement-kr/)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

## 1. Jurisdiction scope and regulatory boundary

This map covers digital goods, games, probability items, subscriptions, social products, and apps processing personal information in the Korean storefront. The Telecommunications Business Act alternative-billing regime and Apple / Google storefront programs are Korea-scoped commercial paths; they must not be copied into a global binary or another country.

Keep Korean statutes, GRAC / regulator requirements, Apple entitlements, Google Play Console declarations, and the app’s actual product/age/data facts as separate evidence sets. A payment option allowed by one platform does not automatically apply to the other platform, another storefront, or another type of game product.

| Release question | Apple App Store | Google Play | Go / No-Go evidence |
| --- | --- | --- | --- |
| Account and entity | The Account Holder requests the entitlement; PSP, support site, and responsible entity must agree | Developer, payments profile, alternative-billing setup, and Korean support must agree | Eligibility, entity documents, support SLA |
| Storefront scope | The external-purchase binary is limited to the Korean App Store | Alternative billing is scoped to Korean users, the Play Console program, and reporting APIs | Country allowlist, binary/package isolation, fallback |
| Game qualification | Ratings, probability items, and metadata reflect actual Korean content | GRAC / IARC, Play rating, and target audience agree | Certificate, probability notices, questionnaire, review pack |

## 2. Apple App Store ↔ Google Play local program and billing matrix

| Control | Apple App Store | Google Play | Engineering implementation |
| --- | --- | --- | --- |
| Korean external payment | `com.apple.developer.storekit.external-purchase` plus `SKExternalPurchase=KR`; a new binary, approved PSP, and current terms limited to Korea | Enable Korean alternative billing / User Choice Billing in Play Console > Monetization settings > Alternative billing | Server-side KR storefront check; never use one global package to impersonate Korea |
| User notice | Show the StoreKit External Purchase modal sheet before each payment flow, explaining that the developer/PSP manages the transaction | Explain the alternative payment and refund/support boundary in checkout | Native UI, Korean copy, screenshots, and review path |
| IAP separation | Do not mix the same Korean external-purchase app with Apple IAP; follow migration requirements for an existing IAP version | Follow current Play terms and keep Play Billing and external callbacks distinct | Isolate products, orders, refunds, and support by payment channel |
| Fees and reports | Pay commission, handle taxes, and submit sales reports under Apple’s current Korea terms | Alternative billing generally carries a 4% service-fee adjustment plus PCI-DSS and 24-hour transaction reporting requirements; use current Console terms | Reconciliation jobs, report-failure alerts, PSP evidence |

Official platform entries: [Apple Korean external purchase](https://developer.apple.com/support/storekit-external-entitlement-kr/) · [Google Play User Choice Billing](https://support.google.com/googleplay/android-developer/answer/12564438?hl=en). Treat fee percentages, report fields, and deadlines as live values.

## 3. Korean statutory blockers: games, probability items, youth, and PIPA

### 3.1 GRAC and probability items

- For content requiring Korean game classification or authorization, confirm the GRAC (게임물관리위원회) certificate, operator, version, and store metadata agree.
- For paid, paid-plus-free, and variable-rate `확률형 아이템`, disclose numerical odds, item pools, pity/guarantee behavior, change dates, and historical versions in the game and in the official web/store notice.
- When odds come from live server configuration, the submitted build, configuration backend, notice, and review video must prove one another. False or stale odds are a blocker; IARC self-rating does not replace the statutory requirement.

### 3.2 청소년보호법 and mature content

`19+` or youth-harmful content needs adult authentication, rating, ad separation, and bypass testing. Do not use one birthday field, manual support re-labeling, or a deep link to bypass the adult gate; declining optional marketing consent must not block the core service.

### 3.3 PIPA (개인정보 보호법)

- Separate `[필수]` required consent from `[선택]` optional marketing consent; never disguise optional ad consent as a condition of using the app.
- Cross-border transfer notices should identify the recipient, country, data categories, purpose, retention period, and withdrawal/support path.
- Assess a Korean representative, data-subject rights, child/teen data, ad SDKs, and supplier/subprocessor flows.
- Use synthetic placeholders such as `<Legal Entity>`, `<Privacy Contact>`, and `<PSP Name>` in the knowledge base; real personal or ticket information belongs only in the controlled submission system.

## 4. Age assurance, content ratings, and minor protection

1. Model all-ages, teen, adult `19+`, and restricted-game paths as separate states with separate content, chat, gacha, purchase, and ad controls.
2. Adult content must not be reachable by a minor during install, launch, feature entry, or purchase; test multiple accounts, reinstall, guest mode, and family devices.
3. Show probability and change history before a probability-item purchase, and do not use minor promotions, push notifications, or host scripts to drive impulsive spending.
4. Use age and content signals only for age-appropriate experience, legal gates, and safety response—not advertising, marketing, analytics, or profiling. Do not retain raw verification data longer than necessary.
5. If platform age signals are used, apply the minimization and revocation principles in the [US state age-assurance and API crosswalk](../us/state-age-assurance-and-apis.en-US.md), without treating US statutes as Korean law.

## 5. Storefront isolation and technical architecture traps

- Apple’s `KR` entitlement requires separate binary/distribution scope; do not silently enable alternative payment outside the Korean storefront.
- The Apple external-purchase modal must be native, Korean, and shown before each payment flow; a WebView, hidden switch, or reviewer-only path is not a substitute.
- Do not hard-code the Google alternative-billing 4% adjustment, PCI-DSS, or 24-hour report as permanent business constants; use Console eligibility and current terms server-side.
- Probability notices and game-server configuration must ship together; block on config rollback, hot updates, probability changes, or failed notices.
- A Korean payment/adult/game flow must not be reused for Japan, the US, or global users; isolate links, payments, content, and support by storefront.

## 6. Pre-release Go / No-Go evidence checklist and official portals

- [ ] Apple entitlement request, approved PSP, `SKExternalPurchase=KR`, modal sheet, Korea-only availability, and report drill are complete.
- [ ] Google Play Korea alternative billing, fee/report behavior, PCI-DSS, 24-hour report, and refund support ownership are confirmed.
- [ ] GRAC / IARC rating, Korean probability notice, live-config snapshot, change history, and game review video are archived.
- [ ] Adult authentication, multi-account/guest/reinstall bypass tests, and youth ad separation pass.
- [ ] PIPA required/optional consent, cross-border transfer, representative assessment, and third-party SDK data flow are complete.
- [ ] Use the [Review Notes & Demo Pack template](../../operations/templates/review-notes-and-demo-pack.en-US.md), replacing `<App Name>` and other placeholders only with real submission-system data.

### 6.1 Evidence packet fields

| Evidence packet | Minimum fields | Review owner |
| --- | --- | --- |
| Apple Korea payment | Entitlement, `KR` metadata, PSP, modal sheet, Korea availability, sales report | payments + release |
| Google alternative billing | Console eligibility, fee/report behavior, PCI-DSS, transaction timestamps, refund owner | platform-google |
| Game odds | GRAC/IARC certificate, odds table, live config, notice version, change history | game compliance |
| PIPA/age | Required/optional consent, cross-border recipient, adult authentication, revocation/deletion | privacy + trust-safety |

### 6.2 Failure and fallback drills

If the entitlement is not granted, a PSP is unavailable, a Play report fails, an odds notice lags the server, or adult authentication fails, purchases and restricted features should enter a blocked/read-only state. Drill new install, upgrade, legacy-IAP migration, refund, support, and Korea-store withdrawal—not only successful payment.

Release records should at least contain `<Release Version>`, `<KR Storefront>`, `<PSP Name>`, `<Odds Snapshot>`, `<Policy Snapshot Date>`, and `<Rollback Ticket>`; real entities, phone numbers, and tickets belong only in the controlled submission system.

### 6.3 Critical scenario regression table

| Scenario | Expected result | Evidence to retain |
| --- | --- | --- |
| KR entitlement + payment | Show Korean modal, use approved PSP, and submit reports | Storefront, modal, PSP evidence |
| Non-KR storefront | Do not provision external payment or allow a client bypass | Provisioning and server block |
| Probability-item hot update | Odds, notice, and client version agree | Config hash, notice, review screenshot |
| `19+` account revocation | Downgrade adult, gacha, and purchase features | Age state and support action |
| PIPA optional-consent refusal | Core service continues and marketing processing stops | Consent and data-flow logs |

When a statute, GRAC notice, or platform page changes, update source date, affected version, and owner before changing a payment or age switch. Platform approval is not Korean legal permission.

Official portals: [Apple Korean external purchase](https://developer.apple.com/support/storekit-external-entitlement-kr/) · [Google Play Korea/alternative billing](https://support.google.com/googleplay/android-developer/answer/12564438?hl=en) · [GRAC](https://www.grac.or.kr/) · [Korean Personal Information Protection Commission](https://www.pipc.go.kr/). This page is not Korean legal advice.

<!-- kb-audit-start -->
<details>
<summary>📋 View source snapshot, import batch notes & additional metadata (Click to expand)</summary>

- `source_url_apple`: [Apple StoreKit External Purchase KR](https://developer.apple.com/support/storekit-external-entitlement-kr/)
- `source_url_google`: [Google Play User Choice Billing](https://support.google.com/googleplay/android-developer/answer/12564438?hl=en)

</details>
<!-- kb-audit-end -->
