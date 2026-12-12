"""Regression checks for the bundled CLI/MCP transport and legacy parity."""
from pathlib import Path
import ast
import unittest

ROOT = Path(__file__).resolve().parents[1]
NATIVE = ROOT / "plugins" / "exams-archive-native" / "scripts"
LEGACY = ROOT / "plugins" / "exams-archive" / "scripts"

class ArchiveTransportTests(unittest.TestCase):
    def test_cli_copies_match_and_mcp_subcommand_exists(self):
        data = (NATIVE / "archive_query.py").read_bytes()
        self.assertEqual(data, (LEGACY / "archive_query.py").read_bytes())
        self.assertIn(b"session.list_tools()", data)
        self.assertIn(b"session.call_tool(opts.tool, args)", data)
        ast.parse(data)

    def test_git_reads_are_bounded_and_isolated(self):
        data = (NATIVE / "archive_history_mcp.py").read_text(encoding="utf-8")
        tree = ast.parse(data)
        helper = next(x for x in tree.body if isinstance(x, ast.FunctionDef) and x.name == "_archive_git")
        source = ast.get_source_segment(data, helper)
        self.assertIn("stdin=subprocess.DEVNULL", source)
        self.assertIn("timeout=timeout", source)
        self.assertIn('"GIT_NO_LAZY_FETCH": "1"', source)
        for name in ("archive_tree", "archive_read"):
            function = next(x for x in tree.body if isinstance(x, ast.FunctionDef) and x.name == name)
            body = ast.get_source_segment(data, function)
            self.assertIn("_archive_git(", body)
            self.assertNotIn("subprocess.check_output(", body)

if __name__ == "__main__":
    unittest.main()
