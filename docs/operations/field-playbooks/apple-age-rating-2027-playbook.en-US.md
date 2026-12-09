---
id: operations.playbooks.apple-age-rating-2027
platform: operations
language: en-US
authority: operational
status: current
kb_checked_at: 2026-12-09
review_due: 2027-03-09
regions: [global, BR]
topics: [field-playbooks, apple, age-ratings, shared-location, dating]
source_url: https://developer.apple.com/news/?id=yxkh08us
coverage_status: detailed-summary
risk: high
owner: trust-safety
---

# Apple Age-Rating Questionnaire: Shared Location and Dating & Relationships

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](apple-age-rating-2027-playbook.zh-CN.md) · 📍 **Navigate:** [Docs Index](../../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `operational` (Official operational guidance) · **Status:** `current` · **Checked:** `2026-12-09` · **Review due:** `2027-03-09` · **Official source:** [Primary Source](https://developer.apple.com/news/?id=yxkh08us)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

> [!IMPORTANT]
> **LonelyCloud Labs Field Playbook — Public Methodology Sample (CC BY 4.0):** this brief demonstrates how to layer evidence, triage applicability, assign decision owners, and define close-out proof. `TrailBuddy` is fictional; full enterprise decision matrices and interactive HTML assessment workbenches remain in private release governance.

## 1. Evidence layering: official facts vs. external reporting or account verification

**Officially confirmed** by [Apple Developer News](https://developer.apple.com/news/?id=yxkh08us):

- App Store Connect adds `Shared Location` and `Dating and Relationships` content descriptors to the age-rating questionnaire.
- `Shared Location` means sharing real-world location with another person or group; using a map or device location alone is not enough to decide the answer.
- `Dating and Relationships` covers dating or relationship connections between real people and virtual companions that engage in sexual or romantic content; a positive answer creates an 18+ minimum rating.
- All apps must complete the declarations by **January 12, 2027**. The declarations are also required when submitting an update or changing the questionnaire. Brazil adds A16/A18 implications for Shared Location and Dating and Relationships.

**Still requiring external or account-level verification**:

- The official announcement does not classify every button, map layer, or group feature; the current version’s observable behavior is the evidence.
- Saved, verified, and storefront-specific states in App Store Connect are account facts; the project team must verify screenshots, version numbers, and regional results in the account.
- A previous questionnaire, store copy, or test-environment feature flag cannot stand in for the version being submitted.

## 2. Three-step applicability and ownership triage

1. **Map the user behavior (Product + Trust & Safety):** separate device location, location sharing, stranger matching, friend groups, and virtual-character conversations; record who can see what, when, and whether the flow creates a relationship connection.
2. **Apply region and rating consequences (Trust & Safety + Regional):** decide whether the behavior matches `Shared Location` or `Dating and Relationships`, then assess Brazil’s A16/A18 treatment separately; do not let one global rating hide storefront differences.
3. **Make the submission decision (Release owner):** Trust & Safety signs the questionnaire answers, the Regional owner signs Brazil or other regional exceptions, and the Release owner binds the final answers, version, and App Store Connect state to the submission gate.

The output should be one of three states: **applies and declared**, **does not apply with evidence**, or **boundary unclear—collect evidence**. The third state is not permission to leave the answer unchecked.

### 2.1 Boundary tests and escalation conditions

- Record who can see each surface: the device owner, the same group, any user, or nobody outside the device.
- Separate “the device obtains location” from “the product shares real-world location with people or a group.”
- Test whether sharing is live, persistent, and replayable by another user; those facts set the evidence scope.
- Test invitation, search, recommendation, and stranger-discovery paths separately; “there is no dating button” is not a conclusion.
- Record whether a virtual character can engage in sexual or romantic interaction; ordinary Q&A is not automatically `Dating and Relationships`.
- Trust & Safety must compare product copy, questionnaire answers, and recordings against the same observable behavior.
- If Brazil or another storefront’s local treatment is unconfirmed, keep the state at “boundary unclear—collect evidence.”
- If behavior changes after the version freeze, the Release owner pauses submission and opens a new applicability record.

### 2.2 Minimum decision record

- `build`: version, build number, and feature-flag snapshot under review.
- `surface`: entry point, audience, duration, off action, and storefront scope.
- `answers`: both questionnaire answers, global result, and Brazil A16/A18 assessment.
- `owners`: Trust & Safety, Regional, and Release decision owners with dates.
- `evidence`: test accounts, recordings, screenshots, and official-source links.
- `next_review`: the earliest review triggered by a product change, questionnaire change, or calendar milestone.

## 3. Fictional walkthrough: `<Example App>` / TrailBuddy

`TrailBuddy` is a fictional hiking app. A trip leader can share a temporary live beacon with members of the same hike group while the hike is active. The product has no stranger matching, dating recommendations, or romantic virtual companion.

1. Product separates “show my own position on a map” from “share a live position with hike members.” The latter is sharing real-world location with people or a group, so the team treats it as `Shared Location`.
2. Trust & Safety records the absence of dating, relationship matching, and romantic or sexual virtual-companion content. A test account proves that members see only the temporary beacon for the same hike.
3. The Regional owner assesses Brazil separately and records the A16 implication for Shared Location. Any future social-matching feature triggers a new review for the 18+ and A18 Dating and Relationships consequences.
4. The Release owner binds the questionnaire capture, test-account recording, version, and January 12 calendar card; “the app uses maps” is not treated as the whole decision.

### Walkthrough pause points

- If the leader can share the beacon with strangers outside the hiking group, reassess the audience boundary and `Shared Location` evidence.
- If the product adds matching, private messaging, or a romantic character, open the `Dating and Relationships` branch instead of reusing the old answer.
- If the Brazil storefront displays a different rating, the Regional owner captures the current storefront evidence before deciding whether regulatory material is needed.
- If members cannot turn sharing off or the recording lacks a non-member view, return the close-out state to “collect evidence.”
- Release can approve submission only after version, storefront, and questionnaire evidence are bound together.

## 4. Minimum close-out evidence and cross-links

Keep at least these reviewable artifacts:

- A feature inventory and configuration snapshot for the version being submitted, including location visibility and sharing controls.
- App Store Connect captures of the `Shared Location` and `Dating and Relationships` answers, with the version or operation date.
- One member-view and one non-member-view test record showing the real sharing boundary and the off switch.
- A Brazil A16/A18 assessment signed by Trust & Safety, Regional, and Release owners.

### Close-out fields

- Decision: applies, does not apply, or boundary unclear.
- Scope: build number, release date, and storefront coverage.
- Capture time: when App Store Connect evidence and test recordings were taken.
- Evidence owners: Product, Trust & Safety, Regional, and Release.
- Reopen triggers: a new audience, relationship feature, virtual-companion interaction, or rating change.
- Calendar link: the January 12, 2027 milestone and the next review date.

Return to [Age Rating Values & Definitions](../../apple-app-store/age-ratings/age-ratings.en-US.md) for the policy topic and track **January 12, 2027** in the [Store Compliance Calendar](../deadlines/README.en-US.md). If product behavior changes, create a new applicability record rather than editing the old decision into silence.
