---
id: apple.rejections.monetization-and-steering
platform: apple
language: en-US
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [app-review, rejection, guideline-3-1-1, guideline-3-1-2, guideline-3-1-3, iap, subscriptions, reader-apps, crypto]
source_url: https://developer.apple.com/app-store/review/guidelines/#business
coverage_status: detailed-summary
risk: high
owner: payments
---

# Guideline 3.1.x Monetization, Subscription Paywall & Anti-Steering Rejection Playbook

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](guideline-3-1-x-monetization-and-steering.zh-CN.md) · 📍 **Navigate:** [Apple App Store Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `operational` (Official operational guidance) · **Status:** `current` · **Checked:** `2026-12-06` · **Review due:** `2027-03-06` · **Official source:** [Primary Source](https://developer.apple.com/app-store/review/guidelines/#business)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

## Evidence boundary and fast conclusion

This page is an operational review and remediation summary, not an approval of eligibility for a specific app. The current App Review Guidelines, developer agreements, App Store Connect eligibility state, and storefront terms control the final decision. Re-open the official source before release.

The default conclusion is straightforward: digital goods, digital services, virtual currency, AI credits, ad removal, and cloud-feature unlocks use StoreKit In-App Purchase (IAP) unless the product genuinely fits an applicable `3.1.3` category or has an entitlement for the target storefront. A program approved for one storefront must not become a global default branch.

## 1. `3.1.1` IAP scope and steering traps

### Digital benefits that require IAP

When unlocked inside the app, the following normally belong on IAP:

- VIP, membership, subscriptions, ad removal, and premium features;
- coins, diamonds, points, AI credits, generation quotas, and cloud quotas;
- digital courses, electronic content, virtual gifts, interactive items, and game content;
- storage, export, synchronization, or productivity features unlocked by a one-time purchase.

Only evaluate an exception after recording the applicable `3.1.3` category or storefront program, purchaser, delivery location, storefront, account eligibility, accepted agreements, and fallback behavior.

### Frequent rejection triggers

| Trigger | Why it is blocked | Pre-submission control |
| --- | --- | --- |
| Embedded H5, `WKWebView`, or `SFSafariViewController` checkout | It looks like an in-app bypass of IAP for digital benefits | Remove external digital checkout; isolate physical or eligible `3.1.3(d)/(e)` services |
| “Contact support to recharge” or WhatsApp / WeChat / Telegram top-up | In-app support copy is still steering and may escalate to a `2.3.1` hidden-switch finding | Search UI, help center, automated support replies, error pages, and remote configuration |
| Gift-code, redeem-code, or invite-code field unlocking an externally sold digital item | The code field can become an alternative path for external digital sales | Keep only uses allowed by the current agreement and storefront program |
| Blind boxes or randomized virtual items without odds before purchase | The user cannot understand the randomized result before paying | Show item probabilities before confirmation and make the behavior reproducible for review |
| Synchronous virtual gifts mixed with “voluntary tips” | Coins or diamonds bought and sent in a live room are normally digital goods | Separate IAP gifts, support for free content, and physical-service settlement |

Never use WebView cloaking, reviewer-account or IP hiding, post-approval remote checkout switches, or a shell that shows one business model to reviewers and another to users. Circumvention can trigger Apple `2.3.1`, the developer agreement, and account enforcement; a regional flag cannot disguise a missing entitlement.

### Live gifts versus creator support

- Coins or diamonds bought and then sent as gifts in a live room are digital goods and use IAP.
- Voluntary support for entirely free digital content should be evaluated only after recording that it gives no digital return, level, or service exchange.
- Physical goods or offline fulfillment may be evaluated under `3.1.3(e)` and storefront rules; do not bundle digital VIP with the same order.

## 2. `3.1.2` auto-renewable subscription paywalls

### Make the billed amount clear and conspicuous

The most prominent price on a paywall must represent the actual charge, not a short-term equivalent that hides the billed amount. If the user is charged `$51.99/year` upfront, a giant `$0.99/week` headline must not imply that the weekly amount is the only charge. At the same visual level, show:

- the subscription name, billing period, and actual charge per period;
- free-trial duration, end condition, and conversion charge;
- auto-renewal, renewal timing, cancellation path, and refund boundary;
- local currency and the actual App Store product price, with no blank or stale hard-coded price.

### Paywall checklist

- Provide a working `Restore Purchases` action near the purchase path; restoration must not demand a second payment.
- Put working `Terms of Use (EULA)` and `Privacy Policy` links on the paywall, and configure a custom EULA or Apple Standard EULA in App Store Connect.
- Do not hide trial conversion in an accordion, low-contrast label, or preselected control.
- Keep subscription groups, product IDs, screenshots, sandbox users, and review notes aligned to the same live products.
- A remotely delivered paywall must show prices and terms in review storefronts, signed-out state, and network-error fallback.

### Evidence for a remediation reply

Attach the paywall recording timestamps, product IDs, sandbox result, restore path, EULA/privacy links, and cancellation instructions in the Resolution Center response. A design mockup alone is not evidence; reviewers need the behavior in the submitted build.

## 3. `3.1.3(a)-(f)` business-model qualification matrix

| Category | Facts that may qualify | Common failure boundary | Design conclusion |
| --- | --- | --- | --- |
| `(a)` Reader Apps | Previously purchased magazines, newspapers, books, audio, or video consumed after sign-in; apply for the `External Link Account Entitlement` when needed | Selling per-item digital upgrades, interactive AI, or productivity tools, or selling content packs in-app | Prove that the primary function is consumption of previously purchased content; do not relabel general SaaS as a reader app |
| `(b)` Multiplatform Services | Users purchase on web or another platform and consume a cross-platform subscription or entitlement after signing in | “Buy on our website,” H5 payment buttons, or support top-up prompts, unless a specific storefront program applies | Cross-platform consumption may be allowed, but keep IAP and a zero-steering interface by default |
| `(c)` Enterprise Services | Sold only to organizations, enterprises, or schools for employee/student use | An individual consumer can sign up and buy one seat | If a consumer purchase path exists, do not claim an enterprise-only model |
| `(d)` Person-to-Person Services | Two real individuals in a live, synchronous one-to-one lesson, consultation, or coaching session | Recorded courses, one-to-many classes, webinars, AI coaches, or automated services | Only live human-to-human one-to-one service enters the external-payment assessment; other digital services use IAP |
| `(e)` Goods & Services Outside the App | Physical goods, transport, food, or offline services fulfilled outside the app | The same order also unlocks digital VIP, virtual currency, or cloud benefits | Separate digital and physical fulfillment, payment, and evidence |
| `(f)` Free Stand-alone Apps | The app provides a genuinely free stand-alone function without a digital purchase unlock | A free shell uses external recharge, codes, or remote switches to become a digital paywall | Free does not authorize a hidden external checkout; every remote commercial path must be explainable |

For `3.1.3(d)`, record all four facts: live, synchronous, two real people, and service delivered at that time. Recorded courses, group classes, AI coaches, and automated support are not substitutes for this exception.

## 4. `3.1.5` cryptocurrency/NFT and `3.2.2` incentive boundaries

- Exchanges, custodial wallets, and financial services require storefront-specific licensing, disclosures, and account-entity checks; do not state that they are globally available by default.
- Do not mine cryptocurrency on the device or use hidden background scripts to consume resources for mining.
- NFTs may be displayed, minted, or transferred where permitted, but must not bypass IAP to unlock app features, digital content, membership, or game functionality.
- Under Apple's unacceptable-business-model and review-integrity boundary, `3.2.2(vi)` **prohibits** offerwalls, task walls, install-for-reward flows, paid five-star reviews, and virtual currency or other rewards for positive ratings. These are not merely “high-risk” patterns; they are prohibited incentivized and review-manipulation behavior.
- Remote configuration, customer-support flows, error pages, reviewer-only switches, or disabling the behavior only for reviewers do not make it acceptable. Remove it from the product, code, server configuration, and operational copy entirely.

## 5. Storefront entitlement boundary

US external links, EU DMA/EEA alternative terms, South Korea/Japan statutory billing programs, and other storefront programs are scoped by storefront, account, product category, and accepted terms. They are not a global exemption from IAP.

Before release, record the target storefront, entitlement or program name, agreement effective date, external-payment disclosure, transaction reporting duties, user eligibility, and fallback. Test the regional branch using the actual storefront/account conditions; never use IP hiding to conceal the commercial path.

Related topics:

- [External Purchase and Alternative Payment Paths](../payments/external-purchase.en-US.md)
- [Regional Terms and Storefront Differences](../regional/terms-and-storefronts.en-US.md)
- [Apple IAP, Subscription, and External-Link Matrix](../../shared/payments-and-links/billing-and-external-links-matrix.en-US.md)
- [Rejection Reply and Appeal Templates](../../operations/templates/rejection-reply-and-appeal-templates.en-US.md)

## 6. Pre-submission Go/No-Go gate

- [ ] Digital goods, VIP, coins, AI credits, ad removal, and cloud unlocks map to IAP or have an auditable applicable exception.
- [ ] A repository-wide search of `WKWebView`, `SFSafariViewController`, support, help center, email, and remote configuration finds no unauthorized recharge or purchase steering.
- [ ] The subscription paywall makes the billed amount, period, trial conversion, restore action, EULA, and privacy policy visible.
- [ ] The `3.1.3` decision records purchaser, delivery method, live-session facts, digital/physical fulfillment, and storefront.
- [ ] Randomized items show odds before purchase; there are no paid reviews, install rewards, or hidden incentive switches.
- [ ] Review notes provide static access, accurate navigation, sandbox evidence, and real storefront behavior without hiding features from reviewers.
- [ ] Screenshots, video, product IDs, prices, and the submitted build agree; replace all placeholders with truthful, reviewable facts under the repository security rules.

## 7. Monetization audit record template

Record at least the following for every monetization change:

- Product ID, digital/physical delivery, purchaser, delivery location, and applicable guideline category;
- StoreKit product, price, currency, subscription group, trial conversion, refund, and restore test result;
- Search results for WebView, deep links, support, email, push, help center, and remote configuration;
- Target storefront, entitlement/program, eligibility evidence, transaction reporting, and ineligible fallback;
- Code version, screenshot/video version, review-note version, owner, and review date.

If an external payment SDK, recharge link, gift code, or randomized product appears, classify it as digital goods, physical/offline service, live one-to-one service, or an approved regional path before deciding whether to keep it. “Not enabled yet” is not a substitute for cleaning code, remote configuration, and support paths.

## 8. Resolution Center reply structure

Write a remediation reply in factual order:

1. **Root cause:** identify the exact page, product, copy, or storefront branch that blocked review.
2. **Completed fix:** state build version, product IDs, removed external path, price, and reviewer entry.
3. **Eligibility boundary:** if relying on `3.1.3` or a storefront entitlement, list purchaser, live-session facts, delivery location, and storefront.
4. **Verification evidence:** attach device video, sandbox receipt, paywall, odds disclosure, EULA/privacy, and fallback result.

Reply only with paths that exist in the submitted build, and replace synthetic account, URL, order, and transaction placeholders with verified facts before sending.

Do not argue with “the reviewer misunderstood,” “competitors do this,” or an unverified agreement name. If eligibility evidence is missing, remove external payment before replying and submit a reproducible IAP path.
