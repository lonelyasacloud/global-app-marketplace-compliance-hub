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


def page(language: str, *, page_id: str = "test.topic", review_due: str = "2027-01-01", platform: str = "shared") -> str:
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
---

# {suffix}

[Official source](https://example.com/test)
"""


class ValidateKnowledgeBaseTests(unittest.TestCase):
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
                    result = validate_kb.main()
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


if __name__ == "__main__":
    unittest.main()

