---
id: regions.jp.app-marketplace-release
platform: regional
language: en-US
authority: regulatory
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [JP]
topics: [regional, japan, msca, alternative-billing, tokushoho, prepaid-coins, gacha]
source_url: https://developer.apple.com/app-store/review/guidelines/
source_url_google: https://support.google.com/googleplay/android-developer/answer/12564438?hl=en
coverage_status: detailed-summary
risk: high
owner: regional
---

# Japan App Marketplace Release Map

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](app-marketplace-release.zh-CN.md) · 📍 **Navigate:** [Regional Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `regulatory` (Regulatory / legal source) · **Status:** `current` · **Checked:** `2026-12-06` · **Review due:** `2027-03-06` · **Official source:** [Primary Source](https://developer.apple.com/app-store/review/guidelines/)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

## 1. Jurisdiction scope and regulatory boundary

This map covers apps serving Japan with digital content, games, virtual currency, subscriptions, and alternative payment paths. Japan’s Mobile Software Competition Act (MSCA, スマホソフトウェア競争促進法) may create platform programs, Apple entitlements, and Google Play User Choice Billing paths, but none of them automatically grants every product permission to collect externally.

Keep three fact sets separate: Japanese statutory and administrative requirements; Apple / Google storefront programs and contract eligibility; and the app’s own product, user age, payer, and delivery facts. Do not copy a Japan configuration into a global binary or another storefront.

| Release question | Apple App Store | Google Play | Go / No-Go evidence |
| --- | --- | --- | --- |
| Storefront and payment | Assess alternative payment/web links only within Japan eligibility, terms, and entitlements; retain a valid IAP design | Verify Japan User Choice Billing, alternative-payment program, and reporting requirements | App Store Connect / Play Console evidence, eligibility, release gate |
| Commercial entity | Japanese seller, support, and refund-responsible entity agree | Developer, payments profile, merchant information, and Japanese consumer page agree | Entity, support, and settlement responsibility matrix |
| Age | Kids, minors, and mature content must be isolated from links and products | Ratings, target audience, and age-restricted content match Japan behavior | Age-path tests, listing metadata, and branch logs |

## 2. Apple App Store ↔ Google Play local program and billing matrix

| Control | Apple App Store | Google Play | Engineering implementation |
| --- | --- | --- | --- |
| Alternative payment | Show it only under an eligible Japan program, accepted terms, and entitlement; disclose payment responsibility | Enroll in the applicable User Choice Billing or Japan alternative-billing program and report as required | `JP` storefront switch, server-side eligibility, no client-only country flag |
| IAP / Play Billing | Digital goods, coins, memberships, and feature unlocks normally use IAP | Digital goods and subscriptions normally use Play Billing | Isolate catalog by storefront, country, and payment path |
| External web path | Links, buttons, and price copy must remain within the current program and explain the handoff and refund boundary | External payment belongs only in the registered and allowed user flow | Record link target, region, age branch, and UI version |
| Transaction reporting | Keep sales, tax, and reporting evidence required by Apple’s current Japan terms | Keep User Choice Billing transaction, fee, and refund reports | Replayable order IDs, exports, and reconciliation hashes |

The [Google User Choice Billing entry](../../google-play/country-specific-distribution/country-specific-distribution.en-US.md) and the [Apple external-purchase guide](../../apple-app-store/payments/external-purchase.en-US.md) are platform entry points; neither replaces Japan’s merchant disclosures.

## 3. Japanese statutory blockers: payments, consumers, games, and privacy

### 3.1 Specified Commercial Transactions Act (Tokushoho) merchant page

Make a reachable Japanese “特定商取引法に基づく表記” page. It should contain the verified legal seller, representative, address, phone or usable support path, item/service price, taxes, delivery timing, cancellation, refund, defect handling, and auto-renewal terms. The knowledge base uses only synthetic placeholders such as `<Legal Entity>` and `<Support URL>`; never place real personal information here.

### 3.2 Payment Services Act and paid / free coins

- Separate paid coins (`有償コイン`) and free bonus coins (`無償コイン`) in ledgers, balances, expiry, and refund logic.
- Run balance, notice, and deposit/reporting assessments on applicable record dates such as March 31 and September 30; do not turn a promotion label into a legal conclusion.
- When discontinuing Japanese virtual currency or the app, prepare balance notices, the statutory claim period, refund verification, support, and unpaid-balance reconciliation.
- Explain coin scope in product pages, purchase confirmation, refund, and support. Do not remotely change an already promised balance rule.

### 3.3 Gacha, privacy, and children

Do not use a “コンプガチャ” collection-combination mechanic to evade consumer protection. Disclose item-level odds before purchase for paid, hybrid, and variable-rate draws, and keep the online notice, client configuration, and review package consistent. Use CERO / IARC ratings that reflect the real content; Japanese ratings do not replace Apple or Google questionnaires. Track APPI data flows, cross-border transfers, ad tracking, and child data separately.

## 4. Age assurance, content ratings, and minor protection

- Split `<13`, teen, and adult paths into separate states; a minor must not reach an adult purchase path through a deep link, web page, or support agent.
- For Kids or likely-child audiences, default off unnecessary external links, personalized advertising, precise profiling, and virtual-currency promotion; assess links under the current Japan terms.
- Mature content, gambling-like mechanics, and paid probability items require coordinated age rating, storefront availability, adult confirmation, and content review; “non-cash” does not make them risk-free.
- Use age signals only for age-appropriate experiences and legal gates, never for advertising, marketing, analytics, or profiling. Process raw verification payloads only as strictly necessary and delete them.

## 5. Storefront isolation and technical architecture traps

1. Let server-side storefront eligibility decide the `JP` entitlement, PSP, external link, and reporting path. Do not trust a client-supplied country parameter as the sole proof.
2. Do not share callbacks between IAP and alternative payment in a way that can issue duplicate digital benefits; tag orders, refunds, taxes, and support by payment path.
3. Japanese merchant disclosures, prices, tax wording, refund entry points, and auto-renewal copy must agree with the App Store / Play listing version.
4. When hiding links or products for Kids / under-13 users, also block deep links, push notifications, support links, and remote configuration—not only the visible button.
5. If reporting fails, a PSP times out, or eligibility is withdrawn, fall back to a compliant store path or block the purchase; never silently switch to an unreviewed web checkout.

## 6. Pre-release Go / No-Go evidence checklist and official portals

- [ ] Verify MSCA program eligibility, Apple entitlement, Google Play User Choice Billing, and transaction reporting.
- [ ] The Japanese “特定商取引法に基づく表記” is reachable and agrees with the seller, price, delivery, cancellation, and refund facts.
- [ ] Paid/free coin ledgers, record-date calculations, deposit/reporting assessment, and discontinuation refund drill are complete.
- [ ] CERO / IARC, probability notices, gacha configuration, minor paths, and gambling-like mechanics are approved.
- [ ] Japanese storefront new install, upgrade, payment failure, refund, support, and deep-link tests are complete.
- [ ] Use the [Review Notes & Demo Pack template](../../operations/templates/review-notes-and-demo-pack.en-US.md); replace `<App Name>`, `<Bundle ID>`, and similar synthetic placeholders only inside the real submission system.

### 6.1 Evidence packet fields

| Evidence packet | Minimum fields | Review owner |
| --- | --- | --- |
| Payment eligibility | Storefront, entitlement, PSP, payment-flow screenshots, order and refund callbacks | payments + release |
| Consumer disclosure | Japanese notice URL, entity, price, delivery, cancellation, refund, update date | Japan legal |
| Coin ledger | Paid/free balances, record-date snapshot, deposit/report assessment, discontinuation refund drill | finance + operations |
| Age and gacha | CERO/IARC, age states, odds config, notice version, support escalation | trust-safety |

### 6.2 Failure and fallback drills

If payment eligibility is withdrawn, a PSP is unavailable, reporting times out, odds notices disagree with server configuration, or a minor reaches a restricted deep link, enter read-only or purchase-blocked mode. The drill must cover new installs, upgrades, existing coins, refunds, support, and regional withdrawal—not only a successful payment.

Release records should at least contain `<Release Version>`, `<Storefront>`, `<Policy Snapshot Date>`, `<Owner>`, and `<Rollback Ticket>`. These are synthetic field examples; real identifiers belong only in the controlled system.

### 6.3 Critical scenario regression table

| Scenario | Expected result | Evidence to retain |
| --- | --- | --- |
| Japan storefront + paid coins | Use an approved path and show Japanese merchant disclosure and refund entry | Product, order, notice screenshots |
| Non-Japan storefront + Japan config | Do not expose the Japan entitlement, PSP, or external link | Server decision and block log |
| Minor + external link | Block button, deep link, push, and support steering | Age-branch recording and test account |
| Odds configuration change | Notice, client, and server must share a version or purchases block | Config hash and release approval |
| Virtual-currency shutdown | Enter discontinuation, balance-notice, and refund flow | Balance snapshot, notice, reconciliation |

When legal or platform pages change, update the source date and affected storefront before changing server switches. Do not turn an unconfirmed Japanese administrative position into a definitive legal obligation.

Official portals: [Apple App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) · [Google Play Japan billing entry](https://support.google.com/googleplay/android-developer/answer/12564438?hl=en) · [Japan Consumer Affairs Agency](https://www.caa.go.jp/) · [Japan Financial Services Agency payment-services information](https://www.fsa.go.jp/). These are verification entry points, not legal advice.

<!-- kb-audit-start -->
<details>
<summary>📋 View source snapshot, import batch notes & additional metadata (Click to expand)</summary>

**Additional snapshot & sub-source metadata:**

- `source_url_apple`: [Apple Guidelines](https://developer.apple.com/app-store/review/guidelines/)
- `source_url_google`: [Google Play User Choice Billing](https://support.google.com/googleplay/android-developer/answer/12564438?hl=en)

</details>
<!-- kb-audit-end -->
