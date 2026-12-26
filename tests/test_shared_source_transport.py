import asyncio
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timedelta,timezone
import json
from pathlib import Path
import sys
import subprocess
import tempfile
import threading
import time
import unittest
from urllib.error import HTTPError

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
import shared_source_transport as transport
import shared_source_replay as replay
import watch_upstream as watch
APPLE="https://developer.apple.com"
PLAY="https://support.google.com/googleplay/android-developer"
DUPLICATES=("apple.app-review-guidelines","apple.guidelines-link-inventory","google-play.consolidated-policy","google-play.policy-center-link-inventory")

class TransportTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.full=json.loads(watch.DEFAULT_CONFIG.read_text())
        cls.baseline=json.loads(watch.DEFAULT_BASELINE.read_text())
        cls.topics=watch.index_local_topics(watch.DEFAULT_DOCS)
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name)
        self.cache=self.root/".private"/"cache";self.cache.mkdir(parents=True,mode=0o700)
        self.time=datetime(2026,12,26,6,tzinfo=timezone.utc)
    def tearDown(self):
        self.tmp.cleanup()
    def clock(self):return self.time
    def config(self,*ids):return {**self.full,"sources":[x for x in self.full["sources"] if x["id"] in ids]}
    def response(self,url,body=b"<main>synthetic text</main>",status=200,headers=None):
        return {"status":status,"final_url":url,"body":body,"headers":headers or {}}
    def make(self,cfg,request,min_interval=900):
        return transport.SharedTransport(cfg,self.cache,self.root,request,self.clock,min_interval)
    def test_actual_evaluator_two_parallel_requests_four_parsers_fresh_cache_zero(self):
        cfg=self.config(*DUPLICATES);calls=[];barrier=threading.Barrier(2)
        def fetch(url,headers):
            calls.append(url);barrier.wait(timeout=2)
            child=APPLE+"/support/synthetic-route" if "apple.com" in url else PLAY+"/answer/99999999"
            return self.response(url,f"<main>Updated December 26, 2026. synthetic<a href='{child}'>New link</a></main>".encode())
        shared=self.make(cfg,fetch)
        r,s=transport.run_candidate(cfg,self.baseline,self.topics,shared)
        self.assertEqual(len(calls),2);self.assertEqual(r["network_requests"],2)
        self.assertEqual(r["source_count"],4);self.assertEqual(len(r["parser_status"]),4)
        self.assertEqual({x["signal"] for x in r["parser_status"]},{"CONTENT_CHANGED","NEW_LINK_DISCOVERED"})
        self.assertEqual(r["candidate_changes"],4)
        self.assertTrue(all(not x["publication_allowed"] and x["mode"]=="manual_live_candidate" and x["first_published_at"] is None and x["effective_at"] is None for x in r["candidates"]))
        self.assertTrue(all(x["status"]=="fetched_200" for x in r["transport_status"]))
        repeat=self.make(cfg,lambda *args:self.fail("fresh cache must not refetch"))
        r2,s2=transport.run_candidate(cfg,self.baseline,self.topics,repeat,s)
        self.assertEqual(r2["network_requests"],0);self.assertEqual(r2["candidate_changes"],0)
        self.assertEqual({x["status"] for x in r2["transport_status"]},{"fresh_shared_cache"})
        self.assertEqual(r["candidates"],r2["candidates"])
    def test_async_overlapping_instances_one_shared_lock_and_request(self):
        cfg=self.config(DUPLICATES[0],DUPLICATES[1]);url=cfg["sources"][0]["url"];calls=[];gate=threading.Lock()
        def fetch(u,h):
            with gate:calls.append(u)
            time.sleep(0.05);return self.response(u)
        instances=[self.make(cfg,fetch) for _ in range(4)]
        async def work():
            return await asyncio.gather(*(asyncio.to_thread(t,url) for t in instances for _ in range(2)))
        outputs=asyncio.run(work())
        self.assertEqual(len(outputs),8);self.assertEqual(len(calls),1);self.assertEqual(sum(x.requests for x in instances),1)
        self.assertTrue(all(x[2]=="<main>synthetic text</main>" for x in outputs))
        self.assertEqual({x.metadata()[0]["status"] for x in instances},{"fetched_200","fresh_shared_cache"})
    def test_two_independent_processes_share_flock_and_atomic_cache(self):
        cfg=self.config(DUPLICATES[0],DUPLICATES[1]);url=cfg["sources"][0]["url"]
        marker=self.root/"fake-request-count.log"
        code=r"""import json,sys,time
from datetime import datetime,timezone
from pathlib import Path
sys.path.insert(0,sys.argv[1])
import shared_source_transport as t
root=Path(sys.argv[2]);cache=root/".private"/"cache";marker=root/"fake-request-count.log";cfg=json.loads(sys.argv[3]);url=sys.argv[4]
def fetch(u,h):
    with marker.open("a") as f:f.write("1\n")
    time.sleep(.18)
    return {"status":200,"final_url":u,"headers":{},"body":b"<main>test</main>"}
x=t.SharedTransport(cfg,cache,root,fetch,lambda:datetime(2026,12,26,6,tzinfo=timezone.utc))
assert x(url)[2]=="<main>test</main>"
print(x.requests)
"""
        args=[sys.executable,"-c",code,str(ROOT/"scripts"),str(self.root),json.dumps(cfg),url]
        procs=[subprocess.Popen(args,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True) for _ in range(2)]
        counts=[]
        for p in procs:
            out,err=p.communicate(timeout=10)
            self.assertEqual(p.returncode,0,err);counts.append(int(out.strip()))
        self.assertEqual(sorted(counts),[0,1])
        self.assertEqual(marker.read_text().splitlines(),["1"])

    def test_conditional_304_reuses_exact_bytes_and_not_new_candidate(self):
        cfg=self.config("apple.asc-release-notes");url=cfg["sources"][0]["url"]
        first=self.make(cfg,lambda u,h:self.response(u,headers={"ETag":'"test-v1"',"Last-Modified":"Fri, 25 Dec 2026 05:00:00 GMT"}),min_interval=1)
        r,s=transport.run_candidate(cfg,self.baseline,self.topics,first)
        self.assertEqual(r["candidate_changes"],1)
        self.time+=timedelta(seconds=2)
        def not_modified(u,h):
            self.assertEqual(h["If-None-Match"],'"test-v1"');self.assertIn("If-Modified-Since",h)
            return self.response(u,b"",304)
        second=self.make(cfg,not_modified,min_interval=1)
        r2,s2=transport.run_candidate(cfg,self.baseline,self.topics,second,s)
        self.assertEqual(r2["network_requests"],1);self.assertEqual(r2["candidate_changes"],0)
        t=r2["transport_status"][0];self.assertEqual(t["http_status"],304);self.assertEqual(t["status"],"not_modified_304")
        self.assertEqual(t["captured_at"],r["transport_status"][0]["captured_at"])
        self.assertEqual(r2["parser_status"][0]["parser_input_http_status"],200)
    def test_rate_limit_shared_failure_deferred_no_stale_body(self):
        cfg=self.config(DUPLICATES[0],DUPLICATES[1])
        warm=self.make(cfg,lambda u,h:self.response(u),min_interval=1)
        r,s=transport.run_candidate(cfg,self.baseline,self.topics,warm)
        self.time+=timedelta(seconds=2)
        limited=self.make(cfg,lambda u,h:self.response(u,b"",429,{"Retry-After":"120"}),min_interval=1)
        r2,s2=transport.run_candidate(cfg,self.baseline,self.topics,limited,s)
        self.assertEqual(r2["network_requests"],1);self.assertEqual(r2["candidate_changes"],0)
        self.assertEqual(r2["transport_status"][0]["status"],"rate_limited")
        self.assertTrue(all(x["signal"].startswith("ACCESS_") for x in r2["parser_status"]))
        self.assertIsNone(r2["transport_status"][0]["body_sha256"])
        self.time+=timedelta(seconds=110)
        deferred=self.make(cfg,lambda *a:self.fail("Retry-After must defer"),min_interval=1)
        r3,s3=transport.run_candidate(cfg,self.baseline,self.topics,deferred,s2)
        self.assertEqual(r3["network_requests"],0);self.assertEqual(r3["transport_status"][0]["status"],"deferred")
        self.assertTrue(all(x["signal"]=="DEFERRED" and x["parser_input_http_status"] is None for x in r3["parser_status"]))
        self.assertEqual(s3["baseline"]["entries"],s2["baseline"]["entries"])
        self.time+=timedelta(seconds=11)
        recover=self.make(cfg,lambda u,h:self.response(u),min_interval=1)
        r4,s4=transport.run_candidate(cfg,self.baseline,self.topics,recover,s3)
        self.assertEqual(r4["network_requests"],1);self.assertEqual(r4["candidate_changes"],0)
    def test_transport_failures_never_candidate_or_follow_redirect(self):
        cfg=self.config("apple.asc-release-notes")
        for n,fetch in enumerate((
            lambda u,h:self.response(u,b"<title>Just a moment</title>"),
            lambda u,h:self.response(u,b"",304),
            lambda u,h:self.response(u,b"",301),
            lambda u,h:{**self.response(u),"final_url":"https://example.invalid"},
            lambda u,h:self.response(u,b""),
        )):
            self.cache=self.root/".private"/str(n);self.cache.mkdir(mode=0o700)
            t=self.make(cfg,fetch);r,_=transport.run_candidate(cfg,self.baseline,self.topics,t)
            self.assertEqual(r["network_requests"],1);self.assertEqual(r["pending_count"],0)
            self.assertIsNone(r["transport_status"][0]["body_sha256"]);self.assertTrue(r["transport_status"][0]["retry_at"])
        self.assertIsNone(transport.NoRedirect().redirect_request(None,None,302,"",{},"https://example.invalid"))
    def test_locale_keys_preserved_and_bad_path_rejected_before_request(self):
        a=PLAY+"/answer/123?hl=en";b=PLAY+"/answer/123?hl=zh-CN"
        cfg={"sources":[{"id":"lang.en","url":a},{"id":"lang.zh","url":b}]};calls=[]
        t=self.make(cfg,lambda u,h:(calls.append(u) or self.response(u)))
        with ThreadPoolExecutor(2) as ex:list(ex.map(t,[a,b]))
        self.assertEqual(set(calls),{a,b})
        with self.assertRaises(ValueError):t("https://example.invalid")
        with self.assertRaises(ValueError):t(PLAY+"/answer/999")
    def test_malformed_rss_parser_is_not_policy_candidate(self):
        cfg=self.config("apple.developer-news-rss")
        t=self.make(cfg,lambda u,h:self.response(u,b"invalid RSS"))
        r,s=transport.run_candidate(cfg,self.baseline,self.topics,t)
        self.assertEqual(r["pending_count"],0)
        self.assertTrue(r["parser_status"][0]["signal"].startswith("ACCESS_"))
        self.assertEqual(r["transport_status"][0]["http_status"],200)
    def test_cache_private_and_integrity_fails_closed(self):
        cfg=self.config("apple.asc-release-notes");url=cfg["sources"][0]["url"]
        t=self.make(cfg,lambda u,h:self.response(u));t(url)
        path,lock=t._paths(url);self.assertEqual(path.stat().st_mode&0o777,0o600);self.assertEqual(lock.stat().st_mode&0o777,0o600)
        data=json.loads(path.read_text());data["body"]="corrupted";path.write_text(json.dumps(data))
        t2=self.make(cfg,lambda *a:self.fail("bad cache must fail closed"))
        with self.assertRaises(HTTPError):t2(url)
        self.assertEqual(t2.requests,0);self.assertEqual(t2.metadata()[0]["status"],"cache_held")
        self.cache=self.root/"public";self.cache.mkdir()
        with self.assertRaises(ValueError):self.make(cfg,lambda *a:None)
