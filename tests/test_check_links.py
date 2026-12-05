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

    def test_ignores_same_page_anchors_and_code_blocks(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "index.md").write_text(
                "[anchor](#section)\n\n```text\n[not-a-link](missing.md)\n```\n",
                encoding="utf-8",
            )

            errors = check_links.check_tree(root)

        self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()

