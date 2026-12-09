---
id: operations.playbooks.apple-retention-messaging
platform: operations
language: en-US
authority: operational
status: current
kb_checked_at: 2026-12-09
review_due: 2027-03-09
regions: [global]
topics: [field-playbooks, apple, subscriptions, retention-messaging, storekit]
source_url: https://developer.apple.com/news/?id=fk9ps3gv
coverage_status: detailed-summary
risk: high
owner: payments
---

# Apple Subscription Retention Messaging

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](apple-retention-messaging-playbook.zh-CN.md) · 📍 **Navigate:** [Docs Index](../../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `operational` (Official operational guidance) · **Status:** `current` · **Checked:** `2026-12-09` · **Review due:** `2027-03-09` · **Official source:** [Primary Source](https://developer.apple.com/news/?id=fk9ps3gv)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

> [!IMPORTANT]
> **LonelyCloud Labs Field Playbook — Public Methodology Sample (CC BY 4.0):** this brief demonstrates how to layer evidence, triage applicability, assign decision owners, and define close-out proof. `LingoFlow` is fictional; full enterprise decision matrices and interactive HTML assessment workbenches remain in private release governance.

## 1. Evidence layering: official facts vs. external reporting or account verification

**Officially confirmed**:

- [Apple’s announcement](https://developer.apple.com/news/?id=fk9ps3gv) says retention messages appear in the subscription cancellation flow and can include text, images, or a special offer.
- Teams can configure retention messages, subscriber eligibility, and the wait time between offers in App Store Connect for auto-renewable subscriptions. They can also request the Retention Messaging API to select a message in real time from subscription details.
- The [real-time request documentation](https://developer.apple.com/documentation/retentionmessaging/responding-to-realtime-retention-messaging-requests) requires the server to process `Get Retention Message` requests and identify the selected message; production responses need to arrive within **700 ms**. If the server fails, Apple falls back to the App Store Connect message or offer, or a preconfigured default.
- The API selects an already configured message; it is not an excuse to hide cancellation or alter the subscription contract.

**Still requiring external or account-level verification**:

- API access is by request. Enablement, request fields, observed latency, and failure rates must be confirmed in the project account and production-like telemetry.
- Offer eligibility, renewal price, and localized copy depend on App Store Connect configuration and current subscription state; a sandbox price is not production evidence.
- Retention is a business goal, not a platform exemption. Payments and Legal still need to verify cancellation, renewal-price disclosure, and offer copy.

## 2. Three-step applicability and ownership triage

1. **Choose the message-selection complexity (Payments + Product):** use static App Store Connect configuration when eligibility, wait time, and copy are stable; consider the API only when selection must depend on subscription details at request time.
2. **Check reliability and transparency (Engineering + Legal):** set an approximately 700 ms end-to-end budget for the API and require a static default message; verify that cancellation, offer terms, post-promotion renewal price, and localized explanations remain clear.
3. **Make the release decision (Release owner):** Payments signs the message and offer matrix, Engineering signs latency and fallback evidence, Legal or Trust signs price transparency and an unobstructed cancellation path, and Release approves the flag.

Prefer the design that is reliable, reviewable, and never leaves a customer unable to cancel; real-time selection should not make cancellation harder.

### 2.1 Boundary tests and escalation conditions

- List the eligibility, wait-time, and localization cases static configuration can cover before identifying fields that truly need real-time selection.
- The API selects an already configured message; the server must not assemble copy that changes the contract or hides cancellation.
- Split the 700 ms budget across network, signature verification, eligibility, message selection, and response serialization.
- Test timeouts, signature errors, empty responses, unknown subscription states, and service outages as separate static-fallback cases.
- Capture storefront-specific treatment of trials, offer periods, post-promotion renewal price, and the Cancel entry point.
- If a variant obscures cancellation, omits the renewal price, or lacks a default message, Payments sends the design back instead of releasing it.
- A latency, offer-eligibility, or StoreKit behavior change reopens the Engineering reliability record.
- Payments, Engineering, Legal/Trust, and Release each retain the basis for their own decision.

### 2.2 Minimum decision record

- `selection_mode`: static App Store Connect configuration or real-time API, with the reason.
- `latency`: end-to-end budget, P95/P99 observations, timeout threshold, and fallback result.
- `price_copy`: offer period, post-promotion renewal price, eligibility terms, and localized text.
- `cancel_path`: the shortest path from the retention message back to cancellation, with a recording.
- `owners`: Payments, Engineering, Legal/Trust, and Release sign-offs with dates.
- `reopen`: re-review triggers for latency, price, eligibility, message, or cancellation changes.

## 3. Fictional walkthrough: `<Example App>` / LingoFlow

`LingoFlow` is a monthly language-learning subscription that wants to test a “keep learning” reminder and a discount offer for customers who are about to cancel.

1. Payments first configures the default message, eligibility, offer, and wait time in App Store Connect. The review sheet includes the renewal price after the promotion and the cancellation entry point in each locale.
2. Product decides that copy based on learning progress needs a real-time choice, so Engineering requests API access but keeps the static message as the fallback for timeouts, signature errors, or service outages.
3. Engineering proves under production-equivalent load that `Get Retention Message` responds within 700 ms; every timeout shows the static default and never blocks the customer’s Cancel action.
4. Payments, Legal, and Release sign the two experiment variants, prices, and cancellation recording. After the experiment, the team retains the final configuration and an API-log summary, not only the conversion rate.

### Walkthrough pause points

- If LingoFlow’s discount is available only in some storefronts, separate storefront eligibility from the copy experiment and record it.
- If only the success path is measured within 700 ms, add timeout, signature-error, and outage samples before approval.
- If the post-promotion renewal price is absent from the user-visible path, pause the experiment and repair the copy and captures.
- If Cancel remains obstructed after the user taps through the message, Legal/Trust returns the state to “not releasable.”
- Close the experiment with final configuration and fallback logs; conversion rate alone is not compliance evidence.

## 4. Minimum close-out evidence and cross-links

Keep at least these artifacts:

- Configuration captures for App Store Connect messages, eligibility, wait time, offer, and static fallback.
- API request/response schema, signature-verification record, P95/P99 latency, and a 700 ms timeout fallback sample; do not retain unnecessary subscriber data.
- Localized screenshots of the cancellation path, offer-period price, post-promotion renewal price, and default message, showing that information is clear and cancellation is not obscured.
- The final decision, experiment flag state, and sign-off from Payments, Engineering, Legal/Trust, and Release.

### Close-out fields

- Mode: static configuration, real-time API, or deferred launch.
- Reliability: the 700 ms budget, failure cases, default fallback, and production-like telemetry.
- Transparency: localized evidence for offer, renewal price, eligibility, and cancellation.
- Data boundary: retain only the minimum subscription state needed for verification.
- Reopen triggers: message, price, offer, API latency, or cancellation-flow changes.
- Calendar link: release window, next review date, and the related subscription policy page.

Return to the [Apple subscriptions topic](../../apple-app-store/payments/subscriptions.en-US.md) for the payment rules and record any release window in the [Store Compliance Calendar](../deadlines/README.en-US.md). Re-run the triage if latency, offer terms, or the cancellation flow changes.
