from pathlib import Path
import unittest


class TraderStatusDeclarationTests(unittest.TestCase):
    def test_chinese_deadline_consequence_matches_official_simplified_chinese_wording(self):
        path = (
            Path(__file__).resolve().parents[1]
            / "docs/google-play/trader-status-declaration/trader-status-declaration.zh-CN.md"
        )
        text = path.read_text(encoding="utf-8")

        self.assertIn(
            "**逾期未完成可能会引发违规处置，包括禁止应用更新以及将应用从全球各地的 Play 商店下架。**",
            text,
        )
        self.assertNotIn("**逾期未完成将触发限制应用更新，甚至在全球 Google Play 下架！**", text)


if __name__ == "__main__":
    unittest.main()
