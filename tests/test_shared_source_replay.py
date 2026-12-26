import json
from pathlib import Path
import sys
import tempfile
import unittest
from copy import deepcopy

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
import shared_source_replay as replay
import watch_upstream as watch

CHECKED="2026-12-26T06:00:00Z"
CAPTURED="2026-12-26T05:44:00Z"
APPLE="https://developer.apple.com"
PLAY="https://support.google.com/googleplay/android-developer"
class ReplayTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.full=json.loads(watch.DEFAULT_CONFIG.read_text())
        cls.baseline=json.loads(watch.DEFAULT_BASELINE.read_text())
        cls.topics=watch.index_local_topics(watch.DEFAULT_DOCS)

    def select(self,*ids):
        return {**self.full,"sources":[x for x in self.full["sources"] if x["id"] in ids]}

    def cap(self,url,body,status=200,headers=None):
        return {"status":status,"final_url":url,"body":body,"headers":headers or {},"captured_at":CAPTURED}

    def run_fixture(self,config,capture,state=None,checked=CHECKED,p1=None,baseline=None):
        calls=[]
        def loader(url):
            calls.append(url)
            return capture(url)
        result,next_state=replay.run(config,baseline or self.baseline,self.topics,loader,checked=checked,state=state,p1=p1)
        self.assertEqual(len(calls),result["fixture_reads"])
        self.assertFalse(result["publication_allowed"])
        return result,next_state,calls

    def test_real_44_config_42_transport_groups_two_distinct_subscriptions_each(self):
        plan=replay.plan(self.full)
        self.assertEqual(len(self.full["sources"]),44)
        self.assertEqual(len(plan),42)
        dup=[x for x in plan if len(x["subscriptions"])>1]
        self.assertEqual(len(dup),2)
        self.assertTrue(all({s["kind"] for s in x["subscriptions"]}=={"html_fingerprint","link_inventory"} for x in dup))
        self.assertEqual({x["p1_route"] for g in plan for x in g["subscriptions"] if x["p1_route"]},{"apple-asc-release","google-play-announcements","apple-news","android-blog"})
        self.assertTrue(all(x["owner"]=="hub" for g in plan for x in g["subscriptions"]))

    def test_actual_watch_dual_parser_one_capture_each_and_repeat_no_new(self):
        config=self.select("apple.app-review-guidelines","apple.guidelines-link-inventory","google-play.consolidated-policy","google-play.policy-center-link-inventory")
        def fixture(u):
            child=APPLE+"/support/synthetic-test" if "apple.com" in u else PLAY+"/answer/999999"
            return self.cap(u,f"<main>Updated December 26, 2026. synthetic permission clause<a href='{child}'>New policy link</a></main>")
        r,s,calls=self.run_fixture(config,fixture)
        self.assertEqual(len(calls),2)
        self.assertEqual(r["active_parser_count"],4)
        self.assertEqual({x["signal"] for x in r["parser_status"]},{"CONTENT_CHANGED","NEW_LINK_DISCOVERED"})
        self.assertEqual(len(r["candidates"]),4)
        self.assertTrue(all(x["first_published_at"] is None and x["effective_at"] is None and not x["publication_allowed"] for x in r["candidates"]))
        r2,s2,calls2=self.run_fixture(config,fixture,s)
        self.assertEqual(r2["candidate_changes"],0)
        self.assertEqual(r2["pending_count"],r["pending_count"])
        self.assertEqual({x["signal"] for x in r2["parser_status"]},{"UNCHANGED"})

    def test_same_url_two_obligations_by_native_guid_not_deduped(self):
        config=self.select("apple.developer-news-rss")
        body=f"<rss><channel><item><title>privacy obligation A</title><link>{APPLE}/news/?id=multi</link><guid>A</guid><pubDate>Fri, 25 Dec 2026 00:00:00 GMT</pubDate></item><item><title>privacy obligation B</title><link>{APPLE}/news/?id=multi</link><guid>B</guid><pubDate>Fri, 25 Dec 2026 00:00:00 GMT</pubDate></item></channel></rss>"
        b={"entries":{"apple.developer-news-rss":{"seen_guids":["old"]}}}
        r,s,c=self.run_fixture(config,lambda u:self.cap(u,body),baseline=b)
        self.assertEqual(len(c),1);self.assertEqual(r["pending_count"],2)
        self.assertEqual({x["source_item_ref"] for x in r["candidates"]},{"A","B"})
        self.assertTrue(all(x["p1_route"]=="apple-news" and x["consumer"]=="dispatch-p1-replay" for x in r["candidates"]))
        self.assertEqual(len({x["observed_locator"] for x in r["candidates"]}),1)
        self.assertTrue(all(x["source_time_role"]=="feed_timestamp_unclassified" and x["first_published_at"] is None for x in r["candidates"]))

    def test_locale_variants_and_identity_query_preserved(self):
        a=PLAY+"/answer/123?hl=en";b=PLAY+"/answer/123?hl=zh-CN"
        config={"rss_keywords":[],"sources":[{"id":"demo.en","url":a},{"id":"demo.zh","url":b}]}
        old={"entries":{"demo.en":{"content_hash":"old"},"demo.zh":{"content_hash":"old"}}}
        r,s,c=self.run_fixture(config,lambda u:self.cap(u,"<main>EN</main>" if u==a else "<main>中文</main>"),baseline=old)
        self.assertEqual(set(c),{a,b});self.assertEqual(r["pending_count"],2)
        self.assertEqual({x["observed_locator"] for x in r["candidates"]},{a,b})
        self.assertNotEqual(replay.transport_key(APPLE+"/news/?id=a"),replay.transport_key(APPLE+"/news/?id=b"))
        self.assertEqual(replay.transport_key(APPLE+"/support/age-assurance/#entry"),replay.transport_key(APPLE+"/support/age-assurance/"))
        self.assertNotEqual(replay.locator(APPLE+"/support/age-assurance/#a",fragment=True),replay.locator(APPLE+"/support/age-assurance/#b",fragment=True))
        for u in ("http://developer.apple.com/x","https://developer.apple.com.evil/x","https://user@developer.apple.com/x","https://developer.apple.com:8443/x"):
            with self.assertRaises(ValueError):replay.locator(u)

    def test_429_backoff_shared_and_challenge_no_publication(self):
        config=self.select("apple.app-review-guidelines","apple.guidelines-link-inventory")
        r,s,c=self.run_fixture(config,lambda u:self.cap(u,"",429,{"Retry-After":"120"}))
        self.assertEqual(len(c),1);self.assertEqual(r["active_parser_count"],0);self.assertEqual(r["pending_count"],0)
        self.assertEqual(r["source_status"][0]["retry_at"],"2026-12-26T06:02:00Z")
        r2,s2,c2=self.run_fixture(config,lambda u: self.fail("deferred attempted"),s,checked="2026-12-26T06:01:00Z")
        self.assertEqual(len(c2),0);self.assertEqual(r2["source_status"][0]["status"],"deferred")
        r3,s3,c3=self.run_fixture(config,lambda u:self.cap(u,"<title>Verify you are human</title>"),s2,checked="2026-12-26T06:02:00Z")
        self.assertEqual(len(c3),1);self.assertEqual(r3["source_status"][0]["http_status"],403)
        self.assertEqual(r3["pending_count"],0)
        self.assertEqual(replay.retry_seconds("nonsense",replay.stamp(CHECKED)),3600)
        self.assertEqual(replay.retry_seconds("Sat, 26 Dec 2026 06:05:00 GMT",replay.stamp(CHECKED)),300)

    def test_empty_redirect_parse_fail_held_no_candidates(self):
        config=self.select("apple.developer-news-rss")
        for fixture in (lambda u:self.cap(u,""),lambda u:{**self.cap(u,"<rss/>"),"final_url":"https://evil.invalid"},lambda u:self.cap(u,"not xml")):
            r,s,c=self.run_fixture(config,fixture)
            self.assertEqual(r["pending_count"],0);self.assertTrue(s["retry_at"])

    def test_304_prior_good_and_separate_checkpoint_contract(self):
        config=self.select("apple.asc-release-notes")
        r,state,c=self.run_fixture(config,lambda u:self.cap(u,"<main>synthetic page</main>"))
        r2,s2,c2=self.run_fixture(config,lambda u:self.cap(u,"",304),state,checked="2026-12-26T06:01:00Z")
        self.assertEqual(r2["source_status"][0]["status"],"not_modified_replay")
        self.assertEqual(r2["candidate_changes"],0)
        r3,s3,c3=self.run_fixture(config,lambda u:self.cap(u,"",304))
        self.assertEqual(r3["source_status"][0]["status"],"access_held")
        with self.assertRaises(ValueError):self.run_fixture(self.select("google-play.policy-announcements"),lambda u:self.cap(u,"<main/>"),state)
        bad=deepcopy(config);bad["sources"][0]["url"]="https://developer.apple.com/support/age-assurance/"
        with self.assertRaises(ValueError):replay.plan(bad)

    def test_p1_metadata_only_no_guessed_dates_and_distinct_native_ids(self):
        config=self.select("apple.asc-release-notes","google-play.policy-announcements")
        def item(identity,route,target,role):
            return {"source":route,"owner":"hub","status":"review_required","publication_allowed":False,
                    "lead":{"identity":identity,"locator":target,"index_date":"2026-12-25","index_date_raw":"December 25, 2026",
                            "date_role":role,"body_excerpt":"PRIVATE_CANARY","publication_allowed":False,"content_hash":"a"*64}}
        p={"schema":1,"mode":"replay","pending":{
            "asc:one":item("asc:one","apple-asc-release",APPLE+"/help/app-store-connect/release-notes/#20261225a","platform_release_entry"),
            "play:a":item("play:a","google-play-announcements",PLAY+"/answer/123","platform_announcement_heading"),
            "play:b":item("play:b","google-play-announcements",PLAY+"/answer/123","platform_announcement_heading")}}
        out=replay.project_p1_pending(p,config)
        self.assertEqual(len(out),3);self.assertNotIn("PRIVATE_CANARY",replay.stable(out))
        self.assertTrue(all(x["first_published_at"] is None and x["decision_at"] is None and x["effective_at"] is None and x["publication_allowed"] is False for x in out.values()))
        p["pending"]["play:b"]["owner"]="dispatch"
        with self.assertRaises(ValueError):replay.project_p1_pending(p,config)
        p["mode"]="live"
        with self.assertRaises(ValueError):replay.project_p1_pending(p,config)

    def test_output_private_path_enforced(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);private=root/".private";private.mkdir();public=root/"public";public.mkdir()
            replay.write_private(private/"report.json",{"publication_allowed":False},root)
            self.assertEqual((private/"report.json").stat().st_mode&0o777,0o600)
            with self.assertRaises(ValueError):replay.write_private(public/"report.json",{},root)
            (private/"escape").symlink_to(public,target_is_directory=True)
            with self.assertRaises(ValueError):replay.write_private(private/"escape"/"report.json",{},root)
