---
id: regions.uk.app-marketplace-release
platform: regional
language: en-US
authority: regulatory
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [UK]
topics: [regional, uk, online-safety-act, dmcca, childrens-code, trader-status, subscriptions]
source_url: https://support.google.com/googleplay/android-developer/answer/17594752?hl=en
source_url_en: https://developer.apple.com/app-store/review/guidelines/
coverage_status: detailed-summary
risk: high
owner: regional
---

# United Kingdom App Marketplace Release Map

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](app-marketplace-release.zh-CN.md) · 📍 **Navigate:** [Regional Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `regulatory` (Regulatory / legal source) · **Status:** `current` · **Checked:** `2026-12-06` · **Review due:** `2027-03-06` · **Official source:** [Primary Source](https://support.google.com/googleplay/android-developer/answer/17594752?hl=en) · [English Official](https://developer.apple.com/app-store/review/guidelines/)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

## 1. Jurisdiction scope and regulatory boundary

This map covers apps serving UK users with UGC, social, chat, multiplayer, interactive AI, adult/mature content, and auto-renewing subscriptions. The Online Safety Act (OSA), Digital Markets, Competition and Consumers Act (DMCCA), UK GDPR / ICO Children’s Code, and Apple / Google storefront programs are separate control layers; one “age gate complete” statement cannot satisfy all of them.

Keep statutory scope, Ofcom / ICO risk assessments, store target-audience/Trader declarations, and actual product data flows separate. UK and EEA Trader concepts overlap but are not identical; do not use the “not distributed in EEA/UK” shortcut just because the app is listed only in the UK.

| Release question | Apple App Store | Google Play | Go / No-Go evidence |
| --- | --- | --- | --- |
| Service type | UGC, social, mature content, AI, and purchase flows must match review guidance and age rating | Target audience, age-restricted content, Child Safety, and Trader declarations match UK facts | Service classification, risk assessments, store forms |
| Commercial entity | Merchant, subscription, refund, and privacy-responsible entity is verifiable | Trader status, address/phone/DUNS, payments profile, and support agree | Trader record, entity, support, refund pack |
| Age and children | Rating and child accessibility cannot be solved by one UI switch | HEAA, age-restricted content, and Play target-audience paths are auditable | Age-assurance tests, error/appeal/deletion records |

## 2. Apple App Store ↔ Google Play local rules and billing matrix

| Control | Apple App Store | Google Play | Engineering implementation |
| --- | --- | --- | --- |
| Digital goods | Digital subscriptions, virtual goods, and feature unlocks follow applicable IAP and store rules | Play Billing, subscription offers, and cancellation follow UK consumer expectations | Isolate catalog, price, and subscription state by storefront |
| Subscription information | Price, period, trial conversion, refund, and cancellation are clear before purchase | Pre-contract summary, renewal reminders, cancellation, and price-change notices are verifiable | Record UI version, reminder time, and cancellation success |
| Trader status | Verify Apple developer/merchant disclosure, support, and privacy identity | Complete applicable declaration by Feb 1, 2027; assess public phone/address/DUNS display from Mar 1, 2027 | Do not let one country variable decide UK/EEA configuration |
| Child safety | Rating, UGC, privacy, and purchase experience must not manipulate children | `Age-Restricted Content`, Child Safety, and age assurance reflect actual service | Age state machine, moderation queue, report and appeal records |

Assess store eligibility, statutory duty, and subscription consumer rights separately for UK users. Starting points: [Google Trader Status](https://support.google.com/googleplay/android-developer/answer/17594752?hl=en) · [Apple App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) · [Billing matrix](../../shared/payments-and-links/billing-and-external-links-matrix.en-US.md).

## 3. UK statutory blockers: OSA, DMCCA, and privacy

### 3.1 Online Safety Act and Ofcom

If users can share content with users, groups, multiplayer rooms, or interactive AI, classify the service and its accessibility to UK users first. Prepare an Illegal Harms Risk Assessment, Children’s Access Assessment, and Children’s Risk Assessment. Record content policy, reporting, blocking, escalation, enforcement response, audit logs, and supplier ownership.

For applicable primary-priority content harmful to children, a simple self-declaration or easily bypassed birthday picker is not Highly Effective Age Assurance (HEAA). Age methods, failure fallbacks, error appeals, parent/user support, and high-risk feature separation need reviewable evidence.

### 3.2 DMCCA subscriptions and consumer rules

Before payment, provide a pre-contract summary with price, period, trial-to-paid conversion, renewal, and cancellation terms. Send renewal or price-change reminders where applicable. Cancellation should be as easy as sign-up; do not hide it behind support, repeated retention screens, or preselected consent. Fake, paid, or incentivized reviews must not appear in the store, app, ads, or referral flow.

### 3.3 UK GDPR and the ICO Children’s Code

Decide separately on likely child access, default visibility, location, push, profiling, advertising, recommendations, retention, and deletion. For services likely to be accessed by under-18s, implement the Children’s Code’s 15 standards with high-privacy defaults: location and profiling off by default, no nudge/dark pattern that weakens privacy choices, and age/parental controls and data-subject support where needed.

## 4. Age assurance, content ratings, and minor protection

1. Age assurance covers not only mature content but also UGC, private chat, live rooms, AI personas, recommendations, advertising, purchases, and external links.
2. Model `child`, `teen`, `adult`, `unknown`, and `revoked` states. `unknown` must not receive adult capabilities, and `revoked` must withdraw high-risk features tied to parental approval.
3. Use age signals only for age-appropriate content/features, legal compliance, and safety controls—not advertising, marketing, analytics, or user profiling. Keep only the minimum derived result needed for the gate.
4. Adult content and pre-purchase flows need a clear age path, block reason, appeal, and support; “I am over 18” is not a substitute for HEAA.
5. Separate access to Trader, support, refund, privacy, and age records; marketing and ad suppliers must not read raw age-verification payloads.

## 5. Storefront isolation and technical architecture traps

- Do not treat UK OSA/HEAA, Trader, or subscription-reminder switches as global rules; compute the UK user, service type, and age state server-side.
- Do not turn platform signals, vendor checks, and account age into a reversible personal profile; retain gate result, version, time, and necessary appeal reference only.
- Cancellation, refund, trial conversion, and renewal reminders must work through Apple, Google, and owned web entry points separately; success on one platform is not cancellation on another.
- When UGC/AI, major features, ad SDKs, or children’s data practices change, trigger risk assessment and the applicable platform Significant Change / Console update process.
- Protect public Trader address/phone, support, and privacy contacts; keep `<Legal Entity>` and `<Support Contact>` placeholders in the knowledge base and review templates.

## 6. Pre-release Go / No-Go evidence checklist and official portals

- [ ] Service classification, Illegal Harms Risk Assessment, Children’s Access/Risk Assessment, and HEAA evidence are complete.
- [ ] Target audience, age rating, mature content, UGC/AI reporting, blocking, escalation SLA, and child-safety contacts agree across stores.
- [ ] DMCCA pre-contract summary, trial/renewal reminders, cancellation, refund, and consumer-review controls pass.
- [ ] UK GDPR / Children’s Code defaults, location/profiling off, minimization, and deletion drill pass.
- [ ] Google Trader declaration and Feb 1, 2027 / Mar 1, 2027 ownership are explicit; Apple merchant disclosures are checked.
- [ ] Use the [Review Notes & Demo Pack template](../../operations/templates/review-notes-and-demo-pack.en-US.md) for age branches, reports, cancellation, and support, replacing synthetic placeholders only with real submission data.

### 6.1 Evidence packet fields

| Evidence packet | Minimum fields | Review owner |
| --- | --- | --- |
| OSA risk assessment | Service type, UK accessibility, Illegal Harms, Children’s Risk, HEAA method | UK legal + trust-safety |
| Subscription consumer | Pre-contract summary, trial/renewal reminders, cancellation, refund, review controls | payments + support |
| Children’s Code | 15 defaults, location/profiling switches, retention/deletion, parent support | privacy |
| Trader | Declaration status, public fields, entity, support, and version date | release + regional |

### 6.2 Failure and fallback drills

If the age vendor is unavailable, HEAA fails, a parent revokes approval, the report queue times out, a renewal reminder fails, or cancellation errors, adult/high-risk features should degrade or block and a subscription must not renew silently. Drill new install, upgrade, existing subscription, refund, parent appeal, deletion, and regional withdrawal.

Release records should at least contain `<Release Version>`, `<UK Policy Snapshot>`, `<Age Vendor Version>`, `<Trader Status Date>`, `<Support Owner>`, and `<Rollback Ticket>`; real addresses, phone numbers, and contacts do not belong in the knowledge base.

### 6.3 Critical scenario regression table

| Scenario | Expected result | Evidence to retain |
| --- | --- | --- |
| UK + high-risk UGC | HEAA, reporting, blocking, and escalation exist before mature access | Risk assessment, age test, SLA |
| Trial ends | Reminder, clear renewal price, and same-channel cancellation are visible | Notice, cancellation, refund record |
| Parent revokes | High-risk features downgrade immediately and required owners are notified | Revocation event and state version |
| Children’s Code change | Location/profiling remain off by default; nudging is re-assessed | Default-setting snapshot |
| Trader status changes | UK/EEA public fields and support page update together | Declaration, date, page version |

When OSA, ICO, or a platform guide changes, record source, applicable service, and publication date before adjusting the age vendor or subscription strategy. A news report, old assessment, or one approval is not a lasting compliance guarantee.

Official portals: [Ofcom Online Safety](https://www.ofcom.org.uk/online-safety) · [ICO Children’s Code](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/childrens-code/) · [Google Trader Status](https://support.google.com/googleplay/android-developer/answer/17594752?hl=en) · [Apple App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/). This page is not UK legal advice.

<!-- kb-audit-start -->
<details>
<summary>📋 View source snapshot, import batch notes & additional metadata (Click to expand)</summary>

- `source_url_google`: [Google Play Trader Status](https://support.google.com/googleplay/android-developer/answer/17594752?hl=en)
- `source_url_apple`: [Apple App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)

</details>
<!-- kb-audit-end -->
