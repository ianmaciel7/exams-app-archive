"""The semantic MCP tool keeps one warm worker process; only the model is faked."""
from concurrent.futures import ThreadPoolExecutor
import importlib.util
import os
from pathlib import Path
import shutil
import sys
import tempfile
import textwrap
import types
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
NATIVE = ROOT / "plugins" / "exams-archive-native" / "scripts"

# Stands in for archive_vectors (sentence-transformers is not installed in CI).
FAKE_VECTORS = """
import os, time
def get_model():
    time.sleep(float(os.environ.get("FAKE_LOAD_SECONDS", "0")))
    print("library noise on stdout")
def search(query, *, repo=None, limit=10):
    if query == "slow":
        time.sleep(30)
    if query == "boom":
        raise ValueError("private detail")
    return {"mode": "dense_multilingual", "query": query, "repo": repo, "pid": os.getpid()}
"""

# Enough of the MCP SDK to import the server without installing it.
STUB_MCP = """
class FastMCP:
    def __init__(self, *a, **k): pass
    def tool(self, *a, **k): return lambda f: f
    def run(self, *a, **k): pass
Image = object
"""


class SemanticWorkerTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        for name, source in {
            "plugin/archive_vectors.py": FAKE_VECTORS,
            "stale/scripts/archive_vectors.py": "raise RuntimeError('stale checkout loaded')",
            "stub/mcp/__init__.py": "",
            "stub/mcp/types.py": "def ToolAnnotations(**k): return k",
            "stub/mcp/server/__init__.py": "",
            "stub/mcp/server/fastmcp.py": STUB_MCP,
        }.items():
            path = root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(textwrap.dedent(source), encoding="utf-8")
        plugin = root / "plugin"
        for name in ("archive_history_mcp.py", "archive_query.py", "archive_recent.py",
                     "archive_recent_public_manifest.json"):
            shutil.copy(NATIVE / name, plugin / name)
        patches = [
            mock.patch.dict(os.environ, {"EXAMS_ARCHIVE_ROOT": str(root / "stale"),
                                         "PYTHONPATH": str(root / "stub")}),
            mock.patch.object(sys, "path", [str(root / "stub"), str(plugin), *sys.path]),
            mock.patch.dict(sys.modules),
        ]
        for patch in patches:
            patch.start()
            self.addCleanup(patch.stop)
        for name in [m for m in sys.modules
                     if m == "mcp" or m.startswith("mcp.") or m.startswith("archive_")]:
            del sys.modules[name]
        spec = importlib.util.spec_from_file_location(
            "history_mcp_under_test", plugin / "archive_history_mcp.py")
        self.server = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.server)
        self.addCleanup(self._stop)

    def _stop(self):
        worker = self.server._worker
        self.server._stop_worker()
        if worker:
            worker["process"].wait(timeout=10)

    def test_queries_reuse_one_worker_and_errors_stay_generic(self):
        first = self.server.archive_semantic_search("sidebar", repo="", limit=5)
        with self.assertRaisesRegex(ValueError, "^Offline semantic search failed"):
            self.server.archive_semantic_search("boom")
        second = self.server.archive_semantic_search("tema escuro ção", repo="exams-app")
        self.assertEqual(first["pid"], second["pid"])
        self.assertNotEqual(first["pid"], os.getpid())
        self.assertEqual(second["query"], "tema escuro ção")
        self.assertEqual(second["repo"], "exams-app")

    def test_slow_warmup_keeps_loading_for_the_retry(self):
        with mock.patch.dict(os.environ, {"FAKE_LOAD_SECONDS": "3"}):
            self.server.BUDGET_SECONDS, self.server.QUERY_RESERVE_SECONDS = 0.2, 0
            with self.assertRaisesRegex(ValueError, "still loading"):
                self.server.archive_semantic_search("sidebar")
        pid = self.server._worker["process"].pid
        self.server.BUDGET_SECONDS = 30
        self.server.archive_semantic_search("sidebar")
        self.assertEqual(pid, self.server._worker["process"].pid)

    def test_concurrent_calls_get_their_own_reply(self):
        queries = [f"query {n}" for n in range(8)]
        with ThreadPoolExecutor(8) as pool:
            replies = list(pool.map(self.server.archive_semantic_search, queries))
        self.assertEqual([r["query"] for r in replies], queries)
        self.assertEqual(len({r["pid"] for r in replies}), 1)

    def test_deadline_stops_the_worker_and_the_next_call_replaces_it(self):
        first = self.server.archive_semantic_search("sidebar")
        process = self.server._worker["process"]
        self.server.BUDGET_SECONDS = 0.5
        with self.assertRaisesRegex(ValueError, "deadline"):
            self.server.archive_semantic_search("slow")
        process.wait(timeout=10)
        self.server.BUDGET_SECONDS = 60
        self.assertNotEqual(first["pid"], self.server.archive_semantic_search("sidebar")["pid"])

    def test_bundled_modules_win_over_a_stale_archive_root(self):
        cli = self.server.cli
        plugin = Path(cli.__file__).parent
        self.assertEqual(cli._find_scripts_dir("archive_history_mcp"), plugin)
        self.assertEqual(cli._find_scripts_dir("archive_vectors"), plugin)


if __name__ == "__main__":
    unittest.main()
