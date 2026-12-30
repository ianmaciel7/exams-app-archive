"""Read-only recovery of checksum-verified Attempt 01 snapshot text.

This is a recovered snapshot adapter, not a claim of complete Git recovery.
"""
from __future__ import annotations
from contextlib import closing
import hashlib
from pathlib import Path
import re
import sqlite3
import content_index as policy

REPO = "exams-app-attempt-01"
WARNING = "Recovered snapshot only; complete original Git history is not recovered."
MAX_BYTES = 2_000_000

def _open(db):
    conn = sqlite3.connect(Path(db).resolve().as_uri()+"?mode=ro", uri=True, timeout=5)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA query_only=ON")
    budget = [10000]
    def progress():
        budget[0] -= 1
        return budget[0] <= 0
    conn.set_progress_handler(progress, 1000)
    return conn

def _identity(repo, sha=None):
    if repo != REPO:
        raise ValueError("Unsupported snapshot repository")
    if sha is not None and not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise ValueError("Full commit SHA required")

def _path(path):
    if len(path)>2000 or any(ord(c)<32 for c in path):
        raise ValueError("Unsafe or sensitive path")
    policy.safe_path(path)
    if policy.is_secret_path(path):
        raise ValueError("Unsafe or sensitive path")
    return path

def _safe_path(path):
    try:
        _path(path)
        return True
    except ValueError:
        return False

def _coverage(conn):
    return {"mode":"verified_snapshot", "coverage":"Recovered paths and UTF-8 snapshot bodies, not complete Git history",
            "coverage_warning":WARNING,
            "indexed_paths":conn.execute("SELECT count(*) FROM attempt_01_provenance").fetchone()[0],
            "indexed_texts":conn.execute("SELECT count(*) FROM attempt_01_body_fts").fetchone()[0]}

def _record(conn, repo, sha, path):
    row=conn.execute("SELECT p.*,r.source FROM attempt_01_provenance p JOIN repositories r ON r.id=p.repo_id WHERE r.name=? AND p.sha=? AND p.path=?",(repo,sha,path)).fetchone()
    if row is None:
        raise ValueError("Path not present at this recovered snapshot commit")
    bodies=conn.execute("SELECT body FROM attempt_01_body_fts WHERE repo_id=? AND sha=? AND path=? LIMIT 2",(row["repo_id"],sha,path)).fetchall()
    if len(bodies)!=1:
        raise ValueError("Exact UTF-8 body unavailable; binary or unrecovered snapshot member")
    text=bodies[0]["body"]
    raw=text.encode("utf-8")
    if len(raw)>MAX_BYTES or b"\0" in raw:
        raise ValueError("Snapshot body exceeds text read policy")
    digest=hashlib.sha256(raw).hexdigest()
    blob=hashlib.sha1(b"blob "+str(len(raw)).encode("ascii")+b"\0"+raw).hexdigest()
    if digest!=row["sha256"] or blob!=row["git_blob"] or len(raw)!=row["bytes"]:
        raise ValueError("Snapshot body checksum verification failed")
    if policy.contains_secret_content(text):
        raise ValueError("Sensitive content withheld")
    return {"repo":repo,"repository":repo,"sha":sha,"commit_sha":sha,"path":path,
            "sha256":digest,"blob_sha":blob,"source":row["source"],"zip_member":row["zip_member"],"bytes":len(raw),"text":text}

def tree(db, repo, sha, offset=0, limit=100):
    _identity(repo,sha)
    offset,limit=max(0,int(offset)),max(1,min(int(limit),500))
    with closing(_open(db)) as conn:
        rows=conn.execute("SELECT p.path FROM attempt_01_provenance p JOIN repositories r ON r.id=p.repo_id WHERE r.name=? AND p.sha=? ORDER BY p.path LIMIT 10001",(repo,sha)).fetchall()
        if len(rows)>10000:
            raise ValueError("Snapshot path inventory exceeds policy")
        if not rows:
            raise ValueError("Recovered snapshot commit unavailable")
        paths=[r["path"] for r in rows if _safe_path(r["path"])]
        return {**_coverage(conn),"repo":repo,"sha":sha,"total":len(paths),"paths":paths[offset:offset+limit],"withheld_paths":len(rows)-len(paths),"next_offset":offset+limit if offset+limit<len(paths) else None}

def read(db, repo, sha, path, offset=0, limit=12000):
    _identity(repo,sha)
    _path(path)
    offset,limit=max(0,int(offset)),max(1,min(int(limit),30000))
    with closing(_open(db)) as conn:
        record=_record(conn,repo,sha,path)
        text=record.pop("text")
        return {**_coverage(conn),**record,"total_chars":len(text),"text":text[offset:offset+limit],"next_offset":offset+limit if offset+limit<len(text) else None}

def search(db, query, repo=REPO, limit=10):
    _identity(repo)
    if not isinstance(query,str) or not query.strip() or len(query)>500:
        raise ValueError("Query must contain 1 to 500 characters")
    tokens=re.findall(r"\w+",query,re.UNICODE)[:8]
    if not tokens:
        raise ValueError("Query contains no searchable terms")
    matcher=" AND ".join('"'+t+'"*' for t in tokens)
    limit=max(1,min(int(limit),30))
    with closing(_open(db)) as conn:
        rows=conn.execute("SELECT path,sha,bm25(attempt_01_body_fts) AS score FROM attempt_01_body_fts WHERE attempt_01_body_fts MATCH ? AND repo_id=(SELECT id FROM repositories WHERE name=?) ORDER BY score,path,sha LIMIT ?",(matcher,repo,min(limit*10,300))).fetchall()
        results,withheld=[],0
        for row in rows:
            if not _safe_path(row["path"]):
                withheld+=1
                continue
            try:
                record=_record(conn,repo,row["sha"],row["path"])
            except ValueError:
                withheld+=1
                continue
            body=record.pop("text")
            positions=[body.casefold().find(t.casefold()) for t in tokens]
            start=max(0,min((p for p in positions if p>=0),default=0)-150)
            results.append({**record,"score":row["score"],"excerpt":body[start:start+1000]})
            if len(results)>=limit:
                break
        return {**_coverage(conn),"mode":"lexical_fts5_snapshot","results":results,"withheld_candidates":withheld,"candidates_examined":len(rows)}
