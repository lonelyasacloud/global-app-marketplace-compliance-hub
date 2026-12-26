import importlib.util
import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "validate_kb.py"
SPEC = importlib.util.spec_from_file_location("validate_kb", SCRIPT)
validate_kb = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(validate_kb)


def page(
    language: str,
    *,
    page_id: str = "test.topic",
    review_due: str = "2027-01-01",
    platform: str = "shared",
    coverage_status: str = "detailed-summary",
    risk: str = "medium",
    owner: str = "privacy",
    extra_body: str = "",
) -> str:
    suffix = "English" if language == "en-US" else "中文"
    return f"""---
id: {page_id}
platform: {platform}
language: {language}
authority: operational
status: current
kb_checked_at: 2026-12-01
review_due: {review_due}
regions: [global]
topics: [test]
coverage_status: {coverage_status}
risk: {risk}
owner: {owner}
---

# {suffix}

{extra_body}
[Official source](https://example.com/test)
"""


class ValidateKnowledgeBaseTests(unittest.TestCase):
    def test_primary_source_url_rejects_apple_chinese_route(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            content = page("en-US").replace(
                "topics: [test]\n",
                "topics: [test]\nsource_url: https://developer.apple.com/cn/app-store/review/guidelines/\n",
            )
            (root / "topic.en-US.md").write_text(content, encoding="utf-8")
            (root / "topic.zh-CN.md").write_text(content.replace("en-US", "zh-CN"), encoding="utf-8")

            errors = validate_kb.validate_docs(root)

        self.assertTrue(any("primary source_url" in error and "Chinese" in error for error in errors))

    def test_primary_source_url_rejects_case_insensitive_google_chinese_query(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            content = page("en-US").replace(
                "topics: [test]\n",
                "topics: [test]\nsource_url: https://support.google.com/googleplay/answer/1?HL=ZH-HANS\n",
            )
            (root / "topic.en-US.md").write_text(content, encoding="utf-8")
            (root / "topic.zh-CN.md").write_text(content.replace("en-US", "zh-CN"), encoding="utf-8")

            errors = validate_kb.validate_docs(root)

        self.assertTrue(any("primary source_url" in error and "Chinese" in error for error in errors))

    def test_primary_source_url_guard_ignores_convenience_fields_and_body_links(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            content = page("en-US").replace(
                "topics: [test]\n",
                "topics: [test]\n"
                "source_url: https://example.com/english\n"
                "source_url_zh: https://developer.apple.com/cn/app-store/review/guidelines/\n"
                "source_url_en: https://support.google.com/googleplay/answer/1?hl=zh-CN\n",
            ).replace(
                "[Official source](https://example.com/test)",
                "[Convenience](https://developer.apple.com/cn/app-store/review/guidelines/)",
            )
            (root / "topic.en-US.md").write_text(content, encoding="utf-8")
            (root / "topic.zh-CN.md").write_text(content.replace("en-US", "zh-CN"), encoding="utf-8")

            errors = validate_kb.validate_docs(root)

        self.assertFalse(any("primary source_url" in error for error in errors))

    def test_pair_metadata_mismatch_is_reported(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "topic.en-US.md").write_text(page("en-US"), encoding="utf-8")
            (root / "topic.zh-CN.md").write_text(page("zh-CN", platform="apple"), encoding="utf-8")

            errors = validate_kb.validate_docs(root)

        self.assertTrue(any("metadata mismatch" in error and "platform" in error for error in errors))

    def test_review_due_before_checked_date_is_reported(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "topic.en-US.md").write_text(page("en-US", review_due="2026-11-30"), encoding="utf-8")
            (root / "topic.zh-CN.md").write_text(page("zh-CN", review_due="2026-11-30"), encoding="utf-8")

            errors = validate_kb.validate_docs(root)

        self.assertTrue(any("review_due" in error and "kb_checked_at" in error for error in errors))

    def test_snapshot_package_requires_a_separate_snapshot_checked_at(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            content = page("en-US", extra_body="- `snapshot_package`: GooglePlay.zip\n")
            (root / "topic.en-US.md").write_text(content, encoding="utf-8")
            (root / "topic.zh-CN.md").write_text(content.replace("en-US", "zh-CN"), encoding="utf-8")

            errors = validate_kb.validate_docs(root)

        self.assertTrue(any("snapshot_checked_at" in error for error in errors))

    def test_snapshot_and_live_checked_at_must_be_iso_dates(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            content = page("en-US").replace(
                "kb_checked_at: 2026-12-01\n",
                "kb_checked_at: 2026-12-01\n"
                "snapshot_checked_at: 2026-10-24\n"
                "live_checked_at: not-a-date\n",
            )
            content += "- `snapshot_package`: GooglePlay.zip\n"
            (root / "topic.en-US.md").write_text(content, encoding="utf-8")
            (root / "topic.zh-CN.md").write_text(content.replace("en-US", "zh-CN"), encoding="utf-8")

            errors = validate_kb.validate_docs(root)

        self.assertTrue(any("live_checked_at" in error and "ISO date" in error for error in errors))

    def test_future_dated_page_requires_effective_date_or_boundary_note(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            content = page("en-US").replace("status: current", "status: future-dated")
            (root / "topic.en-US.md").write_text(content, encoding="utf-8")
            (root / "topic.zh-CN.md").write_text(content.replace("en-US", "zh-CN"), encoding="utf-8")

            errors = validate_kb.validate_docs(root)

        self.assertTrue(any("future-dated" in error and "effective_date" in error for error in errors))

    def test_main_reports_counts_for_the_validated_root(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "topic.en-US.md").write_text(page("en-US"), encoding="utf-8")
            (root / "topic.zh-CN.md").write_text(page("zh-CN"), encoding="utf-8")
            output = io.StringIO()
            original_docs = validate_kb.DOCS
            try:
                validate_kb.DOCS = root
                with redirect_stdout(output):
                    result = validate_kb.main([])
            finally:
                validate_kb.DOCS = original_docs

        self.assertEqual(result, 0)
        self.assertIn("1 English pages, 1 Chinese pages, 1 pairs", output.getvalue())

    def test_front_matter_source_url_satisfies_source_requirement(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            content = page("en-US").replace(
                "topics: [test]\n",
                "topics: [test]\nsource_url: https://example.com/front-matter\n",
            ).replace("\n[Official source](https://example.com/test)\n", "\n")
            (root / "topic.en-US.md").write_text(content, encoding="utf-8")
            (root / "topic.zh-CN.md").write_text(content.replace("en-US", "zh-CN"), encoding="utf-8")

            errors = validate_kb.validate_docs(root)

        self.assertFalse(any("source link" in error for error in errors))

    def test_duplicate_topic_id_across_stems_is_reported(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "a.en-US.md").write_text(page("en-US", page_id="dup.id"), encoding="utf-8")
            (root / "a.zh-CN.md").write_text(page("zh-CN", page_id="dup.id"), encoding="utf-8")
            (root / "b.en-US.md").write_text(page("en-US", page_id="dup.id"), encoding="utf-8")
            (root / "b.zh-CN.md").write_text(page("zh-CN", page_id="dup.id"), encoding="utf-8")

            errors = validate_kb.validate_docs(root)

        self.assertTrue(any("duplicate topic id" in error for error in errors))

    def test_strict_vocab_and_navigation_checks_catch_free_text_and_orphans(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "orphan.en-US.md").write_text(
                page("en-US", coverage_status="custom-free-text"),
                encoding="utf-8",
            )
            (root / "orphan.zh-CN.md").write_text(
                page("zh-CN", coverage_status="custom-free-text"),
                encoding="utf-8",
            )

            errors = validate_kb.validate_docs(root, strict_vocab=True, check_navigation=True)

        self.assertTrue(any("invalid or missing coverage_status" in err for err in errors))
        self.assertTrue(any("missing in-page language switch link" in err for err in errors))
        self.assertTrue(any("orphan localized page" in err for err in errors))

    def test_gfm_table_column_mismatch_is_reported_for_data_and_separator_rows(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            body = """
| Name | Evidence |
| --- | --- | --- |
| alpha | first | extra |
"""
            (root / "topic.en-US.md").write_text(page("en-US", extra_body=body), encoding="utf-8")
            (root / "topic.zh-CN.md").write_text(page("zh-CN", extra_body=body), encoding="utf-8")

            errors = validate_kb.validate_docs(root)

        self.assertTrue(any("GFM table" in error and "separator" in error for error in errors))
        self.assertTrue(any("GFM table" in error and "data" in error for error in errors))

    def test_gfm_table_column_check_ignores_fences_inline_code_and_escaped_pipes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            body = r"""
| Name | Evidence |
| --- | --- |
| alpha | Inline `a|b` and escaped a\|b |

```markdown
| ignored | fenced |
| --- | --- | --- |
| ignored | row | extra |
```
"""
            (root / "topic.en-US.md").write_text(page("en-US", extra_body=body), encoding="utf-8")
            (root / "topic.zh-CN.md").write_text(page("zh-CN", extra_body=body), encoding="utf-8")

            errors = validate_kb.validate_docs(root)

        self.assertFalse(any("GFM table" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
