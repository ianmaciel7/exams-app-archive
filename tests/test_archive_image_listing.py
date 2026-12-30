#!/usr/bin/env python3
"""Image metadata pagination tests using synthetic SQLite fixtures only."""
import contextlib
import importlib.util
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "plugins/exams-archive-native/scripts/archive_query.py"
spec = importlib.util.spec_from_file_location("image_listing_fixture_cli", CLI)
cli = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cli)
KEYS = {"repository", "kind", "sha", "path", "summary", "blob", "bytes", "deleted"}


def create_fixture(conn):
    conn.row_factory = sqlite3.Row
    conn.executescript("""
        CREATE TABLE repositories(id INTEGER PRIMARY KEY, name TEXT UNIQUE NOT NULL);
        CREATE TABLE images(repo_id INTEGER NOT NULL, path TEXT NOT NULL, blob TEXT NOT NULL,
            commit_sha TEXT NOT NULL, kind TEXT NOT NULL, bytes INTEGER NOT NULL,
            PRIMARY KEY(repo_id,path,blob,kind));
        INSERT INTO repositories VALUES(1,'fixture-a'),(2,'fixture-b');
    """)
    conn.executemany("INSERT INTO images VALUES(?,?,?,?,?,?)", [
        (1, "img/x.png", "a"*40, "c"*40, "branch-head", 10),
        (1, "img/x.png", "a"*40, "c"*40, "deleted", 10),
        (2, "img/x.png", "a"*40, "c"*40, "branch-head", 10),
        (1, "img/y.png", "b"*40, "c"*40, "branch-head", 10),
    ])
    conn.commit()


class SyntheticMetadataTests(unittest.TestCase):
    def test_page_occurrences_order_default_keys_and_filter(self):
        with contextlib.closing(sqlite3.connect(":memory:")) as db:
            create_fixture(db)
            expected = cli.list_images(db, None, False, 100)
            first = cli.image_listing(db, None, False, 2, 0)
            second = cli.image_listing(db, None, False, 2, first["next_offset"])
            self.assertEqual((first["total"], second["total"], second["next_offset"]), (4, 4, None))
            self.assertEqual(first["rows"] + second["rows"], expected)
            self.assertEqual([(r["repository"], r["path"], r["summary"]) for r in expected],
                             [("fixture-a", "img/x.png", "branch-head"),
                              ("fixture-a", "img/x.png", "deleted"),
                              ("fixture-a", "img/y.png", "branch-head"),
                              ("fixture-b", "img/x.png", "branch-head")])
            self.assertTrue(all(set(row) == KEYS for row in expected))
            self.assertEqual(len({r["blob"] for r in expected}), 2)
            self.assertEqual(cli.image_listing(db, "fixture-a", True, 2)["total"], 1)
            self.assertEqual(cli.image_listing(db, "fixture-a", True, 2)["rows"][0]["deleted"], 1)
            self.assertEqual(cli.image_listing(db, "missing", False, 2)["total"], 0)
            self.assertEqual(cli.image_listing(db, None, False, 2, 99)["rows"], [])
            self.assertIsNone(cli.image_listing(db, None, False, 2, 99)["next_offset"])
            self.assertFalse(db.in_transaction)

    def test_offset_and_limit_bounds(self):
        with contextlib.closing(sqlite3.connect(":memory:")) as db:
            create_fixture(db)
            for offset in (-1, 2**63, True):
                with self.subTest(offset=offset), self.assertRaises(ValueError):
                    cli.image_listing(db, None, False, 2, offset)
                with self.assertRaises(ValueError):
                    cli.list_images(db, None, False, 2, offset)
            for limit in (0, 101, True):
                with self.subTest(limit=limit), self.assertRaises(ValueError):
                    cli.image_listing(db, None, False, limit)
            self.assertFalse(db.in_transaction)


class FileFixtureTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "fixture.sqlite"
        with contextlib.closing(sqlite3.connect(self.path)) as db:
            create_fixture(db)

    def cmd(self, *args):
        proc = subprocess.run([sys.executable, str(CLI), "--db", str(self.path), *args],
                              text=True, encoding="utf-8", capture_output=True)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        return json.loads(proc.stdout)

    def test_cli_legacy_metadata_list_and_page(self):
        rows = self.cmd("images")
        self.assertEqual(len(rows), 4)
        self.assertTrue(all(set(row) == KEYS for row in rows))
        page = self.cmd("images", "--limit", "2", "--offset", "2", "--with-total")
        self.assertEqual((page["total"], page["offset"], page["next_offset"]), (4, 2, None))
        self.assertEqual(page["rows"], rows[2:])

    def test_count_and_rows_share_read_snapshot(self):
        # A second connection commits a new synthetic occurrence after COUNT
        # but before LIST. WAL allows this without changing the reader snapshot.
        with contextlib.closing(sqlite3.connect(self.path)) as writer:
            self.assertEqual(writer.execute("PRAGMA journal_mode=WAL").fetchone()[0], "wal")
            with contextlib.closing(cli.read_db(self.path)) as reader:
                list_images = cli.list_images
                def change_then_list(*args):
                    writer.execute("INSERT INTO images VALUES(1,'img/new.png',?,?,'branch-head',20)",
                                   ("d"*40, "e"*40))
                    writer.commit()
                    return list_images(*args)
                with mock.patch.object(cli, "list_images", side_effect=change_then_list):
                    page = cli.image_listing(reader, None, False, 100)
                self.assertEqual(page["total"], 4)
                self.assertEqual(len(page["rows"]), 4)
                self.assertFalse(any(row["path"] == "img/new.png" for row in page["rows"]))
                self.assertFalse(reader.in_transaction)
                next_page = cli.image_listing(reader, None, False, 100)
                self.assertEqual(next_page["total"], 5)
                self.assertEqual(len(next_page["rows"]), 5)


if __name__ == "__main__":
    unittest.main()
