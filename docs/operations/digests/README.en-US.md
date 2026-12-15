---
id: operations.digests.index
platform: operations
language: en-US
authority: editorial
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [digests, changelog, announcements, release, operations]
coverage_status: editorial-index
risk: medium
owner: operations
---

# Bi-Weekly Compliance Digests & Team Broadcast Hub

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](README.zh-CN.md) · 📍 **Navigate:** [Docs Index](../../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

This directory archives **Apple App Store and Google Play compliance change digests**, pairing an **engineering/product impact matrix** with **ready-to-copy team broadcast cards** (use GitHub's code-block Copy button to paste directly into Slack, Teams, Feishu, WeCom, or release emails).

See [Automated Radar, Digest PRs & Webhooks](../automation/automation-and-webhooks.en-US.md) for the closed loop: the cloud workflow places each new digest in a pull request, `COMPLIANCE_WEBHOOK_URL` optionally forwards the PR and broadcast card to a team channel, and [`local_radar_agent_sync.py`](../../../scripts/local_radar_agent_sync.py) invokes a local Agent only when a `[Policy Radar]` alert exists.

## Published Digests

| Issue Date | Window & Key Updates | English Digest | 中文简报 |
| --- | --- | --- | --- |
| **2026-12-15** | 2026-12-06 – 2026-12-15: 129 recently verified and upcoming topics | [Read & Copy Broadcast](2026-12-15-biweekly-digest.en-US.md) | [简体中文](2026-12-15-biweekly-digest.zh-CN.md) |
| **2026-12-06** | 2026-11-17 – 2026-12-06: Apple April 2027 SDK 27 + iOS 15 gate, Apple Tax/SaaS attributes & storefront price updates, Google Play Trader Status (Feb 1 deadline / Mar 1 global contact display), Google Play Game Foldable Apr/Aug 2027 preview | [Read & Copy Broadcast](2026-12-06-biweekly-digest.en-US.md) | [简体中文](2026-12-06-biweekly-digest.zh-CN.md) |

## Generate Next Digest Draft Automatically

After adding or refreshing topics in the hub, generate a bilingual digest draft and broadcast card via:

```bash
python3 scripts/build_digest_draft.py --auto-since --write-docs --skip-if-empty --broadcast-out build/digest/broadcast.txt
```

Related pages: [Policy Deadlines & Upcoming Timeline](../deadlines/README.en-US.md) · [Pre-Submission Quick Check](../pre-submission/quick-check.en-US.md)
