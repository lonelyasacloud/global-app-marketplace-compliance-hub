import importlib.util
import json
import re
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "sync_calendar.py"
SPEC = importlib.util.spec_from_file_location("sync_calendar", SCRIPT)
sync_calendar = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(sync_calendar)


class SyncCalendarTests(unittest.TestCase):
    def test_month_precision_rejects_a_non_null_date(self):
        payload = {
            "schema_version": 1,
            "snapshot_date": "2026-12-09",
            "timezone": "Asia/Shanghai",
            "events": [
                {
                    "event_id": "month-with-date",
                    "precision": "month",
                    "date": "2027-04-01",
                    "month": "2027-04",
                    "status": "upcoming",
                }
            ],
        }

        with self.assertRaises(ValueError):
            sync_calendar.validate_events(payload)

    def test_countdown_uses_calendar_days_from_the_snapshot(self):
        self.assertEqual(sync_calendar.days_until("2026-12-09", "2027-01-12"), 34)
        self.assertEqual(sync_calendar.days_until("2026-12-09", "2027-01-31"), 53)

    def test_calendar_renders_all_official_sources(self):
        event = {
            "official_sources": [
                {"label_zh": "规格页", "label_en": "Specs", "url": "https://example.com/specs"},
                {"label_zh": "公告", "label_en": "Announcement", "url": "https://example.com/news"},
            ]
        }

        rendered = sync_calendar._source_link(event, "en-US")

        self.assertIn("[Specs](https://example.com/specs)", rendered)
        self.assertIn("[Announcement](https://example.com/news)", rendered)

    def test_past_day_events_are_classified_as_recently_passed(self):
        events = [
            {
                "event_id": "past",
                "precision": "day",
                "date": "2026-12-08",
                "month": "2026-12",
                "status": "upcoming",
            },
            {
                "event_id": "future",
                "precision": "day",
                "date": "2026-12-10",
                "month": "2026-12",
                "status": "upcoming",
            },
        ]

        upcoming, month_only, recently_passed = sync_calendar.partition_events(
            events, "2026-12-09"
        )

        self.assertEqual([event["event_id"] for event in upcoming], ["future"])
        self.assertEqual(month_only, [])
        self.assertEqual([event["event_id"] for event in recently_passed], ["past"])

    def test_real_calendar_has_no_missing_document_stems(self):
        repo_root = Path(__file__).resolve().parents[1]
        payload = json.loads((repo_root / "data/calendar/events.json").read_text(encoding="utf-8"))

        with tempfile.TemporaryDirectory() as _unused:
            missing = sync_calendar.find_missing_stems(payload["events"], repo_root / "docs")

        self.assertEqual(missing, [])

    def test_html_embeds_all_events_playbooks_and_has_no_external_cdn(self):
        repo_root = Path(__file__).resolve().parents[1]
        events_path = repo_root / "data/calendar/events.json"
        payload = json.loads(events_path.read_text(encoding="utf-8"))

        html = sync_calendar.render_html(payload, repo_root / "docs")

        for event in payload["events"]:
            self.assertIn(event["event_id"], html)
        self.assertIn('<script id="calendar-data" type="application/json">', html)
        self.assertIn("apple-age-rating-2027-playbook", html)
        self.assertIn("google-play-adaptive-foldables-api37-playbook", html)
        embedded = re.search(
            r'<script id="calendar-data" type="application/json">(.*?)</script>',
            html,
            re.DOTALL,
        )
        self.assertIsNotNone(embedded)
        embedded_payload = json.loads(embedded.group(1))
        self.assertEqual(len(embedded_payload["events"]), 16)
        self.assertEqual(len(embedded_payload["field_playbooks"]), 5)
        self.assertNotRegex(html, r'<script\b[^>]+src=["\']https?://')
        self.assertNotRegex(html, r'<link\b[^>]+href=["\']https?://')

    def test_html_escapes_script_terminators_inside_embedded_json(self):
        repo_root = Path(__file__).resolve().parents[1]
        payload = json.loads((repo_root / "data/calendar/events.json").read_text(encoding="utf-8"))
        payload = deepcopy(payload)
        payload["events"][0]["title_en"] = "Unsafe </ScRiPt><script>alert(1)</ScRiPt>"

        html = sync_calendar.render_html(payload, repo_root / "docs")

        self.assertIn("<\\/script>", html)
        embedded = re.search(
            r'<script id="calendar-data" type="application/json">(.*?)</script>',
            html,
            re.DOTALL,
        )
        self.assertIsNotNone(embedded)
        self.assertNotIn("</ScRiPt><script>", embedded.group(1))
        json.loads(embedded.group(1).replace("<\\/script", "</script"))

    def test_check_only_fails_when_generated_html_is_modified(self):
        repo_root = Path(__file__).resolve().parents[1]
        events_path = repo_root / "data/calendar/events.json"
        docs_root = repo_root / "docs"

        with tempfile.TemporaryDirectory() as temporary_dir:
            html_path = Path(temporary_dir) / "calendar" / "index.html"
            sync_calendar.run(events_path, docs_root, html_out=html_path)
            html_path.write_text(html_path.read_text(encoding="utf-8") + "<!-- manual edit -->\n", encoding="utf-8")

            with self.assertRaises(ValueError):
                sync_calendar.run(events_path, docs_root, html_out=html_path, check_only=True)

    def test_html_scopes_event_jump_handlers_to_their_rendered_regions(self):
        repo_root = Path(__file__).resolve().parents[1]
        payload = json.loads((repo_root / "data/calendar/events.json").read_text(encoding="utf-8"))

        html = sync_calendar.render_html(payload, repo_root / "docs")

        self.assertIn('document.querySelectorAll("#urgent-ribbon [data-jump-event]")', html)
        self.assertIn('document.querySelectorAll("#calendar-grid [data-jump-event]")', html)
        self.assertIn('document.querySelectorAll("#all-matching [data-jump-event]")', html)

    def test_html_ribbon_jump_clears_filters_when_target_is_hidden(self):
        repo_root = Path(__file__).resolve().parents[1]
        payload = json.loads((repo_root / "data/calendar/events.json").read_text(encoding="utf-8"))

        html = sync_calendar.render_html(payload, repo_root / "docs")

        self.assertIn("if (!eventMatches(event))", html)
        self.assertIn('state.platform = "all"', html)
        self.assertIn('state.category = "all"', html)
        self.assertIn('state.precision = "all"', html)


if __name__ == "__main__":
    unittest.main()
