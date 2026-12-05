---
id: governance.content-coverage-gap-matrix
platform: shared
language: en-US
authority: editorial
status: current
kb_checked_at: 2026-12-05
review_due: 2027-01-05
regions: [global]
topics: [coverage, gaps, risk, ownership]
source_url: https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub
coverage_status: governance-summary
risk: high
owner: docs-ops
---

# Content Coverage and Gap Matrix

## Baseline

The repository currently has 132 localized page pairs: 128 topic pairs plus 4 internal design/implementation-record pairs. The content breakdown is 23 Apple page pairs, 89 Google Play page pairs, 16 shared/operations page pairs (including the internal records), and 4 regional map pairs. Coverage means that a page exists; it does not mean that the topic is complete or live-verified.

## Priority order

- **P0:** source traceability, bilingual metadata, dates, local links, reports, and CI safety.
- **P1:** platform obligations involving privacy, payments, permissions, safety, account deletion, SDKs, regional distribution, and enforcement.
- **P2:** breadth, historical indexing, convenience navigation, and future product interfaces.

## Closed or improved in this cycle

- Apple high-risk standalone topics: privacy manifest, Required Reason API, App Privacy Details, ATT, IAP, subscriptions, external purchase, account deletion, children/UGC, and regional terms.
- Deterministic metadata/date parity, local-link checking, coverage reporting, and weekly source-health checking.
- Localized pairs for platform maps, operations indexes, and governance pages.

## Remaining gaps

- Add stable source records and owners to legacy pages that still lack front-matter `source_url`, `coverage_status`, or `owner`.
- Expand the existing partial regional maps for the EU, US, and Brazil into business-specific regulatory topics.
- Keep Google Play snapshot pages aligned with live policy and separate current rules from future previews.
- Decide whether a future app/workbench should consume the generated JSON report or a versioned catalog.

The machine-generated report is the measurement source; this page is the editorial interpretation and priority list.
