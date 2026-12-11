import importlib.util
from pathlib import Path
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "normalize_github_ux.py"
SPEC = importlib.util.spec_from_file_location("normalize_github_ux", SCRIPT)
norm = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(norm)


class NormalizeGitHubUXTests(unittest.TestCase):
    def test_normalizes_front_matter_nav_import_note_and_is_idempotent(self):
        sample = """---
id: google-play.sample
platform: google-play
language: zh-CN
authority: normative
status: current
kb_checked_at: 2026-10-24
review_due: 2027-01-24
regions: [global]
topics: [privacy]
snapshot_package: "GooglePlay.zip"
source_url: "https://support.google.com/example"
source_url_extra: "https://developer.android.com/extra"
coverage_status: "snapshot-summary"
risk: medium
owner: platform-google
---

# 示例专题

> **导入说明（Google batch 1）。** 这是一段抓取批次过程说明。

## 核心规则

必须遵守披露义务。

## 正文直链与后代核验

| 链接 | 状态 |
| --- | --- |
| [Android](https://developer.android.com) | 已核对 |

## 关联页面

- [官方页](https://support.google.com/example)
"""
        with tempfile.TemporaryDirectory() as tmp:
            repo_root = Path(tmp)
            docs_root = repo_root / "docs"
            topic_dir = docs_root / "google-play" / "sample"
            topic_dir.mkdir(parents=True)
            target = topic_dir / "sample.zh-CN.md"

            once = norm.normalize_page_text(sample, target, docs_root=docs_root, repo_root=repo_root)
            twice = norm.normalize_page_text(once, target, docs_root=docs_root, repo_root=repo_root)

        self.assertEqual(once, twice)
        self.assertIn("coverage_status: detailed-summary", once)
        self.assertNotIn("snapshot_package:", once.split("\n---\n", 1)[0])
        self.assertNotIn("source_url_extra:", once.split("\n---\n", 1)[0])
        self.assertIn("[English](sample.en-US.md)", once)
        self.assertIn("> [!NOTE]", once)
        self.assertIn("<details>", once)
        self.assertIn("https://developer.android.com/extra", once)

    def test_snapshot_dates_are_preserved_and_labeled_as_separate_tracks(self):
        sample = """---
id: google-play.snapshot-sample
platform: google-play
language: zh-CN
authority: normative
status: current
kb_checked_at: 2026-12-06
snapshot_checked_at: 2026-10-23
review_due: 2027-03-06
regions: [global]
topics: [policy]
snapshot_package: \"GooglePlay.zip\"
source_url: https://support.google.com/example?hl=en
source_url_zh: https://support.google.com/example?hl=zh-CN
coverage_status: snapshot-summary
risk: medium
owner: platform-google
---

# 示例专题

> **导入说明（Google batch 1）。** `kb_checked_at` 使用快照源文件记录的核对日；本次导入没有重新打开线上官方页面。

## 核心规则

必须遵守披露义务。
"""

        normalized = norm.normalize_page_text(
            sample,
            Path("/tmp/docs/google-play/sample/sample.zh-CN.md"),
            docs_root=Path("/tmp/docs"),
            repo_root=Path("/tmp"),
        )

        front_matter = normalized.split("\n---\n", 1)[0]
        self.assertIn("snapshot_checked_at: 2026-10-23", front_matter)
        self.assertIn("source_url: https://support.google.com/example?hl=en", front_matter)
        self.assertIn("source_url_zh: https://support.google.com/example?hl=zh-Hans", front_matter)
        self.assertIn("**仓库更新 / Hub updated：** `2026-12-06`", normalized)
        self.assertIn("**快照核对 / Snapshot checked：** `2026-10-23`", normalized)
        self.assertIn("`snapshot_checked_at` 记录", normalized)
        self.assertNotIn("`kb_checked_at` 使用快照源文件记录", normalized)


if __name__ == "__main__":
    unittest.main()
