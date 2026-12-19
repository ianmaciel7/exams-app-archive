"""Read-only MCP tools for the Exams Archive historical index."""
from __future__ import annotations
import hashlib
import os
import re
from pathlib import Path
import threading
from typing import Literal
import uuid
from mcp.server.fastmcp import FastMCP, Image
from mcp.types import ToolAnnotations
import archive_query as cli

mcp = FastMCP("exams-archive-history")
READ = ToolAnnotations(readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False)
DB = Path(os.environ.get("EXAMS_ARCHIVE_INDEX", str(cli.DEFAULT_DB))).expanduser().resolve()
MAX_IMAGE_BYTES = 2_000_000
MAX_GIF_PIXELS = 4_194_304

def fingerprint():
    if not DB.is_file():
        raise RuntimeError("Local archive index unavailable.")
    with DB.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def checked(value, maximum=500):
    if not value.strip() or len(value) > maximum:
        raise ValueError("Invalid query or repository.")
    return value.strip()

def envelope(data, checksum, coverage):
    if fingerprint() != checksum:
        raise RuntimeError("Index changed during query; retry.")
    return {"ok": True, "id": str(uuid.uuid4()), "index_release": "local-index-snapshot",
            "index_checksum": checksum, "checksum_type": "sha256-sqlite",
            "coverage": coverage, "results": data}

@mcp.tool(annotations=READ)
def archive_search(query: str, repo: str | None = None,
                   kind: Literal["all", "file", "commit", "image"] = "all",
                   limit: int = 20) -> dict:
    """Search historical commit subjects, paths and image metadata, not full source text."""
    checksum = fingerprint()
    with cli.read_db(DB) as conn:
        data = cli.build_results(conn, checked(query), checked(repo, 150) if repo else None,
                                 kind, max(1, min(limit, 50)))
    return envelope(data, checksum, "indexed metadata, not recovered bytes")

@mcp.tool(annotations=READ)
def archive_stats() -> dict:
    """Inspect the local historical index and repository coverage."""
    checksum = fingerprint()
    with cli.read_db(DB) as conn:
        data = [dict(row) for row in conn.execute(
            "SELECT r.name AS repository,COUNT(DISTINCT c.sha) AS commits "
            "FROM repositories r LEFT JOIN commits c ON c.repo_id=r.id "
            "GROUP BY r.id ORDER BY r.name")]
    return envelope(data, checksum, "repository and commit counts")

@mcp.tool(annotations=READ)
def archive_images(repo: str | None = None, deleted_only: bool = False,
                   limit: int = 20) -> dict:
    """List historical image metadata, not image bytes."""
    checksum = fingerprint()
    with cli.read_db(DB) as conn:
        data = cli.list_images(conn, checked(repo, 150) if repo else None,
                               deleted_only, max(1, min(limit, 50)))
    return envelope(data, checksum, "image metadata only")


# December snapshot tools do not depend on the legacy SQLite index.
import archive_recent as recent

@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=True))
def archive_recent_record(kind: Literal["issue", "pull_request", "timeline", "project", "project_items", "project_fields", "public_project", "issue_field_definitions", "issue_field_values", "local_commits", "local_refs", "ci_runs", "snapshot_manifest", "recovery_gaps"], number: int | None = None, offset: int = 0, limit: int = 12000) -> dict:
    """Read a December snapshot or checksum-verified release member; paginate with next_offset."""
    return recent.record(kind, number, offset, limit)

@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=True))
def archive_recent_status() -> dict:
    """Read December snapshot counts, explicit gaps and release inventory."""
    return recent.status()


@mcp.tool(annotations=READ)
def archive_context(query: str, repo: str | None = None, limit: int = 20) -> dict:
    """Retrieve linked historical context from the existing context index."""
    import sqlite3
    from contextlib import closing
    module=cli._load_core_module("context_linker")
    with closing(sqlite3.connect(cli.DEFAULT_CONTEXT_DB.resolve().as_uri()+"?mode=ro",uri=True,timeout=5)) as conn:
        conn.row_factory=sqlite3.Row
        conn.execute("PRAGMA query_only=ON")
        return module.query_history(conn, checked(query), repo=checked(repo,150) if repo else None, limit=max(1,min(limit,100)))

@mcp.tool(annotations=READ)
def archive_graph(entity: str, repo: str | None = None, hops: int = 2, limit: int = 50) -> dict:
    """Retrieve historical entity relationships and temporal supersession."""
    import sqlite3
    from contextlib import closing
    module=cli._load_core_module("graph_linker")
    with closing(sqlite3.connect(cli.DEFAULT_GRAPH_DB.resolve().as_uri()+"?mode=ro",uri=True,timeout=5)) as conn:
        conn.row_factory=sqlite3.Row
        conn.execute("PRAGMA query_only=ON")
        return module.query_neighborhood(conn,checked(entity),repo=checked(repo,150) if repo else None,hops=max(1,min(hops,3)),limit=max(1,min(limit,100)))

# The twelve embedded Notes history bundles use these exact index names.
# "@" is not a generic repo syntax and is never treated as a revision selector.
_REPOSITORY = re.compile(r"(?:[A-Za-z0-9_-]{1,150}|notes-app@old(?:-(?:[1-9]|1[01]))?)")
_COMMIT_SHA = re.compile(r"[0-9a-f]{40}")


def _archive_mirror(repo: str) -> Path:
    if not _REPOSITORY.fullmatch(repo):
        raise ValueError("Invalid archive repository name")
    root = (cli.CACHE / "bundles").resolve()
    mirror = root / (repo + ".git")
    if mirror.resolve() != mirror:
        raise ValueError("Archive mirror must not redirect to another directory")
    return mirror


def _archive_git(args, timeout=15):
    """Bound local Git reads; never inherit MCP protocol stdin or fetch remotely."""
    import subprocess
    env = {**os.environ, "GIT_TERMINAL_PROMPT": "0", "GIT_NO_LAZY_FETCH": "1", "GIT_OPTIONAL_LOCKS": "0"}
    return subprocess.run(args, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env, timeout=timeout, check=True).stdout


def _mirror_head(mirror: Path) -> str:
    from subprocess import CalledProcessError

    try:
        # Only this fixed revision is passed; never interpolate caller selectors.
        value = _archive_git(["git", f"--git-dir={mirror}", "rev-parse", "--verify",
                              "--end-of-options", "HEAD^{commit}"]).strip().decode("ascii")
    except (CalledProcessError, UnicodeDecodeError) as exc:
        raise ValueError("Archive mirror HEAD does not resolve to a commit") from exc
    if not _COMMIT_SHA.fullmatch(value):
        raise ValueError("Archive mirror HEAD did not resolve to an exact commit SHA")
    return value


def _snapshot_head(repo: str) -> tuple[str, str]:
    """Find a named HEAD or the single recovered commit, never a guessed branch."""
    from contextlib import closing

    with closing(cli.read_db(DB)) as conn:
        refs_present = conn.execute(
            "SELECT 1 FROM sqlite_master WHERE type='table' AND name='refs'").fetchone()
        heads = conn.execute(
            "SELECT DISTINCT f.sha FROM refs f JOIN repositories r ON r.id=f.repo_id "
            "WHERE r.name=? AND f.name='HEAD' LIMIT 2", (repo,)).fetchall() if refs_present else []
        if heads:
            if len(heads) != 1 or not _COMMIT_SHA.fullmatch(heads[0][0]):
                raise ValueError("Indexed HEAD is ambiguous; pass an exact commit SHA")
            return heads[0][0], "indexed_HEAD"
        rows = conn.execute(
            "SELECT DISTINCT p.sha FROM attempt_01_provenance p JOIN repositories r ON r.id=p.repo_id "
            "WHERE r.name=? LIMIT 2", (repo,)).fetchall()
    if len(rows) != 1 or not _COMMIT_SHA.fullmatch(rows[0][0]):
        raise ValueError("Snapshot HEAD is unavailable or ambiguous; pass an exact commit SHA")
    return rows[0][0], "single_recovered_snapshot_commit"


@mcp.tool(annotations=READ)
def archive_tree(repo: str, sha: str, offset: int = 0, limit: int = 100) -> dict:
    """List files at an exact commit SHA or literal HEAD; returned sha is always exact."""
    if sha != "HEAD" and not _COMMIT_SHA.fullmatch(sha):
        raise ValueError("Pass an exact commit SHA or literal HEAD")
    bare = _archive_mirror(repo)
    if not (bare / "HEAD").is_file():
        if repo == "exams-app-attempt-01":
            head_source = None
            if sha == "HEAD":
                sha, head_source = _snapshot_head(repo)
            record = cli._load_core_module("attempt_snapshot").tree(DB, repo, sha, offset, limit)
            return {**record, "head_source": head_source} if head_source else record
        raise ValueError("Archive mirror not restored")
    resolved_head = sha == "HEAD"
    if resolved_head:
        sha = _mirror_head(bare)
    paths = _archive_git(["git", f"--git-dir={bare}", "ls-tree", "-r", "--name-only", "-z", sha])
    rows = paths.decode("utf-8").rstrip("\0").split("\0") if paths else []
    offset, limit = max(0, offset), max(1, min(limit, 500))
    result = {"repo": repo, "sha": sha, "total": len(rows), "paths": rows[offset:offset + limit],
              "next_offset": offset + limit if offset + limit < len(rows) else None}
    if resolved_head:
        result["head_source"] = "git_mirror_HEAD"
    return result


@mcp.tool(annotations=READ)
def archive_read(repo: str, sha: str, path: str, offset: int = 0, limit: int = 12000) -> dict:
    """Read bounded text from an exact archived Git blob, with provenance."""
    if not _COMMIT_SHA.fullmatch(sha):
        raise ValueError("Pass an exact commit SHA")
    bare = _archive_mirror(repo)
    if not path or path.startswith("/") or ".." in path.split("/") or "\\" in path or re.search(r"(^|/)(\.env[^/]*|[^/]*\.(pem|key|pfx))$",path,re.I):
        raise ValueError("Unsafe or sensitive path")
    policy = cli._load_core_module("content_index")
    policy.safe_path(path)
    if policy.is_secret_path(path): raise ValueError("Sensitive path")
    if not (bare / "HEAD").is_file():
        if repo == "exams-app-attempt-01":
            return cli._load_core_module("attempt_snapshot").read(DB, repo, sha, path, offset, limit)
        raise ValueError("Archive mirror not restored")
    cmd=["git",f"--git-dir={bare}"]
    obj=sha+":"+path
    size=int(_archive_git(cmd+["cat-file","-s",obj]))
    if size>2000000: raise ValueError("Blob exceeds text read limit")
    raw=_archive_git(cmd+["cat-file","blob",obj])
    if b"\0" in raw: raise ValueError("Binary blob")
    content=raw.decode("utf-8",errors="strict")
    if policy.contains_secret_content(content): raise ValueError("Sensitive content")
    offset=max(0,offset); limit=max(1,min(limit,30000))
    return {"repo":repo,"sha":sha,"path":path,"sha256":hashlib.sha256(raw).hexdigest(),"total_chars":len(content),"text":content[offset:offset+limit],"next_offset":offset+limit if offset+limit<len(content) else None}

@mcp.tool(annotations=READ)
def archive_content_search(query: str, repo: str = "", limit: int = 10) -> dict:
    """Search actual historical text using the archive FTS index, not embeddings."""
    query=checked(query)
    repo=checked(repo,150) if repo else ""
    if repo == "exams-app-attempt-01":
        return {"mode":"lexical_fts5_snapshot", "result":cli._load_core_module("attempt_snapshot").search(DB,query,repo,max(1,min(limit,30)))}
    content = cli._load_core_module("content_index")
    with content.open_read_db(cli.CACHE / "historical-content.sqlite") as conn:
        rows=content.search(conn,query,repo=repo or None,limit=max(1,min(limit,30)))
    conn.close()
    return {"mode":"lexical_fts5", "result":rows}

@mcp.tool(annotations=READ)
def archive_ast(repo: str, sha: str, path: str) -> dict:
    """Extract structural symbols from a verified historical text blob; never execute code."""
    record=archive_read(repo,sha,path,0,30000)
    if record.get("next_offset") is not None:
        raise ValueError("Source exceeds bounded AST extraction limit")
    module=cli._load_core_module("ast_chunker")
    chunks=module.chunk_code(record["text"],language=Path(path).suffix or "text")
    return {"repo":repo,"sha":sha,"path":path,"sha256":record["sha256"],"extractor_version":module.EXTRACTOR_VERSION,"chunks":[c.to_dict() for c in chunks]}

# Importing torch and loading the model can take longer than one call may last, so a
# single worker process stays warm and keeps inference outside the MCP stdio process.
# Remote clients drop a request after about two minutes; one call never exceeds the budget.
BUDGET_SECONDS = 60
QUERY_RESERVE_SECONDS = 15
SEMANTIC_FAILED = "Offline semantic search failed; check local model and vector index"
_worker = None
_worker_lock = threading.Lock()

def _vector_worker():
    """Child entry point: load the model once, then answer one JSON request per line."""
    import json
    import sys
    replies, sys.stdout = sys.stdout, sys.stderr
    vectors = cli._load_core_module("archive_vectors")
    vectors.get_model()
    print(json.dumps({"ready": True}), file=replies, flush=True)
    for line in sys.stdin:
        try:
            reply = vectors.search(**json.loads(line))
        except Exception as error:
            reply = {"error": type(error).__name__}
        print(json.dumps(reply), file=replies, flush=True)

def _start_worker():
    import atexit
    import queue
    import subprocess
    import sys
    env = {**os.environ, "HF_HUB_OFFLINE": "1", "TRANSFORMERS_OFFLINE": "1",
           "HF_HUB_DISABLE_TELEMETRY": "1"}
    process = subprocess.Popen([sys.executable, "-X", "utf8", __file__, "--vector-worker"],
                               stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                               stderr=subprocess.DEVNULL, env=env, text=True, encoding="utf-8")
    lines = queue.Queue()
    def pump():
        for line in process.stdout:
            lines.put(line)
        lines.put("")
    threading.Thread(target=pump, daemon=True).start()
    atexit.register(process.kill)
    return {"process": process, "lines": lines, "ready": False}

def _stop_worker():
    global _worker
    if _worker is not None:
        process, _worker = _worker["process"], None
        try:
            process.stdin.close()  # EOF also ends an interpreter behind a venv launcher
        except OSError:
            pass
        process.kill()

def _vector_search(request):
    with _worker_lock:  # one request and one reply on the pipe at a time
        return _exchange(request)

def _exchange(request):
    global _worker
    import json
    import queue
    import time
    deadline = time.monotonic() + BUDGET_SECONDS
    if _worker is None or _worker["process"].poll() is not None:
        _worker = _start_worker()
    worker = _worker
    if not worker["ready"]:
        try:
            line = worker["lines"].get(timeout=BUDGET_SECONDS - QUERY_RESERVE_SECONDS)
        except queue.Empty:
            # Keep loading: a retry reuses this worker instead of starting over.
            raise ValueError("Semantic model is still loading; retry shortly") from None
        if not line:
            _stop_worker()
            raise ValueError(SEMANTIC_FAILED)
        worker["ready"] = True
    try:
        worker["process"].stdin.write(json.dumps(request) + "\n")
        worker["process"].stdin.flush()
        line = worker["lines"].get(timeout=max(0, deadline - time.monotonic()))
    except queue.Empty:
        _stop_worker()
        raise ValueError(f"Offline semantic search exceeded its {BUDGET_SECONDS}-second deadline") from None
    except OSError:
        line = ""
    if not line:
        _stop_worker()
        raise ValueError(SEMANTIC_FAILED)
    return json.loads(line)

@mcp.tool(annotations=READ)
def archive_semantic_search(query: str, repo: str = "", limit: int = 10) -> dict:
    """Search local neural multilingual vectors; partial index coverage is reported explicitly."""
    query = checked(query)
    repo = checked(repo, 150) if repo else None
    payload = _vector_search({"query": query, "repo": repo, "limit": max(1, min(limit, 30))})
    if "error" in payload:
        raise ValueError(SEMANTIC_FAILED)
    if payload.get("mode") != "dense_multilingual":
        raise ValueError("Unexpected semantic result format")
    return payload

def _gif_first_frame_png(raw: bytes) -> bytes:
    """Render a bounded first display frame, leaving the indexed GIF intact."""
    from io import BytesIO
    try:
        from PIL import Image as PillowImage
    except ImportError as exc:
        raise ValueError("GIF preview requires Pillow on the archive MCP server") from exc

    try:
        with PillowImage.open(BytesIO(raw), formats=["GIF"]) as source:
            if not 0 < source.width * source.height <= MAX_GIF_PIXELS:
                raise ValueError("GIF canvas exceeds the preview pixel limit")
            # Pillow applies the first frame onto its logical canvas, including
            # subrectangle placement and transparency. Do not read later frames.
            with source.convert("RGBA") as first:
                output = BytesIO()
                first.save(output, format="PNG")
    except PillowImage.DecompressionBombError as exc:
        raise ValueError("GIF canvas exceeds the preview pixel limit") from exc
    except (OSError, EOFError) as exc:
        raise ValueError("GIF first display frame could not be decoded") from exc
    png = output.getvalue()
    if not 0 < len(png) <= MAX_IMAGE_BYTES:
        raise ValueError("Generated GIF preview exceeds the image transport limit")
    return png


@mcp.tool(annotations=READ)
def archive_image(repo: str, path: str, blob: str) -> Image:
    """Return a verified PNG, JPEG or WebP, or the first display frame of an indexed GIF as PNG. Includes deleted paths when the archive mirror contains the original blob."""
    from subprocess import CalledProcessError
    if not _COMMIT_SHA.fullmatch(blob):
        raise ValueError("Pass an exact image blob SHA")
    bare = _archive_mirror(repo)
    if not path or len(path) > 1000 or path.startswith("/") or ".." in path.split("/") or "\\" in path:
        raise ValueError("Unsafe path")
    policy = cli._load_core_module("content_index")
    policy.safe_path(path)
    if policy.is_secret_path(path):
        raise ValueError("Sensitive path")
    extension = Path(path).suffix.lower()
    formats = {".png": "png", ".jpg": "jpeg", ".jpeg": "jpeg", ".webp": "webp", ".gif": "gif"}
    if extension not in formats:
        raise ValueError("Unsupported raster format")
    with cli.read_db(DB) as conn:
        row = conn.execute(
            "SELECT i.bytes FROM images i JOIN repositories r ON r.id=i.repo_id "
            "WHERE r.name=? AND i.path=? AND i.blob=? LIMIT 1", (repo, path, blob)
        ).fetchone()
    if row is None:
        raise ValueError("Image is not indexed for this repository and path")
    if not (bare / "HEAD").is_file():
        raise ValueError("Archive mirror not restored")
    cmd = ["git", f"--git-dir={bare}"]
    try:
        size = int(_archive_git(cmd + ["cat-file", "-s", blob]))
    except CalledProcessError as exc:
        raise ValueError("Indexed image blob unavailable in the restored Git mirror") from exc
    if size != row[0]:
        raise ValueError("Git blob size does not match indexed image")
    if not 0 < size <= MAX_IMAGE_BYTES:
        raise ValueError("Original image exceeds the image transport limit or is empty")
    try:
        raw = _archive_git(cmd + ["cat-file", "blob", blob])
    except CalledProcessError as exc:
        raise ValueError("Image blob could not be read from the restored Git mirror") from exc
    if len(raw) != size or hashlib.sha1(f"blob {size}".encode() + bytes([0]) + raw).hexdigest() != blob:
        raise ValueError("Git blob integrity check failed")
    fmt = formats[extension]
    valid = ((fmt == "png" and raw.startswith(bytes.fromhex("89504e470d0a1a0a"))) or
             (fmt == "jpeg" and raw.startswith(bytes.fromhex("ffd8ff"))) or
             (fmt == "webp" and raw.startswith(b"RIFF") and raw[8:12] == b"WEBP") or
             (fmt == "gif" and raw.startswith((b"GIF87a", b"GIF89a"))))
    if not valid:
        raise ValueError("Image signature does not match indexed extension")
    if fmt == "gif":
        return Image(data=_gif_first_frame_png(raw), format="png")
    return Image(data=raw, format=fmt)


if __name__ == "__main__":
    import sys
    if "--vector-worker" in sys.argv:
        _vector_worker()
    else:
        mcp.run(transport="stdio")
