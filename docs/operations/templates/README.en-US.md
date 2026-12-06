---
id: navigation.operations-templates
platform: operations
language: en-US
authority: editorial
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [operations, templates, review-notes, appeals, prominent-disclosure, ai-consent, account-deletion]
coverage_status: editorial-index
risk: high
owner: release
---

# Copy-Paste Submission, Appeal & In-App Compliance UI Template Library

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](README.zh-CN.md) · 📍 **Navigate:** [Docs Index](../../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

> [!IMPORTANT]
> Every copy-pasteable template below is inside a fenced code block so GitHub exposes its one-click **Copy** action. Replace every `<...>` slot with truthful, reviewable facts from the shipped build before submitting. Fabricated credentials, permissions, data flows, or declarations violate developer agreements and can create a new enforcement issue.

## Route by Scenario

| Scenario | English template pack | 简体中文 |
| --- | --- | --- |
| Review notes, app access, hardware demo video, and IAP navigation | [Review Notes & Demo Pack](review-notes-and-demo-pack.en-US.md) | [简体中文](review-notes-and-demo-pack.zh-CN.md) |
| Resolution Center replies, Play resubmission, and formal appeals | [Rejection Reply & Appeal Templates](rejection-reply-and-appeal-templates.en-US.md) | [简体中文](rejection-reply-and-appeal-templates.zh-CN.md) |
| Google Play Prominent Disclosure and iOS permission copy | [Prominent Disclosure & Permission Modals](prominent-disclosure-and-permission-modals.en-US.md) | [简体中文](prominent-disclosure-and-permission-modals.zh-CN.md) |
| AI data-sharing consent, UGC, account deletion, and external deletion page | [AI Consent, UGC & Account Deletion Copy](ai-consent-ugc-and-account-deletion-copy.en-US.md) | [简体中文](ai-consent-ugc-and-account-deletion-copy.zh-CN.md) |

## Placeholder & Sanitization Checklist

- [ ] Replace `<App Name>`, `<com.example.app>`, `<Demo Username>`, and other slots with truthful, reviewable app facts.
- [ ] Use synthetic examples such as `reviewer-demo@example.invalid` and `<STATIC_DEMO_PASSWORD_NO_OTP>`; never place real accounts, passwords, ticket IDs, private URLs, or internal correspondence in the public repository.
- [ ] Keep only permissions, entry points, providers, fields, and retention periods that exist in the current build; delete inapplicable examples instead of leaving placeholder claims.
- [ ] Review submission notes, screenshots, video URLs, and UI copy against [SECURITY.md](../../../SECURITY.md).
- [ ] Confirm that the English reviewer text matches the shipped behavior, adding localized context only where it helps the review queue.

## Suggested Workflow

1. Copy the structure from the relevant pack and fill it with facts and evidence.
2. Replace every `<...>` slot, then compare each statement with the current build, Console form, and physical-device behavior.
3. Remove examples, exemptions, and platform notes that do not apply to this app.
4. Re-open every official source before submission and confirm that the policy, deadline, and form names are current.
