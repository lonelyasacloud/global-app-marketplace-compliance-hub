## Change summary

- What changed:
- Platforms/regions affected:
- Risk level: `low` / `medium` / `high`

## Evidence and dates

- [ ] Official or clearly identified source URL is present in front matter or the body.
- [ ] `kb_checked_at`, `review_due`, and any `effective_date`/`deadline` use the correct date semantics.
- [ ] Current, future-dated, historical, partial, and unavailable-source boundaries are explicit.
- [ ] No credentials, customer data, private notices, or confidential vendor material is included.

## Bilingual and navigation checks

- [ ] Every changed `.en-US.md` page has a matching `.zh-CN.md` page.
- [ ] Paired pages agree on stable `id`, platform, authority, and status.
- [ ] Scope, obligations, dates, evidence level, and translation gaps agree or are explained.
- [ ] The page is linked from the relevant platform, regional, operations, or governance map.

## Verification

- [ ] `python3 -m unittest discover -s tests -v`
- [ ] `python3 scripts/validate_kb.py`
- [ ] `python3 scripts/check_links.py --root docs`
- [ ] `python3 scripts/build_coverage_report.py --docs docs --output-dir build/coverage`
- [ ] `mkdocs build --strict` (or CI will provide the evidence when MkDocs is unavailable locally)

## Release and review

- [ ] High-risk changes have privacy/legal, platform, engineering, regional, or release-owner review as appropriate.
- [ ] The final release decision will re-open the live official source.
