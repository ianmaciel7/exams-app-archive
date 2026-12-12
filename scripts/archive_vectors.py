"""Local multilingual dense vectors over immutable historical chunks.

Private archive text never goes to a remote API. Only bootstrap downloads model
weights; searches require a cached pinned model. The source SQLite stays read-only.
"""
from __future__ import annotations

import argparse
from contextlib import closing
import hashlib
import json
import os
from pathlib import Path
import re
import sqlite3
import sys
import time

MODEL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
# Set to the immutable Hub revision returned by the public model metadata API.
REVISION = "e8f8c211226b894fcb81acc59f3b34ba3efd5f42"
DEFAULT_SOURCE = Path.home() / ".cache/exams-app-archive/historical-content.sqlite"
DEFAULT_VECTORS = Path.home() / ".cache/exams-app-archive/historical-vectors.sqlite"
_models = {}


def fingerprint(path):
    with Path(path).open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def source_db(path):
    conn = sqlite3.connect(Path(path).resolve().as_uri() + "?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA query_only=ON")
    return conn


def vector_db(path, *, writable=False):
    path = Path(path)
    if writable:
        path.parent.mkdir(parents=True, exist_ok=True)
        conn = sqlite3.connect(path)
        conn.executescript("""
            CREATE TABLE IF NOT EXISTS metadata(key TEXT PRIMARY KEY,value TEXT NOT NULL);
            CREATE TABLE IF NOT EXISTS vectors(
                chunk_id INTEGER PRIMARY KEY,blob_sha TEXT NOT NULL,
                content_sha256 TEXT NOT NULL,dimensions INTEGER NOT NULL,vector BLOB NOT NULL);
        """)
        conn.commit()
    else:
        conn = sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)
        conn.execute("PRAGMA query_only=ON")
    conn.row_factory = sqlite3.Row
    return conn


def get_model(*, download=False):
    # HF telemetry is disabled. Model inference is in process, on CPU, offline.
    os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"
    key = (MODEL, REVISION)
    if key not in _models:
        from sentence_transformers import SentenceTransformer
        _models[key] = SentenceTransformer(
            MODEL, revision=REVISION, trust_remote_code=False,
            local_files_only=not download, device="cpu", token=False,
            model_kwargs={"use_safetensors": True},
        )
    return _models[key]


def encode(texts, model=None):
    import numpy as np
    values = (model or get_model()).encode(
        texts, batch_size=32, normalize_embeddings=True,
        convert_to_numpy=True, show_progress_bar=False,
    )
    values = np.asarray(values, dtype="<f4")
    if values.ndim != 2 or not np.isfinite(values).all():
        raise ValueError("Invalid embedding matrix")
    return values


def _meta(conn):
    return dict(conn.execute("SELECT key,value FROM metadata"))


def _setmeta(conn, **values):
    conn.executemany("INSERT OR REPLACE INTO metadata VALUES (?,?)",
                     [(k, str(v)) for k, v in values.items()])
    conn.commit()


def ingest(source=DEFAULT_SOURCE, vectors=DEFAULT_VECTORS, *, batch_size=64,
           max_chunks=None, download=False, model=None):
    """Resume per verified chunk. Failed/interrupted batches leave prior batches valid."""
    t0 = time.perf_counter()
    initial_hash = fingerprint(source)
    with closing(source_db(source)) as src, closing(vector_db(vectors, writable=True)) as dst:
        meta = _meta(dst)
        if meta and (meta.get("model") != MODEL or meta.get("revision") != REVISION):
            raise ValueError("Vector model mismatch; use a separate sidecar")
        _setmeta(dst, model=MODEL, revision=REVISION, state="building",
                 source_path=str(Path(source).resolve()), dtype="float32-le")
        existing = {r["chunk_id"]: r["content_sha256"] for r in dst.execute(
            "SELECT chunk_id,content_sha256 FROM vectors")}
        pending = []
        source_ids = set()
        for row in src.execute("SELECT id,blob_sha,content FROM content_chunks ORDER BY id"):
            source_ids.add(row["id"])
            digest = hashlib.sha256(row["content"].encode("utf-8")).hexdigest()
            if existing.get(row["id"]) != digest:
                pending.append((row["id"], row["blob_sha"], digest, row["content"]))
        dst.executemany("DELETE FROM vectors WHERE chunk_id=?",
                        [(cid,) for cid in existing.keys() - source_ids])
        dst.commit()
        if max_chunks is not None:
            pending = pending[:max(0, max_chunks)]
        active_model = model or (get_model(download=download) if pending else None)
        written = 0
        for offset in range(0, len(pending), max(1, batch_size)):
            batch = pending[offset:offset + max(1, batch_size)]
            matrix = encode([r[3] for r in batch], active_model)
            dst.executemany("INSERT OR REPLACE INTO vectors VALUES (?,?,?,?,?)", [
                (row[0], row[1], row[2], len(vector), vector.tobytes())
                for row, vector in zip(batch, matrix, strict=True)
            ])
            dst.commit()
            written += len(batch)
            print(json.dumps({"embedded": written, "pending": len(pending)}, separators=(",", ":")),
                  file=sys.stderr, flush=True)
        total = src.execute("SELECT COUNT(*) FROM content_chunks").fetchone()[0]
        indexed = dst.execute("SELECT COUNT(*) FROM vectors").fetchone()[0]
        final_hash = fingerprint(source)
        state = "complete" if indexed == total and final_hash == initial_hash else "partial"
        _setmeta(dst, state=state, source_sha256=initial_hash,
                 source_chunks=total, indexed_chunks=indexed)
        return {"mode": "dense_multilingual", "state": state, "model": MODEL,
                "revision": REVISION, "source_sha256": initial_hash,
                "source_unchanged": initial_hash == final_hash,
                "source_chunks": total, "indexed_chunks": indexed,
                "written": written, "seconds": round(time.perf_counter()-t0, 3)}


def _provenance(src, chunk_id, repo=None, limit=20):
    sql = """SELECT DISTINCT o.repo AS repository,o.ref,o.commit_sha,o.path,
             o.previous_path,o.status,o.blob_sha,c.start_line,c.end_line
             FROM content_chunks c JOIN content_occurrences o ON o.blob_sha=c.blob_sha
             WHERE c.id=?"""
    params = [chunk_id]
    if repo:
        sql += " AND o.repo=?"
        params.append(repo)
    sql += " ORDER BY o.repo,o.commit_date DESC,o.path,o.ref LIMIT ?"
    params.append(limit + 1)
    rows = [dict(r) for r in src.execute(sql, params)]
    return rows[:limit], len(rows) > limit


def search(query, source=DEFAULT_SOURCE, vectors=DEFAULT_VECTORS, *, repo=None,
           limit=10, hybrid=False, model=None, allow_partial=False):
    import numpy as np
    if not query.strip() or len(query) > 1000:
        raise ValueError("Query must contain 1 to 1000 characters")
    if repo and (len(repo) > 150 or not re.fullmatch(r"[A-Za-z0-9_@.-]+", repo)):
        raise ValueError("Invalid repository")
    limit = max(1, min(int(limit), 30))
    with closing(source_db(source)) as src, closing(vector_db(vectors)) as vec:
        meta = _meta(vec)
        if meta.get("model") != MODEL or meta.get("revision") != REVISION:
            raise ValueError("Vector model mismatch")
        if meta.get("source_sha256") != fingerprint(source):
            raise ValueError("Source index changed; resume vector ingestion before searching")
        if meta.get("state") != "complete" and not allow_partial:
            raise ValueError("Vector ingestion is incomplete; partial retrieval requires explicit opt-in")
        vec.execute("ATTACH DATABASE ? AS source", (Path(source).resolve().as_uri()+"?mode=ro",))
        sql = """SELECT v.chunk_id,v.dimensions,v.vector,v.content_sha256 FROM vectors v
            JOIN source.content_chunks c ON c.id=v.chunk_id AND c.blob_sha=v.blob_sha
            WHERE EXISTS (SELECT 1 FROM source.content_occurrences o INDEXED BY idx_content_occ_blob WHERE o.blob_sha=c.blob_sha"""
        params = []
        if repo:
            sql += " AND o.repo=?"
            params.append(repo)
        sql += ") ORDER BY v.chunk_id"
        rows = vec.execute(sql, params).fetchall()
        if not rows:
            return {"mode": "dense_multilingual", "results": [], "coverage": meta}
        q = encode([query], model)[0]
        matrix = np.stack([np.frombuffer(r["vector"], dtype="<f4") for r in rows])
        if matrix.shape[1] != len(q):
            raise ValueError("Vector dimensions differ from query model")
        scores = matrix @ q
        ranked = sorted(range(len(rows)), key=lambda i: (-float(scores[i]), rows[i]["chunk_id"]))
        # RRF merges unique chunk IDs; no multiplication by historical occurrences.
        canonical = {}
        groups = {}
        for row in rows:
            cid = canonical.setdefault(row["content_sha256"], row["chunk_id"])
            groups.setdefault(cid, []).append(row["chunk_id"])
        dense_ids = list(dict.fromkeys(canonical[rows[i]["content_sha256"]]
                                      for i in ranked))[:max(100, limit * 5)]
        final_ids = dense_ids
        rrf = {}
        if hybrid:
            tokens = re.findall(r"\w+", query)[:8]
            lexical_ids = []
            if tokens:
                matcher = " OR ".join('"' + t + '"' for t in tokens)
                lsql = """SELECT CAST(f.chunk_id AS INTEGER) AS chunk_id
                     FROM content_fts f WHERE content_fts MATCH ? AND EXISTS
                     (SELECT 1 FROM content_occurrences o WHERE o.blob_sha=f.blob_sha"""
                lp = [matcher]
                if repo:
                    lsql += " AND o.repo=?"
                    lp.append(repo)
                lsql += ") ORDER BY bm25(content_fts), CAST(f.chunk_id AS INTEGER) LIMIT 100"
                for hit in src.execute(lsql, lp):
                    content = src.execute("SELECT content FROM content_chunks WHERE id=?", (hit[0],)).fetchone()[0]
                    digest = hashlib.sha256(content.encode("utf-8")).hexdigest()
                    lexical_ids.append(canonical.get(digest, hit[0]))
            for bucket in (dense_ids, lexical_ids):
                for rank, chunk_id in enumerate(dict.fromkeys(bucket), 1):
                    rrf[chunk_id] = rrf.get(chunk_id, 0.0) + 1 / (60 + rank)
            final_ids = sorted(rrf, key=lambda cid: (-rrf[cid], cid))
        dense_score = {rows[i]["chunk_id"]: float(scores[i]) for i in ranked}
        results = []
        for cid in final_ids[:limit]:
            row = src.execute("SELECT * FROM content_chunks WHERE id=?", (cid,)).fetchone()
            provenance = []
            truncated = False
            for duplicate_id in groups.get(cid, [cid]):
                occurrences, more = _provenance(src, duplicate_id, repo)
                for occurrence in occurrences:
                    if occurrence not in provenance:
                        provenance.append(occurrence)
                truncated = truncated or more or len(provenance) > 20
            provenance = provenance[:20]
            if not provenance:
                continue
            results.append({"chunk_id": cid, "blob_sha": row["blob_sha"],
                            "content_sha256": hashlib.sha256(row["content"].encode()).hexdigest(),
                            "start_line": row["start_line"], "end_line": row["end_line"],
                            "snippet": row["content"][:1500],
                            "cosine_similarity": dense_score.get(cid),
                            "rrf_score": rrf.get(cid), "provenance": provenance,
                            "provenance_truncated": truncated})
        return {"mode": "hybrid_dense_bm25_rrf" if hybrid else "dense_multilingual",
                "model": MODEL, "revision": REVISION, "coverage": meta,
                "eligible_vectors": len(rows), "results": results}


def stats(vectors=DEFAULT_VECTORS):
    with closing(vector_db(vectors)) as conn:
        return {**_meta(conn), "vectors": conn.execute("SELECT COUNT(*) FROM vectors").fetchone()[0]}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    p.add_argument("--vectors", type=Path, default=DEFAULT_VECTORS)
    sub = p.add_subparsers(dest="command", required=True)
    ing = sub.add_parser("ingest")
    ing.add_argument("--download-model", action="store_true")
    ing.add_argument("--max-chunks", type=int)
    ing.add_argument("--batch-size", type=int, default=64)
    q = sub.add_parser("search")
    q.add_argument("query")
    q.add_argument("--repo")
    q.add_argument("--limit", type=int, default=10)
    q.add_argument("--hybrid", action="store_true")
    q.add_argument("--allow-partial", action="store_true")
    sub.add_parser("stats")
    args = p.parse_args()
    if args.command == "ingest":
        out = ingest(args.source, args.vectors, batch_size=args.batch_size,
                     max_chunks=args.max_chunks, download=args.download_model)
    elif args.command == "search":
        out = search(args.query, args.source, args.vectors, repo=args.repo,
                     limit=args.limit, hybrid=args.hybrid, allow_partial=args.allow_partial)
    else:
        out = stats(args.vectors)
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, sqlite3.Error, ImportError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}), file=sys.stderr)
        sys.exit(2)
