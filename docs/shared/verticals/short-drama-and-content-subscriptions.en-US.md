---
id: shared.verticals.short-drama-subscriptions
platform: shared
language: en-US
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [shared, verticals, short-drama, subscriptions, paywall, web2app, copyright, ads]
source_url: https://developer.apple.com/app-store/review/guidelines/#subscriptions
source_url_google: https://support.google.com/googleplay/android-developer/answer/9900533?hl=en
coverage_status: comparison-matrix
risk: high
owner: payments
---

# Short Drama, Serialized Content & Subscription Apps: Dual-Store Outbound One-Pager

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](short-drama-and-content-subscriptions.zh-CN.md) · 📍 **Navigate:** [Shared Controls](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `operational` (Official operational guidance) · **Status:** `current` · **Checked:** `2026-12-06` · **Review due:** `2027-03-06` · **Official source:** [Primary Source](https://developer.apple.com/app-store/review/guidelines/#subscriptions)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

## 1. Category scope and developer-account prerequisites

This page covers short drama, serialized novels, comics, audio stories, and content apps with episode unlocks plus weekly or monthly memberships. Confirm the rights chain, producer authorization, submitting entity, target audience, ad creative, and storefront billing path before release.

| Prerequisite | Apple App Store | Google Play | Go/No-Go |
| --- | --- | --- | --- |
| Submitter | The real rights or distribution entity, or an organization with written authorization, should submit | Developer identity, Trader/payment profile, and content rights holder must agree | No verifiable rights chain means No-Go |
| Content type | Separate reader, video consumption, interactive features, and digital goods | Store listing, rating, ads, and Families declarations must agree | Do not call an interactive paywall a reader app |
| Billing | Episode coins, membership, and ad removal normally use IAP | Digital episodes, coins, membership, and ad removal use Play Billing | External H5 recharge is No-Go by default |
| Audience | Rating must match drama themes, cover, and preview | Audience, ad maturity, and content rating must match behavior | Do not launch before audience/ad review |

The rights file should cover author, actor, music, translation, distribution, territory, term, platform, and revocation handling. A URL in review notes cannot replace proof of rights.

## 2. Apple App Store ↔ Google Play control matrix

| Control | Apple App Store | Google Play | Evidence |
| --- | --- | --- | --- |
| Episode coins | Digital episodes, coins, and unlocks normally use IAP | Digital content and virtual currency normally use Play Billing | Product mapping, balance ledger, refunds |
| Weekly/monthly VIP | `3.1.2` requires the actual billed amount to be most conspicuous and trial conversion clear | Subscription page shows period, renewal amount, trial, and cancellation | On-device paywall recording |
| Restore/cancel | Provide `Restore Purchases`, EULA, and privacy link | Provide Play subscription management and clear cancellation instructions | Restore/cancel path, help copy |
| Web2App acquisition | Web acquisition and cross-platform use may be evaluated, but in-app steering is restricted | Web acquisition does not authorize an in-app H5 checkout | Attribution path and storefront flag |
| Copyright chain | `5.2` requires provable content, music, actor, and territorial rights | Intellectual Property policy likewise requires rights | Rights index, expiry alerts |
| Ad creative | Previews, screenshots, and ads must not misrepresent the actual content | Ads and Families rules restrict sexualized or mature creative for the audience | Versioned creative, audience record |
| Prepaid coins | Explain price, use, refund, expiry, and regional terms | Explain balance, refund, expiry, and consumer rights | Terms, support, ledger |
| Age rating | Violence, sexual themes, gambling-like scenes, and rating must agree | Rating, ad level, and target audience must agree | Rating questionnaire, samples |
| Data and tracking | Minimize viewing history, recommendations, payment, and tracking data | Align Data safety, advertising ID, and privacy policy | Data-flow map, consent record |
| Review access | Static account can browse paid/unpaid samples and restore purchases | Test-track products can launch sandbox billing | Review notes, demo video |

## 3. Monetization, paywall, and Web2App architecture

### Default path for digital content

- Episodes, unlock cards, coins, VIP, ad removal, and offline digital caching are digital benefits and use the applicable store billing system.
- Near the purchase action, show the actual charge, period, trial conversion, renewal, cancellation, EULA/privacy links, and restore action.
- A “first week” price must not hide the later weekly, monthly, or annual charge through typography or color; do not bury the billed total in a footnote.
- Use a server ledger for coin purchase, consumption, refund, gifting, expiry, and negative balance; do not use unexplained remote deductions.

### Web2App boundary

Web advertising, attribution, and cross-platform account consumption can be assessed separately, but the app must not default to an H5 recharge drawer, external purchase button, or “cheaper on our website” prompt. If a storefront program permits an external path, record eligibility, storefront, disclosure, transaction reporting, and fallback.

Never hide payment for review, show reviewers free content by IP or account, open H5 payment after approval through remote configuration, or turn a help center into a concealed recharge path. Circumvention can trigger `2.3.1` and account enforcement.

## 4. Content safety, age, privacy, and permission red lines

- Maintain an episode-level taxonomy for sexual themes, violence, gambling, drugs, dangerous minor situations, and real-crime instruction; do not rely only on user reports.
- Covers, previews, push notifications, ads, and full episodes must have consistent maturity; a general-audience ad must not lead to unlabeled mature content.
- Before purchase, explain what coins buy, refund scope, expiry, and regional prepaid-balance rules.
- Do not request contacts, SMS, call logs, or the full photo library for recommendations; minimize viewing, device, and advertising data and declare it consistently.
- If comments, captions, or creator uploads exist, provide reporting, blocking, moderation SLA, and deletion with retained evidence.
- Request camera, microphone, notification, and tracking permissions only for real features, with a concrete user benefit.

## 5. Regional and storefront landmines

- Japan, Korea, and other markets may have different rules for prepaid coins, balance expiry, refunds, and consumer protection; do not ship a single global “never expires” or “always zeroes” statement.
- EU, US, and other alternative billing, cross-platform, and external-link programs require separate eligibility; an ad landing page does not grant in-app payment eligibility.
- Check content licensing, network distribution, tax, identity, and local payment-provider rules separately for mainland China, Southeast Asia, and Latin American storefronts.
- Music, voice, translation, and actor rights must cover territories, short-video advertising, offline cache, and derivative edits; expiry should block playback rather than silently substitute a title.
- Recheck age and rights declarations when an ad network, deep link, or server-side recommendation configuration changes.

## 6. Pre-submission evidence and review-notes checklist

- [ ] Use the [Review Notes & Demo Pack](../../operations/templates/review-notes-and-demo-pack.en-US.md) for static access, paid/unpaid episodes, billing, restore, and sandbox instructions.
- [ ] Use the [Template Library](../../operations/templates/README.en-US.md) and [Rejection Reply & Appeal Templates](../../operations/templates/rejection-reply-and-appeal-templates.en-US.md), deleting irrelevant regional exceptions.
- [ ] Attach the rights-chain index, territory/term, music and actor licenses, creative approval, and expiry monitoring.
- [ ] Record purchase, trial conversion, billing, refund, restore, cancellation, and balance changes on device.
- [ ] Test Web2App attribution, cross-platform entitlement consumption, non-eligible fallback, and network failure in real storefronts; confirm no external recharge drawer.
- [ ] The reviewer account reaches real ratings, report, block, deletion, and support paths for both general and high-risk content.
- [ ] Complete prepaid-balance, expiry, tax, refund, and consumer-protection review for every target market.

### Price and balance state machine

1. The user opens the paywall: load storefront currency, actual product price, and trial terms.
2. The user selects a product: show charge, renewal, coin quantity, applicable content, and refund boundary.
3. Payment succeeds: add balance or membership only after store receipt verification.
4. Playback/unlock: record episode, debit quantity, failure rollback, and offline-cache expiry.
5. Refund/revocation: freeze unconsumed balance and apply store receipts and local consumer rules.

The client must not mint balance, double-charge after a failed purchase, or create hidden digital benefits through support. Expiry, refund, and inheritance rules for prepaid balance must be visible before purchase.

### Rights and content version control

| Asset | Pre-release check | Expiry action |
| --- | --- | --- |
| Episode/chapter | Author, producer, distributor, territory, term | Block playback and notify users |
| Music/voice | Recording, performance, synchronization, and ad rights | Remove the segment and update the index |
| Translation/subtitles | Language, adaptation, review, territory rights | Roll back to an authorized version |
| Cover/trailer | Likeness, ad edit, and maturity rating | Remove the asset rather than only renaming it |
| Recommendation/deep link | Actual content, storefront, and age boundary | Disable link and retain audit record |

### Web2App attribution decision table

| Event | Acceptable handling | Block condition |
| --- | --- | --- |
| Web ad acquisition | Record anonymous attribution; consume verified entitlement after login | An unauthorized in-app recharge button appears |
| Cross-platform purchase | Consume a verified entitlement after sign-in | Support copy or prompt steers to web payment |
| Ineligible storefront | Show IAP or a non-purchase explanation | IP targeting opens external checkout for ordinary users |
| Network failure | Keep price stable and show retry state | Failure redirects to a hidden H5 payment page |

### Minimum review package

- A rights-chain index by territory, episode, music, actor, subtitle, and ad version;
- A recording of paywall, purchase, balance, episode unlock, refund, restore, and cancellation;
- A Web2App attribution, cross-platform entitlement, storefront eligibility, and fallback diagram;
- A prepaid-balance, expiry, refund, support, and complaint-handling table.

### High-risk regression checklist

- Trial end, price refresh, currency switch, network loss, and delayed receipt never show the wrong amount.
- Receipt replay, repeated taps, and cross-device sync never add the same coins twice.
- When rights expire, downloads, caches, push notifications, previews, and deep links cannot play unauthorized content.
- Creative replacement, rating change, or recommendation change updates store metadata and in-app labels together.
- Refund, revocation, deletion, and storefront migration update balance, membership, history, and support state separately.
- Rights, payments, privacy, content, and distribution owners each confirm their scope in the review package.

### Store forms and support-copy review

- Store listing, content rating, subscription forms, rights notes, Data safety, and review notes use one inventory.
- Support must not send “recharge on our website,” group-buy coin, external discount-code, or undisclosed cross-platform payment links.
- Push, sharing, search, deep links, and ad landing pages cannot bypass age, rights, or subscription-price disclosure.
- When rights, price, currency, trial, or balance rules change, update terms, paywall, and Console before server configuration.
- During playback failure, show a stable error state and do not redirect to a new external checkout.
- Retain rights, product, receipt, balance, refund, moderation, and support events by release version.

### Release record

- The release record includes product IDs, episode inventory, rights term, and storefront scope.
- Support deletion and refund requests do not directly change store transaction state.
- Expired offline cache cannot continue playing unauthorized content.

If the build and evidence cannot prove price, rights, rating, or storefront fallback, mark the release No-Go.
