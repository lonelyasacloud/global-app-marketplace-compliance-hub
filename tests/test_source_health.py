import importlib.util
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_source_health.py"
SPEC = importlib.util.spec_from_file_location("check_source_health", SCRIPT)
health = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(health)


class SourceHealthTests(unittest.TestCase):
    def test_classifies_success_and_http_failures_without_network(self):
        def fetcher(url):
            if url.endswith("ok"):
                return 200, url, "stable body"
            if url.endswith("rate-limited"):
                return 429, url, ""
            return 404, url, ""

        results = health.check_sources(
            ["https://example.com/ok", "https://example.com/rate-limited", "https://example.com/missing"],
            fetcher=fetcher,
        )

        self.assertEqual(results[0]["failure_class"], None)
        self.assertFalse(results[0]["needs_review"])
        self.assertEqual(results[1]["failure_class"], "http-429")
        self.assertTrue(results[1]["needs_review"])
        self.assertEqual(results[2]["failure_class"], "http-4xx")

    def test_collects_front_matter_source_urls_and_registry_links(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            docs = root / "docs"
            docs.mkdir()
            (docs / "topic.en-US.md").write_text(
                "---\nsource_url: https://example.com/topic\nsource_url_zh: https://example.com/topic-zh\n---\n\n[Body source](https://example.com/body)\n",
                encoding="utf-8",
            )
            registry = root / "registry.md"
            registry.write_text("[Registry source](https://example.com/registry)\n", encoding="utf-8")

            urls = health.collect_urls(docs, registry)

        self.assertEqual(
            urls,
            [
                "https://example.com/body",
                "https://example.com/registry",
                "https://example.com/topic",
                "https://example.com/topic-zh",
            ],
        )

    def test_marks_successful_redirect_for_review(self):
        results = health.check_sources(
            ["https://example.com/old"],
            fetcher=lambda url: (200, "https://example.com/new", "stable body"),
        )

        self.assertEqual(results[0]["failure_class"], "redirect")
        self.assertTrue(results[0]["needs_review"])

    def test_bounded_workers_preserve_url_order(self):
        calls = []

        def fetcher(url):
            calls.append(url)
            return 200, url, url

        urls = [
            "https://example.com/first",
            "https://example.com/second",
            "https://example.com/third",
        ]
        results = health.check_sources(urls, fetcher=fetcher, workers=2)

        self.assertEqual([item["url"] for item in results], urls)
        self.assertEqual(sorted(calls), sorted(urls))


if __name__ == "__main__":
    unittest.main()

