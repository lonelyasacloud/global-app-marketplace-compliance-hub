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
coverage_status: governance-doc
risk: high
owner: docs-ops
---

# Content Coverage & Gap Matrix

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](content-coverage-and-gap-matrix.zh-CN.md) · 📍 **Navigate:** [Docs Index](../README.en-US.md) · [Knowledge-Base Map](../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../README.en-US.md)
<!-- kb-nav-end -->

## Current Coverage Baseline

Every reader-facing compliance topic, cross-platform matrix, regional map, and governance document in `docs/` is maintained as a **100% paired `.zh-CN.md` / `.en-US.md` set** with controlled metadata and GitHub navigation bars. Exact live counts and 30-day review queues are generated deterministically by `scripts/build_coverage_report.py` in CI Job Summaries.

> [!NOTE]
> Having a topic page means a source-backed summary and checklist entry exist—it does not mean every local sub-regulation is exhausted or that live pre-submission verification can be skipped.

## Covered Core Domains

- **Apple App Store core & high-risk capabilities:** App Review Guidelines summary, Privacy Manifest, Required Reason API, App Privacy Details, ATT, In-App Purchase, auto-renewable subscriptions, external purchase, account deletion, children/UGC, age ratings, regional terms, submission checklist, and review workflow.
- **Google Play 7-domain inventory:** Developer Distribution Agreement, Consolidated Policy, User Data, Data Safety, sensitive permissions family, Play Billing & external links, child safety & Families, Play Console & release workflows, appeals, and policy archives.
- **Cross-platform comparison matrices (`docs/shared/`):** Privacy baseline, App Privacy Details ↔ Data Safety crosswalk, dual-store account deletion comparison, and dual-store billing/external-purchase comparison.
- **Regional release maps (`docs/regions/`):** China mainland (separating official Apple ICP rules from community case paths), European Union (DMA/EEA), United States, and Brazil.

## Ongoing Expansion Priorities

1. **Rolling live refresh of snapshot topics:** Refresh older snapshot-dated pages as prioritized by `review_due` queues and `watch_upstream.py` change signals.
2. **Focused Apple rejection playbooks:** Add standalone deep dives for Guideline 4.2 (minimum functionality), 4.8 (login services / Sign in with Apple), and generative AI moderation.
3. **Additional regional storefronts:** Expand beyond CN/EU/US/BR into UK Age Appropriate Design, Japan, South Korea, and Southeast Asia as needed.
