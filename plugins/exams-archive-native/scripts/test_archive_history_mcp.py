"""Read-only smoke test against an already prepared local index. Never print private matches."""
import asyncio
import json
import sys
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def main():
    server = Path(__file__).with_name("archive_history_mcp.py")
    async with stdio_client(StdioServerParameters(command=sys.executable, args=[str(server)])) as (r, w):
        async with ClientSession(r, w) as session:
            await session.initialize()
            tools = await session.list_tools()
            assert {tool.name for tool in tools.tools} == {"archive_search", "archive_stats", "archive_images", "archive_recent_record", "archive_recent_status", "archive_context", "archive_graph", "archive_tree", "archive_read", "archive_content_search", "archive_ast", "archive_semantic_search", "archive_image", "research_search", "research_audit"}
            assert all(tool.annotations and tool.annotations.readOnlyHint and not tool.annotations.destructiveHint for tool in tools.tools)
            print(json.dumps({"catalog_count":len(tools.tools),"tools":sorted(tool.name for tool in tools.tools),"transport":"local_stdio_only"}))
            for name, args in [("archive_stats", {}), ("archive_search", {"query": "firebase deploy", "repo": "exams-app-old", "kind": "commit", "limit": 6}), ("archive_images", {"repo": "exams-app-old", "limit": 1})]:
                response = await session.call_tool(name, args)
                assert not response.isError, name
                payload = response.structuredContent or json.loads(response.content[0].text)
                assert payload["ok"] and len(payload["index_checksum"]) == 64
                print(json.dumps({"tool": name, "ok": True, "count": len(payload["results"]), "coverage": payload["coverage"]}))
            for query, product in [("skills lifecycle", "ClickUp"), ("entity-filtering guide", "Linear")]:
                response = await session.call_tool("research_search", {"query":query,"product":product,"kind":"pattern"})
                assert not response.isError
                payload = response.structuredContent or json.loads(response.content[0].text)
                assert payload["ok"] and payload["mode"] == "public_research_fts5"
                assert payload["result"] and all(row["product"] == product for row in payload["result"])
            response = await session.call_tool("research_audit", {})
            assert not response.isError
            payload = response.structuredContent or json.loads(response.content[0].text)
            assert payload["ok"] and payload["record_provenance"]["integrity_passed"]
            print(json.dumps({"tool":"research_audit","ok":True,"catalog_checksum":payload["catalog_checksum"]}))

if __name__ == "__main__":
    asyncio.run(main())
