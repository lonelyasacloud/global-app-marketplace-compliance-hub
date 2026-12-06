---
id: operations.templates.ai-consent-ugc-and-deletion
platform: operations
language: en-US
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [templates, ai-consent, guideline-5-1-2, ugc, account-deletion, modals]
source_url: https://developer.apple.com/app-store/review/guidelines/#data-collection-and-storage
coverage_status: detailed-summary
risk: high
owner: privacy
---

# AI Data-Sharing Consent, UGC & Account Deletion Copy Templates

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](ai-consent-ugc-and-account-deletion-copy.zh-CN.md) · 📍 **Navigate:** [Docs Index](../../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `operational` (Official operational guidance) · **Status:** `current` · **Checked:** `2026-12-06` · **Review due:** `2027-03-06` · **Official source:** [Primary Source](https://developer.apple.com/app-store/review/guidelines/#data-collection-and-storage)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

## Product state machine and gates

```text
AI_FEATURE_REQUESTED
  -> PROVIDER_CONSENT_REQUIRED
  -> [Cancel] -> AI_REQUEST_BLOCKED
  -> [Agree & Continue] -> PROVIDER_CONSENT_RECORDED -> FIRST_API_REQUEST

Switching or adding <Named AI Provider> returns to PROVIDER_CONSENT_REQUIRED.
No prompt, image, context, or metadata may reach a third-party provider before consent.
```

## Template 1: Guideline 5.1.2(i) third-party AI data-sharing consent modal

```text
标题：允许 <Named AI Provider, e.g., OpenAI API> 处理你的内容？

当你使用 <AI 功能名称> 时，<App Name> 会把以下数据发送给 <Named AI Provider, e.g., OpenAI API>：
- <user prompts>
- <uploaded images>
- <conversation context>

用途：这些数据仅用于 <具体功能目的>。供应商会按 <Provider Privacy Terms URL> 处理数据；保存期限为 <RETENTION_DAYS> 天，且 <明确是否用于训练以及如何禁用训练>。

你可以稍后在 <Settings > Privacy > AI Data Sharing> 中关闭该功能。关闭后，<AI 功能名称> 将不可用，但其他核心功能不受影响。

按钮：取消 / 同意并继续
```

```text
English UI copy

Allow <Named AI Provider, e.g., OpenAI API> to process your content?

When you use <AI Feature Name>, <App Name> sends these data fields to <Named AI Provider, e.g., OpenAI API>:
- <user prompts>
- <uploaded images>
- <conversation context>

Purpose: The provider uses this data only for <specific feature purpose>. See <PROVIDER_PRIVACY_TERMS_URL>. Data is retained for <RETENTION_DAYS> days, and <state exactly whether it is used for training and how training is disabled>.

You can turn this off later at <Settings > Privacy > AI Data Sharing>. If disabled, <AI Feature Name> will be unavailable while other core features remain available.

Buttons: Cancel / Agree & Continue
```

Record consent and send the first API request only after the user taps Agree & Continue. Show the gate again when the provider or data categories change.

## Template 2: UGC / AIGC first-use terms and per-output reporting

```text
Community and AI Safety Terms

You can publish content and use AI to generate <content type>. Do not publish Sexual/Explicit, Hate/Harassment, Self-Harm, Violence/Illegal, Spam/Impersonation, or other unsafe content. AI output can be inaccurate; independently verify it before taking an important action.

By publishing, you agree to <COMMUNITY_TERMS_URL> and understand that content may be reviewed by <moderation team or provider>. After a report, our target is an initial safety action within 24 hours; complex cases may take longer.

Buttons: Read Community Rules / Agree & Continue / Not now
```

```text
Report reason

Choose one:
- Sexual/Explicit
- Hate/Harassment
- Self-Harm
- Violence/Illegal
- Harmful/Inaccurate AI Output
- Spam/Impersonation

Actions: Report / Block User / Hide Content / Cancel
Confirmation toast: This content is hidden. You will no longer see content from <User or Content Identifier>. We target an initial safety action within 24 hours.
```

After a report, immediately show the Block User / Hide Content result. Do not collect reports without an available blocking, hiding, or status follow-up control.

## Template 3: Dual-store account deletion confirmation

```text
Delete your <App Name> account permanently?

The following will be permanently deleted: <profile, user-generated content, saved settings, and account identifiers>.
The following must be retained by law or for a legitimate business purpose: <tax invoices, transaction records, fraud-prevention logs> for <RETENTION_DAYS> days, then deleted or anonymized. Retained records are not used for ongoing product features.

Cooldown: You have <0 / 7 / 30> days to cancel the request. After the cooldown, deletion cannot be undone.

Important subscription warning: Deleting your app account does not cancel an auto-renewing Apple App Store or Google Play subscription. Tap Manage Subscriptions and cancel it in the relevant store; account deletion cannot stop store billing.

If you use Sign in with Apple, we will revoke the related tokens through Apple's REST API after the deletion request is submitted. Store subscription status and account deletion progress are shown separately.

Buttons: Manage Subscriptions / Continue Deletion / Cancel
```

```text
中文订阅警告

删除 <App Name> 账号不会自动取消 Apple App Store 或 Google Play 的自动续费订阅。请点击“管理订阅”，在对应商店取消订阅后再继续；删除账号不能停止商店扣款。

删除结果：<立即删除或在 <RETENTION_DAYS> 天后执行>；依法保留的数据：<数据和原因>。提交删除后，Sign in with Apple 令牌会通过 Apple REST API 撤销。

按钮：管理订阅 / 继续删除 / 取消
```

## Template 4: Google Play external account and partial-data deletion page

The public page must be reachable without installing the app. Show the app name, developer name, verification method, full and partial deletion options, and deletion/retention periods.

```markdown
# <App Name> — Account and Data Deletion

Developer: <Developer or Organization Name>
App package: <com.example.app>
Last updated: <YYYY-MM-DD>

## Verify your request

Enter the email address associated with your account and the one-time code sent to that address. We do not ask for your store password. Verification endpoint: <VERIFICATION_METHOD_DESCRIPTION>.

## Choose a deletion option

### Delete the account and associated data
We will delete <profile, user content, saved settings, and account identifiers> within <DELETION_SLA_DAYS> days. Active store subscriptions must be cancelled in Apple App Store or Google Play separately.

### Delete selected data and keep the account
Choose <data categories>. The account remains active, and we will delete the selected categories within <PARTIAL_DELETION_SLA_DAYS> days.

## Data handling after a request

| Data category | Action | Retention and reason |
| --- | --- | --- |
| <Profile and account identifiers> | Deleted | Within <DELETION_SLA_DAYS> days |
| <User-generated content> | Deleted or detached | Within <CONTENT_DELETION_DAYS> days |
| <Tax or transaction invoices> | Retained | <RETENTION_DAYS> days for legal accounting |
| <Fraud-prevention records> | Restricted and retained | <RETENTION_DAYS> days for security |

Submit request: <PUBLIC_DELETION_REQUEST_URL>
Support: <PUBLIC_SUPPORT_EMAIL>
```

## ❌ Instant-Rejection Anti-Patterns / 高频踩坑反例

```text
WRONG: "We may share your data with AI partners" in a Privacy Policy, with no provider, fields, purpose, or consent button.
WRONG: Sending the first prompt or image before the user taps Agree & Continue.
WRONG: A report menu with no Sexual/Explicit, Hate/Harassment, Self-Harm, Violence/Illegal, harmful AI, or spam categories.
WRONG: "Delete account" without saying that Apple or Google subscriptions continue billing.
WRONG: An external deletion page that requires an app install or hides retained tax records.

REPLACE WITH: Named providers, exact fields, a pre-request consent gate, actionable moderation controls, and separate subscription/deletion states.
```
