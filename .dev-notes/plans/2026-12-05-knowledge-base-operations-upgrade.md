# Knowledge Base Operations Upgrade Implementation Plan

Language versions: [English](2026-12-05-knowledge-base-operations-upgrade.en-US.md) · [简体中文](2026-12-05-knowledge-base-operations-upgrade.zh-CN.md)。This canonical plan remains as an internal record; maintain localized reading entries for user-facing access.

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 将现有双语文档仓库升级为具备可验证内容契约、来源健康检查、覆盖率报告和结构化运营目录的合规知识基础设施。

**Architecture:** 保留 `docs/` 作为政策摘要和双语页面的唯一内容源；使用 `data/catalog/` 保存跨页面来源、日期和地区的结构化记录；使用确定性脚本阻断 PR，使用独立的网络健康工作流定期发现外部来源变化；所有报告和站点均由仓库内容生成，不反向成为第二套正文。

**Tech Stack:** Python 3.12、Python 标准库 `unittest`、YAML front matter、Markdown、MkDocs Material、GitHub Actions、GitHub Pages。

**Spec:** `docs/superpowers/specs/2026-12-05-knowledge-base-operations-upgrade-design.md`

> **Implementation status (2026-12-05):** The first content-and-operations wave is now implemented in this worktree. It produced 128 localized English/Chinese pairs, migrated the legacy pages to source/date/coverage/owner metadata, added deterministic validation, local-link checks, coverage reporting, and weekly source-health reporting, and added the first Apple high-risk and EU/US/Brazil regional maps. The implementation intentionally uses `data/sources/source-registry.md` plus page front matter as the current source-identity layer; the separate `data/catalog/*.yml` files described below are deferred until the source-ID vocabulary is stable. The internal `docs/superpowers/` plan/spec artifacts remain development records rather than public policy topics.

This status note records the implementation deviation so future work does not mistake the original catalog design for an already-landed interface.

## Global Constraints

- `docs/` 是政策摘要、执行建议、证据说明和覆盖边界的唯一人工内容源。
- 每个 `.en-US.md` 页面必须有同 stem 的 `.zh-CN.md` 页面，并且双语页面共享 `id`、平台、权威级别和状态。
- `normative` 页面必须暴露官方来源 Markdown 链接；来源访问失败必须显式记录。
- `future-dated`、`historical`、`partial` 和 `superseded` 不得被自动归类为 `current`。
- `kb_checked_at`、`review_due`、`effective_date` 和 `deadline` 必须保持不同语义。
- 网络检查不得登录、提交表单、运行 App 或写入客户数据。
- 生成报告写入构建目录或 CI artifact，不与人工维护的 Markdown 正文混用。
- 新建页面统一使用 `implementation-note`；旧 `implementation` 只在迁移周期内兼容。

## Review Focus

- 缺少语言配对或 stem 相同但 `id` 不同：测试必须报告两个文件和字段差异。
- `review_due` 早于 `kb_checked_at` 或日期格式非法：测试必须失败，而不是静默忽略。
- 规范性页面只有第三方/社区链接：测试必须要求官方来源或明确的覆盖说明。
- 未来生效日期被写入 `status: current`：测试必须保留日期语义并报告冲突。
- 外部链接超时、重定向或 HTTP 429：PR 离线门禁不能误报网络故障，来源健康报告必须记录访问状态。

---

### Task 1: Formalize the metadata and pairing contract

**Files:**
- Modify: `scripts/validate_kb.py`
- Create: `tests/test_validate_kb.py`
- Create: `tests/fixtures/validator/valid-page.en-US.md`
- Create: `tests/fixtures/validator/valid-page.zh-CN.md`
- Create: `tests/fixtures/validator/invalid-pair.en-US.md`
- Create: `tests/fixtures/validator/invalid-pair.zh-CN.md`
- Modify: `.github/workflows/validate-docs.yml`

**Interfaces:**
- Consumes: all localized Markdown pages below `docs/` and isolated fixture pages.
- Produces: deterministic file-level validation errors and exit code `1` on invalid metadata.
- Required helpers: `parse_front_matter(text: str) -> dict[str, str]`, `validate_page(path: Path) -> list[str]`, `validate_pairs(pages: dict[str, dict[str, Path]]) -> list[str]`.

- [ ] **Step 1: Write failing unit tests for pair parity.** Assert that matching stems with different `id`, `platform`, `authority`, or `status` fail and that the error names both paths.
- [ ] **Step 2: Write failing unit tests for date semantics.** Assert that invalid ISO dates, `review_due < kb_checked_at`, and `future-dated` without an effective-date explanation fail.
- [ ] **Step 3: Implement `parse_front_matter` and `validate_page` in `scripts/validate_kb.py`.** Keep the parser limited to the repository's scalar and simple list fields; do not add a full YAML dependency solely for validation.
- [ ] **Step 4: Implement `validate_pairs`.** Compare the required parity fields after parsing both localized files.
- [ ] **Step 5: Run the focused tests.** Run `python3 -m unittest tests.test_validate_kb -v`; expected: PASS.
- [ ] **Step 6: Run the repository validator.** Run `python3 scripts/validate_kb.py`; expected: `102 English pages, 102 Chinese pages, 102 pairs` with no errors.
- [ ] **Step 7: Commit.** Use `ci: strengthen bilingual metadata contract`.

### Task 2: Add source identity and deterministic internal-link checks

**Files:**
- Create: `data/catalog/sources.yml`
- Create: `scripts/check_links.py`
- Create: `tests/test_check_links.py`
- Modify: `scripts/validate_kb.py`
- Modify: `docs/governance/source-and-editorial-policy.md`
- Modify: `.github/workflows/validate-docs.yml`

**Interfaces:**
- Consumes: Markdown links, local paths, page `source_ids`, and `data/catalog/sources.yml`.
- Produces: `check_links.py --root docs` exit code `0/1` and a concise report of unresolved local targets or unknown source IDs.
- Source record shape: `source_id`, `publisher`, `title`, `url`, `source_language`, `authority`, `checked_at`, `status`.

- [ ] **Step 1: Write a fixture with a valid local link, a broken local link, and an unknown `source_id`.** Assert each error is classified separately.
- [ ] **Step 2: Populate `data/catalog/sources.yml` with the source families already listed in `data/sources/source-registry.md`.** Preserve the existing human-readable registry; do not copy policy prose.
- [ ] **Step 3: Implement local Markdown target resolution.** Resolve links relative to the linking file, ignore external URLs, and report anchors separately from missing files.
- [ ] **Step 4: Implement source-ID validation.** Require every newly created high-risk page to reference a known source record; keep a migration warning for legacy pages without `source_ids`.
- [ ] **Step 5: Run `python3 -m unittest tests.test_check_links -v`.** Expected: PASS.
- [ ] **Step 6: Add the link check after `validate_kb.py` in `.github/workflows/validate-docs.yml`.** Expected: PRs fail on deterministic local-link or catalog-ID errors.
- [ ] **Step 7: Commit.** Use `ci: validate source identities and internal links`.

### Task 3: Add review freshness and source-health reporting

**Files:**
- Create: `scripts/check_source_health.py`
- Create: `tests/test_source_health.py`
- Create: `.github/workflows/source-health.yml`
- Modify: `docs/governance/release-readiness.md`
- Modify: `README.md`

**Interfaces:**
- Consumes: `data/catalog/sources.yml`, public source URLs, page `review_due` values, and an optional URL allowlist.
- Produces: JSON and Markdown reports containing `url`, `http_status`, `final_url`, `checked_at`, `content_hash` when available, `failure_class`, and `needs_review`.
- CLI: `python3 scripts/check_source_health.py --catalog data/catalog/sources.yml --output-dir build/source-health`.

- [ ] **Step 1: Write tests for offline classification.** Test timeout, redirect, HTTP 429, HTTP 404, and successful responses through an injectable HTTP client; do not make unit tests depend on the internet.
- [ ] **Step 2: Implement retry and timeout policy.** Use bounded retries, a clear user agent, no authentication, and no form submission; classify access failure separately from source-content change.
- [ ] **Step 3: Implement review-due evaluation.** Produce `upcoming`, `due`, and `overdue` buckets without changing page status automatically.
- [ ] **Step 4: Add a weekly scheduled workflow.** Upload the report as an artifact; keep external failures advisory until maintainers approve a blocking policy.
- [ ] **Step 5: Document the operator response.** A changed hash or broken source creates a review item; it never automatically edits a policy page.
- [ ] **Step 6: Run focused tests and inspect the artifact schema.** Run `python3 -m unittest tests.test_source_health -v`; expected: PASS.
- [ ] **Step 7: Commit.** Use `ops: add scheduled source health reporting`.

### Task 4: Introduce structured deadlines and region catalogs

**Files:**
- Create: `data/catalog/deadlines.yml`
- Create: `data/catalog/regions.yml`
- Create: `scripts/build_coverage_report.py`
- Create: `tests/test_coverage_report.py`
- Modify: `docs/operations/deadlines/README.md`
- Modify: `docs/regions/README.md`

**Interfaces:**
- Deadline record: `deadline_id`, `title`, `kind`, `platform`, `regions`, `audience`, `effective_date`, `deadline_date`, `source_ids`, `status`, `last_checked`.
- Region record: `region_id`, `name`, `storefronts`, `covered_users`, `status`, `topic_ids`, `source_ids`, `owner`, `last_checked`.
- Report CLI: `python3 scripts/build_coverage_report.py --docs docs --sources data/catalog/sources.yml --deadlines data/catalog/deadlines.yml --regions data/catalog/regions.yml --output-dir build/coverage`.

- [ ] **Step 1: Write fixture catalogs for one current deadline, one future deadline, one historical deadline, and one uncovered region.** Assert the report keeps these states distinct.
- [ ] **Step 2: Add the initial catalog entries from the existing Apple and Google snapshot inventories.** Preserve all source dates and access boundaries; do not infer missing dates.
- [ ] **Step 3: Implement report aggregation.** Report page counts by platform, authority, status, owner, region, and review bucket; report pages missing source IDs and coverage labels.
- [ ] **Step 4: Link the generated report from the governance documentation.** Treat the report as generated output, not an authored policy page.
- [ ] **Step 5: Run `python3 -m unittest tests.test_coverage_report -v`.** Expected: PASS.
- [ ] **Step 6: Run the report against the repository.** Expected: output contains 102 bilingual pairs, the Apple gap list, the regional gap list, and the snapshot boundary notes.
- [ ] **Step 7: Commit.** Use `ops: add structured deadline and region catalogs`.

### Task 5: Maintain the coverage and gap matrix

**Files:**
- Modify: `docs/governance/content-coverage-and-gap-matrix.md`
- Modify: `README.md`
- Modify: `docs/README.md`

**Interfaces:**
- Consumes: generated coverage report, snapshot inventories, and manually verified content-gap decisions.
- Produces: a human-readable matrix with priority, current coverage, evidence boundary, owner role, next action, and review trigger.

- [ ] **Step 1: Reconcile each matrix row with an actual repository path or an explicit missing-path marker.** Do not use a topic title without a link or documented absence.
- [ ] **Step 2: Mark P0/P1/P2 based on release risk, not page popularity.** P0 is correctness/freshness infrastructure; P1 is high-risk platform or regional coverage; P2 is breadth and convenience.
- [ ] **Step 3: Add a “last checked” and “next trigger” column.** A trigger may be a platform announcement, source change, effective date, or scheduled review.
- [ ] **Step 4: Link the matrix from both repository entry points.** Expected: a new reader can find gaps and maintenance rules from `README.md`.
- [ ] **Step 5: Commit.** Use `docs: add coverage and gap operating matrix`.

### Task 6: Close the first Apple high-risk content wave

**Files:**
- Create: `docs/apple-app-store/privacy/privacy-manifest.en-US.md`
- Create: `docs/apple-app-store/privacy/privacy-manifest.zh-CN.md`
- Create: `docs/apple-app-store/privacy/required-reason-api.en-US.md`
- Create: `docs/apple-app-store/privacy/required-reason-api.zh-CN.md`
- Create: `docs/apple-app-store/privacy/app-privacy-details.en-US.md`
- Create: `docs/apple-app-store/privacy/app-privacy-details.zh-CN.md`
- Create: `docs/apple-app-store/privacy/app-tracking-transparency.en-US.md`
- Create: `docs/apple-app-store/privacy/app-tracking-transparency.zh-CN.md`
- Create: `docs/apple-app-store/payments/in-app-purchase.en-US.md`
- Create: `docs/apple-app-store/payments/in-app-purchase.zh-CN.md`
- Create: `docs/apple-app-store/payments/subscriptions.en-US.md`
- Create: `docs/apple-app-store/payments/subscriptions.zh-CN.md`
- Create: `docs/apple-app-store/payments/external-purchase.en-US.md`
- Create: `docs/apple-app-store/payments/external-purchase.zh-CN.md`
- Modify: `docs/apple-app-store/README.md`
- Modify: `docs/shared/README.md`
- Modify: `docs/navigation/knowledge-base-map.en-US.md`
- Modify: `docs/navigation/knowledge-base-map.zh-CN.md`

**Interfaces:**
- Consumes: re-opened official Apple sources, current source records, and the content contract from Tasks 1–4.
- Produces: paired pages with stable IDs, explicit source language, official-source links, coverage boundaries, release evidence, and related workflow links.

- [ ] **Step 1: Create a source record for each topic before drafting prose.** Record publisher, URL, language, source update date, knowledge-base check date, and access status.
- [ ] **Step 2: Write the English source-language summary.** Separate platform obligations, App Store Connect operations, implementation notes, and legal/regulatory context.
- [ ] **Step 3: Write the Simplified Chinese page.** Preserve dates, scope, uncertainty, and source-language gaps; label editorial translation where applicable.
- [ ] **Step 4: Add release evidence and failure modes.** Each topic must identify what a release team should retain and what the page does not prove.
- [ ] **Step 5: Link pages from platform maps and shared workflows.** Expected: no orphaned new topic.
- [ ] **Step 6: Run validator, link checker, coverage report, and strict MkDocs build.** Expected: all pass in CI; any source access problem remains documented rather than hidden.
- [ ] **Step 7: Commit each coherent topic group separately.** Use `docs: add Apple privacy and payment topic wave`.

### Task 7: Expand regional coverage in controlled waves

**Files:**
- Create: `docs/regions/eu/app-marketplace-release.en-US.md`
- Create: `docs/regions/eu/app-marketplace-release.zh-CN.md`
- Create: `docs/regions/us/app-marketplace-release.en-US.md`
- Create: `docs/regions/us/app-marketplace-release.zh-CN.md`
- Create: `docs/regions/brazil/app-marketplace-release.en-US.md`
- Create: `docs/regions/brazil/app-marketplace-release.zh-CN.md`
- Modify: `docs/regions/README.md`
- Modify: `data/catalog/regions.yml`

**Interfaces:**
- Consumes: regulator sources, platform storefront requirements, and the existing China mainland Apple topic.
- Produces: region-specific maps with affected users, storefronts, app categories, obligations, dates, platform impact, evidence owner, and boundaries.

- [ ] **Step 1: Choose one region wave at a time.** The default order is EU, United States, then Brazil; China remains a separate platform/storefront track.
- [ ] **Step 2: Build the region source record and applicability table before prose.** Do not generalize a country rule globally.
- [ ] **Step 3: Create paired localized pages.** The Chinese page is an editorial translation unless an official Simplified Chinese source was checked.
- [ ] **Step 4: Add platform-specific links without merging Apple and Google obligations.** Shared controls remain cross-platform objectives only.
- [ ] **Step 5: Update the catalog and coverage matrix.** Expected: region status moves from planned to partial/current only with evidence.
- [ ] **Step 6: Run all deterministic checks and review the boundary notes.** Expected: no region is marked complete solely because a source title exists.
- [ ] **Step 7: Commit one jurisdiction wave.** Use `docs: add <region> marketplace coverage`.

### Task 8: Harden the documentation build and repository governance

**Files:**
- Modify: `.github/workflows/validate-docs.yml`
- Modify: `.github/workflows/docs-site.yml`
- Modify: `requirements-docs.txt`
- Modify: `mkdocs.yml`
- Create: `.github/CODEOWNERS`
- Create: `.github/pull_request_template.md`
- Modify: `CONTRIBUTING.md`

**Interfaces:**
- Consumes: deterministic validators, generated reports, and current MkDocs configuration.
- Produces: consistent Python/MkDocs versions, explicit CI job order, review ownership, and a repeatable PR checklist.

- [ ] **Step 1: Align both workflows to Python 3.12.** Avoid `3.x` drift in the validation workflow.
- [ ] **Step 2: Pin documentation dependencies to a reviewed compatible set.** Record the upgrade procedure; do not add a database or web framework.
- [ ] **Step 3: Make CI run validator, link check, unit tests, coverage report, and strict site build in a readable order.** Upload reports as artifacts on both success and failure where possible.
- [ ] **Step 4: Add CODEOWNERS by content area.** Use role-based ownership placeholders until maintainers choose individual accounts.
- [ ] **Step 5: Add a PR template.** Require source URLs, check dates, status changes, bilingual parity, coverage boundaries, and release-readiness confirmation.
- [ ] **Step 6: Keep Pages deployment behind `workflow_dispatch`.** Document how to verify the artifact before publishing and how to roll back to the previous Git commit.
- [ ] **Step 7: Run the full local command set.** Expected: deterministic checks pass; if MkDocs is unavailable locally, CI evidence must be recorded rather than silently skipped.
- [ ] **Step 8: Commit.** Use `ci: harden documentation build and review ownership`.

### Task 9: Define metrics and the first operating review

**Files:**
- Modify: `docs/governance/quality-gates-and-automation.md`
- Modify: `docs/governance/release-readiness.md`
- Modify: `README.md`

**Interfaces:**
- Consumes: validator output, source-health reports, coverage reports, and GitHub workflow results.
- Produces: monthly operating review inputs and explicit release-quality targets.

- [ ] **Step 1: Record baseline metrics.** Include pair count, missing source IDs, partial pages, overdue pages, broken links, and unresolved region rows.
- [ ] **Step 2: Define thresholds.** All deterministic validation errors block merge; source-health failures create review work; no high-risk page may be overdue without an owner and explanation.
- [ ] **Step 3: Add a monthly review checklist.** Review source changes, future dates, translation gaps, content additions, and unresolved access failures.
- [ ] **Step 4: Verify the first review from generated reports.** Expected: every exception has a disposition, owner role, and next trigger.
- [ ] **Step 5: Commit.** Use `docs: define knowledge-base operating metrics`.

## Suggested execution order

Run Tasks 1–3 as the first quality milestone. Run Task 4 and Task 5 together so the coverage matrix is generated from the same vocabulary as the catalogs. Run Tasks 6–7 in separate content waves. Finish with Tasks 8–9 before enabling a stricter source-health policy.

Each task should be reviewed independently. Do not begin the Apple or regional content waves if the validator cannot preserve `partial`, `future-dated`, `historical`, and unavailable-source boundaries.

