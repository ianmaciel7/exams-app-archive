"""Read-only MCP tools for the Exams Archive historical index."""
from __future__ import annotations
import hashlib
import os
from pathlib import Path
from typing import Literal
import uuid
from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations
import archive_query as cli

mcp = FastMCP("exams-archive-history")
READ = ToolAnnotations(readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False)
DB = Path(os.environ.get("EXAMS_ARCHIVE_INDEX", str(cli.DEFAULT_DB))).expanduser().resolve()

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


if __name__ == "__main__":
    mcp.run(transport="stdio")
