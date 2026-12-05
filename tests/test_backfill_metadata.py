import importlib.util
from pathlib import Path
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "backfill_metadata.py"
SPEC = importlib.util.spec_from_file_location("backfill_metadata", SCRIPT)
backfill = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(backfill)


class BackfillMetadataTests(unittest.TestCase):
    def test_adds_missing_operational_metadata_idempotently(self):
        text = """---
id: apple.example
platform: apple
language: en-US
authority: operational
status: current
kb_checked_at: 2026-11-09
review_due: 2027-02-09
regions: [global]
topics: [review]
snapshot_package: legacy.zip
---

[Official source](https://developer.apple.com/example)
"""

        updated, changed = backfill.backfill_text(text)
        again, second_changed = backfill.backfill_text(updated)

        self.assertTrue(changed)
        self.assertFalse(second_changed)
        self.assertEqual(updated, again)
        self.assertIn("source_url: https://developer.apple.com/example", updated)
        self.assertIn("coverage_status: detailed-summary", updated)
        self.assertIn("owner: platform-apple", updated)
        self.assertIn("risk: medium", updated)
        self.assertNotIn("snapshot_package", updated)


if __name__ == "__main__":
    unittest.main()
