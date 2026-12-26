"""Actual stdio smoke for old historical tools and new public research tools.
Only synthetic historical rows and canonical public sources; no private fixtures.
"""
import asyncio
import hashlib
import json
from pathlib import Path
import sqlite3
import sys
import tempfile
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

ROOT = Path(__file__).resolve().parents[1]
SERVER = ROOT / "plugins/exams-archive-native/scripts/archive_history_mcp.py"

def payload(result):
    assert not result.isError
    return result.structuredContent or json.loads(result.content[0].text)

async def check():
    with tempfile.TemporaryDirectory() as folder:
        db = Path(folder) / "synthetic.sqlite"
        with sqlite3.connect(db) as conn:
            conn.executescript("CREATE TABLE repositories(id INTEGER,name TEXT);"
                               "CREATE TABLE commits(repo_id INTEGER,sha TEXT);"
                               "INSERT INTO repositories VALUES(1,'synthetic');"
                               "INSERT INTO commits VALUES(1,'fixture');")
        digest = hashlib.sha256(db.read_bytes()).hexdigest()
        params = StdioServerParameters(command=sys.executable, args=[str(SERVER)],
                    env={"EXAMS_ARCHIVE_INDEX":str(db), "EXAMS_ARCHIVE_ROOT":str(ROOT), "PYTHONUTF8":"1"})
        async with stdio_client(params) as (read,write):
            async with ClientSession(read,write) as session:
                await session.initialize()
                tools = (await session.list_tools()).tools
                names = {t.name for t in tools}
                assert names == {"archive_search", "archive_stats", "archive_images", "archive_recent_record",
                    "archive_recent_status", "archive_context", "archive_graph", "archive_tree", "archive_read",
                    "archive_content_search", "archive_ast", "archive_semantic_search", "archive_image",
                    "research_search", "research_audit"}
                assert all(t.annotations and t.annotations.readOnlyHint and not t.annotations.destructiveHint for t in tools)
                schema = next(t.inputSchema for t in tools if t.name=="research_search")
                assert set(schema["properties"]) == {"query","kind","product","availability","limit"}
                old = payload(await session.call_tool("archive_stats", {}))
                assert old["index_checksum"] == digest and old["results"] == [{"repository":"synthetic","commits":1}]
                for query,product,ident in (("skills lifecycle","ClickUp","clickup-skills-lifecycle"),
                   ("entity-filtering guide","Linear","linear-guide-filtering")):
                    new = payload(await session.call_tool("research_search", {"query":query,"product":product,"kind":"pattern"}))
                    assert new["mode"] == "public_research_fts5" and new["catalog_checksum"] != digest
                    assert any(row["record_id"]==ident for row in new["result"])
                    assert all(row["product"]==product and row["catalog_path"].startswith("docs/references/") for row in new["result"])
                # The merged #190 catalogue is now queried through real stdio,
                # not merely checked through the local Python index.
                expanded = payload(await session.call_tool("research_search",
                    {"query":"Unified API operators","product":"ClickUp","kind":"pattern"}))
                found = next(row for row in expanded["result"] if row["record_id"]=="clickup-unified-operators")
                assert len(found["record"]["operator_pairs"]) == 62 and len(found["record"]["suboperators"]) == 19
                visual = payload(await session.call_tool("research_search",
                    {"query":"Advanced filter example","product":"Linear","kind":"visual"}))
                found = next(row for row in visual["result"] if row["record_id"]=="li-advanced-filter")
                assert found["record"]["observed_static"] and found["availability"]=="link-only-static-pixels-inspected"
                assert visual["catalog_checksum"] == expanded["catalog_checksum"] == new["catalog_checksum"]
                audit = payload(await session.call_tool("research_audit", {}))
                assert audit["record_provenance"]["integrity_passed"]
                assert audit["catalog_checksum"] == new["catalog_checksum"]
                failed = await session.call_tool("research_search", {"query":"skills","limit":31})
                assert failed.isError
                assert hashlib.sha256(db.read_bytes()).hexdigest() == digest
                print(json.dumps({"tools":len(tools),"old_historical_fixture_verified":True,
                                  "public_search_verified":True,"public_audit_verified":True,
                                  "invalid_limit_rejected":True,"historical_fixture_unchanged":True,"merged_catalog_verified":True}))
if __name__ == "__main__":
    asyncio.run(check())
