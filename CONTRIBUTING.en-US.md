# Contributing

🌐 [简体中文](CONTRIBUTING.zh-CN.md) · [Bilingual entry](CONTRIBUTING.md) · 🏠 [Back to English Home](README.en-US.md)

This repository is a public bilingual compliance knowledge base optimized for native GitHub reading. Sanitize all material before submission (see [SECURITY.md](SECURITY.md)) and provide a verifiable source for every substantive conclusion.

## Documentation requirements

- Give each topic a stable `id` and maintain paired `.en-US.md` and `.zh-CN.md` files.
- Keep the top language-switcher and parent-map navigation bar beneath the H1 heading, and register every topic in its corresponding platform/region map.
- Record platform, region, authority level, status, knowledge-base check date (`kb_checked_at`), and next review date (`review_due`).
- Keep official normative rules, operational guidance, regulatory requirements, implementation advice, and community evidence strictly separate.
- Do not copy third-party code or long source passages. Write original summaries and link to the primary source.
- State conflicts, official translation lag, unavailable pages, and historical requirements explicitly.

## Submission flow

1. Update both language files and keep shared metadata fields aligned.
2. Verify source URLs, date semantics, and top navigation links.
3. Add or verify the topic entry in the relevant directory map so no orphan pages exist.
4. Run the offline deterministic quality gates before opening a pull request:

```bash
python3 -m unittest discover -s tests -v
python3 scripts/validate_kb.py
python3 scripts/check_links.py --root .
python3 scripts/build_coverage_report.py --docs docs --output-dir build/coverage
```

Use the issue forms for [new topics](.github/ISSUE_TEMPLATE/new-topic.yml), [source refreshes](.github/ISSUE_TEMPLATE/source-refresh.yml), and [translation reviews](.github/ISSUE_TEMPLATE/translation-review.yml). Never submit credentials, access tokens, customer data, internal app details, undisclosed vulnerabilities, or private review correspondence.
