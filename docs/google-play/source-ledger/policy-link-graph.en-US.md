---
id: google-play.governance.policy-link-graph
platform: google-play
language: en-US
authority: operational
status: partial
kb_checked_at: 2026-12-05
review_due: 2027-01-05
regions: [global]
topics: [links, graph, audit, coverage]
source_url: https://support.google.com/googleplay/android-developer/
source_ids: [google-play.link-graph]
coverage_status: partial-summary
risk: medium
owner: docs-ops
---

# Google Play Policy Link Graph

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](policy-link-graph.zh-CN.md) · 📍 **Navigate:** [Google Play Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `operational` (Official operational guidance) · **Status:** `partial` · **Checked:** `2026-12-05` · **Review due:** `2027-01-05` · **Official source:** [Primary Source](https://support.google.com/googleplay/android-developer/)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

## Purpose

The reference directory contains a generated recursive link graph and URL audit artifacts. This repository keeps the decision boundary and a deterministic local-link check, while the weekly source-health job checks public external URLs. Generated graph files are intentionally not copied into authored content.

## Graph boundary

- **Nodes:** localized topic pages, source-registry entries, official policy/help pages, and explicit evidence links.
- **Edges:** Markdown links and front-matter source URLs.
- **Excluded:** images/CDN assets, same-page anchors, private Console states, generated HTML/CSV, and link descendants that were never opened.
- **Interpretation:** a link proves an evidence pointer exists; it does not prove that the target is current, applicable, or fully read.

## Checks

- `python3 scripts/check_links.py --root docs` checks repository-local links without network access.
- `python3 scripts/check_source_health.py --docs docs --registry data/sources/source-registry.md` checks public targets and records redirects, failures, and hashes.
- Coverage reports expose missing source metadata and review queue entries.

## Next upgrade

If the graph becomes a product input, persist a versioned JSON edge list with source ID, language, access class, checked date, and target type. Keep it separate from the authored Markdown and do not infer legal applicability from graph topology.
