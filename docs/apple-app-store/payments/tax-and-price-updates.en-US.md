---
id: apple.payments.tax-and-price-updates
platform: apple
language: en-US
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-01-15
effective_date: 2027-01-01
regions: [global, US, BW, CM, CI, RW, CO, EG, TR]
topics: [payments, tax, pricing, saas, california, paid-apps-agreement]
source_url: https://developer.apple.com/news/?id=4o5ie73a
source_url_zh: https://developer.apple.com/cn/news/?id=4o5ie73a
coverage_status: detailed-summary
risk: high
owner: payments
---

# App Store Tax, SaaS Attribute & Storefront Price Updates (Nov 2026 Notice & Jan 2027 California Tax)

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](tax-and-price-updates.zh-CN.md) · 📍 **Navigate:** [Apple App Store Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `operational` (Official operational guidance) · **Status:** `current` · **Checked:** `2026-12-06` · **Review due:** `2027-01-15` · **Effective:** `2027-01-01` · **Official source:** [Primary Source](https://developer.apple.com/news/?id=4o5ie73a) · [Simplified Chinese](https://developer.apple.com/cn/news/?id=4o5ie73a)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

This topic summarizes Apple's **November 17, 2026** announcement ([Tax and price updates for apps, In-App Purchases, and subscriptions](https://developer.apple.com/news/?id=4o5ie73a)) and the **November 18, 2026** update to the English [Exhibits to Schedule 2 and 3 PDF](https://developer.apple.com/support/downloads/terms/exhibits/Exhibits-to-Schedule-2-and-3-English.pdf). The [Simplified Chinese announcement](https://developer.apple.com/cn/news/?id=4o5ie73a) is for convenience; the English notice and agreement exhibits control.

## 1. Milestones & Status (as of 2026-12-06)

| Update Area | Effective / Action Date | Status on 2026-12-06 | Key Rules & Scope |
| --- | --- | --- | --- |
| **Proceeds tax updates & Exhibit B revision** | Nov 17, 2026 notice / Nov 18, 2026 exhibit update | **In effect** | Proceeds for eligible apps and IAPs were adjusted for **Botswana** (14% VAT), **Cameroon** (3% SEP tax), **Côte d'Ivoire** (3% SEP tax), and **Rwanda** (18% VAT). Exhibit B to the Paid Applications Agreement (updated Nov 18, 2026) reflects Apple's tax collection and remittance in Botswana and Rwanda. |
| **Storefront price equalization updates** | **2026-12-03** | **Passed (verify live prices)** | Effective December 3, 2026, app and one-time IAP prices updated in **Botswana, Colombia, Egypt, Rwanda, and Türkiye** unless one of those storefronts was selected as the base storefront (if selected as base, that storefront stayed unchanged while equalized storefronts adjusted). **Auto-renewable subscriptions** and **manually managed storefronts** were unaffected. |
| **New SaaS tax attribute & California sales/use tax** | Attribute live now; tax effective **2027-01-01** | **Upcoming (`2027-01-01`)** | A new **Software as a Service (SaaS)** attribute is available under Pricing and Availability for `App Store Software`, `Software Training Material`, `Dating`, and `Boosting`. Effective **January 1, 2027**, California sales and use tax applies to those categories. US storefront display prices remain tax-exclusive and **developer proceeds do not change**, while tax-inclusive totals charged to California customers may increase. |

## 2. Operational Boundaries

- **Confirm agreement acceptance directly in App Store Connect:** While the [License Agreement page](https://developer.apple.com/support/terms/apple-developer-program-license-agreement/) notes that the English Schedule 2 and 3 exhibits were updated on **November 18, 2026**, public pages do not state whether an in-console re-acceptance prompt is required. Account Holders/Admins should check **App Store Connect → Business** directly.
- **Not listed on Guidelines or Upcoming Requirements:** As of `2026-12-06`, the App Review Guidelines remain dated October 16, 2026, and [Upcoming Requirements](https://developer.apple.com/support/upcoming-requirements/) does not list these tax/pricing milestones.

## 3. Finance, Product & Operations Checklist

- [ ] **Audit post-December-3 live prices** in **App Store Connect → Apps → Pricing and Availability** for paid apps and non-subscription IAPs across Colombia, Egypt, Türkiye, Botswana, and Rwanda.
- [ ] **Review tax categories and the new `SaaS` attribute before January 1, 2027** with tax/finance stakeholders if your app or IAP falls under software, training material, dating, or boosting.
- [ ] **Check App Store Connect → Business** to verify there are no pending Schedule 2/3 agreement banners blocking payouts or price edits.

## 4. Official Sources & Related Topics

- [Tax and price updates for apps, In-App Purchases, and subscriptions (2026-11-17)](https://developer.apple.com/news/?id=4o5ie73a) · [Simplified Chinese](https://developer.apple.com/cn/news/?id=4o5ie73a)
- [Apple Developer Program License Agreement](https://developer.apple.com/support/terms/apple-developer-program-license-agreement/) · [Exhibits to Schedule 2 and 3 PDF (Updated 2026-11-18)](https://developer.apple.com/support/downloads/terms/exhibits/Exhibits-to-Schedule-2-and-3-English.pdf)
- [License Agreement Summary](../developer-program/license-agreement.en-US.md) · [In-App Purchase](in-app-purchase.en-US.md) · [Auto-Renewable Subscriptions](subscriptions.en-US.md)
