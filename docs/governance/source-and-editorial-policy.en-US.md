---
id: governance.source-editorial-policy
platform: shared
language: en-US
authority: editorial
status: current
kb_checked_at: 2026-12-05
review_due: 2027-01-05
regions: [global]
topics: [sources, editorial, translation, public-repository]
coverage_status: governance-doc
risk: high
owner: docs-ops
---

# Source and Editorial Policy

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](source-and-editorial-policy.zh-CN.md) · 📍 **Navigate:** [Docs Index](../README.en-US.md) · [Knowledge-Base Map](../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../README.en-US.md)
<!-- kb-nav-end -->

## Evidence levels

- **Normative:** current Apple/Google rule, agreement, or official policy.
- **Operational:** official help, Console, submission, or workflow guidance.
- **Regulatory:** law, regulator, or government source.
- **Implementation note:** practical advice derived from sources and labelled as advice.
- **Community evidence:** used to discover test cases only.
- **Historical:** superseded, archived, or older translation used for change history.

## Source record

High-risk conclusions record URL, publisher/title, source language, source update date, knowledge-base review date, status, platform/region, reviewer, and unresolved questions. A page may contain a summary, but the official source remains the authority.

The `status` in topic frontmatter describes the rule-page lifecycle (for example, `current` / `future-dated`); `data/sources/source-registry.md` uses `status` for upstream-source verification/monitoring state. The vocabularies are independent and must not be conflated.

For official Google Chinese links, `support.google.com` should use the readable `hl=zh-Hans` parameter and `developer.android.com` should use `hl=zh-cn`. Keep these Chinese convenience links in `source_url_zh` or body convenience references; the primary `source_url` remains English.

## Translation and conflict

English and Chinese pages share a stable ID but are not assumed to be identical. If an official localized page lags, state the gap and label editorial translation. When sources conflict, keep obligations separate; do not merge platform policy, local law, community evidence, and internal controls into one rule.

## Public-repository safety

Never publish credentials, customer data, private legal advice, unreleased enforcement details, private support notices, or confidential vendor materials.
