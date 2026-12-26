import importlib.util,json,tempfile,unittest
from pathlib import Path
from copy import deepcopy
ROOT=Path(__file__).resolve().parents[1]
SPEC=importlib.util.spec_from_file_location("sync_calendar", ROOT/"scripts/sync_calendar.py")
mod=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(mod)
class CrosswalkTest(unittest.TestCase):
    def setUp(self):
        self.events=json.loads((ROOT/"data/calendar/events.json").read_text())["events"]
        self.doc=json.loads((ROOT/"data/calendar/dispatch-crosswalk.json").read_text())
    def load(self,doc):
        with tempfile.TemporaryDirectory() as x:
            p=Path(x)/"map.json";p.write_text(json.dumps(doc));return mod.load_dispatch_crosswalk(self.events,p)
    def test_exact_twelve_unique_links(self):
        a=self.load(self.doc)
        self.assertEqual(len(a),12)
        self.assertEqual(len({r["dispatch_event_id"] for rows in a.values() for r in rows}),8)
        self.assertEqual(a,self.load(self.doc))
        self.assertTrue(all(set(row)=={"dispatch_event_id","relation"} for rows in a.values() for row in rows))
    def test_window_and_precision_contract(self):
        a=self.load(self.doc)
        self.assertEqual(a["apple-al-age-assurance-rollout-paused-watch"][0]["relation"],"window_watch")
        for row_id, relation in [("apple-al-age-assurance-rollout-paused-watch","implementation"),("apple-2027-01-01-ca-age-range-sharing","window_watch")]:
            d=deepcopy(self.doc);next(r for r in d["links"] if r["hub_event_id"]==row_id)["relation"]=relation
            with self.assertRaises(ValueError):self.load(d)
    def test_reject_date_source_id_duplicate_extra_field(self):
        for k,v in [("date","2099-01-01"),("official_url","https://evil.invalid"),("hub_event_id","missing"),("dispatch_event_id","../../etc"),("relation","same_case")]:
            d=deepcopy(self.doc);d["links"][0][k]=v
            with self.assertRaises(ValueError):self.load(d)
        d=deepcopy(self.doc);d["links"].append(d["links"][0])
        with self.assertRaises(ValueError):self.load(d)
        d=deepcopy(self.doc);d["links"][0]["private_notes"]="canary"
        with self.assertRaises(ValueError):self.load(d)
