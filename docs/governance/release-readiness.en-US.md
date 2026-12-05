---
id: governance.release-readiness
platform: shared
language: en-US
authority: editorial
status: current
kb_checked_at: 2026-12-05
review_due: 2027-01-05
regions: [global]
topics: [release, review, bilingual, evidence]
coverage_status: governance-doc
risk: high
owner: release
---

# Knowledge Base Release Readiness Checklist

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](release-readiness.zh-CN.md) · 📍 **Navigate:** [Docs Index](../README.en-US.md) · [Knowledge-Base Map](../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../README.en-US.md)
<!-- kb-nav-end -->

Use this checklist before merging new compliance topics, upstream source refreshes, bilingual edits, or navigation updates.

## 1. Content & Evidence Boundaries

- [ ] Primary official source URLs are reachable, or access restrictions are explicitly documented.
- [ ] `kb_checked_at` and `review_due` are recorded, and `future-dated` previews are separated from current rules.
- [ ] `authority`, `status`, `coverage_status`, `risk`, and `owner` accurately describe the page.
- [ ] Summaries are original and sanitized—no copied third-party passages, credentials, or private review notices.

## 2. Bilingual Parity & Native GitHub UX

- [ ] Every `.en-US.md` page has a matching `.zh-CN.md` page sharing the same `id`, `platform`, `authority`, `status`, `risk`, `owner`, and `regions`.
- [ ] Both pages include the top GitHub language switcher and parent-map navigation bar.
- [ ] Any lag between official English and Chinese source pages is explicitly noted.

## 3. Map Registration & Automated Gates

- [ ] New topics are listed in the relevant platform, regional, shared, or operations map (no orphan pages).
- [ ] `python3 -m unittest discover -s tests -v` passes.
- [ ] `python3 scripts/validate_kb.py` passes with zero errors.
- [ ] `python3 scripts/check_links.py --root .` passes with zero broken paths, anchors, or cross-locale drift.

## 4. Release Decision Reminder

Product, engineering, privacy/legal, and release owners are aligned on changes. Before submitting an app build, re-verify the live [Apple App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) or [Google Play Developer Policy Center](https://play.google.com/about/developer-content-policy/).
