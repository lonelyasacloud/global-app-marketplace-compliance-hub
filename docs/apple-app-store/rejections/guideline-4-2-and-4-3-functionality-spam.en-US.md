---
id: apple.rejections.minimum-functionality-and-spam
platform: apple
language: en-US
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [app-review, rejection, guideline-4-2, guideline-4-3, webview, custom-apps]
source_url: https://developer.apple.com/app-store/review/guidelines/#design
coverage_status: detailed-summary
risk: high
owner: platform-apple
---

# Guideline 4.2 and 4.3: Minimum Functionality, WebView Shells, and Design Spam

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](guideline-4-2-and-4-3-functionality-spam.zh-CN.md) · 📍 **Navigate:** [Apple App Store Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `operational` (Official operational guidance) · **Status:** `current` · **Checked:** `2026-12-06` · **Review due:** `2027-03-06` · **Official source:** [Primary Source](https://developer.apple.com/app-store/review/guidelines/#design)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

> [!CAUTION]
> Do not bypass review with geo-hiding, code obfuscation, or reviewer-only switches. Short-term concealment can turn a product issue into 2.3.1, account-integrity, or termination risk.

## What 4.2 is really testing

Apple looks for meaningful product value for the user, not merely a few Swift or Objective-C files in the project.

A pure `WKWebView` or HTML5 shell, marketing brochure, static directory, or webpage wrapped in a native navigation bar can create a minimum-functionality issue.

When a mandatory login prevents the user from seeing the core utility, the problem can also intersect with `5.1.1(v)` and `4.2`.

### Genuine native-value check

- [ ] The core task has a useful first screen or explanation on a stable network.
- [ ] Native capability solves a product problem rather than adding a Tab Bar, splash screen, or cosmetic menu.
- [ ] Sharing, offline mode, push, camera, location, payment, or device features have a real purpose and clear disclosure.
- [ ] Error, loading, and offline states explain the next step.
- [ ] The core value does not depend entirely on dynamic web scripts.

## WebView-shell red lines

Treat these as a design review before submission, not a final copy edit:

1. The app opens to a webpage without platform-adapted interaction, navigation, or system capabilities.
2. The listing is a marketing landing page while the app cannot complete an independent user task.
3. A login wall blocks a public preview of the information, catalog, or free tool.
4. Tenants differ only by logo, color, city, or WebView URL.

The remedy is to model the user's real task as a verifiable native workflow, while retaining WebView for content where it is a reasonable part of the product.

## 4.3(a) and 4.3(b) design-spam risk

Multi-brand white-label apps, city-by-city clones, and many variants of one saturated template can be treated as duplicate or low-differentiation submissions.

Signals include identical binary structure, the same screenshot composition, only a brand or city change, the same login/payment pages, and separate public apps for partners that offer no independent user value.

Do not assume every customer needs a separate public bundle ID. First decide whether users need independent discovery, ratings, and release cadence.

## Architecture remedy decision

| Business fact | Recommended architecture | What to evidence |
| --- | --- | --- |
| Tenants share essentially the same experience | Consolidate into one App Store app with tenant configuration | Complete public app, clear brand explanation, and compliant login |
| Enterprise, franchise, or partner users only | Apple Business Manager / Custom Apps | Audience, distribution scope, business relationship, and non-public rationale |
| Each brand has a genuinely distinct task and content | Keep separate apps with real differences | Independent feature set, content, user value, and maintenance owner |
| Only a region or city name changes | Stop cloning | Redesign as a shared product or Custom Apps plan |

Custom Apps is Apple's official enterprise distribution path; see [Apple Business Manager Custom Apps](https://developer.apple.com/business/custom-apps/).

## 4.2 intersections with privacy, accounts, and payments

Even a free tool should explain why login is needed, what data is collected, and when an account can be deleted. If the service is only for registered business users, say so in the listing and Review Notes.

When purchase, subscription, or enterprise authorization is central, make the IAP or commercial path reproducible with the review account instead of sending the reviewer to an unexplained web page.

See [Review materials and submission objects](../review-workflow/review-workflow.en-US.md), [Account deletion](../privacy/account-deletion.en-US.md), and [In-App Purchase](../payments/in-app-purchase.en-US.md).

## Prohibited review-evasion patterns

Do not hide a feature by reviewer IP, country, device model, account email, remote configuration, or time window.

Do not use obfuscation specifically to conceal the review path, or give the review account a product story that differs from normal users.

These are not compliant A/B tests. Community observations can signal risk but cannot replace the official rule or justify evasion.

## Submission self-test

- [ ] A clean install explains the core purpose without login, or the listing clearly explains the login restriction.
- [ ] At least one native capability creates a real, verifiable user benefit.
- [ ] WebView failure, offline, and empty states have understandable native handling.
- [ ] Brand and regional variants differ by more than logo, color, or URL.
- [ ] White-label customers were evaluated for a unified app and Custom Apps.
- [ ] Review Notes, listing assets, and the live product have no reviewer-only variation.
- [ ] Account deletion, privacy, payment, and authorization paths work with the demo account.

## Review packet

Prepare a short video from first launch through the core task, a product-difference matrix, the white-label tenant list, and the architecture decision record.

Describe facts and user value for each difference; “the reviewer should understand” is not verifiable evidence.

Official sources: [App Review Guidelines: Design](https://developer.apple.com/app-store/review/guidelines/#design) and [Custom Apps](https://developer.apple.com/business/custom-apps/).
