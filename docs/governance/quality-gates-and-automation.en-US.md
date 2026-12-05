---
id: governance.quality-gates-automation
platform: shared
language: en-US
authority: operational
status: current
kb_checked_at: 2026-12-05
review_due: 2027-01-05
regions: [global]
topics: [quality-gates, ci, source-health, coverage, automation]
source_url: https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub
coverage_status: governance-summary
risk: high
owner: docs-ops
---

# Quality Gates and Automation

## Deterministic PR gates

Run these without network access:

```bash
python3 -m unittest discover -s tests -v
python3 scripts/validate_kb.py
python3 scripts/check_links.py --root docs
python3 scripts/build_coverage_report.py --docs docs --output-dir build/coverage
```

The CI workflows use Python 3.12 and upload the coverage artifact. `mkdocs build --strict` remains the site-rendering gate; it is not replaced by the Markdown link checker.

## Source health

`.github/workflows/source-health.yml` runs weekly and manually. `scripts/check_source_health.py` checks public URLs with bounded concurrency, preserves deterministic report order, and classifies HTTP errors, timeouts, network failures, and rate limits. It never rewrites content, logs in, or creates an issue automatically.

## Quality contract

- Every localized page has a matching pair and stable core metadata.
- New high-risk pages have a source, review date, scope, evidence boundary, owner, and risk label.
- Future dates are not written as current obligations.
- External reachability failures are review signals, not automatic policy changes.
- Human review decides policy meaning, translation strength, regional applicability, and legal conclusions.

## Current measurement gap

As of 2026-12-05, the coverage report shows zero localized pages missing front-matter `source_url`, `coverage_status`, or `owner`. The remaining gap is a stable source-ID catalog, anchor semantics, and per-source content-change detection; those are intentionally deferred beyond this minimum gate.
