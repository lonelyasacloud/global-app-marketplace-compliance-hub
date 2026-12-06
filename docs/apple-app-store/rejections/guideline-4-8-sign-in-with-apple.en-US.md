---
id: apple.rejections.sign-in-with-apple
platform: apple
language: en-US
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [app-review, rejection, guideline-4-8, sign-in-with-apple, authentication, account-deletion]
source_url: https://developer.apple.com/app-store/review/guidelines/#sign-in-with-apple
coverage_status: detailed-summary
risk: high
owner: platform-apple
---

# Guideline 4.8: Third-Party Login, Sign in with Apple, and Account Deletion

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](guideline-4-8-sign-in-with-apple.zh-CN.md) · 📍 **Navigate:** [Apple App Store Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `operational` (Official operational guidance) · **Status:** `current` · **Checked:** `2026-12-06` · **Review due:** `2027-03-06` · **Official source:** [Primary Source](https://developer.apple.com/app-store/review/guidelines/#sign-in-with-apple)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

> [!IMPORTANT]
> If the app offers a third-party or social login to create or authenticate the user's primary account, assess the 4.8 trigger first. Hiding the button in a secondary menu is not a reliable exemption.

## Trigger: what login does the product offer?

Google, Facebook, WeChat, Line, X, and similar services can trigger Guideline 4.8 when they create or authenticate the user's primary account.

Audit first registration, login, linking, account recovery, pre-payment authentication, and mixed web/native login. Do not inspect only the home screen.

| Entry point | Question | Evidence |
| --- | --- | --- |
| First registration | Can a third-party identity create the primary account? | First-run recording and account model |
| Existing-account login | Is Google/WeChat/etc. the primary credential? | Login API and server-side subject mapping |
| Account linking | Can linking bypass the Apple-login requirement? | Unlink, device-change, and recovery tests |
| Enterprise/education entry | Is the official exemption actually met? | Contract, audience, and access control |

## Five official exemption directions

Apple exemptions are factual conditions, not a general excuse that “we already have email login.” Prove whether the product fits one of these directions:

1. It uses only first-party credentials owned by the developer's company or system.
2. It is an education, enterprise, or business app where the organization account is necessary.
3. It uses a government- or industry-backed citizen identity system.
4. It is a client for a specific third-party service rather than a new primary-account system.
5. It does not create accounts and has no account system.

If a public consumer app offers Google/WeChat login and email registration, do not expand an enterprise use case into a blanket exemption.

## UI and HIG checks

Sign in with Apple should appear at the same level, with comparable prominence and clear branding. Do not hide it under “more login methods,” Settings, or the bottom of a scroll view.

Follow the [Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/sign-in-with-apple) for label, color, shape, spacing, and states. Do not draw an icon that makes it look like an ordinary Apple ID setting.

When Private Email Relay returns a relay address, do not force a real email or phone number before the user can continue unless there is a clear, necessary, and explainable product reason consistent with privacy requirements.

## 4.8 coupled to 5.1.1 account lifecycle

When a user deletes an account in the app, the server account, sessions, data, and Sign in with Apple authorization state must be handled together.

The server should call Apple's Sign in with Apple REST API token revocation endpoint for the relevant token. Deleting a local record or replacing the delete button with “email support” is not enough.

See the [account deletion matrix](../../shared/account-lifecycle/account-deletion-matrix.en-US.md) for revocation timing, retries, audit fields, and failure handling.

### Deletion-flow tests

- [ ] A newly registered Apple Relay account can delete itself in the app.
- [ ] An account linked to another login still has a clear delete entry.
- [ ] Access token, refresh token, and server sessions become invalid after deletion.
- [ ] A token-revocation failure has a comprehensible user result and a backend retry/alert.
- [ ] Data deletion, retention exceptions, and vendor responsibilities are recorded.
- [ ] Reinstalling or changing devices cannot silently resurrect the deleted account.

## The shortest reviewer-visible path

Review Notes should state:

1. Where Sign in with Apple appears and how a reviewer obtains test access.
2. What other login methods exist and for which audience.
3. Expected behavior with a Private Email Relay address.
4. The account-deletion entry point, confirmation steps, and post-delete verification.
5. If the primary account is enterprise or education, why the facts meet an exemption.

Do not require a reviewer to obtain one-time authorization from email, an external web page, or support.

## Common misreadings

| Misreading | Actual risk | Correction |
| --- | --- | --- |
| Only Google login triggers 4.8 | Every third-party social login needs assessment | Inventory SDKs, buttons, and server authentication |
| Apple login can live on a secondary page | Unequal placement can look evasive | Put it on the primary login layer and follow HIG |
| A real email helps support | It conflicts with Private Relay design | Use the relay address and collect only necessary fields |
| Local account deletion is enough | 5.1.1(v) also covers tokens and vendor data | Revoke the API token and verify the lifecycle |

## Delivery gate

- [ ] Code, lockfiles, and server services identify every third-party login.
- [ ] Sign in with Apple is a first-class option when applicable.
- [ ] Exemption facts are evidenced rather than asserted in marketing copy.
- [ ] Private Email Relay is not replaced by a forced real contact.
- [ ] Deletion includes Apple token revocation and third-party data ownership.
- [ ] Review Notes match the actual binary entry points.

Official sources: [Guideline 4.8](https://developer.apple.com/app-store/review/guidelines/#sign-in-with-apple), [Sign in with Apple](https://developer.apple.com/sign-in-with-apple/), and [Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/sign-in-with-apple).
