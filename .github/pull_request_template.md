## Change summary

- What changed:
- Platforms/regions affected:
- Risk level: `low` / `medium` / `high`

## Evidence and dates

- [ ] Official or clearly identified source URL is present in front matter and body.
- [ ] `kb_checked_at`, `review_due`, and any `effective_date`/`deadline` use the correct date semantics.
- [ ] Current, future-dated, historical, partial, and unavailable-source boundaries are explicit.
- [ ] No credentials, customer data, private notices, or confidential vendor material is included.

## Bilingual and GitHub navigation checks

- [ ] Every changed `.en-US.md` page has a matching `.zh-CN.md` page.
- [ ] Paired pages agree on stable `id`, platform, authority, status, risk, owner, and regions.
- [ ] Both pages expose the top GitHub language switcher and parent map navigation bar.
- [ ] The topic is linked from the relevant platform, regional, shared, operations, or governance map (no orphan pages).

## Verification

- [ ] `python3 -m unittest discover -s tests -v`
- [ ] `python3 scripts/validate_kb.py`
- [ ] `python3 scripts/check_links.py --root .`
- [ ] `python3 scripts/build_coverage_report.py --docs docs --output-dir build/coverage`

## Release and review

- [ ] High-risk changes have privacy/legal, platform, engineering, regional, or release-owner review as appropriate.
- [ ] The final release decision will re-open the live official source.
