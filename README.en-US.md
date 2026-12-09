# Global App Marketplace Compliance Hub

🌐 **Language:** [简体中文](README.zh-CN.md) · [Bilingual Overview](README.md)

[![Validate knowledge base](https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub/actions/workflows/validate-docs.yml/badge.svg)](https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub/actions/workflows/validate-docs.yml)
[![Policy radar & source health](https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub/actions/workflows/source-health.yml/badge.svg)](https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub/actions/workflows/source-health.yml)
[![License: CC BY 4.0 & MIT](https://img.shields.io/badge/License-CC%20BY%204.0%20%26%20MIT-blue.svg)](LICENSE)

A source-backed, bilingual compliance knowledge base for global mobile app releases across **Apple App Store** and **Google Play**—designed for native GitHub reading, fast navigation, deterministic validation, and continuous upstream policy monitoring.

> [!IMPORTANT]
> **Scope & Disclaimer:** This repository provides original operational summaries, release checklists, and official source navigation. It does **not** replace live Apple, Google, regulatory, or legal texts, and it does **not** guarantee review approval. Always re-open the linked primary source before making a release decision.

---

## 🚀 Start Here by Scenario

| Your current task | Recommended entry |
| --- | --- |
| Explore the hub for the first time | [Knowledge-Base Map](docs/navigation/knowledge-base-map.en-US.md) · [Docs Root](docs/README.en-US.md) |
| 🗓️ Track store compliance milestones and countdowns | [Store Compliance Calendar & Countdowns](docs/operations/deadlines/README.en-US.md) · [Interactive Monthly Calendar](https://lonelyasacloud.github.io/global-app-marketplace-compliance-hub/) |
| 🧭 Triage work and close the evidence loop | [Field Playbooks (Methodology Samples)](docs/operations/field-playbooks/README.en-US.md) |
| Run a final check before app submission | [Pre-Submission Quick Check](docs/operations/pre-submission/quick-check.en-US.md) |
| Compare iOS & Android obligations side by side | [Shared Controls & Cross-Platform Matrices](docs/shared/README.en-US.md) |
| Look up Apple App Store review & privacy rules | [Apple App Store Categorized Map](docs/apple-app-store/README.en-US.md) |
| Look up Google Play policies, permissions & Console rules | [Google Play 7-Domain Categorized Map](docs/google-play/README.en-US.md) |
| Check regional rules (China, EU, US, Brazil, and new growth markets) | [9-pair Global Regional & Age-Assurance Maps](docs/regions/README.en-US.md) |
| Respond to an app rejection, warning, or enforcement | [Rejection & Appeals Playbook](docs/operations/rejection-and-appeals/README.en-US.md) |
| Track upcoming effective dates and migration windows | [Policy Deadlines & Previews](docs/operations/deadlines/README.en-US.md) |
| Share bi-weekly policy updates with product & eng | [Bi-Weekly Compliance Digests](docs/operations/digests/README.en-US.md) · [Latest Issue (2026-12-06)](docs/operations/digests/2026-12-06-biweekly-digest.en-US.md) |
| Configure policy radar, digest PRs, and team notifications | [Automated Radar, Digest PRs & Webhooks](docs/operations/automation/automation-and-webhooks.en-US.md) |
| Scan a local iOS / Android repo before submission | [Repo Compliance Preflight Skill & Static Scanner](docs/operations/preflight-skill/preflight-skill.en-US.md) |
| Copy submission, appeal, and compliance UI text | [Copy-Paste Template Library](docs/operations/templates/README.en-US.md) |

---

## ✨ Tier-1 Release Readiness Capabilities

- **🗓️ Store Compliance Calendar ↔ 🧭 Field Playbooks:** use the [Store Compliance Calendar](docs/operations/deadlines/README.en-US.md) for *when* and the [Field Playbooks](docs/operations/field-playbooks/README.en-US.md) for *how to triage, decide, and close with minimum evidence*; the [Interactive Monthly Calendar](https://lonelyasacloud.github.io/global-app-marketplace-compliance-hub/) adds month navigation, filters, and live countdowns.
- **Apple high-frequency rejection playbooks:** [Rejection map](docs/apple-app-store/rejections/README.md) covers integrity and hardware demos, WebView/template apps, Sign in with Apple, and UGC plus third-party LLM consent paths.
- **Google Play `Action Required` triage:** [Email triage guide](docs/google-play/action-required-email-triage/action-required-email-triage.en-US.md) separates five response tracks, the 30-second phishing verification gate, and countdown handling; [common rejection playbooks](docs/google-play/common-rejection-playbooks/common-rejection-playbooks.en-US.md) cover stale test-track artifacts, test accounts, sensitive permissions, Data Safety, SDK, and metadata remediation.
- **Cross-platform matrices:** [Third-party SDK governance](docs/shared/sdk-governance/third-party-sdk-compliance-matrix.en-US.md) and [AIGC/UGC moderation](docs/shared/ai-and-ugc/aigc-and-ugc-moderation-matrix.en-US.md) map Apple Privacy Manifest/ATT controls to Google Play SDK Index/Data Safety controls.
- **One-line GitHub Action integration:** `uses: lonelyasacloud/global-app-marketplace-compliance-hub/.github/actions/compliance-preflight@main`; see the [Action definition](.github/actions/compliance-preflight/action.yml).

## 🚦High-Risk Verticals & Monetization Rejections

- **Apple `3.1.x` monetization rejection playbook:** [Paywalls, IAP, `3.1.3` qualification, and anti-circumvention boundaries](docs/apple-app-store/rejections/guideline-3-1-x-monetization-and-steering.en-US.md).
- **Five outbound vertical one-pagers:** [AI companions & generative apps](docs/shared/verticals/ai-companion-and-generative-apps.en-US.md) · [Short drama & content subscriptions](docs/shared/verticals/short-drama-and-content-subscriptions.en-US.md) · [Voice chat, live social & tipping](docs/shared/verticals/voice-chat-live-and-social-tipping.en-US.md) · [Fintech lending & Crypto/NFT](docs/shared/verticals/fintech-lending-and-crypto.en-US.md) · [VPN, network utilities & health hardware](docs/shared/verticals/vpn-utility-and-health-hardware.en-US.md).

## 🌏 Global Regional & Age-Assurance Maps (9 Bilingual Pairs)

- [China mainland](docs/regions/china/apple-app-store-release.en-US.md) · [European Union / EEA](docs/regions/eu/app-marketplace-release.en-US.md) · [US storefront](docs/regions/us/app-marketplace-release.en-US.md) · [US State Age Assurance & Age Signal APIs](docs/regions/us/state-age-assurance-and-apis.en-US.md)
- [Japan](docs/regions/japan/app-marketplace-release.en-US.md) · [South Korea](docs/regions/south-korea/app-marketplace-release.en-US.md) · [United Kingdom](docs/regions/uk/app-marketplace-release.en-US.md) · [Southeast Asia (Indonesia / Vietnam / Singapore)](docs/regions/southeast-asia/app-marketplace-release.en-US.md) · [Brazil](docs/regions/brazil/app-marketplace-release.en-US.md)
- The age-assurance map separates Apple `DeclaredAgeRange` and Google Play `Age Signals` implementation, statutory dates, litigation/injunction posture, platform API obligations, and privacy boundaries. It is an engineering and release-planning entry point, not legal advice.

## 🗂️ Repository Directory Guide

- **[docs/apple-app-store/](docs/apple-app-store/README.en-US.md)** — App Review Guidelines summary, Privacy Manifest, Required Reason API, App Privacy Details, ATT, In-App Purchase, auto-renewable subscriptions, external purchase, account deletion, children/UGC, age ratings, regional terms, and submission workflows.
- **[docs/google-play/](docs/google-play/README.en-US.md)** — Organized into 7 domains covering the Developer Distribution Agreement, Consolidated Policy, User Data, Data Safety, sensitive permissions, Play Billing & external links, child safety & Families, Play Console & publishing, appeals, and historical policy archives.
- **[docs/shared/](docs/shared/README.en-US.md)** — Cross-platform privacy baseline plus side-by-side crosswalks for Privacy Details ↔ Data Safety, dual-store account deletion, and billing/external-purchase rules.
- **[docs/regions/](docs/regions/README.en-US.md)** — 9 paired regional topics covering China mainland, the EU, the US (including state age APIs), Japan, South Korea, the UK, Southeast Asia (Indonesia / Vietnam / Singapore), and Brazil.
- **[docs/operations/](docs/operations/)** — Pre-submission release gate, policy deadline governance, rejection/appeal response workflows, and automated digest operations.
- **[docs/governance/](docs/governance/)** — [Source & Editorial Policy](docs/governance/source-and-editorial-policy.en-US.md), [Coverage & Gap Matrix](docs/governance/content-coverage-and-gap-matrix.en-US.md), [Quality Gates & Automation](docs/governance/quality-gates-and-automation.en-US.md), and [Release Readiness](docs/governance/release-readiness.en-US.md).
- **[data/](data/)** — Human-readable [Source Registry](data/sources/source-registry.md), upstream policy watch definitions (`data/watch/`), and baseline snapshot inventories.
- **[scripts/](scripts/README.md)** — Zero-dependency Python 3.12 tools for metadata validation, local link & anchor verification, GitHub UX normalization, index generation, digest drafting, coverage reporting, and upstream policy change detection.
- **[skills/](skills/README.md)** — Plug-and-play AI Agent Skill ([app-store-compliance-preflight](skills/app-store-compliance-preflight/README.md)) and read-only static iOS/Android project scanner.

---

## 🏷️ Authority & Evidence Model

Every topic is maintained as a `.zh-CN.md` / `.en-US.md` pair with a stable `id`, check date (`kb_checked_at`), next review date (`review_due`), `risk`, and `authority`:

- `normative`: Current binding official platform rule or developer agreement.
- `operational`: Official Console help, declaration steps, or workflow guidance.
- `regulatory`: Statute, regulation, or supervisory authority guidance.
- `implementation-note`: Official Android/Apple engineering guidance (not policy eligibility).
- `community`: Practitioner case evidence used for test discovery only.
- `historical`: Archived change notices or retired programs.
- `editorial`: Curated maps, comparison tables, and repository governance docs.

---

## 🛡️ Quality Gates & Upstream Policy Watch

Run deterministic offline checks before opening a pull request:

```bash
python3 -m unittest discover -s tests -v
python3 scripts/validate_kb.py
python3 scripts/check_links.py --root .
python3 scripts/build_coverage_report.py --docs docs --output-dir build/coverage
```

Scheduled runs of `scripts/watch_upstream.py` (`.github/workflows/source-health.yml`) monitor Apple Developer News RSS, App Review Guidelines, Google Play policy announcements/deadlines, normalized upstream fingerprints, and local `review_due` queues—publishing Job Summaries and opening deduplicated review issues when upstream changes are detected.

See [Automated Radar, Digest PRs & Webhooks](docs/operations/automation/automation-and-webhooks.en-US.md) for the maintenance loop: optionally set the `COMPLIANCE_WEBHOOK_URL` GitHub Secret, let `biweekly-digest.yml` open reviewable digest PRs, and use `local_radar_agent_sync.py` as a zero-idle-token local Agent gate.

Read [CONTRIBUTING.en-US.md](CONTRIBUTING.en-US.md) and [SECURITY.md](SECURITY.md) before contributing.

---

## About LonelyCloud Labs

Initiated and maintained by **LonelyCloud Labs**, an independent software and research lab focused on privacy compliance, regulatory research, and practical developer tools. Licensed under [CC BY 4.0 & MIT](LICENSE).
