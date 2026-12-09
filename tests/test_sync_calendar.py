import importlib.util
import json
import tempfile
import unittest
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


if __name__ == "__main__":
    unittest.main()
