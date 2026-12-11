from collections import Counter
from pathlib import Path
import unittest
from urllib.parse import parse_qs, urlsplit

import sys


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import kb_core  # noqa: E402


class SnapshotMetadataTests(unittest.TestCase):
    def test_all_imported_snapshot_pages_have_page_level_dates(self):
        pages = [
            path
            for area in ("apple-app-store", "google-play")
            for path in (ROOT / "docs" / area).rglob("*.md")
            if kb_core.page_language(path) and "snapshot_package" in path.read_text(encoding="utf-8")
        ]

        self.assertEqual(len(pages), 208)
        dates = Counter()
        for path in pages:
            fields = kb_core.parse_front_matter_structured(path.read_text(encoding="utf-8"))
            self.assertIn("snapshot_checked_at", fields, path.as_posix())
            dates[(fields["platform"], fields["snapshot_checked_at"])] += 1
            self.assertNotIn("live_checked_at", fields, path.as_posix())

        self.assertEqual(
            dates,
            Counter(
                {
                    ("google-play", "2026-10-22"): 48,
                    ("google-play", "2026-10-23"): 48,
                    ("google-play", "2026-10-24"): 72,
                    ("apple", "2026-11-10"): 40,
                }
            ),
        )

    def test_snapshot_banner_uses_hub_updated_label(self):
        for path in (
            ROOT / "docs/google-play/data-safety/data-safety.zh-CN.md",
            ROOT / "docs/apple-app-store/age-ratings/age-ratings.en-US.md",
        ):
            text = path.read_text(encoding="utf-8")
            self.assertIn("Hub updated", text, path.as_posix())
            self.assertIn("Snapshot checked", text, path.as_posix())

    def test_google_chinese_convenience_urls_use_readable_hans_locale(self):
        urls = []
        for path in (ROOT / "docs/google-play").rglob("*.zh-CN.md"):
            fields = kb_core.parse_front_matter_structured(path.read_text(encoding="utf-8"))
            source_url_zh = str(fields.get("source_url_zh", ""))
            if urlsplit(source_url_zh).netloc.lower() == "support.google.com":
                urls.append(source_url_zh)

        self.assertEqual(len(urls), 33)
        self.assertTrue(all(parse_qs(urlsplit(url).query).get("hl") == ["zh-Hans"] for url in urls))


if __name__ == "__main__":
    unittest.main()
