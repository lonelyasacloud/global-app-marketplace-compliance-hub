# Global App Marketplace Compliance Hub

[简体中文](README.zh-CN.md) · [Bilingual root entry](README.md)

A bilingual, source-backed knowledge base for global mobile app marketplace compliance across Apple App Store and Google Play.

## Start here

- [Knowledge-base map](docs/navigation/knowledge-base-map.en-US.md)
- [Pre-submission quick check](docs/operations/pre-submission/quick-check.en-US.md)
- [Apple App Store map](docs/apple-app-store/README.en-US.md)
- [Google Play map](docs/google-play/README.en-US.md)
- [Shared controls](docs/shared/README.en-US.md)
- [Regional requirements](docs/regions/README.en-US.md)
- [Rejection and appeals](docs/operations/rejection-and-appeals/README.en-US.md)

## What this repository contains

- Original operational summaries, not copied policy text.
- Official-source navigation and dated evidence boundaries.
- Release checklists, deadlines, source records, and bilingual topic pairs.
- Automated validation, local-link checking, coverage reporting, and scheduled source-health review.

The current content set contains 128 localized topic pairs plus localized design and implementation records. The snapshots are evidence inventories, not live-policy guarantees; re-open the current official source before making a release decision.

## Governance

- [Coverage and gap matrix](docs/governance/content-coverage-and-gap-matrix.en-US.md)
- [Quality gates and automation](docs/governance/quality-gates-and-automation.en-US.md)
- [Release readiness](docs/governance/release-readiness.en-US.md)
- [Source and editorial policy](docs/governance/source-and-editorial-policy.en-US.md)
- [Operations upgrade design](docs/superpowers/specs/2026-12-05-knowledge-base-operations-upgrade-design.en-US.md)
- [Implementation plan](docs/superpowers/plans/2026-12-05-knowledge-base-operations-upgrade.en-US.md)

## Quality gates

```bash
python3 scripts/validate_kb.py
python3 scripts/check_links.py --root docs
python3 -m unittest discover -s tests -v
mkdocs build --strict
```

Read [CONTRIBUTING.en-US.md](CONTRIBUTING.en-US.md) before adding or changing content. This project is operational guidance, not legal advice or an approval guarantee.

## Official starting points

- [Apple App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)
- [Google Play Developer Policy Center](https://play.google.com/about/developer-content-policy/)
