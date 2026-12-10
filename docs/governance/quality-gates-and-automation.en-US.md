---
id: governance.quality-gates-automation
platform: shared
language: en-US
authority: editorial
status: current
kb_checked_at: 2026-12-07
review_due: 2027-03-07
regions: [global]
topics: [quality-gates, ci, source-health, coverage, automation]
coverage_status: governance-doc
risk: high
owner: docs-ops
---

# Quality Gates & Upstream Policy Watch

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](quality-gates-and-automation.zh-CN.md) · 📍 **Navigate:** [Docs Index](../README.en-US.md) · [Knowledge-Base Map](../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../README.en-US.md)
<!-- kb-nav-end -->

This document defines the repository's offline deterministic PR gates and scheduled upstream policy watch pipeline. Guiding principle: **automation enforces structural parity, link integrity, and upstream change detection; human reviewers decide policy meaning, scope, and legal boundaries.**

## 1. Deterministic Offline PR Gates

Every push and pull request runs `.github/workflows/validate-docs.yml` on Python 3.12 without network access:

```bash
python3 -m unittest discover -s tests -v
python3 scripts/validate_kb.py
python3 scripts/check_links.py --root .
python3 scripts/build_coverage_report.py --docs docs --output-dir build/coverage
```

- **`validate_kb.py`** enforces `.zh-CN.md` / `.en-US.md` pairing, globally unique topic `id`s, controlled vocabularies (`authority`, `status`, `risk`, `coverage_status`, `owner`), bilingual metadata parity, ISO date ordering, top in-page language switchers, and **zero orphan topic pages**.
- **`check_links.py --root .`** verifies relative Markdown paths across root and `docs/`, GFM `#anchor` slugs, and locale-consistent cross-links.
- **`build_coverage_report.py`** generates platform/status/risk counts and the 30-day review queue, publishing the Markdown table directly to GitHub Actions `$GITHUB_STEP_SUMMARY`.

## 2. Upstream Policy Watch Pipeline

`.github/workflows/source-health.yml` runs `scripts/watch_upstream.py` on a schedule and via manual dispatch:

1. **Feed & normalized fingerprint tracking:** Compares live responses against `data/watch/sources.json` and `data/watch/baseline.json` across Apple Developer News RSS, Apple App Review Guidelines update dates and section hashes, Google Play Policy Announcements, Policy Deadlines, and Consolidated Policy sections.
2. **Five-way signal classification:** Separates `CONTENT_CHANGED`, `NEW_ANNOUNCEMENT`, `NEW_LINK_DISCOVERED` (a new official link found in a monitored directory), `REVIEW_DUE`, and transient `ACCESS_ISSUE` (HTTP 429/timeouts are never treated as policy changes). The radar currently covers 41 official sources.
3. **Deduplicated GitHub Issue triage:** Publishes a visual Job Summary and opens/updates a single deduplicated maintenance Issue listing impacted `blob/main/...` files for human review, including newly discovered official links.

## 3. Daily Operations Automation Loop

- **Biweekly digest PRs:** `.github/workflows/biweekly-digest.yml` periodically generates bilingual digests, refreshes indexes, and opens or updates a pull request.
- **Online interactive store compliance calendar:** [Open the GitHub Pages calendar](https://lonelyasacloud.github.io/global-app-marketplace-compliance-hub/); `.github/workflows/deploy-calendar-pages.yml` verifies and deploys only `calendar/index.html` and `data/calendar/events.json`.
- **Multi-platform notifications:** `scripts/notify_webhook.py` adapts to Feishu, WeCom, DingTalk, Slack, Discord, and generic HTTPS Webhooks; it exits quietly when no secret is configured.
- **Local zero-idle-token gate:** `scripts/local_radar_agent_sync.py` writes no prompt and invokes no Agent when there is no alert; an actionable `[Policy Radar]` issue generates a controlled prompt and can invoke a local Agent CLI.
- **Reusable preflight Action:** `.github/actions/compliance-preflight` exposes the same repository compliance preflight rules for reuse in other projects.
