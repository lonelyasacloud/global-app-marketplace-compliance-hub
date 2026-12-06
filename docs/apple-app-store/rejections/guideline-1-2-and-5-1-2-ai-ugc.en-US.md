---
id: apple.rejections.ai-and-ugc-moderation
platform: apple
language: en-US
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [app-review, rejection, guideline-1-2, guideline-5-1-2, ai, ugc, privacy]
source_url: https://developer.apple.com/app-store/review/guidelines/#safety
coverage_status: detailed-summary
risk: high
owner: platform-apple
---

# Guideline 1.2 and 5.1.2(i): UGC, AIGC Moderation, and Third-Party AI Sharing

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](guideline-1-2-and-5-1-2-ai-ugc.zh-CN.md) · 📍 **Navigate:** [Apple App Store Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `operational` (Official operational guidance) · **Status:** `current` · **Checked:** `2026-12-06` · **Review due:** `2027-03-06` · **Official source:** [Primary Source](https://developer.apple.com/app-store/review/guidelines/#safety)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

> [!CAUTION]
> AI output is still a product output. Filtering, reporting, blocking, removal, and sharing consent cannot be delegated to a vendor's default behavior merely because a model generated the content.

## The four pillars of Guideline 1.2

For user-generated content or generative-AI output, prepare four controls that can be verified in the app:

1. Users see and accept an EULA/Terms before posting, including prohibited content and consequences.
2. Automated filtering screens posts, images, audio, video, prompts, and model output for objectionable material.
3. Every individual UGC item or AI output has an in-app report path that sends object, reason, and time to the backend.
4. Users can block other users; the developer can remove abusive content and provides reachable contact information.

An email address on a website, account-level reporting only, or “we manually review everything” does not demonstrate the four pillars.

## AI-specific product controls

Model output can vary, be prompt-injected, and be copied into public spaces. Every output needs a visible report/feedback action rather than a single Settings switch.

Filtering should cover input, output, image/audio attachments, public sharing, and search indexing. High-risk categories need escalation, human review, rate limits, and audit records.

Blocking, removal, appeals, and false-positive recovery need a state machine; deleting a client cache is not enough.

## Guideline 5.1.2(i): third-party AI data sharing

If personal data is sent to OpenAI, Anthropic, Gemini, or another third-party AI/LLM service, explain before first use:

- Which fields are sent, including prompts, attachments, account identifiers, location, or diagnostics.
- Which provider receives them, for what feature, and whether training or human review is involved.
- How long data is retained, how it is deleted, and which regions or subprocessors can access it.
- How the user can refuse, withdraw consent, or continue with a feature that does not require the sharing.

Privacy-policy text alone is not a substitute for explicit permission before transmission. The permission dialog, consent copy, and actual API payload must agree.

### Consent-modal gate

- [ ] It appears before the first AI use rather than being pre-checked after registration.
- [ ] “Continue” is a clear affirmative action; refusal is not disguised as a close icon.
- [ ] Copy names the data categories, provider, and purpose.
- [ ] The user can review, withdraw, or change the choice in Settings.
- [ ] The server refuses to send personal data while consent is absent.
- [ ] Consent copy, time, region, and policy version are versioned.

## Age rating and child safety

AI chat, open web access, public UGC, and stranger interaction affect age-rating and target-audience decisions.

Re-answer the [age-rating](../age-ratings/age-ratings.en-US.md) questions against real prompts, output, reports, direct messages, search, and ads rather than retaining a generic “utility” answer.

For child or young-user experiences, also review [Children and UGC safety](../safety/children-and-ugc.en-US.md), including age gates, parental controls, child data, and regional reporting.

## End-to-end architecture checklist

| Control | Minimum implementation | Review evidence |
| --- | --- | --- |
| Terms | Accept Terms before first post/generation | Versioned terms, time, and account state |
| Filtering | Classify, block, or downgrade input and output | Rule version, samples, human escalation |
| Reporting | Report every message/post/output | UI recording, event schema, handling SLA |
| Blocking | User-level block and content hiding | A/B account test and post-delete state |
| Removal | Developer can remove abusive content and linked data | Backend audit and appeal record |
| Sharing | Name provider and fields; obtain consent before send | Consent log, API payload, withdrawal test |
| Children | Adapt age, content, ads, and interaction | Questionnaire, rule matrix, region differences |

## Appeal evidence and privacy boundary

Moderation logs can record object ID, rule version, action, actor, and time, but never put real prompts, child content, customer names, or private model responses in this public repository.

Provide an auditable appeal path for false positives. For severe illegal content, have an escalation process to trained teams and applicable regional reporting channels.

See the [cross-platform AIGC/UGC matrix](../../shared/ai-and-ugc/aigc-and-ugc-moderation-matrix.en-US.md) to compare controls; it does not replace either platform's policy.

## Submission gate

- [ ] Terms, filtering, reporting, blocking/removal, and contact information are in the app.
- [ ] Every AI output and UGC item has a report action.
- [ ] Explicit consent appears before third-party AI transmission and refusal works.
- [ ] The actual API payload agrees with consent copy and the privacy policy.
- [ ] Age rating, child safety, and ad settings reflect the actual experience.
- [ ] Appeal, audit, and regional escalation flows have been exercised.

Official sources: [Guideline 1.2](https://developer.apple.com/app-store/review/guidelines/#safety) and [Guideline 5.1.2](https://developer.apple.com/app-store/review/guidelines/#data-collection-and-storage).
