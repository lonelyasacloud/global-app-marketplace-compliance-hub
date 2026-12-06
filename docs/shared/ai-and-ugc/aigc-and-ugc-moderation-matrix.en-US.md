---
id: shared.ai-ugc.moderation-matrix
platform: shared
language: en-US
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [shared, ai, aigc, ugc, moderation, child-safety, privacy]
source_url: https://developer.apple.com/app-store/review/guidelines/#safety
source_url_google: https://support.google.com/googleplay/android-developer/answer/13837418?hl=en
coverage_status: comparison-matrix
risk: high
owner: trust-safety
---

# AIGC and UGC Moderation Risk Matrix

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](aigc-and-ugc-moderation-matrix.zh-CN.md) · 📍 **Navigate:** [Shared Controls](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `operational` (Official operational guidance) · **Status:** `current` · **Checked:** `2026-12-06` · **Review due:** `2027-03-06` · **Official source:** [Primary Source](https://developer.apple.com/app-store/review/guidelines/#safety)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

> [!IMPORTANT]
> AI output and user posts are product-content surfaces. Assess Apple's 1.2/5.1.2(i) and Google Play UGC, AI-generated-content, user-data, and child-safety requirements separately, then use this matrix for architecture review.

## Ten-dimension Apple ↔ Google Play crosswalk

| Dimension | Apple focus | Google Play focus | Shared deliverable |
| --- | --- | --- | --- |
| 1. Terms/EULA | Accept before posting/generation; state prohibited content and consequences | UGC terms, user-data, and content-policy disclosure | Versioned Terms and consent log |
| 2. Pre-generation filtering | Prompt, upload, and public-entry controls | AI-generated content and user-data risk control | Classifier, block rules, degradation |
| 3. Post-generation filtering | Review output, posts, media, and search index | Review UGC, AI output, and ad content | Automation plus human escalation |
| 4. Item reporting | In-app report for every output/post | Report every UGC/AI item | Object ID, reason, state, SLA |
| 5. User blocking | Block users, remove abuse, provide developer contact | User safety, reports, bans, and child protection | Blocking state machine and notice |
| 6. Third-party AI consent | 5.1.2(i): provider, fields, purpose, and explicit permission before send | User Data, Prominent Disclosure, sensitive data, and sharing | Consent log, payload, withdrawal |
| 7. Red teaming | Demonstrate durable model/community controls | Demonstrate misuse and bypass tests | Test set, rule version, remediation |
| 8. CSAM/child safety | Zero tolerance, age controls, regional escalation | Child safety policy, reporting, age-appropriate experience | Escalation, retention, reporting matrix |
| 9. Age rating/IARC | AI chat, open UGC, and interaction affect rating | Rating, target audience, Families/child questionnaire | Versioned rating answers |
| 10. Clone/deepfake/impersonation | Safety, privacy, IP, and review integrity | Impersonation, misleading AI content, abuse | Labels, limits, appeal route |

## Minimum product architecture

### Controls on every message

Show a report action on every AI message bubble, UGC post, comment, image, or audio detail view. Do not hide it only in global Settings.

At minimum, a report carries object ID, user reason, language/region, time, and moderation state; the server handles deduplication and rate limits.

### Shared consent before first AI use

Before sending personal data, prompts, or attachments to a third-party model for the first time, name the data categories, provider, purpose, retention, and refusal path.

A privacy-policy link can add detail but cannot replace explicit permission. The server should not send personal data while consent is absent.

### Server-side moderation audit log

Record object, rule version, model version, classifier result, action, human reviewer, time, and appeal result.

Do not put logs in the public repository. Real prompts, child content, customer names, and private model responses belong in a least-privilege controlled system.

## Filtering and enforcement state machine

```text
Input/upload
  ↓ pre-classification → allow / degrade / block
Model or user post
  ↓ post-classification → visible / rate-limit / hide / escalate
Report
  ↓ deduplicate and freeze evidence → action / remove / ban / appeal
Review
  ↓ rule or model update → regression test and audit
```

Do not rely only on a vendor's default safety filter. Define stronger product actions for public content, child risk, deepfakes, hate, sexual content, personal-data exposure, and self-harm.

## Children and regional differences

Evaluate target audience, age gate, parental controls, ads, direct messages, search, and open-web behavior in one matrix.

When minors may use the AI or UGC experience, review [Apple children and UGC safety](../../apple-app-store/safety/children-and-ugc.en-US.md), [Google Play AI-generated content](../../google-play/ai-generated-content/ai-generated-content.en-US.md), and [age-restricted child safety](../../google-play/age-restricted-child-safety/age-restricted-child-safety.en-US.md) separately.

Regional laws, reporting channels, and retention periods can differ. A regional configuration must not remove reporting or blocking for other users.

## Pre-release AI/UGC checklist

- [ ] Terms/EULA is shown and accepted before posting or generation.
- [ ] Input, output, attachments, public sharing, and search have filtering.
- [ ] Every message bubble, post, and AI output has a report action.
- [ ] Users can block; the developer can remove, ban, and contact users.
- [ ] Explicit consent exists before third-party AI transmission; refusal and withdrawal are testable.
- [ ] Server audit logs support moderation, appeals, and regression tests.
- [ ] Age rating, child safety, advertising, and regional reporting match the real feature.
- [ ] Deepfake, impersonation, and clone features have labels, limits, and appeals.

## Evidence bundle template

```text
Feature surface: <chat / post / image / audio / search>
Providers and data fields: <sanitized inventory>
Pre/post controls: <rules, model versions, fallback>
Report/block/delete flow: <states and SLA>
Consent version and withdrawal: <version, time, region>
Child-safety and regional escalation: <owner and channel>
Next review: <date>
```

Official sources: [Apple Safety](https://developer.apple.com/app-store/review/guidelines/#safety), [Apple Data Collection and Storage](https://developer.apple.com/app-store/review/guidelines/#data-collection-and-storage), and [Google Play AI-generated content](https://support.google.com/googleplay/android-developer/answer/13837418?hl=en).
