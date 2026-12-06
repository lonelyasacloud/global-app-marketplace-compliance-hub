import importlib.util
from datetime import date
from pathlib import Path
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "build_digest_draft.py"
SPEC = importlib.util.spec_from_file_location("build_digest_draft", SCRIPT)
digest = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(digest)


class BuildDigestDraftTests(unittest.TestCase):
    def test_collects_recent_non_editorial_topics_and_renders_bilingual_snippets(self):
        with tempfile.TemporaryDirectory() as tmp:
            docs = Path(tmp) / "docs"
            docs.mkdir()
            for lang, title in [("zh-CN", "测试新规"), ("en-US", "Test Rule")]:
                (docs / f"rule.{lang}.md").write_text(
                    f"""---
id: apple.new-rule
platform: apple
language: {lang}
authority: normative
status: future-dated
kb_checked_at: 2026-12-06
review_due: 2027-03-06
effective_date: 2027-04-01
regions: [global]
topics: [sdk]
source_url: https://developer.apple.com/app-store/submitting/
coverage_status: detailed-summary
risk: high
owner: platform-apple
---

# {title}
""",
                    encoding="utf-8",
                )

            entries = digest.collect_digest_entries(docs, since=date(2026, 12, 5))
            rendered = digest.render_bilingual_digest(entries, since=date(2026, 12, 5), generated_on=date(2026, 12, 6))

        self.assertEqual(len(entries), 1)
        self.assertIn("测试新规", rendered)
        self.assertIn("Test Rule", rendered)
        self.assertIn("2027-04-01", rendered)


if __name__ == "__main__":
    unittest.main()
