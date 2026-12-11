from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class DocumentStructureTests(unittest.TestCase):
    def test_china_release_sections_are_sequential_and_bilingual_symmetric(self):
        zh = (ROOT / "docs/regions/china/apple-app-store-release.zh-CN.md").read_text(encoding="utf-8")
        en = (ROOT / "docs/regions/china/apple-app-store-release.en-US.md").read_text(encoding="utf-8")

        for text in (zh, en):
            self.assertNotIn("## 1.1 ", text)
        self.assertIn("## 1. 中国大陆 AIGC 与安全评估声明", zh)
        self.assertIn("## 2. Apple 官方要求（规范性来源）", zh)
        self.assertIn("## 3. 无 ICP 备案号时联系 Apple", zh)
        self.assertIn("## 4. 发布前证据与决策记录", zh)
        self.assertIn("## 1. China Mainland AIGC and Security Assessment Declarations", en)
        self.assertIn("## 2. Apple’s published requirements", en)
        self.assertIn("## 3. Contacting Apple without an ICP filing", en)
        self.assertIn("## 4. Release evidence and decision record", en)

    def test_payments_section_five_uses_direct_third_level_headings(self):
        for language in ("zh-CN", "en-US"):
            path = ROOT / f"docs/google-play/payments/payments-and-subscriptions.{language}.md"
            text = path.read_text(encoding="utf-8")
            section = text.split("## 5.", 1)[1].split("## 6.", 1)[0]

            self.assertIn("### ", section)
            self.assertNotIn("#### 一次性商品", section)
            self.assertNotIn("#### One-time products", section)
            self.assertNotIn("#### EEA 产品分类", section)
            self.assertNotIn("#### EEA product classification", section)

            if language == "zh-CN":
                self.assertIn("### 一次性商品：CSV 停用后的迁移路径", section)
                self.assertIn("### EEA 产品分类：法规直链与操作页（2026-10-23 复核）", section)
            else:
                self.assertIn("### One-time products: migration after CSV retirement", section)
                self.assertIn(
                    "### EEA product classification: legal links and operational pages (reviewed October 23, 2026)",
                    section,
                )

    def test_validate_workflow_runs_offline_policy_watch(self):
        workflow = (ROOT / ".github/workflows/validate-docs.yml").read_text(encoding="utf-8")

        self.assertIn("python3 scripts/watch_upstream.py --offline-only", workflow)

    def test_governance_policy_defines_status_vocabularies_and_google_locale_parameters(self):
        zh = (ROOT / "docs/governance/source-and-editorial-policy.zh-CN.md").read_text(encoding="utf-8")
        en = (ROOT / "docs/governance/source-and-editorial-policy.en-US.md").read_text(encoding="utf-8")

        self.assertIn("专题 frontmatter 的 `status` 表示规则页面生命周期", zh)
        self.assertIn("`data/sources/source-registry.md` 的 `status` 表示上游源核验/监测状态", zh)
        self.assertIn("`support.google.com` 优先使用实际可读的 `hl=zh-Hans`", zh)
        self.assertIn("`developer.android.com` 使用 `hl=zh-cn`", zh)
        self.assertIn("`source_url_zh`", zh)

        self.assertIn("The `status` in topic frontmatter describes the rule-page lifecycle", en)
        self.assertIn("`data/sources/source-registry.md` uses `status` for upstream-source verification/monitoring state", en)
        self.assertIn("`support.google.com` should use the readable `hl=zh-Hans`", en)
        self.assertIn("`developer.android.com` should use `hl=zh-cn`", en)
        self.assertIn("`source_url_zh`", en)


if __name__ == "__main__":
    unittest.main()
