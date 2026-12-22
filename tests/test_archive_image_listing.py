#!/usr/bin/env python3
"""Black-box tests of image pagination and private captions (synthetic data, stdlib only)."""
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "plugins/exams-archive-native/scripts/archive_query.py"


class ImageListingTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.dir = Path(self.temp.name)
        self.db = self.dir / "tiny.sqlite"
        conn = sqlite3.connect(self.db)
        conn.executescript("""
          CREATE TABLE repositories(id INTEGER PRIMARY KEY,name TEXT);
          CREATE TABLE images(repo_id INTEGER,path TEXT,blob TEXT,commit_sha TEXT,kind TEXT,bytes INTEGER);
          INSERT INTO repositories VALUES(1,'sample');
        """)
        # Equal sizes on purpose: ordering must still be total across pages.
        conn.executemany("INSERT INTO images VALUES(1,?,?,?,'branch-head',10)",
                         [(f"img/{n}.png", f"{n:040x}", "a" * 40) for n in range(7)])
        conn.commit()
        conn.close()
        self.captions = self.dir / "captions.json"

    def cmd(self, *args):
        env = {**os.environ, "EXAMS_ARCHIVE_CAPTIONS": str(self.captions), "PYTHONUTF8": "1"}
        p = subprocess.run([sys.executable, str(CLI), "--db", str(self.db), *args],
                           text=True, encoding="utf-8", capture_output=True, env=env)
        return p, json.loads(p.stdout) if p.returncode == 0 else None

    def add_caption(self):
        source = self.dir / "source.json"
        source.write_text(json.dumps([{"id": "blob:" + f"{3:040x}", "repo": "sample",
                                       "description": "Gráfico em tema escuro",
                                       "keywords": ["grafo"]}]), encoding="utf-8")
        return self.cmd("captions-import", str(source))

    def test_default_call_still_returns_a_list(self):
        p, rows = self.cmd("images")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(len(rows), 7)
        self.assertNotIn("caption", rows[0])

    def test_pages_cover_every_row_once(self):
        paths, offset = [], 0
        while offset is not None:
            p, page = self.cmd("images", "--limit", "3", "--offset", str(offset), "--with-total")
            self.assertEqual(p.returncode, 0, p.stderr)
            self.assertEqual(page["total"], 7)
            paths += [r["path"] for r in page["rows"]]
            offset = page["next_offset"]
        self.assertEqual(paths, [f"img/{n}.png" for n in range(7)])

    def test_offset_past_the_end(self):
        _, page = self.cmd("images", "--offset", "99", "--with-total")
        self.assertEqual((page["rows"], page["next_offset"]), ([], None))

    def test_imported_caption_is_attached_and_searchable(self):
        p, result = self.add_caption()
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(result["records"], 1)
        _, page = self.cmd("images", "--caption", "GRAFO escuro", "--with-total")
        self.assertEqual(page["total"], 1)
        self.assertEqual(page["rows"][0]["path"], "img/3.png")
        self.assertEqual(page["rows"][0]["caption"]["keywords"], ["grafo"])
        _, rows = self.cmd("images", "--caption", "inexistente")
        self.assertEqual(rows, [])

    def test_import_refuses_git_checkout(self):
        (self.dir / ".git").mkdir()
        p, _ = self.add_caption()
        self.assertNotEqual(p.returncode, 0)
        self.assertFalse(self.captions.exists())


if __name__ == "__main__":
    unittest.main()
