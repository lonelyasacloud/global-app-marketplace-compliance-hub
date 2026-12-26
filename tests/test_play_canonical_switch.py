from concurrent.futures import ThreadPoolExecutor
from contextlib import redirect_stdout,redirect_stderr
from copy import deepcopy
from datetime import datetime,timezone
import io
import json
from pathlib import Path
import sys
import tempfile
import threading
import time
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
import shared_source_transport as t
import shared_source_replay as replay
import watch_upstream as watch

KNOWN=list(t.PLAY_REVIEWED_INVENTORY)
UNKNOWN="https://support.google.com/googleplay/android-developer/answer/99999999"
OLD_LINK="https://support.google.com/googleplay/android-developer/answer/18100766"
BODY=("<main>Example policy center; not official content. " +
      "".join(f'<a href="{url}">Sample {n}</a>' for n,url in enumerate(KNOWN+[UNKNOWN]))+"</main>").encode()

class CanonicalSwitch(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.original_config=json.loads(watch.DEFAULT_CONFIG.read_text())
        cls.cfg={**cls.original_config,"sources":[x for x in cls.original_config["sources"] if x["id"] in t.PLAY_KINDS]}
        cls.topics=watch.index_local_topics(watch.DEFAULT_DOCS)
        cls.real_baseline=json.loads(watch.DEFAULT_BASELINE.read_text())
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name)
        self.cache=self.root/".private"/"shared-cache";self.cache.mkdir(parents=True,mode=0o700)
        self.now=datetime(2026,12,26,6,tzinfo=timezone.utc)
        self.base=deepcopy(self.real_baseline)
        old=self.base["entries"]
        old["google-play.consolidated-policy"]["content_hash"]=watch.normalize_html_for_fingerprint(BODY.decode())[0]
        old["google-play.policy-center-link-inventory"]["seen_urls"]=[OLD_LINK]
    def tearDown(self):self.tmp.cleanup()
    def make(self,request,enabled=False,cfg=None):
        return t.SharedTransport(cfg or self.cfg,self.cache,self.root,request,lambda:self.now,canonical_enabled=enabled)
    def response(self,url,body=BODY,status=200,headers=None):
        return {"status":status,"final_url":url,"body":body,"headers":headers or {}}
    def held_state(self):
        old=self.make(lambda u,h:self.response(u,b"",301))
        r,s=t.run_candidate(self.cfg,self.base,self.topics,old)
        self.assertEqual(r["network_requests"],1)
        self.assertEqual(r["transport_status"][0]["status"],"access_held")
        return old,r,s
    def test_default_off_and_exact_mapping_only(self):
        t0=self.make(lambda *a:self.fail("no call"))
        self.assertFalse(t0.canonical_enabled)
        self.assertEqual(t0.key_for(t.PLAY_OLD),t.PLAY_OLD)
        self.assertEqual(t.canonical_plan(self.cfg)[0]["transport_url"],t.PLAY_OLD)
        self.assertEqual(t.canonical_plan(self.cfg,True)[0]["transport_url"],t.PLAY_CANONICAL)
        for bad in (t.PLAY_CANONICAL+"?hl=en",t.PLAY_CANONICAL+"#x","https://play.google/another","https://play.google:443/developer-content-policy/","https://example.com/developer-content-policy/"):
            with self.assertRaises(ValueError):t.approved_key(bad,True)
        with self.assertRaises(ValueError):replay.transport_key(t.PLAY_CANONICAL)
        with self.assertRaises(ValueError):t.manual_request(t.PLAY_CANONICAL,{})
        for change in ("id","kind","url","extra","subset"):
            cfg=deepcopy(self.cfg)
            if change=="id":cfg["sources"][0]["id"]="google-play.fake"
            if change=="kind":cfg["sources"][0]["kind"]="rss"
            if change=="url":cfg["sources"][0]["url"]=t.PLAY_CANONICAL
            if change=="extra":cfg["sources"].append({"id":"other","kind":"html_fingerprint","url":t.PLAY_OLD})
            if change=="subset":cfg["sources"].pop()
            with self.assertRaises(ValueError):t.canonical_plan(cfg,True)
        self.assertFalse((self.cache/t.PLAY_NAMESPACE).exists())

    def test_separate_origin_etag_cache_and_rollback(self):
        old_calls=[]
        def old_request(u,h):
            old_calls.append((u,h));return self.response(u,headers={"ETag":'"old-origin"'})
        old=self.make(old_request)
        r,s=t.run_candidate(self.cfg,self.base,self.topics,old)
        self.assertEqual(r["network_requests"],1)
        old_path,old_lock=old._paths(t.PLAY_OLD)
        old_bytes=old_path.read_bytes();self.assertIn(b"old-origin",old_bytes)
        original=deepcopy(s)
        calls=[]
        def new_request(u,h):
            calls.append((u,h))
            self.assertEqual(u,t.PLAY_CANONICAL);self.assertEqual(h,{})
            return self.response(u,headers={"ETag":'"canonical-origin"'})
        new=self.make(new_request,True)
        r2,s2=t.run_candidate(self.cfg,self.base,self.topics,new,previous_canonical_seed=s)
        self.assertEqual(calls,[(t.PLAY_CANONICAL,{})])
        self.assertEqual(r2["network_requests"],1);self.assertEqual(r2["candidate_changes"],0);self.assertEqual(r2["pending_count"],0)
        self.assertEqual(s,original);self.assertEqual(old_path.read_bytes(),old_bytes)
        new_path,new_lock=new._paths(t.PLAY_CANONICAL);self.assertNotEqual(old_path,new_path)
        self.assertEqual(new_path.parent,self.cache/t.PLAY_NAMESPACE)
        self.assertIn(b"canonical-origin",new_path.read_bytes());self.assertNotIn(b"old-origin",new_path.read_bytes())
        self.assertEqual(new_path.stat().st_mode&0o777,0o600)
        rolled=self.make(lambda *a:self.fail("rollback should reuse old cache"))
        r3,s3=t.run_candidate(self.cfg,self.base,self.topics,rolled,s)
        self.assertEqual(r3["network_requests"],0);self.assertFalse(r3["canonical_switch_enabled"])
        self.assertEqual(r3["transport_status"][0]["transport_url"],t.PLAY_OLD)
        self.assertEqual(old_path.read_bytes(),old_bytes)
        self.assertNotIn("canonical-origin",old_path.read_text())

    def test_prior_held_preserved_known_inventory_and_old_version_not_replayed(self):
        old,r,s=self.held_state()
        # Model an unresolved old candidate whose version is recognized by the stable source ID.
        sid="google-play.policy-center-link-inventory"
        native=next(v for v in watch.extract_matching_links(BODY.decode(),t.PLAY_CANONICAL,r"^https://support\.google\.com/googleplay/android-developer/answer/\d+") if v["url"]==UNKNOWN)
        cid="hub-observation-"+replay.sha(replay.stable([sid,"NEW_LINK_DISCOVERED",UNKNOWN,UNKNOWN]))
        s["pending"][cid]={"source_id":sid,"source_owner":"hub","publication_allowed":False,"candidate_id":cid,"observed_version_sha256":replay.sha(replay.stable(native))}
        snapshot=deepcopy(s);old_path,_=old._paths(t.PLAY_OLD);old_bytes=old_path.read_bytes()
        new=self.make(lambda u,h:self.response(u),True)
        r2,s2=t.run_candidate(self.cfg,self.base,self.topics,new,previous_canonical_seed=s)
        self.assertEqual(r2["network_requests"],1)
        self.assertEqual({x["source_id"] for x in r2["parser_status"]},set(t.PLAY_KINDS))
        self.assertEqual({x["signal"] for x in r2["parser_status"]},{"UNCHANGED","NEW_LINK_DISCOVERED"})
        self.assertEqual(r2["candidate_changes"],0);self.assertEqual(r2["pending_count"],0)
        self.assertEqual({x["reason"] for x in r2["suppressed_migration_candidates"]},{"existing_hub_source","existing_three_hub_milestones","prior_candidate_version_not_replayed"})
        self.assertEqual(set(s2["baseline"]["entries"][sid]["seen_urls"]),set([OLD_LINK]+KNOWN+[UNKNOWN]))
        self.assertEqual(s,snapshot);self.assertEqual(old_path.read_bytes(),old_bytes)
        self.assertEqual(r2["canonical_mapping"]["prior_source_state"][sid]["consecutive_failures"],1)
        repeat=self.make(lambda *a:self.fail("same canonical window must not fetch again"),True)
        r3,s3=t.run_candidate(self.cfg,self.base,self.topics,repeat,s2)
        self.assertEqual(r3["network_requests"],0);self.assertEqual(r3["pending_count"],0);self.assertFalse(r3["publication_allowed"])
        rollback=self.make(lambda *a:self.fail("old held state cannot silently retry"))
        r4,s4=t.run_candidate(self.cfg,self.base,self.topics,rollback,s)
        self.assertEqual(r4["network_requests"],0);self.assertEqual(r4["transport_status"][0]["status"],"deferred")
        self.assertEqual(s4["baseline"]["entries"],s["baseline"]["entries"])
        self.assertEqual(old_path.read_bytes(),old_bytes)
        self.assertEqual(r4["candidate_changes"],0)

    def test_canonical_shared_window_concurrent_one_request(self):
        calls=[];lock=threading.Lock()
        def fake(u,h):
            with lock:calls.append(u)
            time.sleep(.05)
            return self.response(u)
        objs=[self.make(fake,True) for _ in range(3)]
        with ThreadPoolExecutor(6) as pool:
            outputs=list(pool.map(lambda obj:obj(t.PLAY_OLD),objs*2))
        self.assertEqual(calls,[t.PLAY_CANONICAL]);self.assertEqual(sum(o.requests for o in objs),1)
        self.assertTrue(all(x[1]==t.PLAY_CANONICAL for x in outputs))
        with self.assertRaises(ValueError):objs[0](t.PLAY_CANONICAL)

    def test_no_seed_or_cross_state_or_foreign_response(self):
        old,r,s=self.held_state()
        enabled=self.make(lambda *a:self.fail("missing seed must fail before request"),True)
        with self.assertRaises(ValueError):t.run_candidate(self.cfg,self.base,self.topics,enabled)
        with self.assertRaises(ValueError):t.run_candidate(self.cfg,self.base,self.topics,enabled,s)
        valid=self.make(lambda u,h:{**self.response(u),"final_url":t.PLAY_CANONICAL+"other"},True)
        r2,s2=t.run_candidate(self.cfg,self.base,self.topics,valid,previous_canonical_seed=s)
        self.assertEqual(r2["network_requests"],1);self.assertEqual(r2["transport_status"][0]["status"],"transport_held");self.assertEqual(r2["pending_count"],0)
        default=self.make(lambda *a:self.fail("canonical state cannot be used in default mode"))
        with self.assertRaises(ValueError):t.run_candidate(self.cfg,self.base,self.topics,default,s2)

    def test_actual_cli_explicit_flag_private_paths_and_seed(self):
        # Execute CLI entry with injected fake request, real source registry/config,
        # no network. Use real clock for its fresh private cache window.
        old,r,s=self.held_state()
        original=self.root/".private"/"legacy-state.json"
        replay.write_private(original,s,self.root)
        old_bytes=original.read_bytes()
        ns=self.cache/t.PLAY_NAMESPACE
        argv=["--manual-live","--sources",*t.PLAY_KINDS,"--cache-dir",str(self.cache),
              "--state",str(ns/"state.json"),"--output",str(ns/"report.json"),
              "--reviewed-play-canonical","--canonical-from-state",str(original)]
        calls=[]
        def fake(u,h):
            calls.append((u,h));return self.response(u,BODY.replace(b"</main>",b" synthetic changed clause</main>"))
        with patch.object(watch,"ROOT",self.root), redirect_stdout(io.StringIO()):
            t.main(argv,request=fake)
        self.assertEqual(calls,[(t.PLAY_CANONICAL,{})])
        self.assertEqual(original.read_bytes(),old_bytes)
        report=json.loads((ns/"report.json").read_text())
        self.assertTrue(report["canonical_switch_enabled"]);self.assertFalse(report["publication_allowed"])
        self.assertEqual(report["network_requests"],1)
        self.assertTrue(report["candidates"]) # synthetic changed representation may be a metadata lead only
        self.assertTrue(all(x["publication_allowed"] is False and x["first_published_at"] is None and x["decision_at"] is None and x["effective_at"] is None for x in report["candidates"]))
        self.assertEqual(next(x for x in report["candidates"] if x["signal"]=="CONTENT_CHANGED")["observed_locator"],t.PLAY_CANONICAL)
        self.assertEqual((ns/"report.json").stat().st_mode&0o777,0o600)
        # A second run no seed, same namespace/state, fresh-cache zero network.
        repeat=argv[:-2]
        with patch.object(watch,"ROOT",self.root), redirect_stdout(io.StringIO()):
            t.main(repeat,request=lambda *a:self.fail("repeat network"))
        self.assertEqual(json.loads((ns/"report.json").read_text())["network_requests"],0)
        # Default cannot consume canonical state/output, even if it exists.
        default=[x for x in repeat if x!="--reviewed-play-canonical"]
        with patch.object(watch,"ROOT",self.root), redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit):t.main(default,request=lambda *a:self.fail("must reject before request"))
        # Flag cannot write to original state namespace.
        bad=argv.copy();bad[bad.index("--state")+1]=str(original)
        with patch.object(watch,"ROOT",self.root), redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit):t.main(bad,request=lambda *a:self.fail("must reject before request"))
        self.assertEqual(original.read_bytes(),old_bytes)
