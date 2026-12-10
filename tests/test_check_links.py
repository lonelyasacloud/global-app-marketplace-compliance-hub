import importlib.util
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_links.py"
SPEC = importlib.util.spec_from_file_location("check_links", SCRIPT)
check_links = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(check_links)


class CheckLinksTests(unittest.TestCase):
    def test_ignores_inline_code_link_literals_and_lang_placeholders(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "index.md").write_text(
                "`[example]({lang}.md)`\n\n[valid](topic.md)\n",
                encoding="utf-8",
            )
            (root / "topic.md").write_text("# Topic\n", encoding="utf-8")

            errors = check_links.check_tree(root)

        self.assertEqual(errors, [])

    def test_checks_destination_after_inline_code_link_label(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "index.md").write_text("[`spec`](missing.md)\n", encoding="utf-8")

            errors = check_links.check_tree(root)

        self.assertEqual(len(errors), 1)
        self.assertIn("missing.md", errors[0])

    def test_code_label_brackets_do_not_hide_outer_destination(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "index.md").write_text("[See `items[0]`](missing.md)\n", encoding="utf-8")

            errors = check_links.check_tree(root)

        self.assertEqual(len(errors), 1)
        self.assertIn("missing.md", errors[0])

    def test_nested_example_link_in_code_label_does_not_create_false_target(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "index.md").write_text(
                "[See `[example]({lang}.md)`](topic.md)\n",
                encoding="utf-8",
            )
            (root / "topic.md").write_text("# Topic\n", encoding="utf-8")

            errors = check_links.check_tree(root)

        self.assertEqual(errors, [])

    def test_checks_dev_notes_instead_of_skipping_the_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            notes = root / ".dev-notes"
            notes.mkdir()
            (notes / "archive.md").write_text("[missing](not-present.md)\n", encoding="utf-8")

            errors = check_links.check_tree(root)

        self.assertEqual(len(errors), 1)
        self.assertIn("not-present.md", errors[0])

    def test_reports_missing_local_markdown_target(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "index.md").write_text(
                "[valid](topic.md) [missing](missing.md) [external](https://example.com)\n",
                encoding="utf-8",
            )
            (root / "topic.md").write_text("# Topic\n", encoding="utf-8")

            errors = check_links.check_tree(root)

        self.assertEqual(len(errors), 1)
        self.assertIn("missing.md", errors[0])

    def test_ignores_same_page_anchors_and_code_blocks_by_default(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "index.md").write_text(
                "[anchor](#section)\n\n```text\n[not-a-link](missing.md)\n```\n",
                encoding="utf-8",
            )

            errors = check_links.check_tree(root)

        self.assertEqual(errors, [])

    def test_validates_heading_anchors_when_enabled(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "topic.md").write_text("# Core Rules / 核心规则\n", encoding="utf-8")
            (root / "index.md").write_text(
                "[ok](topic.md#core-rules--核心规则) [bad](topic.md#nonexistent)\n",
                encoding="utf-8",
            )

            errors = check_links.check_tree(root, check_anchors=True)

        self.assertEqual(len(errors), 1)
        self.assertIn("#nonexistent", errors[0])

    def test_flags_accidental_cross_locale_link_but_allows_pair_switch(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "a.zh-CN.md").write_text(
                "[Switch](a.en-US.md) [Wrong](b.en-US.md)\n",
                encoding="utf-8",
            )
            (root / "a.en-US.md").write_text("# A\n", encoding="utf-8")
            (root / "b.en-US.md").write_text("# B\n", encoding="utf-8")
            (root / "b.zh-CN.md").write_text("# B zh\n", encoding="utf-8")

            errors = check_links.check_tree(root, check_locale_consistency=True)

        self.assertEqual(len(errors), 1)
        self.assertIn("cross-locale link", errors[0])


if __name__ == "__main__":
    unittest.main()
