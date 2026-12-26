import importlib.util
import json
import re
import shutil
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
    @staticmethod
    def _window_payload():
        return {
            "schema_version": 1,
            "snapshot_date": "2026-12-09",
            "timezone": "Asia/Shanghai",
            "events": [
                {
                    "event_id": "window-card",
                    "platform": "google-play",
                    "precision": "window",
                    "date": None,
                    "month": None,
                    "window_label_zh": "2027 年初",
                    "window_label_en": "Early 2027",
                    "category": "technical-sdk",
                    "source_tier": "public-official",
                    "status": "upcoming",
                    "regions": ["global"],
                    "title_zh": "窗口节点",
                    "title_en": "Window milestone",
                    "applies_to_zh": "适用对象",
                    "applies_to_en": "Scope",
                    "action_zh": "执行动作",
                    "action_en": "Required action",
                    "channel_note_zh": "官方来源",
                    "channel_note_en": "Official source",
                    "official_sources": [{"label_zh": "官方", "label_en": "Official", "url": "https://developer.android.com/blog"}],
                    "kb_topic_stem": "docs/google-play/target-api/target-api-level",
                    "checked_at": "2026-12-09",
                    "history": [],
                }
            ],
        }

    def test_window_precision_accepts_only_null_dates_and_window_labels(self):
        payload = self._window_payload()

        sync_calendar.validate_events(payload)

        payload["events"][0]["date"] = "2027-01-01"
        with self.assertRaises(ValueError):
            sync_calendar.validate_events(payload)

        payload = self._window_payload()
        payload["events"][0]["window_label_en"] = ""
        with self.assertRaises(ValueError):
            sync_calendar.validate_events(payload)

    def test_render_calendar_exposes_window_watchlist_without_fake_date(self):
        repo_root = Path(__file__).resolve().parents[1]

        rendered = sync_calendar.render_calendar(self._window_payload(), repo_root / "docs", "en-US")

        self.assertIn("Seasonal, TBD & Trigger-Based Watchlist", rendered)
        self.assertIn("Early 2027", rendered)
        self.assertNotIn("2027-01-01", rendered)

    def test_validate_events_rejects_non_store_platforms(self):
        repo_root = Path(__file__).resolve().parents[1]
        payload = json.loads((repo_root / "data/calendar/events.json").read_text(encoding="utf-8"))
        payload["events"] = [deepcopy(payload["events"][0])]
        payload["events"][0]["platform"] = "shared"

        with self.assertRaises(ValueError):
            sync_calendar.validate_events(payload)

    def test_html_exposes_window_filter_watchlist_and_adjacent_today_guard(self):
        repo_root = Path(__file__).resolve().parents[1]
        payload = json.loads((repo_root / "data/calendar/events.json").read_text(encoding="utf-8"))
        payload["events"] = [event for event in payload["events"] if event["platform"] in {"apple", "google-play"}]

        html = sync_calendar.render_html(payload, repo_root / "docs")

        self.assertIn('<option value="window">', html)
        self.assertIn("Seasonal, TBD &amp; Trigger-Based Watchlist", html)
        self.assertNotIn("Shared &amp; Regulatory", html)
        self.assertIn("const isToday = !adjacent && date === today;", html)

    def test_html_month_selector_excludes_window_cards_without_months(self):
        repo_root = Path(__file__).resolve().parents[1]
        payload = json.loads((repo_root / "data/calendar/events.json").read_text(encoding="utf-8"))

        html = sync_calendar.render_html(payload, repo_root / "docs")

        self.assertIn(
            "const MONTHS = [...new Set(DATA.events.filter((event) => event.month).map((event) => event.month))].sort();",
            html,
        )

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

        upcoming, month_only, windows, recently_passed = sync_calendar.partition_events(
            events, "2026-12-09"
        )

        self.assertEqual([event["event_id"] for event in upcoming], ["future"])
        self.assertEqual(month_only, [])
        self.assertEqual(windows, [])
        self.assertEqual([event["event_id"] for event in recently_passed], ["past"])

    def test_real_calendar_has_no_missing_document_stems(self):
        repo_root = Path(__file__).resolve().parents[1]
        payload = json.loads((repo_root / "data/calendar/events.json").read_text(encoding="utf-8"))

        with tempfile.TemporaryDirectory() as _unused:
            missing = sync_calendar.find_missing_stems(payload["events"], repo_root / "docs")

        self.assertEqual(missing, [])

    def test_real_calendar_has_47_pure_store_events_by_precision(self):
        repo_root = Path(__file__).resolve().parents[1]
        payload = json.loads((repo_root / "data/calendar/events.json").read_text(encoding="utf-8"))
        events = payload["events"]

        self.assertEqual(len(events), 47)
        self.assertEqual({event["platform"] for event in events}, {"apple", "google-play"})
        self.assertEqual(sum(event["precision"] == "day" for event in events), 29)
        self.assertEqual(sum(event["precision"] == "month" for event in events), 12)
        self.assertEqual(sum(event["precision"] == "window" for event in events), 6)
        day_events = [event for event in events if event["precision"] == "day"]
        self.assertEqual(sum(event["status"] == "recently-passed" for event in day_events), 1)
        self.assertEqual(sum(event["status"] == "upcoming" for event in day_events), 28)
        self.assertTrue(all(event["kb_topic_stem"] for event in events))
        self.assertTrue(all(event["date"] is None and event["month"] is None for event in events if event["precision"] == "window"))

    def test_calendar_counts_are_derived_from_payload_and_public_playbooks(self):
        repo_root = Path(__file__).resolve().parents[1]
        payload = json.loads((repo_root / "data/calendar/events.json").read_text(encoding="utf-8"))

        self.assertEqual(
            sync_calendar.calendar_counts(payload),
            {"total": 47, "day": 29, "month": 12, "window": 6, "playbooks": 5},
        )

    def test_check_only_covers_calendar_and_data_readme_count_summaries(self):
        source_root = Path(__file__).resolve().parents[1]

        for relative_path, old_count, stale_count in (
            (Path("calendar/README.md"), "47", "46"),
            (Path("data/calendar/README.md"), "47", "46"),
        ):
            with self.subTest(relative_path=relative_path):
                with tempfile.TemporaryDirectory() as temporary_dir:
                    repo_root = Path(temporary_dir)
                    shutil.copytree(source_root / "docs", repo_root / "docs")
                    (repo_root / "data" / "calendar").mkdir(parents=True)
                    shutil.copy2(
                        source_root / "data" / "calendar" / "events.json",
                        repo_root / "data" / "calendar" / "events.json",
                    )
                    (repo_root / "calendar").mkdir(parents=True)
                    shutil.copy2(source_root / "calendar" / "index.html", repo_root / "calendar" / "index.html")
                    shutil.copy2(source_root / "calendar" / "README.md", repo_root / "calendar" / "README.md")
                    shutil.copy2(
                        source_root / "data" / "calendar" / "README.md",
                        repo_root / "data" / "calendar" / "README.md",
                    )
                    target = repo_root / relative_path
                    target.write_text(
                        target.read_text(encoding="utf-8").replace(old_count, stale_count, 1),
                        encoding="utf-8",
                    )
                    with self.assertRaises(ValueError):
                        sync_calendar.run(
                            repo_root / "data" / "calendar" / "events.json",
                            repo_root / "docs",
                            html_out=repo_root / "calendar" / "index.html",
                            check_only=True,
                        )

    def test_apple_regional_date_and_unannounced_windows_remain_distinct(self):
        root = Path(__file__).resolve().parents[1]
        payload = json.loads((root / "data/calendar/events.json").read_text(encoding="utf-8"))
        events = {e["event_id"]: e for e in payload["events"]}
        ca = events["apple-2027-01-01-ca-age-range-sharing"]
        self.assertEqual((ca["precision"],ca["date"],ca["regions"]), ("day","2027-01-01",["US-CA"]))
        for id in ("apple-al-age-assurance-rollout-paused-watch","apple-id-ae-age-assurance-upcoming-watch"):
            row = events[id]
            self.assertEqual((row["precision"],row["date"],row["month"]), ("window",None,None))
        self.assertEqual(len(events),len(payload["events"]))
        html = sync_calendar.render_html(payload,root/"docs")
        self.assertIn('return state.lang === "en-US" ? "Date passed" : "日期已过"',html)
        markdown = sync_calendar.render_calendar(payload,root/"docs","en-US")
        self.assertIn("Baseline: "+chr(96)+"2026-12-26"+chr(96),markdown)

    def test_manage_contacts_promotes_original_id_and_keeps_summer_prompt(self):
        root = Path(__file__).resolve().parents[1]
        events = json.loads((root / "data/calendar/events.json").read_text(encoding="utf-8"))["events"]
        rows = [e for e in events if "manage-contacts" in e["event_id"]]
        self.assertEqual(len(rows),2)
        dated = next(e for e in rows if e["event_id"] == "gp-2027-08-manage-contacts-month-level")
        self.assertEqual((dated["precision"],dated["date"]),("day","2027-08-25"))
        self.assertEqual(dated["history"][-1]["previous_precision"],"month")
        summer = next(e for e in rows if e["event_id"] == "gp-2027-summer-manage-contacts-declare")
        self.assertEqual((summer["precision"],summer["date"],summer["month"]),("window",None,None))

    def test_google_play_product_requirements_use_the_confirmed_enforcement_day(self):
        repo_root = Path(__file__).resolve().parents[1]
        payload = json.loads((repo_root / "data/calendar/events.json").read_text(encoding="utf-8"))
        ids = {
            "gp-2027-02-bitmap-memory-threshold",
            "gp-2027-02-dex-shrinking-optimization",
            "gp-2027-02-rss-swap-memory-threshold",
        }
        upcoming, months, _, _ = sync_calendar.partition_events(payload["events"], payload["snapshot_date"])
        dated = [e for e in upcoming if e["event_id"] in ids]
        self.assertEqual({e["event_id"] for e in dated}, ids)
        self.assertEqual(len(dated), 3)
        self.assertFalse(any(e["event_id"] in ids for e in months))
        for event in dated:
            self.assertEqual(event["date"], "2027-02-15")
            self.assertIn("google-play-product-requirements", event["kb_topic_stem"])
            self.assertFalse(re.search(r"TBD|28.day|待定|28 天", event["action_en"] + event["action_zh"]))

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
        self.assertEqual(len(embedded_payload["events"]), 47)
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
        source_root = Path(__file__).resolve().parents[1]

        with tempfile.TemporaryDirectory() as temporary_dir:
            repo_root = Path(temporary_dir)
            shutil.copytree(source_root / "docs", repo_root / "docs")
            (repo_root / "data" / "calendar").mkdir(parents=True)
            shutil.copy2(
                source_root / "data" / "calendar" / "events.json",
                repo_root / "data" / "calendar" / "events.json",
            )
            (repo_root / "calendar").mkdir(parents=True)
            shutil.copy2(source_root / "calendar" / "README.md", repo_root / "calendar" / "README.md")
            shutil.copy2(
                source_root / "data" / "calendar" / "README.md",
                repo_root / "data" / "calendar" / "README.md",
            )
            events_path = repo_root / "data/calendar/events.json"
            docs_root = repo_root / "docs"
            html_path = repo_root / "calendar" / "index.html"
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
