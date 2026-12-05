---
id: shared.account.deletion-matrix
platform: shared
language: en-US
authority: operational
status: current
kb_checked_at: 2026-12-05
review_due: 2027-03-05
regions: [global]
topics: [account-deletion, privacy, sign-in-with-apple, user-data]
source_url: https://developer.apple.com/help/app-review/guideline-reference/5-1-1-account-deletion/
source_url_google: https://support.google.com/googleplay/android-developer/answer/13327111?hl=en
coverage_status: comparison-matrix
risk: high
owner: privacy
---

# Dual-Store Account & Data Deletion Matrix (Apple 5.1.1(v) ↔ Google Play)

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](account-deletion-matrix.zh-CN.md) · 📍 **Navigate:** [Shared Controls](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `operational` (Official operational guidance) · **Status:** `current` · **Checked:** `2026-12-05` · **Review due:** `2027-03-05` · **Official source:** [Primary Source](https://developer.apple.com/help/app-review/guideline-reference/5-1-1-account-deletion/)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

Account deletion is one of the most frequent rejection triggers on both stores. Implementing only one store's mental model—such as building an in-app button without Google's mandatory external web link, or deleting a database row without revoking Sign in with Apple tokens—leads directly to review blocks.

## 1. Side-by-Side Requirement Comparison

| Requirement Area | Apple App Store (Guideline 5.1.1(v)) | Google Play (Account Deletion Policy) | Unified Dual-Store Engineering Standard |
| --- | --- | --- | --- |
| **Trigger condition** | Any app that supports account creation (including silent account creation via social login). | Any app that allows users to create an account from within the app. | Ship full deletion capabilities on both platforms whenever in-app registration exists. |
| **In-app deletion path** | **Mandatory:** Must be easy to find inside the app (typically Account/Settings) and initiate deletion directly in-app. | **Mandatory:** Must provide a readily discoverable in-app deletion path. | Place `Settings → Account → Delete Account` within 2–3 taps, with clear confirmation copy. |
| **External web deletion URL** | Not a separate Console field—and you **cannot** force users out to a web-only email/phone support ticket instead of an in-app flow (outside strictly regulated industries). | **Mandatory:** Must provide a **public web resource URL** where users can request account/data deletion **without reinstalling the app**, registered in Play Console. | Build one authenticated web self-service deletion portal wired to the same backend deletion job, and enter its URL in Play Console. |
| **Scope (Account vs. Data)** | Must delete the account record and personal data associated with the account—not merely sign out or deactivate. | Must delete the account and associated user data; **freezing, disabling, or deactivating is not deletion**. Optional granular data-only deletion may also be offered. | Implement a real backend purge/anonymization pipeline and label temporary deactivation separately from deletion. |
| **OAuth / Sign in with Apple token revocation** | **Strict Apple blocker:** Apps offering **Sign in with Apple** MUST call the Sign in with Apple REST API to **revoke user tokens** upon account deletion. | Unlink OAuth sessions and invalidate associated refresh/access tokens. | Integrate `appleid.apple.com/auth/revoke` directly into the backend deletion state machine and log completion. |
| **Active subscriptions** | Warn users if they hold active auto-renewableIAP subscriptions and explain how to cancel renewal in Apple system settings. | Clearly explain billing/entitlement impact when an account with active subscriptions is deleted. | Check subscription status before final confirmation and display platform-specific cancellation instructions. |
| **Verification friction** | Reasonable confirmation (e.g., OTP or re-authentication) is allowed, but **artificial barriers** (mandatory phone calls to customer service, mailed forms) are rejected. | Verification must be reasonable and must not obstruct users from completing deletion. | Use automated re-authentication matching the user's sign-in method (OTP / OAuth). |
| **Legal retention exceptions** | Disclose any statutory retention (tax, regulated financial records, fraud prevention) transparently. | Explicitly disclose retained data categories, legal/security basis, and retention periods to users. | Align pre-deletion UI disclosures with privacy-policy retention schedules. |

## 2. Pre-Submission Dual-Store Verification Checklist

- [ ] Walk through end-to-end in-app deletion on both iOS and Android builds (ensure review demo credentials either reset cleanly or provide reviewer notes so reviewers do not lock themselves out mid-review).
- [ ] Open the Play Console external web deletion URL in an incognito browser to confirm global reachability without login walls blocking initial access.
- [ ] Confirm server logs show successful Sign in with Apple token revocation when deleting an Apple-linked account.
- [ ] Confirm Data Safety deletion checkboxes in Play Console match live app behavior.

## 3. Related Topics & Primary Sources

- **Platform deep dives:** [Apple Account Deletion](../../apple-app-store/privacy/account-deletion.en-US.md) · [Google Play Account Deletion](../../google-play/account-deletion/account-deletion.en-US.md)
- **Official sources:** [Apple Guideline 5.1.1(v) Reference](https://developer.apple.com/help/app-review/guideline-reference/5-1-1-account-deletion/) · [Google Play Account Deletion Requirements](https://support.google.com/googleplay/android-developer/answer/13327111?hl=en)
