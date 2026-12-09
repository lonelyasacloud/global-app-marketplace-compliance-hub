---
id: operations.playbooks.apple-cn-aigc
platform: operations
language: en-US
authority: operational
status: current
kb_checked_at: 2026-12-09
review_due: 2027-03-09
regions: [CN]
topics: [field-playbooks, apple, china-mainland, aigc, app-store-connect]
source_url: https://developer.apple.com/help/app-store-connect/manage-compliance-information/view-china-mainland-compliance-information/
coverage_status: detailed-summary
risk: high
owner: regional
---

# Apple China Mainland AIGC and Compliance Declarations

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](apple-cn-aigc-compliance-playbook.zh-CN.md) · 📍 **Navigate:** [Docs Index](../../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `operational` (Official operational guidance) · **Status:** `current` · **Checked:** `2026-12-09` · **Review due:** `2027-03-09` · **Official source:** [Primary Source](https://developer.apple.com/help/app-store-connect/manage-compliance-information/view-china-mainland-compliance-information/)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

> [!IMPORTANT]
> **LonelyCloud Labs Field Playbook — Public Methodology Sample (CC BY 4.0):** this brief demonstrates how to layer evidence, triage applicability, assign decision owners, and define close-out proof. `NoteSpark CN` is fictional; full enterprise decision matrices and interactive HTML assessment workbenches remain in private release governance.

## 1. Evidence layering: official facts vs. external reporting or account verification

**Officially confirmed**:

- [Apple’s View China mainland compliance information](https://developer.apple.com/help/app-store-connect/manage-compliance-information/view-china-mainland-compliance-information/) page puts the flow in the App Store Connect **App Compliance** sidebar. Apps available in China mainland must declare whether they offer regulated features and provide documents when the answer requires them.
- AI-generated or synthetic services require a declaration and, when applicable, approved Large Language Model or algorithm filing details. If the technology belongs to another company, Apple also asks for an authorization or usage agreement from the technology owner.
- If an app distributes AI-generated or synthetic content in China mainland or provides features such as end-to-end encrypted instant messaging (EIM) that require an assessment, the team must provide proof of a passed Security Assessment and the report. A failed verification can leave the app available in other regions but unavailable in China mainland.
- Apple’s Help page says existing China mainland apps must complete and pass the declarations by **January 31, 2027**; the new flow applies immediately to new apps from **November 16, 2026**. The [App Store Connect release notes](https://developer.apple.com/help/app-store-connect/release-notes/) record the App Compliance navigation change.
- The [CAC November 9, 2026 notice](https://www.cac.gov.cn/2026-11/09/c_1795978604463007.htm) says the Internet New Technology and New Application Information Service filing system launched as a unified portal for generative AI, algorithm, deep-synthesis, and blockchain filings; it is an external regulatory verification path, not an Apple account decision.

**Still requiring external or account-level verification**:

- CAC filing or registration status, model-owner authorization, local regulator steps, and App Store Connect `Pending Verification` or `Active` status must be verified by the Regional or Legal owner in the current systems.
- Whether a feature is actually available to mainland users depends on version, regional flags, backend routing, and content delivery—not only on a roadmap or contract title.
- Early media reporting can start an investigation, but it cannot replace the Apple Help page or the account’s verified state.

## 2. Three-step applicability and ownership triage

1. **Map the feature and region boundary (Product + Engineering):** list the model, algorithm, third-party API, user entry points, generated output, regional flags, and backend route, then confirm whether China mainland users can reach it.
2. **Split the evidence into three chains (Regional + Legal):** AIGC declaration and model/algorithm filing details; third-party technology authorization; and conditional Security Assessment evidence when the app distributes generated content or includes public-opinion/social-mobilization or EIM capabilities. Give each chain its own Yes/No decision and gap list.
3. **Make the account submission decision (Release owner):** Regional owns the Apple answers, Legal/Compliance owns external filing and assessment conclusions, and Release records the immediate new-app gate or the January 31, 2027 existing-app deadline plus verification state.

When Help pages, release notes, and early reporting move at different speeds, record “source date—fact—open verification—next action.” Do not put a media date directly into the App Store Connect conclusion.

### 2.1 Boundary tests and escalation conditions

- Record the owner, serving region, output type, and version for every model, algorithm, and third-party API.
- Separate “accessible in mainland China” from “publicly distributing generated content”; a provider contract title is not product behavior.
- Test public feeds, mobilization features, EIM, private meeting summaries, and ordinary text generation as separate paths.
- Confirm that the third-party provider, authorizing entity, filing information, and App user are actually connected.
- `Pending Verification` is an Apple account state; it is not proof of CAC filing or a completed security assessment.
- When Help pages, release notes, and media dates differ, the Regional owner saves source snapshots before escalating to Legal.
- An unknown item in one evidence chain must not be collapsed into a single “compliant” conclusion.
- A version, regional route, or model-provider change reopens the three-chain record.

### 2.2 Minimum decision record

- `service`: mainland reachability, output delivery, and whether public distribution exists.
- `chain_a`: AIGC service declaration, model/algorithm filing details, and captures.
- `chain_b`: third-party technology owner, authorizing entity, and agreement validity.
- `chain_c`: security-assessment applicability, proof capture, and report custody.
- `account_state`: App Compliance save, Pending Verification, and final-state timeline.
- `owners`: Regional, Legal/Compliance, Engineering, and Release decisions with dates.

## 3. Fictional walkthrough: `<Example App>` / NoteSpark CN

`NoteSpark CN` is a meeting-notes summarizer that calls a licensed third-party mainland LLM API. It returns summaries to the user but has no public feed, social-mobilization entry point, or EIM.

1. Engineering proves that the mainland route calls the licensed provider, that the product does not train its own model, and that it does not distribute a public generated-content feed.
2. Regional marks the AIGC declaration chain “Yes” and collects the provider’s model/algorithm filing details and authorization agreement. Legal records the conditional Security Assessment chain as “No, with evidence” because there is no EIM, public-opinion, or social-mobilization feature.
3. Because this is an existing app, Release treats January 31, 2027 as a hard date: save the App Compliance declarations, then monitor the transition from `Pending Verification` to an eligible status. A version or regional-flag change reopens all three chains.
4. The project keeps the CAC system lookup as external evidence and the Apple account state as platform close-out evidence; “a filing exists” is never treated as “Apple has verified the app.”

### Walkthrough pause points

- If NoteSpark CN adds a public searchable summary feed, reassess distribution, algorithm filing, and security-assessment chains.
- If the LLM provider or route changes to an overseas service, pause reuse of the old authorization agreement and regional decision.
- If `Pending Verification` remains unresolved before version submission, preserve other-storefront plans without claiming mainland approval.
- If EIM, public-opinion, or mobilization features appear, Legal/Compliance rechecks whether security assessment is triggered.
- The submission gate opens only when all three chains have separate evidence, owners, and states.

## 4. Minimum close-out evidence and cross-links

Keep at least these artifacts:

- A China mainland feature matrix covering model/algorithm, provider, entry point, regional flag, backend route, and version.
- AIGC declaration capture, filing or registration number and name, and the provider authorization agreement mapping the model owner, authorized party, and filing details.
- The Security Assessment Yes/No decision; if it applies, retain the passed-review screenshot and full report while redacting confidential or proprietary information.
- A timeline from saving the App Compliance information to verification, signed by Regional, Legal, and Release owners.

### Close-out fields

- Scope: version, region, model/algorithm, and third-party service boundary.
- Three-chain state: declaration/filing, authorization, and security assessment as Yes/No/open evidence.
- Platform state: current App Compliance status and last verification time.
- External verification: CAC or other regulator query time, reference number, and evidence location.
- Reopen triggers: public distribution, EIM, model ownership, regional routing, or version changes.
- Calendar link: immediate new-app gating, the January 31, 2027 existing-app milestone, and next review date.

Return to the [Apple China mainland distribution topic](../../regions/china/apple-app-store-release.en-US.md), track **January 31, 2027** in the [Store Compliance Calendar](../deadlines/README.en-US.md), and recheck the [Apple Help page](https://developer.apple.com/help/app-store-connect/manage-compliance-information/view-china-mainland-compliance-information/) and [CAC filing notice](https://www.cac.gov.cn/2026-11/09/c_1795978604463007.htm) before release.
