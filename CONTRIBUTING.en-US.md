# Contributing

[简体中文](CONTRIBUTING.zh-CN.md) · [Bilingual entry](CONTRIBUTING.md)

This repository is a public bilingual compliance knowledge base. Sanitize all material before submission and provide an accessible source for every important conclusion.

## Documentation requirements

- Give each topic a stable ID and maintain `.en-US.md` and `.zh-CN.md` files.
- Record platform, region, evidence level, source update date, knowledge-base check date, and next review date.
- Keep official rules, official operational guidance, regulatory requirements, implementation advice, and community evidence separate.
- Do not copy third-party code or long source passages. Write original summaries and link to the source.
- Do not present community cases, internal experience, or legal advice as Apple or Google requirements.
- State conflicts, translation lag, unavailable pages, and historical requirements explicitly.

## Submission flow

1. Update both language files.
2. Check that the topic pair is complete and shares the required metadata.
3. Check source links and date semantics.
4. Run `python3 scripts/validate_kb.py` and `python3 scripts/check_links.py --root docs`.
5. Describe affected platforms, regions, risk, and topics in the change summary.

Use the issue forms for [new topics](.github/ISSUE_TEMPLATE/new-topic.yml), [source refreshes](.github/ISSUE_TEMPLATE/source-refresh.yml), and [translation reviews](.github/ISSUE_TEMPLATE/translation-review.yml). Before opening a pull request, run the full documented quality-gate command set, including `mkdocs build --strict` in the CI environment.

Never submit credentials, access tokens, customer data, internal app details, undisclosed vulnerabilities, or unapproved legal advice.
