import importlib.util
import tempfile
import unittest
from datetime import date
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "build_coverage_report.py"
SPEC = importlib.util.spec_from_file_location("build_coverage_report", SCRIPT)
coverage = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(coverage)


def page(language: str, page_id: str, review_due: str, status: str = "current") -> str:
    return f"""---
id: {page_id}
platform: shared
language: {language}
authority: operational
status: {status}
kb_checked_at: 2026-12-01
review_due: {review_due}
regions: [global]
topics: [test]
source_url: https://example.com/{page_id}
coverage_status: detailed-summary
---

# Test

[Source](https://example.com/{page_id})
"""


class CoverageReportTests(unittest.TestCase):
    def test_build_report_counts_pairs_and_review_buckets(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "current.en-US.md").write_text(page("en-US", "test.current", "2027-01-01"), encoding="utf-8")
            (root / "current.zh-CN.md").write_text(page("zh-CN", "test.current", "2027-01-01"), encoding="utf-8")
            (root / "overdue.en-US.md").write_text(page("en-US", "test.overdue", "2026-11-01", "partial"), encoding="utf-8")
            (root / "overdue.zh-CN.md").write_text(page("zh-CN", "test.overdue", "2026-11-01", "partial"), encoding="utf-8")

            report = coverage.build_report(root, today=date(2026, 12, 5))

        self.assertEqual(report["english_pages"], 2)
        self.assertEqual(report["chinese_pages"], 2)
        self.assertEqual(report["pairs"], 2)
        self.assertEqual(report["by_status"]["partial"], 2)
        self.assertEqual(report["review_buckets"]["overdue"], 2)

    def test_markdown_report_exposes_actionable_summary(self):
        report = {
            "english_pages": 1,
            "chinese_pages": 1,
            "pairs": 1,
            "by_platform": {"shared": 2},
            "by_status": {"current": 2},
            "review_buckets": {"overdue": 0, "due_30_days": 2, "future": 0},
            "missing_source_url": 0,
            "missing_coverage_status": 0,
        }

        rendered = coverage.render_markdown(report)

        self.assertIn("Bilingual pairs", rendered)
        self.assertIn("due_30_days", rendered)
        self.assertIn("source_url", rendered)


if __name__ == "__main__":
    unittest.main()

