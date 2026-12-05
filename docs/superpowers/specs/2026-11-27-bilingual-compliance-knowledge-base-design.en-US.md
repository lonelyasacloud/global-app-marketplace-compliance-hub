---
id: internal.design.bilingual-compliance-knowledge-base
platform: shared
language: en-US
authority: editorial
status: current
kb_checked_at: 2026-12-05
review_due: 2027-03-05
regions: [global]
topics: [architecture, bilingual, docs-as-code, mkdocs]
source_url: https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub/blob/main/docs/superpowers/specs/2026-11-27-bilingual-compliance-knowledge-base-design.md
coverage_status: internal-design-summary
risk: low
owner: docs-ops
---

# Bilingual Compliance Knowledge Base Design

[简体中文](2026-11-27-bilingual-compliance-knowledge-base-design.zh-CN.md) · [Canonical mixed-language design](2026-11-27-bilingual-compliance-knowledge-base-design.md)

This is the English reading entry for the original design record. It describes the repository as a single authored Markdown source, GitHub as the review layer, and MkDocs as the reading and search layer.

## Product shape

The public experience has four entry paths: Apple App Store, Google Play, regional requirements, and operational workflows. Topic pages expose platform, language, authority, status, review date, effective date, source links, coverage boundaries, and related release controls.

## Content contract

Every localized page uses a stable ID and a paired `.en-US.md` / `.zh-CN.md` filename. Normative summaries link to official sources; future-dated requirements remain future-dated; editorial translations are labelled when the official Chinese page differs.

## Delivery phases

The original design covers the content contract, bilingual navigation and demo, the static documentation site, and the operating model. It deliberately excludes a database, CMS, customer evidence storage, approval guarantee, and automatic policy conclusions.

## Current status

The later operations-upgrade design and plan supersede the initial rollout details. This page is an internal development record, not a platform policy source.
