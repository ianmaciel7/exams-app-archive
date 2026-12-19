"""Exercise image previews through real stdio with synthetic Git and SQLite fixtures."""

from __future__ import annotations

import asyncio
import base64
import hashlib
from io import BytesIO
import os
from pathlib import Path
from random import Random
import sqlite3
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from PIL import Image as PillowImage

import archive_history_mcp as server


def still(fmt: str) -> bytes:
    output = BytesIO()
    with PillowImage.new("RGB", (12, 8), (40, 80, 120)) as image:
        image.save(output, format=fmt)
    return output.getvalue()


def animated_gif() -> bytes:
    output = BytesIO()
    with PillowImage.new("P", (12, 8)) as first, PillowImage.new("P", (12, 8), 2) as second:
        palette = [0, 0, 0, 255, 0, 0, 0, 155, 0] + [0] * (768 - 9)
        first.putpalette(palette)
        second.putpalette(palette)
        first.putpixel((3, 4), 1)
        first.save(output, format="GIF", save_all=True, append_images=[second],
                   transparency=0, duration=[50, 90], loop=0, disposal=2, optimize=False)
    return output.getvalue()


def put_object(mirror: Path, payload: bytes) -> str:
    return subprocess.run(["git", f"--git-dir={mirror}", "hash-object", "-w", "--stdin"],
                          input=payload, stdout=subprocess.PIPE, check=True).stdout.decode().strip()


class GifPreviewLimits(unittest.TestCase):
    def test_decoded_canvas_limit(self):
        raw = animated_gif()
        with patch.object(server, "MAX_GIF_PIXELS", 95):
            with self.assertRaisesRegex(ValueError, "canvas exceeds"):
                server._gif_first_frame_png(raw)

    def test_generated_png_limit(self):
        raw = animated_gif()
        with patch.object(server, "MAX_IMAGE_BYTES", 12):
            with self.assertRaisesRegex(ValueError, "Generated GIF preview exceeds"):
                server._gif_first_frame_png(raw)


class ArchiveImageTransport(unittest.IsolatedAsyncioTestCase):
    async def test_image_formats_through_stdio(self):
        with TemporaryDirectory() as temp:
            home = Path(temp)
            mirror = home / ".cache/exams-app-archive/bundles/fixture.git"
            mirror.parent.mkdir(parents=True)
            subprocess.run(["git", "init", "--quiet", "--bare", str(mirror)], check=True)
            db = home / "fixture.sqlite"
            originals = {ext: still(fmt) for ext, fmt in
                         (("png", "PNG"), ("jpg", "JPEG"), ("webp", "WEBP"))}
            originals["gif"] = animated_gif()
            args = {}
            with sqlite3.connect(db) as conn:
                conn.executescript(
                    "CREATE TABLE repositories(id INTEGER PRIMARY KEY, name TEXT);"
                    "INSERT INTO repositories VALUES(1,'fixture'),(2,'missing');"
                    "CREATE TABLE images(repo_id INTEGER, path TEXT, blob TEXT, bytes INTEGER);"
                )
                for extension, payload in originals.items():
                    path = f"References/design/fixture.{extension}"
                    blob = put_object(mirror, payload)
                    conn.execute("INSERT INTO images VALUES(?,?,?,?)", (1, path, blob, len(payload)))
                    args[extension] = {"repo": "fixture", "path": path, "blob": blob}
                conn.execute("INSERT INTO images SELECT 2,path,blob,bytes FROM images WHERE path LIKE '%.gif'")
                conn.execute("INSERT INTO images VALUES(?,?,?,?)",
                             (1, "References/design/mismatch.gif",
                              args["gif"]["blob"], len(originals["gif"]) + 1))
                # Valid image metadata with no matching object in this mirror.
                with PillowImage.new("RGB", (2, 2), "purple") as synthetic:
                    stream = BytesIO()
                    synthetic.save(stream, format="PNG")
                    missing = stream.getvalue()
                missing_blob = hashlib.sha1(f"blob {len(missing)}".encode() + bytes([0]) + missing).hexdigest()
                conn.execute("INSERT INTO images VALUES(?,?,?,?)",
                             (1, "missing-blob.png", missing_blob, len(missing)))
                # High-entropy but entirely valid PNG, over the input transport ceiling.
                with PillowImage.frombytes("RGB", (960, 800), Random(33).randbytes(960 * 800 * 3)) as large:
                    stream = BytesIO()
                    large.save(stream, format="PNG")
                    original_large = stream.getvalue()
                self.assertGreater(len(original_large), 2_000_000)
                large_blob = put_object(mirror, original_large)
                conn.execute("INSERT INTO images VALUES(?,?,?,?)",
                             (1, "large.png", large_blob, len(original_large)))

            conn.close()

            # Only scratch data is available to the server. No user index or Git configuration.
            env = {"HOME": str(home), "USERPROFILE": str(home),
                   "EXAMS_ARCHIVE_INDEX": str(db), "GIT_CONFIG_NOSYSTEM": "1",
                   "PYTHONDONTWRITEBYTECODE": "1"}
            if "EXAMS_ARCHIVE_ROOT" in os.environ:
                env["EXAMS_ARCHIVE_ROOT"] = os.environ["EXAMS_ARCHIVE_ROOT"]
            script = Path(__file__).with_name("archive_history_mcp.py")
            settings = StdioServerParameters(command=sys.executable, args=[str(script)], env=env)
            async with stdio_client(settings) as (reader, writer):
                async with ClientSession(reader, writer) as session:
                    await session.initialize()
                    catalog = await session.list_tools()
                    image_tool = next(t for t in catalog.tools if t.name == "archive_image")
                    self.assertTrue(image_tool.annotations.readOnlyHint)
                    for ext, kwargs in args.items():
                        with self.subTest(ext=ext):
                            result = await session.call_tool("archive_image", kwargs)
                            self.assertFalse(result.isError, result.content)
                            self.assertEqual(len(result.content), 1)
                            item = result.content[0]
                            self.assertEqual(item.type, "image")
                            self.assertEqual(item.mimeType, "image/" + {
                                "png": "png", "jpg": "jpeg", "webp": "webp", "gif": "png"}[ext])
                            data = base64.b64decode(item.data, validate=True)
                            if ext != "gif":
                                self.assertEqual(data, originals[ext])
                            else:
                                with PillowImage.open(BytesIO(data)) as preview:
                                    self.assertEqual(preview.size, (12, 8))
                                    self.assertEqual(preview.n_frames, 1)
                                    self.assertEqual(preview.getpixel((3, 4)), (255, 0, 0, 255))
                                    self.assertEqual(preview.getpixel((0, 0))[3], 0)
                                self.assertEqual(subprocess.check_output(
                                    ["git", f"--git-dir={mirror}", "cat-file", "blob", kwargs["blob"]]),
                                    originals["gif"])
                    for override, expected in [
                        ({"repo": "missing"}, "Archive mirror not restored"),
                        ({"path": "References/design/missing.gif"}, "Image is not indexed"),
                        ({"path": "References/design/mismatch.gif"}, "size does not match"),
                        ({"path": "missing-blob.png", "blob": missing_blob}, "blob unavailable"),
                        ({"path": "large.png", "blob": large_blob}, "Original image exceeds"),
                    ]:
                        result = await session.call_tool("archive_image", {**args["gif"], **override})
                        self.assertTrue(result.isError)
                        self.assertIn(expected, result.content[0].text)


if __name__ == "__main__":
    unittest.main()
