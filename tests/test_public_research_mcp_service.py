"""Public research bridge regression; no personal index, server, network or external data."""
import importlib.util
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]

def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / (name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

index = load("research_index")
service = load("research_mcp_service")

class ResearchMcpServiceTests(unittest.TestCase):
    def test_search_and_audit_share_public_fingerprint(self):
        for query, product, ident in [
            ("skills lifecycle","ClickUp","clickup-skills-lifecycle"),
            ("entity-filtering guide","Linear","linear-guide-filtering"),
        ]:
            result = service.search(index, query, "pattern", product, limit=10)
            self.assertTrue(result["ok"])
            self.assertEqual(result["mode"], "public_research_fts5")
            self.assertTrue(any(row["record_id"] == ident for row in result["result"]))
            self.assertTrue(all(row["product"] == product for row in result["result"]))
            self.assertTrue(all(row["catalog_path"].startswith("docs/references/") for row in result["result"]))
        audit = service.audit(index)
        self.assertEqual(audit["catalog_checksum"], result["catalog_checksum"])
        self.assertTrue(audit["record_provenance"]["integrity_passed"])
        self.assertEqual(result["coverage"]["catalog_records"], audit["record_provenance"]["checked"])
    def test_input_fails_before_catalog_load(self):
        with patch.object(index, "load_records", side_effect=AssertionError("must not load")):
            for kwargs in ({"query":""},{"query":"x"*241},{"query":"!"},
                           {"query":"skills","kind":"private"},{"query":"skills","limit":31},
                           {"query":"skills","limit":True},{"query":"skills","product":""}):
                with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                    service.search(index, **kwargs)
    def test_unsafe_catalog_fails_without_reading(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp).resolve()
            (root / "docs/references").mkdir(parents=True)
            outside = root / "secret"
            outside.write_text("synthetic fixture only", encoding="utf-8")
            symlink = root / "docs/references/unsafe.json"
            try:
                symlink.symlink_to(outside)
            except (OSError, NotImplementedError):
                self.skipTest("symlinks not supported")
            with patch.object(index,"ROOT",root), patch.object(service,"_catalog_paths",return_value=["docs/references/unsafe.json"]), patch.object(index,"load_records",side_effect=AssertionError("must not read")):
                with self.assertRaisesRegex(RuntimeError,"Approved public research catalogs unavailable"):
                    service.audit(index)
    def test_missing_catalog_fails_closed(self):
        with tempfile.TemporaryDirectory() as temp, patch.object(index,"ROOT",Path(temp)), patch.object(index,"load_records",side_effect=AssertionError("must not read")):
            with self.assertRaisesRegex(RuntimeError,"Approved public research catalogs unavailable"):
                service.search(index,"skills")
