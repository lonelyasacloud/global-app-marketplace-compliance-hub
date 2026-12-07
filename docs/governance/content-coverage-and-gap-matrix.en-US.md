---
id: governance.content-coverage-gap-matrix
platform: shared
language: en-US
authority: editorial
status: current
kb_checked_at: 2026-12-07
review_due: 2027-03-07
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

- **Apple App Store six-domain coverage and rejection playbooks:** Review and release quality, privacy/ATT, monetization and subscriptions, children/age/UGC, regional storefronts, and operations; with completed `2.1/2.5.19`, `3.1.x`, `4.2/4.3`, `4.8`, and `1.2/5.1.2(i)` rejection deep dives.
- **Google Play seven-domain coverage and rejection triage:** Developer Distribution Agreement, Consolidated Policy, User Data/Data Safety, sensitive permissions, billing/external links, account and release operations, and regional/child safety; including the five-path `Action Required` email triage and common rejection playbooks.
- **Cross-platform matrices and verticals (`docs/shared/`):** Six paired horizontal comparison matrices covering privacy, account deletion, billing/external links, third-party SDKs, AIGC/UGC and related governance, plus five high-risk outbound vertical one-pagers.
- **Global market and age-signal maps (`docs/regions/`):** Nine paired topics covering mainland China, the EU, the United States, Brazil, Japan, South Korea, the UK, Southeast Asia, and U.S. state age assurance with the dual-store Age Signal API comparison.
- **Operations and delivery assets (`docs/operations/`):** A copy-ready template library, repository preflight skill, biweekly digest/Webhook loop, and local zero-idle-token Radar gate.

## Ongoing Expansion Priorities

1. **Snapshot freshness:** Roll snapshot topics through their `review_due` dates and refresh evidence-backed summaries on a continuous queue.
2. **Emerging-market expansion:** Add Middle East, India, and additional Latin American markets as product and regulatory needs arise.
3. **Scanner evolution:** Continue iterating preflight rules, exemptions, and evidence boundaries as new platform requirements land.
