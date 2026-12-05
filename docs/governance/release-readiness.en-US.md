---
id: governance.release-readiness
platform: shared
language: en-US
authority: operational
status: current
kb_checked_at: 2026-12-05
review_due: 2027-01-05
regions: [global]
topics: [release, review, bilingual, evidence]
source_url: https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub
coverage_status: governance-checklist
risk: high
owner: release
---

# Knowledge Base Release Readiness

Use this checklist before merging a policy import, translation update, navigation change, or site configuration change.

## Content and evidence

- [ ] The official source is reachable or the failure is documented.
- [ ] The page states its knowledge-base check date and separates effective dates from previews.
- [ ] Authority, status, scope, omissions, and access limits are accurate.
- [ ] No third-party text has been copied; summaries are original and attributed.

## Bilingual parity

- [ ] Every `.en-US.md` has a matching `.zh-CN.md`.
- [ ] Both pages share the same stable ID, platform, authority, and status.
- [ ] Dates, scope, obligations, evidence levels, and language gaps agree or are explained.

## Navigation and verification

- [ ] The page is linked from the relevant map.
- [ ] `python3 -m unittest discover -s tests -v` passes.
- [ ] `python3 scripts/validate_kb.py` passes.
- [ ] `python3 scripts/check_links.py --root docs` passes.
- [ ] `mkdocs build --strict` passes in the documented CI environment.

## Release decision

Product, engineering, privacy/legal, and release owners know what changed. High-risk topics have a follow-up date. The final decision rechecks the current [Apple App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) or [Google Play Policy Center](https://play.google.com/about/developer-content-policy/).
