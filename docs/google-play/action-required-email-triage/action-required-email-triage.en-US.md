---
id: google-play.action-required-email-triage
platform: google-play
language: en-US
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [enforcement, action-required, policy-status, phishing, appeals, deadlines]
source_url: https://support.google.com/googleplay/android-developer/answer/9842754?hl=en
coverage_status: detailed-summary
risk: high
owner: platform-google
---

# Google Play “Action Required” Email Triage, Phishing Verification & Deadline Runbook

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](action-required-email-triage.zh-CN.md) · 📍 **Navigate:** [Google Play Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `operational` (Official operational guidance) · **Status:** `current` · **Checked:** `2026-12-06` · **Review due:** `2027-03-06` · **Official source:** [Primary Source](https://support.google.com/googleplay/android-developer/answer/9842754?hl=en)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

> [!CAUTION]
> `Action Required` is an operational triage clue, not a contract clause. Never click a link in the email. Open `https://play.google.com/console` manually, then check the bell notifications, the app's `Policy status`, `App content`, and account details. Open `https://pay.google.com` manually for payment issues.

## What this runbook is for

Google Play uses the same email prefix for several enforcement and account workflows. A subject can help choose the first console screen, but the current Play Console state and notice control the response.

This page separates five tracks: app policy, SDK/API deadlines, developer account, payments and tax, and phishing.

All email examples use sanitized placeholders such as `<App Name>` and `<com.example.app>`.

## The 30-second anti-phishing gate

Pause before taking action and follow this order:

1. Do not click email buttons, QR codes, forms, Google Chat invitations, or “re-verify” links.
2. Check whether the sender uses a trusted `@google.com` domain; a display name is not evidence, and reply-to and destination domains still matter.
3. Never reply with 2FA codes, recovery codes, screenshots, passwords, or payment information.
4. Do not add an unfamiliar email as a Play Console user or accept remote-assistance instructions.
5. Type `https://play.google.com/console` yourself and check Notifications and the app's `Policy status`.
6. Check `Account details` for verification, Trader, and inactivity notices; use Payments Center for payment and tax notices.
7. If Console, the bell, and Payments Center contain no matching record, treat the email as phishing and report it through an official channel.

Red flags include a non-`@google.com` sender, an external or lookalike login page, requests for codes or screenshots, requests to invite an outside address, requests to join private Google Chat, and artificial “account termination in hours” pressure.

## Five notification tracks

The generic subjects below are **operational triage clues, not official contract text**. `Policy status`, `App content`, `Account details`, or Payments Center is the authoritative place to act.

| Track | Sanitized subject clues | Manual verification path | Typical impact | Runbook |
| --- | --- | --- | --- | --- |
| 1. App policy issue | `Action Required: Your app <App Name> (<com.example.app>) is not compliant with Google Play Policies`; `Issue found with your app`; account-deletion update | App → Policy status / App content | Rejection, warning countdown, removal, or suspension | [Enforcement and appeals](../enforcement-and-appeals/enforcement-and-appeals.en-US.md), [Data Safety](../data-safety/data-safety.en-US.md), [Account deletion](../account-deletion/account-deletion.en-US.md) |
| 2. SDK and technical deadline | `Update your SDK dependencies`; `Vulnerable SDK version detected`; `Meet Google Play's target API level requirement` | Policy status, App bundle explorer, Play SDK Index | New submissions blocked; wider impact after the deadline | [SDK requirements](../sdk-requirements/sdk-requirements.en-US.md), [Target API](../target-api/target-api-level.en-US.md) |
| 3. Account, Trader, and inactivity | `Verify your Google Play Developer account`; `Declare your trader status`; scheduled inactive-account closure | Account details, Developer page, bell | Account restriction, catalog removal, or closure | [Developer verification](../android-developer-verification/android-developer-verification.en-US.md), [Trader declaration](../trader-status-declaration/trader-status-declaration.en-US.md) |
| 4. Merchant, tax, and payments | `Action required: Verify your payment profile`; submit tax information | Payments Center and Play Console → Settings → Payments profile | Payout hold, merchant restriction, or Play Billing limits | [Payments and subscriptions](../payments/payments-and-subscriptions.en-US.md) |
| 5. Fake or phishing notice | `Developer Account Termination`, `Urgent Policy Violation`, or similar fear-based subject | Only manual Console and Payments Center checks | Credential theft or account takeover | Stop interacting and report if no Console record exists |

### Track 1: App policy notices

Save the policy category, deadline, and affected version from the notice, then confirm the same record in Console.

If only an update is rejected, the new version is normally blocked while the live version may remain available. That is different from removal, suspension, or termination.

Do not fix only Production. Older AABs in Open, Closed, or Internal testing can remain part of the review surface.

Handle account deletion, Data Safety, sensitive permissions, and listing issues in their dedicated playbooks, then submit one complete evidence package.

### Track 2: SDK and target API

Confirm the SDK name, version, and remediation in Play SDK Index. Keep lockfiles, the merged manifest, and the final AAB version together in the evidence set.

Target API is an annual technical deadline. An app that remains installable is not necessarily eligible for a new submission.

If Console offers an extension, record its scope and new date. An extension changes timing; it does not replace code changes or verification.

### Track 3: Account, Trader, and inactivity

Identity verification and Trader declaration are account-level tasks and cannot be fixed by uploading another app build.

The current official help page lists **2027-02-01** as the Trader deadline and **2027-03-01** for public display; confirm dates on the official page before execution.

Inactivity notices commonly use a 60 / 30 / 7-day ladder. Follow the timer shown in Account details and retain completion evidence.

### Track 4: Payments and tax

Verify payment details only after manually opening Payments Center. Check the legal entity, address, tax forms, and payment method for consistency.

Do not confuse a payout hold with an app-policy rejection, and never paste banking or tax details into an email reply.

### Track 5: Phishing alerts

Treat requests for external login, 2FA, Console screenshots, or unfamiliar users as a security incident.

Preserve safe email metadata if needed, then report through an official help route. Do not place recovery codes, payment data, or personal data in the repository.

## Countdown and enforcement ladder

| State | Typical meaning | Response focus |
| --- | --- | --- |
| Rejection | A new app or update cannot publish; a live version usually remains available | Fix the version and declarations, verify, and resubmit |
| Warning | A 7 / 14 / 30 / 60+ day remediation window | Record the deadline and timezone; submit early |
| Removal | The app is removed from the store | Fix every related issue and use the Console appeal or resubmission path |
| Suspension | The app is suspended and the account records an enforcement strike | Do not bypass it with a new package name; review the account and related apps |
| Account termination | The account and catalog may be terminated | Follow the notice's appeal route and use the appeal deadline shown by the official help page |

After a fix is submitted, an `In review` banner can remain visible until the review finishes. Do not upload duplicate builds simply because the old banner has not disappeared.

## End-to-end remediation checklist

### Fix the facts first

- [ ] Save subject, sender domain, receipt time, and the text of the Console notice without storing sensitive content in this public repository.
- [ ] Confirm app, package, version, policy category, and deadline in Console.
- [ ] Classify the issue as declaration/metadata, code/AAB, account, or Payments Center.
- [ ] List every track, draft release, and reachable old version.

### Declaration or metadata fix

- [ ] Recheck Data Safety, App content, App access, Trader status, and store listing.
- [ ] Test privacy-policy, account-deletion, demo-account, and disclosure URLs without a login wall.
- [ ] Review pricing, ranking, brand, audience, and ad claims for evidence.
- [ ] Keep screenshots in the controlled case system; use placeholders in the repository.

### Code or AAB fix

- [ ] Build a Release AAB from a clean environment and inspect the merged manifest, permissions, target API, and dependency locks.
- [ ] Audit Production, Open, Closed, and Internal testing tracks and retire residual builds.
- [ ] Reproduce the core flow with a static review account without OTP or geo restrictions.
- [ ] Reconcile third-party SDK data flows, SDK Index status, and Data Safety answers.

### Submit and learn

- [ ] Structure the submission as facts, fix, verification, and residual risk.
- [ ] Submit one complete fix; do not use duplicate uploads to clear a banner.
- [ ] Monitor Console while the review is in progress, never an email link.
- [ ] Record approval, rejection, appeal, and the next review date.

## Minimum evidence and redaction

An evidence bundle can contain version numbers, track inventory, merged-manifest summaries, build hashes, demo-account instructions, and reproduction steps.

Remove real developer names, private package names, case numbers, phone numbers, email addresses, 2FA data, payment details, user data in screenshots, and private correspondence.

The public knowledge base keeps generic subjects and reproducible steps; verify every binding rule against the current official Help Center or policy page.

## Official entry points

- [Policy status and app compliance](https://support.google.com/googleplay/android-developer/answer/9842754?hl=en)
- [Google Play enforcement and appeals](https://support.google.com/googleplay/android-developer/answer/9899234?hl=en)
- [Google Play account termination and appeals](https://support.google.com/googleplay/android-developer/answer/16659089?hl=en)
- [Google Play security and reporting](https://support.google.com/googleplay/answer/2812853?hl=en)

This page is an operational triage aid, not a substitute for current policy, the Developer Distribution Agreement, or case-specific legal advice.
