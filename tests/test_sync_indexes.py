import importlib.util
from pathlib import Path
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "sync_indexes.py"
SPEC = importlib.util.spec_from_file_location("sync_indexes", SCRIPT)
sync_indexes = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(sync_indexes)


def _stub_pair(folder: Path, name: str, topic_id: str, platform: str) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    for lang, title in [("zh-CN", "中文标题"), ("en-US", "English Title")]:
        (folder / f"{name}.{lang}.md").write_text(
            f"""---
id: {topic_id}
platform: {platform}
language: {lang}
authority: normative
status: current
kb_checked_at: 2026-12-05
review_due: 2027-03-05
regions: [global]
topics: [test]
source_url: https://example.com/{name}
coverage_status: detailed-summary
risk: high
owner: privacy
---

# {title}

[Source](https://example.com/{name})
""",
            encoding="utf-8",
        )


class SyncIndexesTests(unittest.TestCase):
    def test_google_compatibility_fast_paths_use_second_level_heading(self):
        repo_root = Path(__file__).resolve().parents[1]
        text = (repo_root / "docs/google-play/README.md").read_text(encoding="utf-8")

        self.assertIn("## 高频必读直达 / Top Fast Paths", text)
        self.assertNotIn("### 高频必读直达 / Top Fast Paths", text)

    def test_source_ledger_count_is_synchronized_from_current_google_play_pairs(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            docs = repo / "docs"
            google_play = docs / "google-play"
            for stem in ["topic-one/topic-one", "topic-two/topic-two"]:
                folder, name = stem.rsplit("/", 1)
                _stub_pair(google_play / folder, name, f"gp.{name}", "google-play")

            ledger = google_play / "source-ledger"
            ledger.mkdir(parents=True, exist_ok=True)
            (ledger / "source-ledger.zh-CN.md").write_text(
                "对照于 2026-12-05 完成。当前 Google 专题集合有 85 对双语主题；参考目录有 85 对主题。\n",
                encoding="utf-8",
            )
            (ledger / "source-ledger.en-US.md").write_text(
                "At the 2026-12-05 comparison snapshot, the historical comparison baseline was 85 bilingual topic pairs; the current Google topic set has 85 bilingual topic pairs.\n",
                encoding="utf-8",
            )

            sync_indexes.sync_source_ledger_counts(docs)

            self.assertIn(
                "当前 `docs/google-play/` 目录（不含分区 README）动态实测为 3 对双语专题",
                (ledger / "source-ledger.zh-CN.md").read_text(encoding="utf-8"),
            )
            self.assertIn(
                "the current `docs/google-play` directory (excluding section READMEs) dynamically measures 3 bilingual topic pairs",
                (ledger / "source-ledger.en-US.md").read_text(encoding="utf-8"),
            )

    def test_clean_zh_title_preserves_parenthesized_slashes_and_requires_english_suffix(self):
        self.assertEqual(
            sync_indexes._clean_zh_title("东南亚（印尼 / 越南 / 新加坡）应用商店发布地图"),
            "东南亚（印尼 / 越南 / 新加坡）应用商店发布地图",
        )
        self.assertEqual(
            sync_indexes._clean_zh_title("（2027 年 4 月 / 8 月）"),
            "（2027 年 4 月 / 8 月）",
        )
        self.assertEqual(
            sync_indexes._clean_zh_title("标题（内部 / 外部） / English Title"),
            "标题（内部 / 外部）",
        )
        self.assertEqual(
            sync_indexes._clean_zh_title("标题(内部 / 外部) / English Title"),
            "标题(内部 / 外部)",
        )
        self.assertEqual(
            sync_indexes._clean_zh_title("仅输出中文报告 / 仅输出英文报告"),
            "仅输出中文报告 / 仅输出英文报告",
        )
        self.assertEqual(
            sync_indexes._clean_zh_title("提交前快速检查 / Pre-submission Quick Check"),
            "提交前快速检查",
        )

    def test_sync_all_creates_categorized_maps_and_subdir_readmes(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            docs = repo / "docs"
            (repo / "README.zh-CN.md").write_text("# Home ZH\n", encoding="utf-8")
            (repo / "README.en-US.md").write_text("# Home EN\n", encoding="utf-8")
            (repo / "README.md").write_text("# Home\n", encoding="utf-8")
            _stub_pair(docs / "apple-app-store" / "privacy", "privacy-manifest", "apple.pm", "apple")
            _stub_pair(docs / "google-play" / "user-data", "user-data", "gp.ud", "google-play")
            _stub_pair(docs / "regions" / "eu", "eu-release", "reg.eu", "regional")
            _stub_pair(docs / "shared" / "privacy-data-protection", "baseline", "sh.base", "shared")
            _stub_pair(docs / "operations" / "pre-submission", "quick-check", "op.qc", "operations")
            (docs / "operations" / "deadlines").mkdir(parents=True, exist_ok=True)
            (docs / "operations" / "rejection-and-appeals").mkdir(parents=True, exist_ok=True)
            (docs / "operations" / "templates").mkdir(parents=True, exist_ok=True)
            (docs / "governance").mkdir(parents=True, exist_ok=True)
            (docs / "navigation").mkdir(parents=True, exist_ok=True)

            stats = sync_indexes.sync_all(docs, repo)

            self.assertEqual(stats["apple_pairs"], 1)
            self.assertEqual(stats["google_pairs"], 1)
            self.assertTrue((docs / "google-play" / "user-data" / "README.md").exists())
            self.assertTrue((docs / "apple-app-store" / "privacy" / "README.md").exists())

    def test_tier1_topics_have_dedicated_navigation_and_fast_paths(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            docs = repo / "docs"
            for name in ["README.zh-CN.md", "README.en-US.md", "README.md"]:
                (repo / name).write_text("# Home\n", encoding="utf-8")
            _stub_pair(docs / "apple-app-store" / "rejections", "completeness", "apple.rejections.completeness", "apple")
            _stub_pair(docs / "google-play" / "action-required-email-triage", "triage", "gp.triage", "google-play")
            _stub_pair(docs / "google-play" / "common-rejection-playbooks", "playbooks", "gp.playbooks", "google-play")
            _stub_pair(docs / "shared" / "sdk-governance", "sdk-matrix", "shared.sdk", "shared")
            _stub_pair(docs / "shared" / "ai-and-ugc", "ai-matrix", "shared.ai", "shared")
            for section in [
                "operations/rejection-and-appeals",
                "operations/deadlines",
                "operations/pre-submission",
                "operations/templates",
                "governance",
                "navigation",
                "regions",
            ]:
                (docs / section).mkdir(parents=True, exist_ok=True)

            sync_indexes.sync_all(docs, repo)

            apple_map = (docs / "apple-app-store" / "README.zh-CN.md").read_text(encoding="utf-8")
            google_index = (docs / "google-play" / "README.md").read_text(encoding="utf-8")
            shared_map = (docs / "shared" / "README.zh-CN.md").read_text(encoding="utf-8")
            root_map = (docs / "navigation" / "knowledge-base-map.zh-CN.md").read_text(encoding="utf-8")

            self.assertIn("6. 高频拒审条款拆解与排障手册", apple_map)
            self.assertIn("6 compliance domains", (docs / "apple-app-store" / "README.en-US.md").read_text(encoding="utf-8"))
            self.assertIn("action-required-email-triage", google_index)
            self.assertIn("common-rejection-playbooks", google_index)
            self.assertIn("SDK", shared_map)
            self.assertIn("AIGC", shared_map)
            self.assertIn("Action Required", root_map)
            self.assertIn("高频拒审", root_map)

    def test_templates_have_root_navigation_and_compatibility_entry(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            docs = repo / "docs"
            for name in ["README.zh-CN.md", "README.en-US.md", "README.md"]:
                (repo / name).write_text("# Home\n", encoding="utf-8")
            _stub_pair(
                docs / "operations" / "templates",
                "template-pack",
                "operations.templates",
                "operations",
            )
            for section in [
                "apple-app-store",
                "google-play",
                "regions",
                "shared",
                "operations/templates",
                "operations/pre-submission",
                "operations/deadlines",
                "operations/rejection-and-appeals",
                "governance",
                "navigation",
            ]:
                (docs / section).mkdir(parents=True, exist_ok=True)

            sync_indexes.sync_all(docs, repo)

            zh_map = (docs / "navigation" / "knowledge-base-map.zh-CN.md").read_text(encoding="utf-8")
            docs_zh = (docs / "README.zh-CN.md").read_text(encoding="utf-8")
            docs_en = (docs / "README.en-US.md").read_text(encoding="utf-8")
            docs_compat = (docs / "README.md").read_text(encoding="utf-8")

            self.assertIn("../operations/templates/README.zh-CN.md", zh_map)
            self.assertIn("operations/templates/README.zh-CN.md", docs_zh)
            self.assertIn("8 组", docs_zh)
            self.assertIn("operations/templates/README.en-US.md", docs_en)
            self.assertIn("8 sets", docs_en)
            self.assertIn("operations/templates/README.zh-CN.md", docs_compat)
            self.assertTrue((docs / "operations" / "templates" / "README.md").exists())

    def test_shared_map_splits_verticals_and_highlights_bc_routes(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            docs = repo / "docs"
            for name in ["README.zh-CN.md", "README.en-US.md", "README.md"]:
                (repo / name).write_text("# Home\n", encoding="utf-8")
            _stub_pair(
                docs / "shared" / "sdk-governance",
                "sdk-matrix",
                "shared.sdk",
                "shared",
            )
            _stub_pair(
                docs / "shared" / "verticals",
                "vertical-pack",
                "shared.vertical",
                "shared",
            )
            _stub_pair(
                docs / "apple-app-store" / "rejections",
                "guideline-3-1-x-monetization-and-steering",
                "apple.rejections.monetization-and-steering",
                "apple",
            )
            for section in [
                "apple-app-store",
                "google-play",
                "regions",
                "operations/rejection-and-appeals",
                "operations/pre-submission",
                "operations/deadlines",
                "operations/templates",
                "governance",
                "navigation",
            ]:
                (docs / section).mkdir(parents=True, exist_ok=True)

            sync_indexes.sync_all(docs, repo)

            shared_map = (docs / "shared" / "README.zh-CN.md").read_text(encoding="utf-8")
            root_map = (docs / "navigation" / "knowledge-base-map.zh-CN.md").read_text(encoding="utf-8")

            self.assertIn("## 1. 通用控制基线与双端横向对照矩阵（1 对）", shared_map)
            self.assertIn("## 2. 高风险出海垂直赛道双端一页通（1 对）", shared_map)
            self.assertIn("guideline-3-1-x-monetization-and-steering.zh-CN.md", root_map)
            self.assertIn("AI 伴侣", root_map)
            self.assertIn("双端横向对照矩阵（1 对）", root_map)
            self.assertIn("高风险出海垂直赛道（1 对）", root_map)

            root_map_en = (docs / "navigation" / "knowledge-base-map.en-US.md").read_text(
                encoding="utf-8"
            )
            self.assertIn("Cross-platform matrices (1 pairs)", root_map_en)
            self.assertIn("High-risk outbound vertical playbooks (1 pairs)", root_map_en)

    def test_regions_map_lists_nine_markets_and_age_assurance(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            docs = repo / "docs"
            for name in ["README.zh-CN.md", "README.en-US.md", "README.md"]:
                (repo / name).write_text("# Home\n", encoding="utf-8")

            regional_pairs = [
                ("eu", "eu-release", "reg.eu"),
                ("us", "app-marketplace-release", "reg.us"),
                ("us", "state-age-assurance-and-apis", "reg.us.age"),
                ("china", "app-marketplace-release", "reg.cn"),
                ("brazil", "app-marketplace-release", "reg.br"),
                ("japan", "app-marketplace-release", "reg.jp"),
                ("south-korea", "app-marketplace-release", "reg.kr"),
                ("uk", "app-marketplace-release", "reg.uk"),
                ("southeast-asia", "app-marketplace-release", "reg.sea"),
            ]
            for folder, name, topic_id in regional_pairs:
                _stub_pair(docs / "regions" / folder, name, topic_id, "regional")
            for section in [
                "apple-app-store",
                "google-play",
                "shared",
                "operations/deadlines",
                "operations/rejection-and-appeals",
                "operations/pre-submission",
                "operations/templates",
                "governance",
                "navigation",
            ]:
                (docs / section).mkdir(parents=True, exist_ok=True)

            stats = sync_indexes.sync_all(docs, repo)

            self.assertEqual(stats["regional_pairs"], 9)
            region_map = (docs / "regions" / "README.zh-CN.md").read_text(encoding="utf-8")
            self.assertIn("regions: [EU, US, CN, BR, JP, KR, UK, SEA, global]", region_map)
            self.assertIn("app-marketplace-release.zh-CN.md", region_map)
            self.assertIn("state-age-assurance-and-apis.zh-CN.md", region_map)
            self.assertIn("DeclaredAgeRange", region_map)

            root_map = (docs / "navigation" / "knowledge-base-map.zh-CN.md").read_text(
                encoding="utf-8"
            )
            for expected in [
                "日本应用商店发布地图",
                "韩国应用商店发布地图",
                "英国应用商店发布地图",
                "东南亚应用商店发布地图",
                "美国州级年龄验证与 Age Signal API",
            ]:
                self.assertIn(expected, root_map)

            root_map_en = (docs / "navigation" / "knowledge-base-map.en-US.md").read_text(
                encoding="utf-8"
            )
            for expected in [
                "Japan App Marketplace Release Map",
                "South Korea App Marketplace Release Map",
                "UK App Marketplace Release Map",
                "Southeast Asia App Marketplace Release Map",
                "US State Age Assurance & Age Signal APIs",
            ]:
                self.assertIn(expected, root_map_en)

            docs_zh = (docs / "README.zh-CN.md").read_text(encoding="utf-8")
            docs_en = (docs / "README.en-US.md").read_text(encoding="utf-8")
            self.assertIn("中国大陆、欧盟、美国（含州级年龄 API）、日本、韩国、英国、东南亚与巴西", docs_zh)
            self.assertIn("China, EU, US (including state age APIs), Japan, South Korea, UK, Southeast Asia, and Brazil", docs_en)

    def test_automation_guide_is_wired_into_navigation_and_operations_count(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            docs = repo / "docs"
            for name in ["README.zh-CN.md", "README.en-US.md", "README.md"]:
                (repo / name).write_text("# Home\n", encoding="utf-8")
            _stub_pair(
                docs / "operations" / "automation",
                "automation-and-webhooks",
                "operations.automation.pipeline",
                "operations",
            )
            for section in [
                "apple-app-store",
                "google-play",
                "regions",
                "shared",
                "operations/deadlines",
                "operations/digests",
                "operations/rejection-and-appeals",
                "operations/pre-submission",
                "operations/templates",
                "operations/automation",
                "governance",
                "navigation",
            ]:
                (docs / section).mkdir(parents=True, exist_ok=True)

            sync_indexes.sync_all(docs, repo)

            root_map_zh = (docs / "navigation" / "knowledge-base-map.zh-CN.md").read_text(
                encoding="utf-8"
            )
            root_map_en = (docs / "navigation" / "knowledge-base-map.en-US.md").read_text(
                encoding="utf-8"
            )
            docs_zh = (docs / "README.zh-CN.md").read_text(encoding="utf-8")
            docs_en = (docs / "README.en-US.md").read_text(encoding="utf-8")

            self.assertIn("automation/automation-and-webhooks.zh-CN.md", root_map_zh)
            self.assertIn("automation/automation-and-webhooks.en-US.md", root_map_en)
            self.assertIn("operations/automation/automation-and-webhooks.zh-CN.md", docs_zh)
            self.assertIn("operations/automation/automation-and-webhooks.en-US.md", docs_en)
            self.assertIn("8 组", docs_zh)
            self.assertIn("8 sets", docs_en)


if __name__ == "__main__":
    unittest.main()
