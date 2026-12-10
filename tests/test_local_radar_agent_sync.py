import importlib.util
import json
from pathlib import Path
import plistlib
import tempfile
from unittest import mock
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "local_radar_agent_sync.py"
SPEC = importlib.util.spec_from_file_location("local_radar_agent_sync", SCRIPT)
radar = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(radar)


class LocalRadarAgentSyncTests(unittest.TestCase):
    def test_zero_open_issues_exits_without_prompt_or_agent(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            report = root / "watch-report.json"
            report.write_text(json.dumps({"action_required": False}), encoding="utf-8")
            output_dir = root / "build" / "radar-sync"
            with mock.patch.object(radar.subprocess, "run") as run:
                result = radar.main(
                    [
                        "--repo-root",
                        str(root),
                        "--watch-report",
                        str(report),
                        "--output-dir",
                        str(output_dir),
                        "--agent-cmd",
                        "echo should-not-run",
                    ]
                )

        self.assertEqual(result, 0)
        run.assert_not_called()
        self.assertFalse(output_dir.exists())

    def test_open_issue_generates_schema_locked_prompt(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            report = root / "watch-report.json"
            report.write_text(
                json.dumps(
                    {
                        "action_required": True,
                        "issues": [
                            {
                                "number": 42,
                                "title": "[Policy Radar] Policy changed",
                                "body": "Official source changed.",
                                "url": "https://github.com/example/repo/issues/42",
                            }
                        ],
                    }
                ),
                encoding="utf-8",
            )
            output_dir = root / "build" / "radar-sync"
            result = radar.main(
                [
                    "--repo-root",
                    str(root),
                    "--watch-report",
                    str(report),
                    "--output-dir",
                    str(output_dir),
                    "--dry-run",
                ]
            )
            prompt = (output_dir / "agent-task-prompt.md").read_text(encoding="utf-8")

        self.assertEqual(result, 0)
        self.assertIn("#42", prompt)
        self.assertIn("Official source changed.", prompt)
        self.assertIn("fix/radar-sync-", prompt)
        self.assertIn("scripts/kb_core.py", prompt)
        self.assertIn("SECURITY.md", prompt)
        self.assertIn("watch_upstream.py --update-baseline", prompt)
        self.assertIn("python3 scripts/check_links.py --root .", prompt)
        self.assertIn("Closes #42", prompt)

    def test_print_launchd_outputs_valid_plist(self):
        with tempfile.TemporaryDirectory() as tmp:
            with mock.patch("sys.stdout") as stdout:
                result = radar.main(["--repo-root", tmp, "--print-launchd"])
                xml = "".join(str(call.args[0]) for call in stdout.write.call_args_list)

        self.assertEqual(result, 0)
        plist = plistlib.loads(xml.encode("utf-8"))
        self.assertEqual(plist["Label"], "com.lonelycloud.compliance-radar-sync")
        intervals = plist["StartCalendarInterval"]
        self.assertEqual(len(intervals), 5)
        self.assertEqual({item["Weekday"] for item in intervals}, {2, 3, 4, 5, 6})
        self.assertTrue(all(item["Hour"] == 12 and item["Minute"] == 5 for item in intervals))
        self.assertIn("EnvironmentVariables", plist)
        self.assertIn("PATH", plist["EnvironmentVariables"])
        self.assertIn("COMPLIANCE_AGENT_CMD", plist["EnvironmentVariables"])


if __name__ == "__main__":
    unittest.main()
