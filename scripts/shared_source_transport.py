#!/usr/bin/env python3
"""Disabled-by-default manual Hub shared transport. No publisher or scheduler.

One strict transport key, concurrent source parsers, private conditional cache.
Live fetch is only exposed through an explicit manually bounded CLI.
"""
from __future__ import annotations
import argparse
from concurrent.futures import Future
from datetime import datetime, timedelta, timezone
import fcntl
import hashlib
import json
import os
from pathlib import Path
import threading
from urllib.error import HTTPError, URLError
from urllib.request import build_opener, HTTPRedirectHandler, Request

import shared_source_replay as replay
import watch_upstream as watch

SCHEMA="hub-shared-transport-v1"
MAX_BYTES=10_000_000
MIN_INTERVAL=900
USER_AGENT="global-app-marketplace-compliance-hub/policy-watch (+https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub)"
PLAY_OLD="https://play.google.com/about/developer-content-policy/"
PLAY_CANONICAL="https://play.google/developer-content-policy/"
PLAY_KINDS={"google-play.consolidated-policy":"html_fingerprint",
            "google-play.policy-center-link-inventory":"link_inventory"}
PLAY_NAMESPACE="play-canonical-v1"
PLAY_VERIFICATION={"verified_at":"2026-12-26T06:16:17Z",
                   "direct_http_status":200,"self_canonical":PLAY_CANONICAL,
                   "body_sha256":"532f3ceb5eb798e8a8dfa11d203470f6c78f6aee08e218fbba94e3a0fb2e1c15",
                   "normalized_fingerprint_same":True,"inventory_old":67,"inventory_current":67,"overlap":65}
PLAY_REVIEWED_INVENTORY={
    "https://support.google.com/googleplay/android-developer/answer/18977446":"existing_hub_source",
    "https://support.google.com/googleplay/android-developer/answer/19029379":"existing_three_hub_milestones",
}


def approved_key(url, canonical_enabled=False):
    # Exact reviewed URL only; no broad play.google host or other path/query.
    if canonical_enabled and url==PLAY_CANONICAL:
        return (PLAY_CANONICAL,replay.DEFAULT_LANGUAGE)
    return replay.transport_key(url)


def canonical_plan(config, enabled=False):
    groups=replay.plan(config)
    if not enabled:
        return groups
    sources=config["sources"]
    if (len(sources)!=2 or {s["id"]:s.get("kind","html_fingerprint") for s in sources}!=PLAY_KINDS
        or any(s["url"]!=PLAY_OLD for s in sources) or len(groups)!=1 or groups[0]["transport_url"]!=PLAY_OLD):
        raise ValueError("canonical switch requires exactly the two reviewed configured Play subscriptions")
    return [{**groups[0],"configured_transport_url":PLAY_OLD,"transport_url":PLAY_CANONICAL,
             "canonical_mapping_version":PLAY_NAMESPACE}]


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None  # a redirect is held, not a second implicit GET


def manual_request(url, headers, *, canonical_enabled=False):
    """One actual HTTPS GET, explicit no-redirect, bounded response, no cookies."""
    approved_key(url,canonical_enabled)
    req=Request(url,headers={"User-Agent":USER_AGENT,"Accept-Language":replay.DEFAULT_LANGUAGE,**headers},method="GET")
    opener=build_opener(NoRedirect)
    try:
        response=opener.open(req,timeout=15)
    except HTTPError as err:
        response=err
    with response:
        status=response.code
        body=response.read(MAX_BYTES+1) if status==200 else b""
        return {"status":status,"final_url":response.geturl(),"body":body,
                "headers":{k:v for k,v in response.headers.items() if k.lower() in ("etag","last-modified","retry-after")}}


def now_utc():
    return datetime.now(timezone.utc)


def normalized_headers(headers):
    return {k.lower():str(v) for k,v in headers.items() if k.lower() in ("etag","last-modified","retry-after") and len(str(v))<=1024 and "\r" not in str(v) and "\n" not in str(v)}


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


class SharedTransport:
    """Run-scoped single-flight, cross-process file lock and private cache.

    A new instance is a new run. Per-key lock is held across the request and
    atomically persisted, so overlapping runs may consume a fresh cached
    representation instead of scheduling a duplicate request.
    """
    def __init__(self, config, cache_dir, root, request=manual_request, clock=now_utc, min_interval=MIN_INTERVAL, *, canonical_enabled=False):
        self.canonical_enabled=canonical_enabled
        self.groups=canonical_plan(config,canonical_enabled)
        self.allowed={g.get("configured_transport_url",g["transport_url"]):g["transport_url"] for g in self.groups}
        self.cache_dir=Path(cache_dir); self.root=Path(root)
        replay.validate_private(self.cache_dir/"check",self.root)
        if canonical_enabled:
            if PLAY_NAMESPACE in self.cache_dir.resolve().parts:
                raise ValueError("supply the original shared cache root, not canonical namespace")
            self.cache_dir=self.cache_dir/PLAY_NAMESPACE
            if self.cache_dir.is_symlink():raise ValueError("canonical namespace symlink")
            self.cache_dir.mkdir(mode=0o700,exist_ok=True)
            replay.validate_private(self.cache_dir/"check",self.root)
            if self.cache_dir.stat().st_mode&0o077:raise ValueError("unsafe canonical namespace permissions")
        elif PLAY_NAMESPACE in self.cache_dir.resolve().parts:
            raise ValueError("default transport cannot use canonical namespace")
        if not 1<=min_interval<=14400:
            raise ValueError("invalid minimum interval")
        self.clock=clock;self.request=(lambda u,h: manual_request(u,h,canonical_enabled=self.canonical_enabled)) if request is manual_request else request;self.min_interval=min_interval
        self._lock=threading.Lock();self._flights={};self._results={};self.requests=0

    def key_for(self,url):
        configured=replay.transport_key(url)[0]
        if configured not in self.allowed:raise ValueError("unplanned source")
        return self.allowed[configured]

    def _paths(self,key):
        stem=replay.sha(replay.stable(approved_key(key,self.canonical_enabled)))
        return self.cache_dir/(stem+".json"),self.cache_dir/(stem+".lock")

    def _load(self,path,key):
        if not path.exists():
            if path.is_symlink(): raise ValueError("cache symlink")
            return {}
        fd=os.open(path,os.O_RDONLY|os.O_NOFOLLOW)
        with os.fdopen(fd,"r",encoding="utf-8") as f:
            if os.fstat(f.fileno()).st_mode & 0o077 or os.fstat(f.fileno()).st_size>MAX_BYTES*2:
                raise ValueError("unsafe cache file")
            data=json.load(f)
        if data.get("schema")!=SCHEMA or data.get("transport_url")!=key:
            raise ValueError("cache identity mismatch")
        if "body" in data:
            raw=data["body"].encode("utf-8")
            if len(raw)>MAX_BYTES or digest(raw)!=data.get("body_sha256") or not data.get("captured_at") or not data.get("last_good_at"):
                raise ValueError("cache body integrity failure")
            replay.stamp(data["captured_at"]);replay.stamp(data["last_good_at"])
        return data

    def _result(self,key,state,status,network,http_status=None,body=False):
        return {"transport_url":key,"request_language":replay.DEFAULT_LANGUAGE,
                "status":status,"network_requests":int(network),"http_status":http_status,
                "body":state.get("body") if body else None,
                "body_sha256":state.get("body_sha256") if body else None,
                "captured_at":state.get("captured_at") if body else None,
                "last_live_success":state.get("last_good_at"),
                "last_attempt_at":state.get("last_attempt_at"),"retry_at":state.get("retry_at")}

    def _locked(self,key):
        path,lockpath=self._paths(key)
        fd=os.open(lockpath,os.O_CREAT|os.O_RDWR|os.O_NOFOLLOW,0o600)
        with os.fdopen(fd,"a+") as lock:
            if os.fstat(lock.fileno()).st_mode & 0o077: raise ValueError("unsafe lock")
            fcntl.flock(lock,fcntl.LOCK_EX)
            state=self._load(path,key)
            now=self.clock()
            if now.tzinfo is None:raise ValueError("clock must be timezone-aware")
            checked=replay.iso(now)
            if state.get("retry_at") and replay.stamp(state["retry_at"])>now:
                return self._result(key,state,"deferred",False)
            if (state.get("last_result") in ("fetched_200","not_modified_304") and state.get("body") is not None
                and timedelta(0)<=now-replay.stamp(state["last_good_at"])<timedelta(seconds=self.min_interval)):
                return self._result(key,state,"fresh_shared_cache",False,body=True)
            old=state
            state={**old,"schema":SCHEMA,"transport_url":key,"last_attempt_at":checked}
            headers={}
            if old.get("body") is not None:
                safe=normalized_headers(old.get("validators",{}))
                if safe.get("etag"): headers["If-None-Match"]=safe["etag"]
                if safe.get("last-modified"): headers["If-Modified-Since"]=safe["last-modified"]
            with self._lock:self.requests+=1
            try:
                r=self.request(key,headers)
                status=r["status"];final=r["final_url"];raw=r["body"];resp_headers=normalized_headers(r.get("headers",{}))
                if not isinstance(status,int) or not 100<=status<=599 or not isinstance(raw,bytes):
                    raise ValueError("malformed response")
                if approved_key(final,self.canonical_enabled)!=approved_key(key,self.canonical_enabled):
                    raise ValueError("unreviewed redirect")
                if status==200:
                    if not raw or len(raw)>MAX_BYTES: raise ValueError("empty or oversize representation")
                    body=raw.decode("utf-8",errors="strict")
                    if replay.challenge(body):
                        status=403
                    else:
                        state.update(body=body,body_sha256=digest(raw),captured_at=checked,last_good_at=checked,
                                     validators={k:v for k,v in resp_headers.items() if k in ("etag","last-modified")},
                                     last_result="fetched_200",retry_at=None)
                        replay.write_private(path,state,self.root)
                        return self._result(key,state,"fetched_200",True,200,True)
                if status==304 and headers and old.get("body") is not None:
                    state.update(last_good_at=checked,last_result="not_modified_304",retry_at=None,
                                 validators={**old.get("validators",{}),**{k:v for k,v in resp_headers.items() if k in ("etag","last-modified")}})
                    replay.write_private(path,state,self.root)
                    return self._result(key,state,"not_modified_304",True,304,True)
                wait=replay.retry_seconds(resp_headers.get("retry-after"),now) if status==429 else 14400 if status==403 else 900
                state.update(last_result="held",retry_at=replay.iso(now+timedelta(seconds=wait)))
                replay.write_private(path,state,self.root)
                return self._result(key,state,"rate_limited" if status==429 else "access_held",True,status)
            except (ValueError,KeyError,TypeError,URLError,TimeoutError,OSError):
                # Keep prior good bytes for future conditional revalidation, not
                # for parsing as if a failed/deferred request succeeded.
                state.update(last_result="held",retry_at=replay.iso(now+timedelta(minutes=15)))
                replay.write_private(path,state,self.root)
                return self._result(key,state,"transport_held",True)

    def __call__(self,url):
        key=self.key_for(url)
        with self._lock:
            future=self._flights.get(key)
            owner=future is None
            if owner:
                future=Future();self._flights[key]=future
        if owner:
            try:
                result=self._locked(key)
            except (OSError,ValueError,TypeError,KeyError):
                result=self._result(key,{},"cache_held",False)
            except BaseException as error:
                future.set_exception(error);raise
            with self._lock:self._results[key]=result
            future.set_result(result)
        else:
            result=future.result()
        if result["body"] is None:
            status=result["http_status"] if result["http_status"] and result["http_status"]>=400 else 503
            raise HTTPError(key,status,"Shared transport held; no current representation",{},None)
        # 304/cached transport metadata remains separate from parser-input status.
        return 200,key,result["body"]

    def metadata(self):
        with self._lock:
            return [{k:v for k,v in r.items() if k!="body"} for _,r in sorted(self._results.items())]


def canonical_seed_state(baseline, previous):
    """Private migration comparison only: preserve history, no old pending export."""
    import copy
    if (not isinstance(previous,dict) or previous.get("schema")!=SCHEMA
        or previous.get("mode")!="manual_live_candidate" or previous.get("canonical_switch_enabled",False)):
        raise ValueError("original manual candidate state required")
    entries=previous.get("baseline",{}).get("entries",{})
    if (not set(PLAY_KINDS).issubset(entries)
        or not isinstance(entries["google-play.consolidated-policy"].get("content_hash"),str)
        or len(entries["google-play.consolidated-policy"]["content_hash"])!=64
        or not isinstance(entries["google-play.policy-center-link-inventory"].get("seen_urls"),list)
        or not entries["google-play.policy-center-link-inventory"]["seen_urls"]):
        raise ValueError("original state lacks reviewed source baseline")
    merged=copy.deepcopy(baseline)
    for sid in PLAY_KINDS:merged["entries"][sid]=copy.deepcopy(entries[sid])
    tombstones={}
    for cid,row in previous.get("pending",{}).items():
        if row.get("source_id") not in PLAY_KINDS:continue
        if row.get("source_owner")!="hub" or row.get("publication_allowed") is not False or cid!=row.get("candidate_id"):
            raise ValueError("invalid prior pending candidate")
        v=row.get("observed_version_sha256","")
        if len(v)!=64 or any(ch not in "0123456789abcdef" for ch in v):
            raise ValueError("invalid prior candidate version")
        tombstones[cid]=v
    return {"schema":SCHEMA,"mode":"manual_live_candidate","canonical_switch_enabled":True,
            "baseline":merged,"pending":{},"migration_seen_versions":tombstones,
            "prior_source_state":{sid:{"checked_at":entries[sid].get("checked_at"),"consecutive_failures":entries[sid].get("consecutive_failures",0)} for sid in PLAY_KINDS}}


def run_candidate(config,baseline,topics,transport,state=None,*,previous_canonical_seed=None):
    checked=replay.iso(transport.clock())
    groups=canonical_plan(config,transport.canonical_enabled)
    if groups!=transport.groups:raise ValueError("transport/config plan mismatch")
    ph=replay.sha(replay.stable(groups))
    if transport.canonical_enabled:
        if state is None:
            if previous_canonical_seed is None:raise ValueError("explicit original state required for first canonical run")
            old=canonical_seed_state(baseline,previous_canonical_seed)
        else:
            if previous_canonical_seed is not None:raise ValueError("canonical state already initialized")
            old=state
    else:
        if previous_canonical_seed is not None:raise ValueError("canonical seed requires explicit switch")
        old=state or {"schema":SCHEMA,"mode":"manual_live_candidate","baseline":baseline,"pending":{}}
    if old.get("canonical_switch_enabled",False)!=transport.canonical_enabled:
        raise ValueError("separate canonical candidate state required")
    if old.get("schema")!=SCHEMA or old.get("mode")!="manual_live_candidate" or (state is not None and (old.get("plan_sha256")!=ph or replay.stamp(old["checked_at"])>replay.stamp(checked))):
        raise ValueError("separate live candidate state required")
    if watch.validate_watch_config(config,topics):raise ValueError("invalid source configuration")
    report,nextbase=watch.evaluate_upstream(config,old["baseline"],topics,today=replay.stamp(checked).date(),fetcher=transport,workers=6)
    meta=transport.metadata();byurl={r["transport_url"]:r for r in meta};caps={}
    for source in config["sources"]:
        key=transport.key_for(source["url"]);r=byurl[key]
        if r["body_sha256"]:
            caps[source["id"]]=r
    # No request during deferred/cache-held means no new source failure.
    # The existing parser runner uses a synthetic HTTPError for held transport;
    # retain the prior parser baseline and report that skip explicitly rather
    # than incrementing a failure counter for a request that did not occur.
    parser_status=[]
    for item in report["source_results"]:
        sid=item["id"]; meta_row=byurl[transport.key_for(item["url"])]
        if meta_row["status"] in ("deferred","cache_held"):
            prior=old["baseline"].get("entries",{})
            if sid in prior:nextbase["entries"][sid]=prior[sid]
            else:nextbase["entries"].pop(sid,None)
            parser_status.append({"source_id":sid,"signal":meta_row["status"].upper(),"parser_input_http_status":None})
        else:
            parser_status.append({"source_id":sid,"signal":item["signal"],"parser_input_http_status":item.get("http_status")})
    rows=replay.candidate_rows(report,caps,checked)
    pending=dict(old["pending"]);changes=0
    suppressed=[]
    migration_seen=dict(old.get("migration_seen_versions",{}))
    for cid,row in rows.items():
        if transport.canonical_enabled:
            if migration_seen.get(cid)==row["observed_version_sha256"]:
                suppressed.append({"candidate_id":cid,"source_id":row["source_id"],"reason":"prior_candidate_version_not_replayed"})
                continue
            if (row["source_id"]=="google-play.policy-center-link-inventory" and row["signal"]=="NEW_LINK_DISCOVERED"
                and row["observed_locator"] in PLAY_REVIEWED_INVENTORY):
                suppressed.append({"candidate_id":cid,"source_id":row["source_id"],"locator":row["observed_locator"],
                                   "reason":PLAY_REVIEWED_INVENTORY[row["observed_locator"]]})
                migration_seen[cid]=row["observed_version_sha256"]
                continue
            if row["signal"]=="CONTENT_CHANGED":
                # Identity remains keyed by original source ID/locator; evidence
                # points at the exact reviewed representation actually used.
                row={**row,"source_configured_url":PLAY_OLD,"observed_locator":PLAY_CANONICAL}
        source=byurl[row["transport_url"]]
        row={**row,"mode":"manual_live_candidate","observed_at":row["replayed_at"],"transport_status":source["status"],"transport_http_status":source["http_status"]}
        del row["replayed_at"]
        prior=pending.get(cid)
        if not prior or prior["observed_version_sha256"]!=row["observed_version_sha256"]:
            pending[cid]=row;changes+=1
    # A parser may fail despite a successful HTTP representation; it is not a
    # policy signal. The independent watch parser status records that distinction.
    result={"schema":SCHEMA,"mode":"manual_live_candidate","publication_allowed":False,
            "checked_at":checked,"source_count":len(config["sources"]),"transport_count":len(groups),
            "network_requests":transport.requests,"transport_status":meta,
            "parser_status":parser_status,
            "candidate_changes":changes,"pending_count":len(pending),"candidates":sorted(pending.values(),key=lambda x:x["candidate_id"]),
            "canonical_switch_enabled":transport.canonical_enabled,"suppressed_migration_candidates":suppressed}
    next_state={"schema":SCHEMA,"mode":"manual_live_candidate","checked_at":checked,"plan_sha256":ph,"baseline":nextbase,"pending":pending}
    if transport.canonical_enabled:
        result["canonical_mapping"]={"configured_url":PLAY_OLD,"transport_url":PLAY_CANONICAL,"source_ids":sorted(PLAY_KINDS),
                                     "verified":PLAY_VERIFICATION,"prior_source_state":old["prior_source_state"],"publication_allowed":False}
        next_state.update(canonical_switch_enabled=True,migration_seen_versions=migration_seen,prior_source_state=old["prior_source_state"])
    return result,next_state


def main(argv=None, *, request=manual_request):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--manual-live",action="store_true",required=True)
    p.add_argument("--sources",nargs="+",required=True)
    p.add_argument("--cache-dir",type=Path,required=True)
    p.add_argument("--state",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--reviewed-play-canonical",action="store_true",help="explicit opt-in: exact reviewed Play pair only")
    p.add_argument("--canonical-from-state",type=Path,help="read-only original manual state, required on first canonical run")
    a=p.parse_args(argv)
    cfg=json.loads(watch.DEFAULT_CONFIG.read_text())
    requested=set(a.sources)
    if requested-{x["id"] for x in cfg["sources"]}:p.error("unknown source ID")
    cfg["sources"]=[x for x in cfg["sources"] if x["id"] in requested]
    if not 1<=len(canonical_plan(cfg,a.reviewed_play_canonical))<=2:p.error("manual live pilot at most two planned transport resources")
    if a.state.resolve()==a.output.resolve():p.error("state and report must differ")
    transport=SharedTransport(cfg,a.cache_dir,watch.ROOT,request=request,canonical_enabled=a.reviewed_play_canonical)
    replay.validate_private(a.state,watch.ROOT);replay.validate_private(a.output,watch.ROOT)
    if a.reviewed_play_canonical:
        if not all(x.resolve().is_relative_to(transport.cache_dir.resolve()) for x in (a.state,a.output)):
            p.error("canonical state and report must reside in separate canonical cache namespace")
        if a.canonical_from_state:
            replay.validate_private(a.canonical_from_state,watch.ROOT)
            if PLAY_NAMESPACE in a.canonical_from_state.resolve().parts:
                p.error("original seed cannot be in canonical namespace")
    elif a.canonical_from_state or any(PLAY_NAMESPACE in x.resolve().parts for x in (a.state,a.output)):
        p.error("default mode cannot consume canonical state or namespace")
    lockpath=a.state.with_suffix(a.state.suffix+".lock")
    protected={f.resolve() for group in transport.groups for f in transport._paths(group["transport_url"])}
    if any(x.resolve() in protected for x in (a.state,a.output,lockpath)):
        p.error("candidate state/report cannot overwrite transport cache or locks")
    replay.validate_private(lockpath,watch.ROOT)
    fd=os.open(lockpath,os.O_CREAT|os.O_RDWR|os.O_NOFOLLOW,0o600)
    with os.fdopen(fd,"a+") as lock:
        if os.fstat(lock.fileno()).st_mode & 0o077:raise ValueError("unsafe state lock")
        fcntl.flock(lock,fcntl.LOCK_EX)
        old=json.loads(a.state.read_text()) if a.state.exists() else None
        seed=json.loads(a.canonical_from_state.read_text()) if a.canonical_from_state else None
        result,state=run_candidate(cfg,json.loads(watch.DEFAULT_BASELINE.read_text()),watch.index_local_topics(watch.DEFAULT_DOCS),transport,old,previous_canonical_seed=seed)
        replay.write_private(a.state,state,watch.ROOT);replay.write_private(a.output,result,watch.ROOT)
    print(json.dumps({k:result[k] for k in ("mode","source_count","transport_count","network_requests","candidate_changes","pending_count")}))
if __name__=="__main__":main()
