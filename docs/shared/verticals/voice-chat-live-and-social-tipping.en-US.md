---
id: shared.verticals.live-social-tipping
platform: shared
language: en-US
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [shared, verticals, live-streaming, voice-chat, dating, tipping, child-safety, loot-box]
source_url: https://support.google.com/googleplay/android-developer/answer/16302250?hl=en
source_url_en: https://developer.apple.com/app-store/review/guidelines/#safety
coverage_status: comparison-matrix
risk: high
owner: trust-safety
---

# Voice Chat, Live Social, and Tipping Apps: Dual-Store Outbound One-Pager

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](voice-chat-live-and-social-tipping.zh-CN.md) · 📍 **Navigate:** [Shared Controls](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `operational` (Official operational guidance) · **Status:** `current` · **Checked:** `2026-12-06` · **Review due:** `2027-03-06` · **Official source:** [Primary Source](https://support.google.com/googleplay/android-developer/answer/16302250?hl=en) · [English Official](https://developer.apple.com/app-store/review/guidelines/#safety)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

## 1. Category scope and developer-account prerequisites

This page covers multi-guest voice rooms, live video, random stranger matching, dating, social tipping, and virtual gifts. Confirm the service entity, host rules, target age, moderation shifts, payment entity, and cash-out boundary before release.

| Prerequisite | Apple App Store | Google Play | Go/No-Go |
| --- | --- | --- | --- |
| Social category | `1.2` requires UGC filtering, reporting, blocking, and ongoing response; clone-like dating/chat products face `4.3(b)` risk | Social, Dating, Anonymous/Random Chat require content and child-safety declarations | No real-time action capability means No-Go |
| Submitter | Account, brand, host contracts, and payment entity must agree | Trader, developer verification, and child-safety contact details must be accurate | Do not hide the commercial entity in an individual account |
| Age control | Rating, adult themes, room labels, and behavior must agree | `Age-Restricted Content`, 18+, and `Restrict Minor Access` must match behavior | A bypassable minor gate means No-Go |
| Hosts/moderators | Document content rules, training, bans, and appeals | Console declaration, reporting, and records must be auditable | Community self-policing alone is insufficient |

Google Play Dating, Social, random-stranger, and anonymous-chat paths require review of `Age-Restricted Content` (`answer/16302250`) and the applicable `Child Safety Standards` Console declaration. Complete each platform's forms separately.

## 2. Apple App Store ↔ Google Play control matrix

| Control | Apple App Store | Google Play | Evidence |
| --- | --- | --- | --- |
| Live rooms | Real-time audio/video moderation, reporting, blocking, room shutdown, and escalation SLA | Live and social UGC require usable reporting and action paths | Room logs, SLA, shutdown demo |
| Dating/random matching | `4.3(b)` risk for repetitive, low-value, clone-like social products | `Age-Restricted Content` and child-safety requirements are stricter | Product value, matching safety tests |
| Age limits | Rating and mature labels cover rooms, DMs, and gifts | Set 18+, `Restrict Minor Access`, and target audience correctly | Console capture, bypass tests |
| Child safety | Record minor-risk assessment, reporting, escalation, and protection contact | Social/Dating `Child Safety Standards` declaration where applicable | Policy, training, incident reports |
| Virtual gifts | Coins, diamonds, VIP, and badges are normally IAP digital goods | Gifts, coins, and VIP use Play Billing | Product IDs, purchase/refund logs |
| Loot boxes | Show item probabilities before purchase; do not hide results in lucky language | Disclose randomized outcomes and real value before purchase | Odds page, pre-purchase video |
| Cash-out | Do not turn gifts into casino, wagering, or unlicensed cash games | Real-Money Gambling and payments rules add restrictions | Cash-flow map, region flags |
| Microphone/camera | Foreground purpose, truthful copy, and user control | Foreground service type, runtime permission, and Data safety agree | Permission UI, service status |
| DMs/UGC | Reporting, blocking, deletion, and queue status cannot be buried | User reports and bans must be traceable | End-to-end case record |
| Review access | Static account, test room, host, and violation sample must be reproducible | Test track can reach live room and report controls | Review notes, demo video |

## 3. Monetization, paywall, and gift architecture

- Coins/diamonds, gifts, VIP rooms, badges, queue priority, and matching privileges are digital benefits and normally use IAP and Play Billing.
- Before purchase, show coin price, gift value, refund scope, balance change, recipient, and the fact that the item does not represent cash.
- Subscription paywalls show billed amount, period, trial conversion, renewal, EULA/privacy, restore, and cancellation.
- Separate platform virtual gifts from voluntary support; never exchange gifts for casino chips, cash draws, or an external-payment discount.
- If hosts receive a share or cash-out, document service entity, storefront eligibility, KYC, tax, AML, and payment-provider boundaries; do not present virtual balance as guaranteed income.

Do not disable gifts, matching, cash-out, or mature rooms for review and open them later through remote configuration. Do not use IP targeting to show reviewers a safer room. Hidden content or commercial controls are circumvention risks.

## 4. Content safety, age, privacy, and permission red lines

### Real-time moderation

- Live rooms need real-time or near-real-time text, audio, and video risk detection, human escalation, and emergency shutdown.
- Put reporting and blocking near each room, DM, post, and gift entry, with categories for sexual/explicit, hate/harassment, self-harm, violence/illegal, fraud/impersonation, and spam.
- Show the hide/block result, case reference, or status after reporting; record initial and final action times.
- Escalate minors, sextortion, offline-meeting coercion, dangerous challenges, and cash gambling; hosts must not restore them themselves.

### Age and child safety

- Use a real age gate for adult or dating content; an 18+ label alone does not complete `Restrict Minor Access`.
- Keep age labels, metadata, ads, deep links, room recommendations, and DM permissions on one policy version.
- Prepare the child-safety contact, risk assessment, reporting route, law-enforcement response, and incident retention rules.

### Microphone, camera, and data

- Request microphone/camera only when the user enters a room, joins a stage, or starts streaming; background use needs a visible indicator and stop control.
- Do not make contacts, precise location, recordings, or face templates the default condition for finding friends; offer narrow selectors and deletion.
- Apply minimum retention to recordings, DMs, report attachments, and payment records; privacy policy, Data safety, and upload fields must agree.

## 5. Regional and storefront landmines

- Dating, random chat, live streaming, and child safety can require local identity, age, reporting, content, and law-enforcement response controls; configure by storefront.
- Review virtual gifts, host cash-out, draws, wagering, and cash conversion separately for gambling, payments, tax, and AML; “entertainment” is not a workaround.
- Check live, social, minor-safety, data-transfer, and local-payment rules separately for mainland China, Korea, Japan, EU, and Latin American storefronts.
- Ads must not place adult live rooms, suggestive matching, or “guaranteed cash-out” in general-audience inventory; ad age must not be lower than product reality.
- Re-run child-safety and odds-disclosure tests when policies, host vendors, gift prices, or recommendation algorithms change.

## 6. Pre-submission evidence and review-notes checklist

- [ ] Use the [Template Library](../../operations/templates/README.en-US.md) and [Review Notes & Demo Pack](../../operations/templates/review-notes-and-demo-pack.en-US.md) for test rooms, account roles, synthetic access, and entry paths.
- [ ] Use the [Prominent Disclosure & Permission Modal Templates](../../operations/templates/prominent-disclosure-and-permission-modals.en-US.md) for microphone, camera, background service, and sharing disclosures.
- [ ] Attach `Age-Restricted Content`, `Restrict Minor Access`, child-safety declaration, moderation shifts, ban SLA, and law-enforcement process.
- [ ] Record joining a room, taking a stage, reporting, blocking, shutdown, odds disclosure, and subscription cancellation.
- [ ] Provide virtual-gift products, refund, host split, cash-out, KYC, tax, and cash-flow exclusion evidence.
- [ ] Use test accounts to verify minor, random-match, adult-content, violating-host, and network-failure paths cannot bypass enforcement.
- [ ] Give each storefront an owner and fallback for age, live content, payments, gambling, and retention review.

### Real-time enforcement state machine

1. Content enters a room: run text, audio, video, and account-risk checks.
2. A user reports: hide or limit propagation immediately and show status plus initial-response target.
3. A high-risk match occurs: freeze stage access, gifts, DMs, and cash-out; notify human review.
4. A moderator decides: record evidence, rule version, action scope, ban term, and appeal path.
5. An appeal completes: restore only after re-review and retain the original decision and reason.

Automation, hosts, and support cannot skip a high-risk queue. Analytics, transcription, and recommendation services must not re-push hidden content to minors.

### Gift, odds, and cash-flow checks

| Event | Must show/record | Must not happen |
| --- | --- | --- |
| Buy coins | Price, quantity, currency, refund, and balance | Client-side balance minting |
| Send virtual gift | Recipient, debit, and no-cash-equivalent boundary | Gift silently becomes casino credit |
| Lucky box | Item probability and pre-purchase confirmation | Replace detail with vague “high chance” copy |
| Host share | Terms, settlement, tax, KYC, and hold | Guaranteed returns or cash-back gambling |
| Violating room | Hide, shutdown, ban, and notice | Reviewer-only versus user-only configuration |

### Minimum review package

- Test roles for ordinary user, host, moderator, and banned user;
- A recording of joining, taking a stage, reporting, blocking, shutdown, gift purchase, odds disclosure, and subscription cancellation;
- Age, child-safety, host-training, report SLA, law-enforcement, and appeal flow;
- A funds-flow map for gifts, split, cash-out, KYC, tax, refunds, and gambling exclusion.

### High-risk regression checklist

- A banned account cannot regain rooms or cash-out through reinstall, rename, invitation link, or a new device.
- Disconnects, transcription failures, moderation timeouts, and network jitter cannot remove report/block controls.
- Gifts, odds, balance, and host split remain consistent through receipt replay, refund, and risk holds.
- Age, ad, and recommendation configuration cannot downgrade through deep links, push, share pages, or storefront changes.
- Evidence, action, notice, appeal, restoration, and law-enforcement request export by event ID.
- Host, moderation, support, child-safety, and payments owners sign their scope before release.

### Host enforcement and support-copy review

- The real service entity owns host onboarding, training, identity checks, bans, and cash-out eligibility.
- Support must not guide users around age gates, report queues, gift refunds, or cash-out restrictions.
- Push, invitation links, share pages, and recommendations cannot re-display hidden rooms to minors.
- Gift price, odds, host split, or withdrawal changes update pre-purchase disclosure and Console data first.
- During moderation failure, tighten stage, DM, gift, and cash-out access instead of using a temporary release.
- Keep version, owner, and timestamp for each incident, room, account, gift, and moderator decision.

### Release record

- The release record includes room type, age rating, gift products, and cash-out configuration.
- Hidden content cannot reappear in transcription, search indexes, or recommendation caches.
- An appeal restoration must pass age and safety rules again.
- The child-safety owner confirms the original incident is closed before reopening a room.
- Payments confirms odds and refund behavior before gift or lucky-box changes.

If real-time moderation, age control, gift billing, or cash-out boundaries cannot be proven, mark the release No-Go.
