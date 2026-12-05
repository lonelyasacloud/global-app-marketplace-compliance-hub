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


if __name__ == "__main__":
    unittest.main()
