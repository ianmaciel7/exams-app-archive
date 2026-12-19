"""Synthetic, offline proofs for Notes mirrors and exact HEAD resolution."""

import base64
import json
from contextlib import closing
from io import BytesIO
from pathlib import Path
import sqlite3
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from PIL import Image

NOTES = "notes-app@old-4"
SNAPSHOT = "exams-app-attempt-01"
SHA_A, SHA_B = "a" * 40, "b" * 40


def git(mirror, *args, data=None):
    return subprocess.run(
        ["git", f"--git-dir={mirror}", "-c", "user.name=Fixture",
         "-c", "user.email=fixture@example.invalid", *args],
        input=data, stdout=subprocess.PIPE, check=True).stdout.decode().strip()


class ArchiveTreeTransport(unittest.IsolatedAsyncioTestCase):
    async def test_literal_head_exact_read_image_and_rejected_revisions(self):
        with TemporaryDirectory() as directory:
            home = Path(directory)
            root = home / ".cache/exams-app-archive/bundles"
            mirror = root / f"{NOTES}.git"
            mirror.parent.mkdir(parents=True)
            subprocess.run(["git", "init", "--quiet", "--bare", str(mirror)], check=True)
            text = b"Public offline fixture note.\n"
            stream = BytesIO()
            with Image.new("RGB", (2, 3), "purple") as fixture:
                fixture.save(stream, format="PNG")
            png = stream.getvalue()
            blob = git(mirror, "hash-object", "-w", "--stdin", data=text)
            png_blob = git(mirror, "hash-object", "-w", "--stdin", data=png)
            tree = git(mirror, "mktree", data=(
                f"100644 blob {blob}\tnote.md\n100644 blob {png_blob}\tsample.png\n").encode())
            sha = git(mirror, "commit-tree", tree, "-m", "Synthetic archive fixture")
            git(mirror, "update-ref", "refs/heads/archive-head", sha)
            git(mirror, "symbolic-ref", "HEAD", "refs/heads/archive-head")
            db = home / "fixture.sqlite"
            with closing(sqlite3.connect(db)) as conn:
                conn.executescript(
                    "CREATE TABLE repositories(id INTEGER PRIMARY KEY, name TEXT);"
                    "CREATE TABLE refs(repo_id INTEGER, name TEXT, sha TEXT);"
                    "CREATE TABLE images(repo_id INTEGER, path TEXT, blob TEXT, bytes INTEGER);"
                    "CREATE TABLE attempt_01_provenance(repo_id INTEGER, sha TEXT, path TEXT);"
                    "CREATE TABLE attempt_01_body_fts(body TEXT);"
                )
                conn.executemany("INSERT INTO repositories VALUES(?,?)", [(1, NOTES), (2, SNAPSHOT)])
                conn.execute("INSERT INTO images VALUES(?,?,?,?)", (1, "sample.png", png_blob, len(png)))
                conn.execute("INSERT INTO attempt_01_provenance VALUES(?,?,?)", (2, SHA_A, "a.md"))
                conn.commit()
            # Probe exact aliases plus symlink defense without touching real files.
            redirect = root / "notes-app@old-3.git"
            try:
                redirect.symlink_to(mirror, target_is_directory=True)
            except (NotImplementedError, OSError):
                redirect = None

            server = Path(__file__).with_name("archive_history_mcp.py")
            params = StdioServerParameters(command=sys.executable, args=[str(server)], env={
                "HOME": str(home), "USERPROFILE": str(home), "EXAMS_ARCHIVE_INDEX": str(db),
                "GIT_CONFIG_NOSYSTEM": "1", "PYTHONDONTWRITEBYTECODE": "1",
            })
            async with stdio_client(params) as (reader, writer):
                async with ClientSession(reader, writer) as session:
                    await session.initialize()

                    async def call(name, **arguments):
                        result = await session.call_tool(name, arguments)
                        self.assertFalse(result.isError, result.content)
                        return result

                    async def payload(name, **arguments):
                        result = await call(name, **arguments)
                        return result.structuredContent or json.loads(result.content[0].text)

                    async def rejected(name, label, **arguments):
                        result = await session.call_tool(name, arguments)
                        self.assertTrue(result.isError, result.content)
                        self.assertIn(label, result.content[0].text)

                    head = await payload("archive_tree", repo=NOTES, sha="HEAD", limit=1)
                    exact = await payload("archive_tree", repo=NOTES, sha=sha, limit=1)
                    self.assertEqual(head.pop("head_source"), "git_mirror_HEAD")
                    self.assertEqual(head, exact)
                    self.assertEqual(head["sha"], sha)
                    self.assertEqual(head["paths"], ["note.md"])
                    self.assertEqual(head["next_offset"], 1)
                    record = await payload("archive_read", repo=NOTES, sha=sha, path="note.md")
                    self.assertEqual(record["text"].encode(), text)
                    raster = await call("archive_image", repo=NOTES, path="sample.png", blob=png_blob)
                    self.assertEqual(raster.content[0].mimeType, "image/png")
                    self.assertEqual(base64.b64decode(raster.content[0].data), png)

                    for revision in ("HEAD~1", "HEAD^{commit}", "head", "refs/heads/archive-head", sha[:8]):
                        await rejected("archive_tree", "literal HEAD", repo=NOTES, sha=revision)
                    for alias in ("notes-app@old-12", "notes-app@old-04", "other@old-4", "../notes-app", "a/b"):
                        await rejected("archive_tree", "Invalid archive repository", repo=alias, sha="HEAD")
                    if redirect is not None:
                        await rejected("archive_tree", "must not redirect", repo="notes-app@old-3", sha="HEAD")
                    await rejected("archive_tree", "mirror not restored", repo="notes-app@old-11", sha="HEAD")
                    await rejected("archive_read", "exact commit", repo=NOTES, sha="HEAD", path="note.md")

                    snapshot = await payload("archive_tree", repo=SNAPSHOT, sha="HEAD")
                    self.assertEqual(snapshot["sha"], SHA_A)
                    self.assertEqual(snapshot["head_source"], "single_recovered_snapshot_commit")
                    with closing(sqlite3.connect(db)) as conn:
                        conn.execute("INSERT INTO attempt_01_provenance VALUES(?,?,?)", (2, SHA_B, "b.md"))
                        conn.commit()
                    await rejected("archive_tree", "unavailable or ambiguous", repo=SNAPSHOT, sha="HEAD")
                    with closing(sqlite3.connect(db)) as conn:
                        conn.execute("INSERT INTO refs VALUES(?,?,?)", (2, "HEAD", SHA_B))
                        conn.commit()
                    snapshot = await payload("archive_tree", repo=SNAPSHOT, sha="HEAD")
                    self.assertEqual(snapshot["sha"], SHA_B)
                    self.assertEqual(snapshot["paths"], ["b.md"])
                    self.assertEqual(snapshot["head_source"], "indexed_HEAD")


if __name__ == "__main__":
    unittest.main()
