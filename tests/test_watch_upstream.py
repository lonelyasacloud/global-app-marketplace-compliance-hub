import importlib.util
from datetime import date
from pathlib import Path
import tempfile
import unittest
from urllib.error import HTTPError


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "watch_upstream.py"
SPEC = importlib.util.spec_from_file_location("watch_upstream", SCRIPT)
watch = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(watch)


SAMPLE_RSS = """<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
  <channel>
    <title>Apple Developer News</title>
    <item>
      <title>Updated App Review Guidelines now available</title>
      <link>https://developer.apple.com/news/?id=new123</link>
      <guid>guid-new123</guid>
      <pubDate>Sat, 05 Dec 2026 10:00:00 GMT</pubDate>
      <description>New privacy and StoreKit clarifications.</description>
    </item>
    <item>
      <title>Swift Compiler Performance Tips</title>
      <link>https://developer.apple.com/news/?id=swift999</link>
      <guid>guid-swift999</guid>
      <pubDate>Fri, 04 Dec 2026 10:00:00 GMT</pubDate>
      <description>General compiler optimizations.</description>
    </item>
  </channel>
</rss>
"""


class WatchUpstreamTests(unittest.TestCase):
    def test_html_fingerprint_ignores_scripts_but_detects_clause_edits(self):
        html_v1 = """
        <html><head><script>window.nonce='aaaa1111bbbb2222cccc3333';</script></head>
        <body><nav>Menu</nav><main><h1>Policy</h1><p>Updated October 16, 2026</p><p>Must disclose SDK data.</p></main></body></html>
        """
        html_v1_different_nonce = html_v1.replace("aaaa1111bbbb2222cccc3333", "999988887777666655554444")
        html_v2_clause_change = html_v1.replace("Must disclose SDK data.", "Must disclose SDK and AI data within 7 days.")

        h1, d1 = watch.normalize_html_for_fingerprint(html_v1)
        h1_b, d1_b = watch.normalize_html_for_fingerprint(html_v1_different_nonce)
        h2, _ = watch.normalize_html_for_fingerprint(html_v2_clause_change)

        self.assertEqual(h1, h1_b)
        self.assertEqual(d1, "October 16, 2026")
        self.assertEqual(d1, d1_b)
        self.assertNotEqual(h1, h2)

    def test_evaluates_rss_announcements_content_diff_and_transient_429(self):
        with tempfile.TemporaryDirectory() as tmp:
            docs = Path(tmp) / "docs"
            docs.mkdir()
            (docs / "topic.zh-CN.md").write_text(
                """---
id: apple.test-topic
platform: apple
language: zh-CN
authority: normative
status: current
kb_checked_at: 2026-12-01
review_due: 2027-02-01
regions: [global]
topics: [privacy]
source_url: https://developer.apple.com/guidelines
coverage_status: detailed-summary
risk: high
owner: platform-apple
---
# 测试
""",
                encoding="utf-8",
            )
            topic_index = watch.index_local_topics(docs)
            old_hash, _ = watch.normalize_html_for_fingerprint("<main>Old policy text</main>")

            config = {
                "rss_keywords": ["app review", "privacy"],
                "sources": [
                    {
                        "id": "apple.rss",
                        "kind": "rss",
                        "title": "Apple RSS",
                        "url": "https://developer.apple.com/news/rss/news.rss",
                        "impacted_topic_ids": ["apple.test-topic"],
                    },
                    {
                        "id": "apple.guidelines",
                        "kind": "html_fingerprint",
                        "title": "Guidelines",
                        "url": "https://developer.apple.com/guidelines",
                        "impacted_topic_ids": ["apple.test-topic"],
                    },
                    {
                        "id": "google.rate-limited",
                        "kind": "html_fingerprint",
                        "title": "Google User Data",
                        "url": "https://support.google.com/429",
                        "impacted_topic_ids": ["apple.test-topic"],
                    },
                ],
            }
            baseline = {
                "entries": {
                    "apple.rss": {"seen_guids": ["older-guid"]},
                    "apple.guidelines": {"content_hash": old_hash, "declared_date": "October 16, 2026"},
                    "google.rate-limited": {"content_hash": "abc", "consecutive_failures": 0},
                }
            }

            def fake_fetch(url: str):
                if url.endswith(".rss"):
                    return 200, url, SAMPLE_RSS
                if url.endswith("/guidelines"):
                    return 200, url, "<main>Updated December 5, 2026. New policy text!</main>"
                raise HTTPError(url, 429, "Too Many Requests", hdrs=None, fp=None)

            report, _ = watch.evaluate_upstream(
                config,
                baseline,
                topic_index,
                today=date(2026, 12, 5),
                fetcher=fake_fetch,
                workers=2,
            )

        by_id = {r["id"]: r for r in report["source_results"]}
        self.assertEqual(by_id["apple.rss"]["signal"], "NEW_ANNOUNCEMENT")
        self.assertEqual(len(by_id["apple.rss"]["new_announcements"]), 1)
        self.assertEqual(by_id["apple.guidelines"]["signal"], "CONTENT_CHANGED")
        self.assertEqual(by_id["google.rate-limited"]["signal"], "ACCESS_TRANSIENT")
        self.assertTrue(report["action_required"])

    def test_link_inventory_discovers_brand_new_help_answer_ids(self):
        with tempfile.TemporaryDirectory() as tmp:
            docs = Path(tmp) / "docs"
            docs.mkdir()
            (docs / "hub.zh-CN.md").write_text(
                """---
id: google-play.hub
platform: google-play
language: zh-CN
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [policy]
source_url: https://support.google.com/googleplay/android-developer/topic/3450769?hl=en
coverage_status: detailed-summary
risk: high
owner: platform-google
---
# 目录
""",
                encoding="utf-8",
            )
            topic_index = watch.index_local_topics(docs)
            config = {
                "sources": [
                    {
                        "id": "gp.account-hub",
                        "kind": "link_inventory",
                        "title": "Account Hub",
                        "url": "https://support.google.com/googleplay/android-developer/topic/3450769?hl=en",
                        "url_pattern": r"^https://support\.google\.com/googleplay/android-developer/answer/\d+",
                        "impacted_topic_ids": ["google-play.hub"],
                    }
                ]
            }
            baseline = {
                "entries": {
                    "gp.account-hub": {
                        "seen_urls": ["https://support.google.com/googleplay/android-developer/answer/10788890"]
                    }
                }
            }
            html = """
            <a href="/googleplay/android-developer/answer/10788890?hl=en">Play Console Requirements</a>
            <a href="https://support.google.com/googleplay/android-developer/answer/17594752?hl=en#top">Trader status declaration</a>
            """
            report, _ = watch.evaluate_upstream(
                config,
                baseline,
                topic_index,
                today=date(2026, 12, 6),
                fetcher=lambda u: (200, u, html),
                workers=1,
            )

        res = report["source_results"][0]
        self.assertEqual(res["signal"], "NEW_LINK_DISCOVERED")
        self.assertEqual(len(res["new_links"]), 1)
        self.assertEqual(
            res["new_links"][0]["url"],
            "https://support.google.com/googleplay/android-developer/answer/17594752",
        )
        self.assertTrue(report["action_required"])

    def test_repo_watch_config_links_only_valid_local_topic_ids(self):
        repo_root = Path(__file__).resolve().parents[1]
        import json

        config = json.loads((repo_root / "data" / "watch" / "sources.json").read_text(encoding="utf-8"))
        topic_index = watch.index_local_topics(repo_root / "docs")
        errors = watch.validate_watch_config(config, topic_index)
        self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()
