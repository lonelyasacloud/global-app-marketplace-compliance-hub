import importlib.util
from contextlib import redirect_stdout
from datetime import date
from io import StringIO
from pathlib import Path
import shutil
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "build_digest_draft.py"
SPEC = importlib.util.spec_from_file_location("build_digest_draft", SCRIPT)
digest = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(digest)

VALIDATE_SPEC = importlib.util.spec_from_file_location(
    "validate_kb", Path(__file__).resolve().parents[1] / "scripts" / "validate_kb.py"
)
validate_kb = importlib.util.module_from_spec(VALIDATE_SPEC)
assert VALIDATE_SPEC.loader is not None
VALIDATE_SPEC.loader.exec_module(validate_kb)

CHECK_LINKS_SPEC = importlib.util.spec_from_file_location(
    "check_links", Path(__file__).resolve().parents[1] / "scripts" / "check_links.py"
)
check_links = importlib.util.module_from_spec(CHECK_LINKS_SPEC)
assert CHECK_LINKS_SPEC.loader is not None
CHECK_LINKS_SPEC.loader.exec_module(check_links)

REPO_ROOT = Path(__file__).resolve().parents[1]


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

    def test_auto_since_uses_latest_prior_digest_date(self):
        with tempfile.TemporaryDirectory() as tmp:
            docs = Path(tmp) / "docs"
            digest_dir = docs / "operations" / "digests"
            digest_dir.mkdir(parents=True)
            for digest_date in ["2026-11-20", "2026-12-06", "2026-12-07", "2026-12-09"]:
                (digest_dir / f"{digest_date}-biweekly-digest.zh-CN.md").write_text("", encoding="utf-8")

            self.assertEqual(
                digest.resolve_since(docs, date(2026, 12, 7)),
                date(2026, 12, 6),
            )

    def test_skips_unpaired_topics_instead_of_cross_locale_link(self):
        with tempfile.TemporaryDirectory() as tmp:
            docs = Path(tmp) / "docs"
            docs.mkdir()
            (docs / "orphan.zh-CN.md").write_text(
                """---
id: apple.orphan
platform: apple
language: zh-CN
authority: normative
status: current
kb_checked_at: 2026-12-07
review_due: 2027-03-07
regions: [global]
topics: [sdk]
source_url: https://developer.apple.com/app-store/submitting/
coverage_status: detailed-summary
risk: medium
owner: platform-apple
---

# 未配对专题
""",
                encoding="utf-8",
            )

            self.assertEqual(
                digest.collect_digest_entries(docs, since=date(2026, 12, 1)),
                [],
            )

    def test_write_docs_is_paired_idempotent_and_validation_compatible(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            docs = root / "docs"
            shutil.copytree(REPO_ROOT / "docs", docs)
            for name in ["README.md", "README.zh-CN.md", "README.en-US.md"]:
                shutil.copy2(REPO_ROOT / name, root / name)
            (root / "scripts").mkdir()
            shutil.copy2(
                REPO_ROOT / "scripts" / "local_radar_agent_sync.py",
                root / "scripts" / "local_radar_agent_sync.py",
            )
            broadcast = root / "build" / "digest" / "broadcast.txt"
            args = [
                "--docs",
                str(docs),
                "--today",
                "2026-12-07",
                "--auto-since",
                "--write-docs",
                "--skip-if-empty",
                "--broadcast-out",
                str(broadcast),
            ]

            with redirect_stdout(StringIO()):
                self.assertEqual(digest.main(args), 0)
            zh_path = docs / "operations" / "digests" / "2026-12-07-biweekly-digest.zh-CN.md"
            en_path = docs / "operations" / "digests" / "2026-12-07-biweekly-digest.en-US.md"
            self.assertTrue(zh_path.exists())
            self.assertTrue(en_path.exists())
            self.assertIn("../../apple-app-store/", zh_path.read_text(encoding="utf-8"))
            self.assertIn(digest.REPO_BLOB, zh_path.read_text(encoding="utf-8"))
            self.assertIn("双周合规动态简报", zh_path.read_text(encoding="utf-8"))
            self.assertIn("Bi-Weekly Compliance Digest", en_path.read_text(encoding="utf-8"))
            self.assertIn("应用商店合规更新速递", broadcast.read_text(encoding="utf-8"))
            self.assertIn("Mobile Store Compliance Digest", broadcast.read_text(encoding="utf-8"))

            zh_index = docs / "operations" / "digests" / "README.zh-CN.md"
            en_index = docs / "operations" / "digests" / "README.en-US.md"
            old_zh = zh_index.read_text(encoding="utf-8")
            old_en = en_index.read_text(encoding="utf-8")
            self.assertIn("**2026-12-06**", old_zh)
            self.assertIn("**2026-12-06**", old_en)
            self.assertEqual(old_zh.count("**2026-12-07**"), 1)
            self.assertEqual(old_en.count("**2026-12-07**"), 1)

            with redirect_stdout(StringIO()):
                self.assertEqual(digest.main(args), 0)
            self.assertEqual(zh_index.read_text(encoding="utf-8").count("**2026-12-07**"), 1)
            self.assertEqual(en_index.read_text(encoding="utf-8").count("**2026-12-07**"), 1)

            self.assertEqual(
                validate_kb.validate_docs(docs, strict_vocab=True, check_navigation=False), []
            )
            self.assertEqual(
                check_links.check_tree(
                    docs / "operations" / "digests",
                    check_anchors=True,
                    check_locale_consistency=True,
                ),
                [],
            )

    def test_skip_if_empty_writes_nothing(self):
        with tempfile.TemporaryDirectory() as tmp:
            docs = Path(tmp) / "docs"
            docs.mkdir()
            with redirect_stdout(StringIO()):
                result = digest.main(
                    [
                        "--docs",
                        str(docs),
                        "--since",
                        "2026-12-07",
                        "--today",
                        "2026-12-07",
                        "--write-docs",
                        "--skip-if-empty",
                    ]
                )

            self.assertEqual(result, 0)
            self.assertFalse((docs / "operations" / "digests").exists())


if __name__ == "__main__":
    unittest.main()
