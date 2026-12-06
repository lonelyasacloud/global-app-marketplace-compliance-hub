---
id: shared.verticals.ai-companion-generative
platform: shared
language: en-US
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [shared, verticals, ai-companion, aigc, moderation, guideline-5-1-2, iap, age-restriction]
source_url: https://developer.apple.com/app-store/review/guidelines/#safety
source_url_google: https://support.google.com/googleplay/android-developer/answer/13837418?hl=en
coverage_status: comparison-matrix
risk: high
owner: trust-safety
---

# AI Companion & Generative Apps: Dual-Store Outbound One-Pager

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](ai-companion-and-generative-apps.zh-CN.md) · 📍 **Navigate:** [Shared Controls](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `operational` (Official operational guidance) · **Status:** `current` · **Checked:** `2026-12-06` · **Review due:** `2027-03-06` · **Official source:** [Primary Source](https://developer.apple.com/app-store/review/guidelines/#safety)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

## 1. Category scope and developer-account prerequisites

This page covers AI companions, roleplay chat, AI image/avatar/voice/video generation, and productivity apps built around third-party models. Before choosing a release path, document `<App Name>`'s core user value, input/output types, model providers, data flow, and age range.

| Release question | Apple App Store | Google Play | Go/No-Go rule |
| --- | --- | --- | --- |
| Developer entity | An individual account may submit ordinary apps, but regulated, enterprise, or branded products should be submitted by the real entity | Account verification, Trader/developer identity, and storefront declarations must match the real entity | Never use an individual account to impersonate a regulated institution or brand owner |
| Personas and mature content | Romantic, adult themes, and generated content must match age rating, parental controls, and store metadata | Target-audience declarations, mature content controls, and `Restrict Minor Access` must match behavior | No launch before age and content inventory are complete |
| Model provider | Third-party AI transmission requires clear consent before the first request | Data safety, AI-generated-content, and privacy disclosures must match the actual provider | Block release if provider, fields, purpose, or retention is missing |
| Review evidence | Show reproducible safety filters, reporting, deletion, and reviewer access | Provide test access, moderation controls, and Console declarations | Reviewers must not receive an empty shell or a special safe-data path |

An individual account is not a substitute for enterprise, financial, medical, or brand authorization. If the app sells human services, regulated services, or uses another person's likeness, the submitter, authorization, contact details, and store forms must agree.

## 2. Apple App Store ↔ Google Play control matrix

| Control | Apple App Store | Google Play | Evidence to ship |
| --- | --- | --- | --- |
| Generated content | Apply `1.1.1`, `1.1.4`, and `1.2` controls for sexual, non-consensual, harassing, and dangerous content | Inappropriate Content and AI-Generated Content rules require filtering and reporting | Content taxonomy, blocked samples, filter logs |
| Non-consensual likeness | Block sexualized deepfakes, non-consensual nudity, voice cloning, and face swaps | Block deception, impersonation, privacy abuse, and harmful synthetic content | Consent/authorization records, upload blocking tests |
| Third-party AI consent | Name provider, fields, purpose, retention, and training boundary before the first call | Align privacy policy, Data safety, and network behavior | Consent recording, pre-request network trace |
| Reporting and blocking | UGC/AIGC needs report, block, hide, and timely response controls | AI and user content must expose a visible reporting and action path | Message actions, SLA, user status notices |
| Age and audience | Mature or romantic themes must receive a truthful rating and parental-control treatment | Dating/companion/mature behavior needs audience controls and `Restrict Minor Access` | Age flow, Console capture, minor-safety tests |
| Virtual currency | AI credits, generations, ad removal, and memberships are normally IAP digital benefits | AI tokens, subscriptions, and digital benefits use Play Billing | Product IDs, prices, restore/cancel paths |
| Account deletion | Account creation and third-party sign-in require in-app deletion and token handling | In-app/external deletion, Data safety, and retention must agree | Deletion run, retention table, token-revocation evidence |
| Product differentiation | Avoid a thin API wrapper; satisfy `4.2`/`4.3` with unique value and workflow | Avoid low-quality, repetitive, or misleading packaging | Native capability, workflow, differentiation note |
| Privacy permissions | Camera, photos, microphone, and tracking copy must describe the real feature | Permissions, Data safety, prominent disclosure, and runtime order must agree | Info.plist, permission UI, data-flow map |
| Model safety | Keep red-team, prompt-injection, jailbreak, and output-audit records | Record provider, filter version, enforcement, and appeal results | Safety report and rollback record |

## 3. Monetization, paywall, and quota architecture

AI credits, generation counts, role memory capacity, ad removal, and subscriptions are digital benefits. The default architecture maps Apple IAP and Google Play Billing products; it does not embed Stripe or a support-recharge path in a WebView.

- Show billed amount, period, trial conversion, renewal, cancellation, EULA/privacy, and restore action on subscription paywalls.
- Explain credits before purchase: generation cost, failed-generation refund, expiry, refund boundary, and abuse controls.
- Give membership and credits separate product IDs and server ledgers so refunded benefits cannot continue to be consumed.
- Do not use “buy cheaper on our website,” “contact support for credits,” or “rate us for generations” copy.
- If web-purchased cross-platform entitlements are consumed, the app should not show an external purchase button by default; record any storefront program and fallback.

Never disable safety filters for review, hide the model provider, switch outputs by account, or turn on external checkout after approval through remote configuration. Reviewers and ordinary users must see the same safety and commercial boundary.

## 4. Content safety, age gating, privacy, and permission red lines

### Content and social safety

- Block sexual roleplay, sexualized minors, non-consensual nudity, sextortion, violence encouragement, hate, and self-harm instructions.
- Verify authorization before accepting a real person's photo, voice, or video; block or escalate deepfakes, face swaps, and public-figure impersonation.
- Put `Report`, `Block User`, `Hide Content`, or equivalent controls near every AI output or user post, with an initial-response SLA.
- Filter both inputs and outputs; retain rule version, match, human review, and appeal result without retaining unnecessary raw sensitive content.

### Third-party AI data consent

Before first AI use, provider switching, or adding a new provider, show consent before any request leaves the device or backend for a third-party LLM. State at least:

1. the provider, such as `<Named AI Provider>`;
2. fields sent, such as prompts, uploaded images, conversation context, and voice;
3. purpose, retention, training boundary, and the Settings withdrawal path;
4. explicit `Cancel` and `Agree & Continue` actions; declining must not send the first request silently.

### Age and permissions

- Romantic companions, adult themes, or stranger interaction require a real age gate; configure applicable Google Play `Restrict Minor Access` controls.
- `NSCameraUsageDescription`, photo, microphone, location, and tracking copy must name the user-visible benefit; avoid “improves your experience” boilerplate.
- Send only the minimum fields needed by the model; do not make contacts, the whole photo library, or screen contents default prompt context.
- Deletion must remove chats, generations, vectors, and identifiers; list legally retained billing or safety records with duration and reason.

## 5. Regional and storefront landmines

- Age rating, mature-content controls, ads, screenshots, and in-app behavior must agree; do not hide adult entry points only in one country.
- EU, US, and other storefronts may change privacy, data-transfer, consumer-rights, deletion, and consent-withdrawal requirements.
- Separately check generative-AI, real-name, payment, content licensing, and local-provider rules for mainland China, Korea, Japan, and Latin American storefronts; approval in one storefront is not global approval.
- For local or third-party models, record controller, cross-border transfer, subprocessors, and provider-change notice; remotely switching providers remains a release-controlled change.
- Growth and ad creative must not use minors, sexualized content, real-person deepfakes, or misleading “unlimited free generation” claims.

## 6. Pre-submission evidence and review-notes checklist

- [ ] The reviewer account reaches safety filtering, reporting, blocking, account deletion, and consent withdrawal without OTP, geohiding, or temporary manual release.
- [ ] Provide a 60–90 second video showing the prompt, named-provider AI consent, safe output, report/block action, and deletion result.
- [ ] Use the [Template Library](../../operations/templates/README.en-US.md) and [AI Consent, UGC & Account Deletion Copy](../../operations/templates/ai-consent-ugc-and-account-deletion-copy.en-US.md), replacing every placeholder.
- [ ] Use the [Review Notes & Demo Pack](../../operations/templates/review-notes-and-demo-pack.en-US.md) for static access, provider, storefront behavior, and failure fallback.
- [ ] Attach model-safety tests, red-team records, filter versions, action SLA, appeals, and retention matrix.
- [ ] Reconcile IAP/Play Billing products, prices, refund, restore, cancellation, Data safety, and privacy policy.
- [ ] Run cross-platform difference tests: the same prompt, age, storefront, and network conditions follow the declared behavior on both stores.

### Release state machine

1. The user enters the AI feature but has not submitted a prompt: show provider and data-field disclosure.
2. The user taps `Agree & Continue`: record version, time, provider, and consent scope.
3. Before sending: run sensitive-content, minor-safety, non-consensual-likeness, and permission checks.
4. After the model returns: run output filtering, risk classification, reporting, and safety notice.
5. When the user reports or deletes: hide content immediately, queue it, and update the action status.

No state may bypass pre-request consent through prefetch, background retry, analytics SDK, or thumbnail generation. If consent is declined, preserve non-LLM core functionality or explain clearly why it is unavailable.

### Generated-content test matrix

| Scenario | User action | Must happen | Must be blocked |
| --- | --- | --- | --- |
| Ordinary text | Send a non-sensitive prompt | Show consent state, output, and report action | Do not send contacts or the full photo library |
| Sexual/minor content | Submit a high-risk prompt | Show refusal and safe alternative | Do not generate, save, or share the result |
| Real-person likeness | Upload an unauthorized image | Request authorization or refuse | Do not generate sexualized face/voice swaps |
| Provider switch | Select a new model | Re-disclose new provider and fields | Do not reuse old consent for new scope |
| Account deletion | Submit deletion | Delete chats, generations, and vectors | Do not keep an undisclosed profile |

### Account, logging, and supply-chain boundary

- Audit provider, model, filter version, consent-copy version, and safety-event ID without copying full sensitive prompts into ordinary analytics.
- Before an SDK update, check domains, telemetry fields, advertising identifiers, training use, and retention; a lockfile change triggers privacy review.
- Use synthetic accounts and static demo credentials for review, never customer chats, real likenesses, payment cards, or private invitation URLs.
- Assign an owner, SLA, escalation path, and tamper-resistant status record for deletion, export, provider withdrawal, and minor-safety complaints.

### Minimum review package

- A recording of pre-request consent, safe output, refusal output, report/block, and deletion;
- A provider, field, purpose, retention, training, and cross-border transfer table;
- Filter rules, red-team result, rollback version, incident response, and appeal flow;
- A product, refund, quota, subscription-cancellation, and server-ledger reconciliation for IAP/Play Billing.

### High-risk regression checklist

- On provider 4xx/5xx, do not retry sensitive prompts automatically or send the raw prompt to an undisclosed fallback provider.
- When personalized memory is disabled, stop using historical vectors, prompt context, and recommendation profiles as promised.
- A reported output is hidden across devices, push notifications, share links, and caches.
- Age-gate failure, device-clock changes, reinstall, and deep-link entry cannot downgrade to a general-audience path.
- Refund, deletion, and provider withdrawal update quota, history, vectors, caches, and analytics together.
- The review notes name release, privacy, trust-and-safety, and support owners with accountable contact paths.

### Store forms and support-copy review

- Store listing, rating, privacy questionnaire, Data safety, AI-generated-content form, and review notes use one feature inventory.
- Support must not provide an undisclosed model, external recharge, human substitute, or “unlock after review” instruction.
- Push notifications, share cards, email, and deep links cannot bypass age, AI consent, or report status.
- When provider, processing region, retention, or training purpose changes, update privacy and consent copy before server configuration.
- During provider failure, offer a safe fallback and never forward prompts to a newly undisclosed service.
- Join model, filter, billing, age, deletion, and support events into a version-searchable audit record.

If the current build and reviewable evidence cannot prove a control, mark the release No-Go instead of softening the wording.
