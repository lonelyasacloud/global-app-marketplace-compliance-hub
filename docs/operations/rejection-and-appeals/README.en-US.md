---
id: navigation.operations-rejection-appeals
platform: operations
language: en-US
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [review, rejection, appeals, evidence]
source_url: https://developer.apple.com/app-store/review/
coverage_status: editorial-index
risk: high
owner: release
---

# Cross-Platform Rejection, Enforcement, and Appeals Router

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](README.zh-CN.md) · 📍 **Navigate:** [Docs Index](../../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `operational` (Official operational guidance) · **Status:** `current` · **Checked:** `2026-12-06` · **Review due:** `2027-03-06` · **Official source:** [Primary Source](https://developer.apple.com/app-store/review/)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

> 📋 **Copy-paste templates:** [Rejection Reply & Appeal Templates](../templates/rejection-reply-and-appeal-templates.en-US.md) · [Review Notes & Demo Pack](../templates/review-notes-and-demo-pack.en-US.md)

## How to use the router

1. Preserve time, platform, app/build version, storefront, track, and context, while redacting names, package IDs, case IDs, accounts, and credentials in public records.
2. Manually verify the notice in the official console or Resolution Center.
3. Reproduce the facts, then select a playbook below; do not infer a root cause from one code.
4. Choose reply, metadata fix, new binary, appeal, or account-enforcement handling and record the next review date.

## Table 1: Apple App Review rejection-code router

| Symptom/code | First assessment | Direct playbook |
| --- | --- | --- |
| `2.1` launch crash, blank screen, or reviewer cannot enter | Reproduce on clean install, Release, non-China IP, and IPv6-only network | [2.1/2.5.19 completeness](../../apple-app-store/rejections/guideline-2-1-and-2-5-19-completeness.en-US.md) |
| `2.5.19`, hardware/IoT cannot be demonstrated | Provide a real video, device steps, and a no-hardware fallback | [2.1/2.5.19 completeness](../../apple-app-store/rejections/guideline-2-1-and-2-5-19-completeness.en-US.md) |
| `3.1.1` purchase, subscription, or payment path | Verify IAP products, Sandbox, restore, and submission objects | [In-App Purchase](../../apple-app-store/payments/in-app-purchase.en-US.md) · [3.1.x monetization rejections](../../apple-app-store/rejections/guideline-3-1-x-monetization-and-steering.en-US.md) |
| `3.1.2` auto-renewable paywall, trial, or inconspicuous charge | Check billed amount, period, trial conversion, EULA, privacy policy, and restore | [3.1.x monetization rejections](../../apple-app-store/rejections/guideline-3-1-x-monetization-and-steering.en-US.md) · [Auto-Renewable Subscriptions](../../apple-app-store/payments/subscriptions.en-US.md) |
| `3.1.3` Reader, multiplatform, enterprise, live one-to-one, or physical service eligibility | Classify purchaser, live-session facts, delivery, storefront entitlement, and external-payment boundary | [3.1.x monetization rejections](../../apple-app-store/rejections/guideline-3-1-x-monetization-and-steering.en-US.md) · [Dual-Store Billing and External-Link Matrix](../../shared/payments-and-links/billing-and-external-links-matrix.en-US.md) |
| `4.2` WebView shell, marketing page, or login wall | Demonstrate genuine native value and previewable core utility | [4.2/4.3 functionality and spam](../../apple-app-store/rejections/guideline-4-2-and-4-3-functionality-spam.en-US.md) |
| `4.3(a)/(b)` white-label, city clones, duplicate template | Evaluate one public app or Custom Apps | [4.2/4.3 functionality and spam](../../apple-app-store/rejections/guideline-4-2-and-4-3-functionality-spam.en-US.md) |
| `4.8` Google, Facebook, WeChat, Line, X, or another social login | Check primary-account authentication, five exemptions, prominence, and HIG | [4.8 Sign in with Apple](../../apple-app-store/rejections/guideline-4-8-sign-in-with-apple.en-US.md) |
| `5.1.1(v)` account deletion, relay email, or forced real contact | Check in-app deletion and Apple token revocation | [4.8 Sign in with Apple](../../apple-app-store/rejections/guideline-4-8-sign-in-with-apple.en-US.md) |
| `5.1.2(i)` personal data sent to third-party AI | Check provider, fields, purpose, and explicit permission before send | [1.2/5.1.2 AI and UGC](../../apple-app-store/rejections/guideline-1-2-and-5-1-2-ai-ugc.en-US.md) |
| `1.2` UGC/AIGC lacks filtering, reporting, blocking, or removal | Check the four pillars for every item/output | [1.2/5.1.2 AI and UGC](../../apple-app-store/rejections/guideline-1-2-and-5-1-2-ai-ugc.en-US.md) |
| China ICP or regional qualification | Separate regional requirements from product function, entity, and storefront | [Regions and storefronts](../../apple-app-store/regional/terms-and-storefronts.en-US.md) |

## Table 2: Google Play `Action Required` and enforcement router

Google's generic subject is an **operational triage signal, not contract text**. Manually open Play Console and check the bell, `Policy status`, `App content`, `Account details`, or Payments Center.

| Email/Console symptom | First assessment | Direct playbook |
| --- | --- | --- |
| `Your app ... is not compliant`, `Issue found`, account-deletion policy | App policy, declaration, or metadata enforcement | [Action Required email triage](../../google-play/action-required-email-triage/action-required-email-triage.en-US.md); [Enforcement and appeals](../../google-play/enforcement-and-appeals/enforcement-and-appeals.en-US.md) |
| `Update your SDK dependencies`, `Vulnerable SDK`, target API deadline | SDK Index, target API, and all-track versions | [Action Required email triage](../../google-play/action-required-email-triage/action-required-email-triage.en-US.md); [SDK requirements](../../google-play/sdk-requirements/sdk-requirements.en-US.md) |
| Production fixed but testing track still rejects | Check Open, Closed, Internal, and draft AAB residue | [Common rejection playbooks](../../google-play/common-rejection-playbooks/common-rejection-playbooks.en-US.md) |
| Reviewer cannot log in, OTP, geo lock, empty feed | Rebuild static App access account and sample data | [Common rejection playbooks](../../google-play/common-rejection-playbooks/common-rejection-playbooks.en-US.md) |
| Sensitive permission, Prominent Disclosure, or declaration video | Check merged manifest, necessity, and consent sequence | [Common rejection playbooks](../../google-play/common-rejection-playbooks/common-rejection-playbooks.en-US.md) |
| Data Safety, privacy policy, or account deletion mismatch | Reconcile live network behavior and reachable URLs | [Common rejection playbooks](../../google-play/common-rejection-playbooks/common-rejection-playbooks.en-US.md) |
| `Verify your ... account`, Trader, inactivity countdown | Account identity and inactivity workflow | [Action Required email triage](../../google-play/action-required-email-triage/action-required-email-triage.en-US.md); [Enforcement and appeals](../../google-play/enforcement-and-appeals/enforcement-and-appeals.en-US.md) |
| Payment profile, tax, or payout hold | Manually open Payments Center | [Action Required email triage](../../google-play/action-required-email-triage/action-required-email-triage.en-US.md); [Payments and subscriptions](../../google-play/payments/payments-and-subscriptions.en-US.md) |
| Termination scare, external login, request for 2FA/screenshots/Console access | Treat as phishing and check for a real Console record | [Action Required email triage](../../google-play/action-required-email-triage/action-required-email-triage.en-US.md) |

## Reply, rebuild, or appeal

| Fact | Apple | Google Play |
| --- | --- | --- |
| Runtime error is reproducible | Submit a fixed New Binary | Upload a compliant AAB and inspect every track |
| Only account, entry, or test instructions are missing | Reply in Resolution Center | Update App access/App content and resubmit |
| Declaration and behavior disagree | Fix privacy, IAP, age, or listing data | Fix Data Safety, permissions, account deletion, or metadata |
| Platform or account-level action | Add evidence first, then appeal if applicable | Check Policy status, related apps, and account before appeal |
| Suspicious email but no Console record | Do not interact with the email | Do not interact with the email; use official reporting |

## Standard incident evidence bundle

- [ ] Platform, storefront, time, timezone, app/package (redacted in public copies).
- [ ] Submitted build, commit, version, track, or App Store submission object.
- [ ] Review notice, code, subject, and official source URL; keep full email in a controlled system only.
- [ ] Clean install, Release, device, OS, language, region, network, and backend state.
- [ ] Demo-account path, role, seeded data, and OTP/region restriction results.
- [ ] Merged manifest, permissions, SDK locks, Privacy Manifest, Data Safety, and network-data summary.
- [ ] Before/after fix, regression result, submission action, owner, and next review date.

## `SECURITY.md` redaction rules

Never commit real developer names, private Bundle IDs/application IDs, case numbers, customer data, emails, phone numbers, passwords, 2FA, payment details, private support correspondence, or screenshots containing them to the knowledge base, issue tracker, logs, or examples.

Use placeholders such as `<App Name>`, `<com.example.app>`, `<case-id>`, and `<review-account>`. Crop screenshots and remove accounts, notifications, URL parameters, and personal data first.

If email headers or audit logs must be preserved, keep them in a controlled system and record only category, time range, and official verification path here.

## One-page decision tree

```text
Receive notice
  ├─ Matching Console/Resolution Center record?
  │    ├─ No → Suspected phishing: do not click, preserve safe metadata, report
  │    └─ Yes → Reproduce and classify metadata, code, account, payment, or access
  ├─ Reproducible?
  │    ├─ Yes → Fix and submit the smallest complete evidence bundle
  │    └─ No → Reply with path/materials; do not resubmit guesses
  └─ In review/Waiting for Review?
       └─ Monitor the queue; do not upload duplicates to clear a banner
```

Official entries: [Apple App Review](https://developer.apple.com/app-store/review/), [Google Play Policy status](https://support.google.com/googleplay/android-developer/answer/9842754?hl=en), and [SECURITY.md](../../../SECURITY.md).
