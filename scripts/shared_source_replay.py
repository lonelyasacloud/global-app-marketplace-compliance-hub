#!/usr/bin/env python3
"""Manual, replay-only Hub-owned fetch fan-out to independent candidate consumers.

No HTTP client, event writer, publication queue or scheduler. An immutable captured
response is shared by transport identity, not by event identity. Existing radar
parsers remain separate. Output is deliberately not a Dispatch public snapshot.
"""
from __future__ import annotations
import argparse
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile
from urllib.parse import urlsplit, urlunsplit
import watch_upstream as watch

HOSTS = {"developer.apple.com", "developer.android.com", "play.google.com", "support.google.com"}
P1_ROUTES = {
    "apple.asc-release-notes": "apple-asc-release",
    "google-play.policy-announcements": "google-play-announcements",
    "apple.developer-news-rss": "apple-news",
    "android.developers-blog-feed": "android-blog",
}
P1_ENDPOINTS = {
    "apple.asc-release-notes": "https://developer.apple.com/help/app-store-connect/release-notes/",
    "google-play.policy-announcements": "https://support.google.com/googleplay/android-developer/announcements/13412212?hl=en",
    "apple.developer-news-rss": "https://developer.apple.com/news/rss/news.rss",
    "android.developers-blog-feed": "https://developer.android.com/static/blog/atom.xml",
}
SCHEMA = "hub-owned-source-replay-v1"
CANDIDATE_SIGNALS = {"CONTENT_CHANGED", "NEW_ANNOUNCEMENT", "NEW_LINK_DISCOVERED"}
DEFAULT_LANGUAGE = "en-US,en;q=0.9"  # actual Hub watch Accept-Language


def stable(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def sha(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def locator(url, *, fragment=False):
    """Conservative canonical URL: retain path, query order, locale, repeated keys.

    Remove fragment only for transport. Never infer alias equivalence from wording,
    stripped ID parameters, trailing slash or the language of a downstream edition.
    """
    if not isinstance(url, str) or any(ord(c) < 33 for c in url) or "\\" in url:
        raise ValueError("invalid URL")
    p = urlsplit(url)
    if p.scheme != "https" or p.hostname not in HOSTS or p.username or p.password or p.port not in (None, 443):
        raise ValueError("unrecognized official source")
    return urlunsplit(("https", p.hostname, p.path or "/", p.query, p.fragment if fragment else ""))


def transport_key(url):
    return locator(url), DEFAULT_LANGUAGE


def plan(config):
    groups = defaultdict(list)
    seen = set()
    for source in config["sources"]:
        sid = source["id"]
        if not re.fullmatch(r"[a-z0-9][a-z0-9.-]+", sid) or sid in seen:
            raise ValueError("duplicate/invalid watch source ID")
        seen.add(sid)
        if sid in P1_ENDPOINTS and transport_key(source["url"])!=transport_key(P1_ENDPOINTS[sid]):
            raise ValueError("P1 ownership endpoint drift")
        groups[transport_key(source["url"])].append({
            "source_id": sid, "kind": source.get("kind","html_fingerprint"),
            "owner": "hub", "consumers": ["hub", "dispatch-p1-replay"] if sid in P1_ROUTES else ["hub"],
            "p1_route": P1_ROUTES.get(sid),
        })
    return [{"transport_url": key[0], "request_language": key[1],
             "subscriptions": sorted(rows, key=lambda x:x["source_id"])}
            for key,rows in sorted(groups.items())]


def stamp(v):
    dt = datetime.fromisoformat(v.replace("Z","+00:00"))
    if dt.tzinfo is None:
        raise ValueError("timezone required")
    return dt.astimezone(timezone.utc)


def iso(dt):
    return dt.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00","Z")


def retry_seconds(raw, now):
    if raw is not None:
        try:
            text = str(raw).strip()
            sec = int(text) if re.fullmatch(r"[0-9]+",text) else int((parsedate_to_datetime(text)-now).total_seconds())
            return min(86400,max(60,sec))
        except (TypeError,ValueError,OverflowError):
            pass
    return 3600


def challenge(body):
    title = re.search(r"(?is)<title[^>]*>(.*?)</title>", body)
    return bool(title and re.search(r"(?i)access denied|captcha|verify (?:you are|that you)|just a moment|forbidden|service unavailable",title.group(1)))


def candidate_rows(report, captures, checked):
    """Signal observations, not facts or obligations; no raw page text retained."""
    out = {}
    seen_versions = {}
    for result in report["source_results"]:
        signal = result["signal"]
        if signal not in CANDIDATE_SIGNALS:
            continue
        sid = result["id"]
        if sid not in captures:
            raise ValueError("unbound observation")
        metadata = captures[sid]
        rows = ([{"locator":result["url"], "native_id":sid, "time_raw":result.get("declared_date"),
                  "time_role":"page_declared_date_unclassified", "version":result.get("content_hash")}]
                if signal=="CONTENT_CHANGED" else
                [{"locator":v["link"],"native_id":v["guid"],"time_raw":v.get("pub_date"),
                  "time_role":"feed_timestamp_unclassified","version":sha(stable(v))}
                 for v in result.get("new_announcements",[])] if signal=="NEW_ANNOUNCEMENT" else
                [{"locator":v["url"],"native_id":v["url"],"time_raw":None,
                  "time_role":"unknown","version":sha(stable(v))}
                 for v in result.get("new_links",[])])
        for row in rows:
            try:
                target = locator(row["locator"], fragment=True)
            except ValueError:
                # Cross-origin linked material is not verified by the captured page.
                continue
            identity = "hub-observation-"+sha(stable([sid,signal,row["native_id"],target]))
            version = row["version"] or metadata["body_sha256"]
            if identity in seen_versions and seen_versions[identity]!=version:
                # Fail closed rather than silently choosing one of two conflicting rows.
                raise ValueError("conflicting observation identity")
            seen_versions[identity]=version
            out[identity] = {
                "candidate_id":identity,"source_id":sid,"source_owner":"hub",
                "consumer":"dispatch-p1-replay" if sid in P1_ROUTES else "hub",
                "p1_route":P1_ROUTES.get(sid),"candidate_status":"review_required",
                "signal":signal,"source_item_ref":str(row["native_id"]),
                "observed_locator":target,"transport_url":metadata["transport_url"],
                "observed_version_sha256":version,"capture_sha256":metadata["body_sha256"],
                "captured_at":metadata["captured_at"],"replayed_at":checked,
                "source_time_raw":row["time_raw"],"source_time_role":row["time_role"],
                "first_published_at":None,"decision_at":None,"effective_at":None,
                "locator_requires_review":signal=="NEW_LINK_DISCOVERED", # upstream inventory strips query params
                "publication_allowed":False,"mode":"replay",
            }
    return out


def project_p1_pending(checkpoint, config):
    """Read only Hub-owned P1 replay pending metadata, never body_excerpt or raw cache.

    A previously captured P1 replay cannot be treated as a new live source alert.
    Independent native IDs are retained, even if they point at the same URL.
    """
    if checkpoint.get("schema")!=1 or checkpoint.get("mode")!="replay":
        raise ValueError("P1 replay checkpoint required")
    routes={P1_ROUTES[k]:k for k in ("apple.asc-release-notes","google-play.policy-announcements")}
    urls={x["id"]:x["url"] for x in config["sources"]}
    out={}
    for ident,item in checkpoint.get("pending",{}).items():
        sid=routes.get(item.get("source"))
        if sid is None or sid not in urls:
            continue
        lead=item["lead"]
        if item.get("owner")!="hub" or item.get("publication_allowed") is not False or lead.get("publication_allowed") is not False or lead.get("identity")!=ident:
            raise ValueError("P1 owner/publication/identity mismatch")
        role=lead.get("date_role")
        if role not in ("platform_release_entry","platform_announcement_heading","unverified"):
            raise ValueError("P1 time role mismatch")
        value=lead.get("index_date")
        if value is not None:
            from datetime import date
            if date.fromisoformat(value).isoformat()!=value:
                raise ValueError("invalid P1 index date")
        target=locator(lead["locator"],fragment=True)
        version=lead["content_hash"]
        if not re.fullmatch(r"[0-9a-f]{64}",version):
            raise ValueError("invalid P1 version hash")
        # Pending from P1 must retain the same official host as its transport.
        if urlsplit(target).hostname!=urlsplit(urls[sid]).hostname:
            raise ValueError("P1 candidate origin mismatch")
        if sid=="apple.asc-release-notes" and locator(target)!=locator(urls[sid]):
            raise ValueError("P1 ASC entry locator not on index")
        if sid=="google-play.policy-announcements" and not re.fullmatch(r"/googleplay/android-developer/answer/[0-9]+",urlsplit(target).path):
            raise ValueError("P1 Play article locator invalid")
        cid="p1-observation-"+sha(stable([sid,ident]))
        out[cid]={"candidate_id":cid,"source_id":sid,"source_owner":"hub",
                  "consumer":"dispatch-p1-replay","p1_route":item["source"],
                  "source_item_ref":ident,"observed_locator":target,
                  "transport_url":locator(urls[sid]),"observed_version_sha256":version,
                  "source_time_role":role,"source_time_raw":lead.get("index_date_raw"),
                  "index_date":value,"candidate_status":"hold" if item.get("status")!="review_required" or lead.get("hold_reason") else "review_required",
                  "first_published_at":None,"decision_at":None,"effective_at":None,
                  "publication_allowed":False,"mode":"replay"}
    return out


def run(config, baseline, topic_index, capture_loader, *, checked, state=None, p1=None):
    """Run existing Hub parsers using a once-per-resource replay cache.

    capture_loader is called once per due transport key. It is supplied by the
    CLI's local immutable fixture reader, never a HTTP client. Replay state is
    distinct from the production watch baseline and may never be promoted.
    """
    current=stamp(checked); checked=iso(current)
    old=state or {"schema":SCHEMA,"mode":"replay","baseline":baseline,"retry_at":{},"pending":{}}
    if old.get("schema")!=SCHEMA or old.get("mode")!="replay":
        raise ValueError("replay state required")
    errors=watch.validate_watch_config(config,topic_index)
    if errors:
        raise ValueError("invalid watch config")
    groups=plan(config); plan_hash=sha(stable(groups))
    if state is not None and (old.get("plan_sha256")!=plan_hash or stamp(old["checked_at"])>current):
        raise ValueError("separate replay checkpoint required for changed plan or earlier time")
    responses={}; caps={}; statuses=[]; active=[]; retries=dict(old["retry_at"]); good=set(old.get("good_capture_keys",[]))
    byid={s["id"]:s for s in config["sources"]}
    reads=0
    for group in groups:
        key=group["transport_url"]; ids=[x["source_id"] for x in group["subscriptions"]]
        if key in retries and stamp(retries[key])>current:
            statuses.append({**group,"status":"deferred","retry_at":retries[key],"fixture_reads":0,"last_live_success":None})
            continue
        try:
            reads+=1;cap=capture_loader(key)
            status=cap["status"];body=cap["body"];final=cap["final_url"]
            captured=iso(stamp(cap["captured_at"]))
            if not isinstance(status,int) or not 100<=status<=599 or not isinstance(body,str):
                raise ValueError("invalid capture")
            if stamp(captured)>current or transport_key(final)!=transport_key(key):
                raise ValueError("future capture or unreviewed redirect")
            if status==304 and key in good:
                statuses.append({**group,"status":"not_modified_replay","http_status":304,"fixture_reads":1,"last_live_success":None})
                retries.pop(key,None)
                continue
            if status==200 and challenge(body):
                status=403
            if status==200 and not body.strip():
                status=502
            if status!=200:
                # A failed shared fetch cannot produce one candidate per parser.
                # 429/403 honor backoff; malformed/redirect/5xx use conservative hold.
                raw=next((v for k,v in cap.get("headers",{}).items() if k.lower()=="retry-after"),None)
                delay=retry_seconds(raw,current) if status==429 else 14400 if status==403 else 900
                retries[key]=iso(current+timedelta(seconds=delay))
                statuses.append({**group,"status":"rate_limited" if status==429 else "access_held",
                                 "http_status":status,"retry_at":retries[key],"fixture_reads":1,"last_live_success":None})
                continue
            responses[key]=(status,final,body)
            for sid in ids:
                active.append(byid[sid])
                caps[sid]={"transport_url":key,"body_sha256":sha(body),"captured_at":captured}
            statuses.append({**group,"status":"captured_replay","http_status":200,"fixture_reads":1,"last_live_success":None})
            retries.pop(key,None)
        except (ValueError,KeyError,TypeError,OSError):
            retries[key]=iso(current+timedelta(minutes=15))
            statuses.append({**group,"status":"capture_held","retry_at":retries[key],"fixture_reads":1,"last_live_success":None})
    report,nextbase=watch.evaluate_upstream({**config,"sources":active},old["baseline"],topic_index,
        today=current.date(),fetcher=lambda u:responses[transport_key(u)[0]],workers=6)
    failed=set()
    for result in report["source_results"]:
        if result["signal"] in ("ACCESS_ALERT","ACCESS_TRANSIENT"):
            key=transport_key(result["url"])[0];failed.add(key)
            retries[key]=iso(current+timedelta(minutes=15))
    good.update(set(responses)-failed)
    good.difference_update(failed)
    new=candidate_rows(report,caps,checked)
    if p1 is not None:
        new.update(project_p1_pending(p1,config))
    pending=dict(old["pending"])
    changed=0
    for cid,row in new.items():
        prior=pending.get(cid)
        if not prior or prior["observed_version_sha256"]!=row["observed_version_sha256"] or prior["candidate_status"]!=row["candidate_status"]:
            pending[cid]=row;changed+=1
    result={"schema":SCHEMA,"mode":"replay","publication_allowed":False,"checked_at":checked,
            "source_count":len(config["sources"]),"transport_count":len(groups),"fixture_reads":reads,
            "active_parser_count":len(active),"source_status":statuses,
            "parser_status":[{"source_id":r["id"],"signal":r["signal"],"http_status":r.get("http_status")} for r in report["source_results"]],
            "candidate_changes":changed,"pending_count":len(pending),"candidates":sorted(pending.values(),key=lambda x:x["candidate_id"])}
    return result,{"schema":SCHEMA,"mode":"replay","checked_at":checked,"plan_sha256":plan_hash,"good_capture_keys":sorted(good),"baseline":nextbase,"retry_at":retries,"pending":pending}


def validate_private(path,root):
    root=root.resolve()
    parent=path.parent.resolve()
    private=root/".private"
    if private.is_symlink() or not private.is_dir() or not parent.is_relative_to(private) or path.is_symlink():
        raise ValueError("only existing repository .private directory output allowed")
    return parent

def write_private(path,data,root):
    parent=validate_private(path,root)
    fd,tmp=tempfile.mkstemp(prefix=".shared-source-",dir=parent)
    try:
        os.fchmod(fd,0o600)
        with os.fdopen(fd,"w") as fh:
            fh.write(stable(data)+"\n");fh.flush();os.fsync(fh.fileno())
        os.replace(tmp,path)
    finally:
        if os.path.exists(tmp):os.unlink(tmp)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--plan",action="store_true")
    p.add_argument("--manifest",type=Path)
    p.add_argument("--sources",nargs="+")
    p.add_argument("--checked-at")
    p.add_argument("--p1-replay",type=Path)
    p.add_argument("--output",type=Path)
    p.add_argument("--state",type=Path)
    a=p.parse_args()
    config=json.loads(watch.DEFAULT_CONFIG.read_text())
    if a.sources:
        wanted=set(a.sources)
        if wanted-{x["id"] for x in config["sources"]}:p.error("unknown source ID")
        config["sources"]=[s for s in config["sources"] if s["id"] in wanted]
    if a.plan:
        print(json.dumps({"source_count":len(config["sources"]),"groups":plan(config)},ensure_ascii=False,indent=2));return
    if not (a.manifest and a.checked_at and a.output and a.state):p.error("manual replay requires manifest, time, output and state")
    if a.output.resolve()==a.state.resolve():p.error("state/report must be distinct")
    validate_private(a.state,watch.ROOT);validate_private(a.output,watch.ROOT)
    fixtures=json.loads(a.manifest.read_text())
    base=a.manifest.parent.resolve()
    def load(key):
        row=dict(fixtures[key]);name=row.pop("file")
        if not isinstance(name,str) or Path(name).name!=name:raise ValueError("fixture must be a basename")
        body=base/name
        if body.is_symlink() or not body.is_file() or body.stat().st_size>10_000_000:raise ValueError("invalid fixture")
        row["body"]=body.read_bytes().decode("utf-8",errors="strict");return row
    old=json.loads(a.state.read_text()) if a.state.exists() else None
    result,state=run(config,json.loads(watch.DEFAULT_BASELINE.read_text()),watch.index_local_topics(watch.DEFAULT_DOCS),load,
        checked=a.checked_at,state=old,p1=json.loads(a.p1_replay.read_text()) if a.p1_replay else None)
    write_private(a.state,state,watch.ROOT);write_private(a.output,result,watch.ROOT)
    print(json.dumps({k:result[k] for k in ("mode","source_count","transport_count","fixture_reads","active_parser_count","candidate_changes","pending_count")}))
if __name__=="__main__":main()
