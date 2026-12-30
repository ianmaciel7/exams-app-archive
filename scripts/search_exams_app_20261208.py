#!/usr/bin/env python3
"""Read the December 8 archived GitHub snapshot without the original repository."""
import argparse
import json
import re
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/"snapshots/exams-app/2026-12-08"

def records():
    for kind in ("issues","pull-requests"):
        for path in sorted((ROOT/"github"/kind).glob("*.json")):
            if not path.stem.isdecimal(): continue
            obj=json.loads(path.read_text(encoding="utf-8"))
            yield kind,obj,path

def search(query,limit=20):
    query=query.strip().casefold()
    if not query or len(query)>500: raise ValueError("Expected 1–500 characters")
    result=[]
    exact=re.fullmatch(r"#?(\d+)",query)
    for kind,obj,path in records():
        searchable=json.dumps(obj,ensure_ascii=False).casefold()
        if (exact and obj.get("number")==int(exact[1])) or (not exact and all(t in searchable for t in query.split())):
            result.append({"kind":kind,"number":obj.get("number"),"title":obj.get("title"),"state":obj.get("state"),"path":str(path.relative_to(ROOT.parent.parent.parent)),"source_url":obj.get("source_url")})
    return result[:max(1,min(limit,50))]

def verify():
    items=list(records())
    counts={kind:sum(k==kind for k,_,_ in items) for kind in ("issues","pull-requests")}
    assert counts=={"issues":126,"pull-requests":228},counts
    assert len({(k,o["number"]) for k,o,_ in items})==354
    assert search("#386") and search("#387")
    assert search("sidebar")
    return {"counts":counts,"exact_issue":386,"exact_pr":387,"text_search":"pass","scope":"archived GitHub issue/PR JSON; not the canonical full-history FTS index"}

if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("query",nargs="?");ap.add_argument("--verify",action="store_true");ap.add_argument("--limit",type=int,default=20)
    a=ap.parse_args()
    print(json.dumps(verify() if a.verify else search(a.query or "",a.limit),indent=2,ensure_ascii=False))
