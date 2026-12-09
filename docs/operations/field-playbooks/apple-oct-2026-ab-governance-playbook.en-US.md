---
id: operations.playbooks.apple-ab-hidden-feature-audit
platform: operations
language: en-US
authority: operational
status: current
kb_checked_at: 2026-12-09
review_due: 2027-03-09
regions: [global]
topics: [field-playbooks, apple, guideline-2-5-19, ab-testing, remote-config]
source_url: https://developer.apple.com/news/?id=92th7e5i
coverage_status: detailed-summary
risk: high
owner: release
---

# Apple Dynamic-Feature and Review-Parity A/B Governance

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](apple-oct-2026-ab-governance-playbook.zh-CN.md) · 📍 **Navigate:** [Docs Index](../../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `operational` (Official operational guidance) · **Status:** `current` · **Checked:** `2026-12-09` · **Review due:** `2027-03-09` · **Official source:** [Primary Source](https://developer.apple.com/news/?id=92th7e5i)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

> [!IMPORTANT]
> **LonelyCloud Labs Field Playbook — Public Methodology Sample (CC BY 4.0):** this brief demonstrates how to layer evidence, triage applicability, assign decision owners, and define close-out proof. `PhotoCraft` is fictional; full enterprise decision matrices and interactive HTML assessment workbenches remain in private release governance.

## 1. Evidence layering: official facts vs. external reporting or account verification

**Officially confirmed**:

- The [Apple October 16, 2026 guideline update](https://developer.apple.com/news/?id=92th7e5i) adds `2.3.14` for creative assets and makes `2.5.19` explicit for hidden, dormant, or undocumented features; it also clarifies `1.2` content safeguards, `3.1.1(a)` permitted destinations, and Section 5 enforcement for human trafficking or child exploitation content.
- A [companion Apple announcement](https://developer.apple.com/news/?id=vvzx6cul) explains that presenting one purpose during review and changing or activating harmful capabilities after approval is bait-and-switch risk; hidden functionality, remote configuration, and advertising entry points belong in the parity review.
- The concern is the difference between the submitted version and the experience delivered to users, not whether a switch is labeled “A/B.”

**Still requiring external or account-level verification**:

- Whether Apple raised a question for a particular account, version, or asset must be confirmed in the current App Review communication and release evidence; a blog post is not a case outcome.
- The actual behavior of remote config, experiment cohorts, ad deep links, and backend policy needs to be checked from release snapshots, logs, and test accounts rather than source-code defaults.
- Any reason a reviewer account cannot see a feature must be a legitimate safety, region, or eligibility boundary with evidence that no hidden or post-approval capability exists.

## 2. Three-step applicability and ownership triage

1. **Inventory every dynamic surface (Engineering + Product + Marketing):** list feature flags, remote config, experiment cohorts, ad deep links, Web backend responses, push delivery, and remotely served creative assets; mark whether each can change a core feature, paywall, or safety behavior.
2. **Run reviewer-versus-user parity checks (Trust & Safety + App Review owner):** execute the same path with reviewer, production, and region/eligibility combinations; record `2.5.19` hidden-feature, `2.3.14` creative-asset, `1.2` safety, and `3.1.1(a)` link risks separately.
3. **Set the release decision (Release owner):** Release owns the flag and rollback gate, Engineering owns immutable configuration snapshots and logs, Product/Marketing owns ads and assets, and Trust & Safety owns whether a high-risk capability is safe to expose.

Use three horizons: a **24–72 hour rapid sweep**, **mid-term release-gate diffing**, and **ongoing radar ownership**. Every horizon needs an input, an observed result, and close-out evidence.

### 2.1 Boundary tests and escalation conditions

- Record publisher, version, hash, and scope for every flag, remote config, ad deep link, and Web response.
- Run the same path with reviewer, ordinary production, and region/eligibility accounts; do not compare only home-page screenshots.
- Test creative assets and feature behavior separately: satisfying `2.3.14` does not prove a remote feature satisfies `2.5.19`.
- Record `1.2`, `3.1.1(a)`, and Section 5 observations separately for AI output, UGC, paywall, and link behavior.
- If a reviewer-visible difference cannot be explained by a safety, region, or eligibility rule, escalate instead of continuing the experiment.
- Re-run the parity check after any ad-asset, Web-backend, or push-delivery change.
- Release keeps the freeze, rollback, and re-ramp decision; commercial metrics are not a risk exemption.
- A horizon without an input or observed result cannot be marked complete.

### 2.2 Minimum decision record

- `surfaces`: dynamic entries, flags, backend responses, creative assets, and push scope.
- `parity`: same-path outcomes for reviewer, production, and region/eligibility combinations.
- `guidelines`: individual judgments for `1.2`, `2.3.14`, `2.5.19`, `3.1.1(a)`, and Section 5.
- `rollback`: freeze condition, rollback build, executor, and recovery verification.
- `owners`: Release, Engineering, Product/Marketing, and Trust & Safety sign-offs.
- `next_radar`: the next automatic review trigger for remote config, ads, or Web rules.

## 3. Fictional walkthrough: `<Example App>` / PhotoCraft

`PhotoCraft` is a photo editor testing an AI restyle tab and a subscription paywall through remote flags.

1. In the 24–72 hour sweep, Marketing exports ad deep links and screenshots, Engineering exports remote configuration, and the App Review owner opens each entry with a reviewer account. The reviewer cohort has the tab off, but a public ad deep link can open it, so the experiment is frozen.
2. For the mid-term gate, Release creates a submission-build flag allow-list and backend configuration hash. Trust & Safety rechecks AI-output reporting and blocking, while Product proves reviewer and user cohorts receive the same capability; paywall copy and assets are bound to the version.
3. The ongoing radar reruns parity checks for every remote-config publish, ad-asset update, or Web-backend rule change. A newly exposed capability reopens `2.5.19` and `2.3.14` review instead of reusing an old review recording.
4. The decision is to keep the AI tab off for production users until evidence is complete; commercial value from an A/B test never becomes a reason to make reviewer visibility the experiment variable.

### Walkthrough pause points

- If a public ad still opens the AI tab that the reviewer cohort cannot see, keep the experiment frozen.
- If the configuration hash differs from the submission build, Release regenerates the allow-list and adds rollback evidence.
- If Product changes the paywall or creative assets, recheck `2.3.14` and `3.1.1(a)` separately instead of reusing feature-test results.
- If AI-output safety handling or the UGC-reporting path lacks version evidence, Trust & Safety withholds sign-off.
- Any unexplained reviewer/production difference requires disabling the remote capability and restarting triage.

## 4. Minimum close-out evidence and cross-links

Keep at least these artifacts:

- A 72-hour snapshot of feature flags, remote config, ad deep links, and Web responses, with hashes, timestamps, and publishers.
- A same-path recording or screenshot for reviewer, production, and region/eligibility cohorts, with every difference justified.
- Version-level checks for AI behavior, paywall, creative assets, links, and safety controls, including a rollback exercise.
- The decision, observation window, and ongoing owner signed by Release, Engineering, Product/Marketing, and Trust & Safety.

### Close-out fields

- Dynamic scope: snapshot time for every entry, flag, backend policy, ad, and push path.
- Parity result: reviewer, production, and region/eligibility differences with explanations.
- Guideline mapping: conclusion, evidence link, and open item for each relevant guideline.
- Rollback state: exercised or planned build, owner, and recovery result.
- Reopen triggers: any config, asset, link, AI/UGC, or paywall change.
- Calendar link: release gate, observation window, and next radar review date.

Return to [Guideline 2.1 and 2.5.19 Completeness](../../apple-app-store/rejections/guideline-2-1-and-2-5-19-completeness.en-US.md) for the policy topic and record related release milestones in the [Store Compliance Calendar](../deadlines/README.en-US.md). Any remote-capability change should generate a new parity diff.
