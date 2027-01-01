"""Synthetic, public-only first-turn discovery and retrieval checks (#180)."""
import hashlib
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import archive_context as ac


def row(name, kind, availability, statement):
    return {"id": f"fixture:{name}", "kind": kind,
            "title": f"Sidebar / Barra lateral: {name}",
            "catalog": "fictional", "catalog_path": "synthetic://catalog",
            "catalog_sha256": "a" * 64,
            "record_sha256": hashlib.sha256(name.encode()).hexdigest(),
            "availability": availability,
            "record": {"definition": statement,
                       "source_path": f"synthetic://{name}"}}


class SidebarFirstQueryEvidenceTests(unittest.TestCase):
    def setUp(self):
        self.records = [
            row("spec-v1", "pattern", "documented", "Fictional old rule; applicability unknown."),
            row("decision-v2", "pattern", "documented", "Fictional later proposal; acceptance unknown."),
            row("prototype", "pattern", "documented", "Fictional prototype, not shipped."),
            row("test", "pattern", "documented", "Fictional test plan, not executed."),
            row("capture", "visual", "unavailable", "Catalog pointer only; pixels unavailable."),
        ]
        self.taxonomy = {"concepts": [{"id": "ui.navigation.sidebar", "en": "Sidebar", "pt": "Barra lateral", "parent": None, "aliases": [], "members": [r["id"] for r in self.records]}]}

    def test_first_discovery_expanded_retrieval_and_version_gap(self):
        for q in ("sidebar", "barra lateral"):
            with self.subTest(query=q):
                first = ac.discover(q, self.records, self.taxonomy)
                self.assertEqual(first["status"], "resolved")
                self.assertNotIn("snippets", first)
                match = first["matches"][0]
                self.assertEqual(match["records"], 5)
                bounded = ac.retrieve(match["id"], q, self.records, self.taxonomy,
                                      revision=first["snapshot"], limit=1)
                self.assertEqual(bounded["available_by_type"], {"pattern": 4, "visual": 1})
                self.assertEqual(len(bounded["snippets"]), 1)
                self.assertEqual(bounded["omitted"], 4)
                expanded = ac.retrieve(match["id"], q, self.records, self.taxonomy,
                                       revision=first["snapshot"], limit=5)
                self.assertEqual(expanded["snapshot"], first["snapshot"])
                self.assertEqual(expanded["status"], "ok")
                self.assertEqual(expanded["omitted"], 0)
                self.assertEqual(expanded["missing_types"], [])
                snippets = {b["snippet"]["id"]: b["snippet"] for b in expanded["snippets"]}
                self.assertEqual(set(snippets), {r["id"] for r in self.records})
                capture = snippets["fixture:capture"]
                self.assertEqual(capture["provenance"]["availability"], "unavailable")
                self.assertEqual(capture["provenance"]["pointer"]["source_path"], "synthetic://capture")
                self.assertIn("applicability unknown", snippets["fixture:spec-v1"]["statements"]["definition"])
                self.assertIn("acceptance unknown", snippets["fixture:decision-v2"]["statements"]["definition"])
                self.assertIn("Catalog statements are not independently verified product behavior.", expanded["limitations"])
                changed = ac.retrieve(match["id"], q, self.records, self.taxonomy, revision="0"*64)
                self.assertEqual(changed["status"], "snapshot-mismatch")
                self.assertEqual(changed["snippets"], [])
                self.assertIn("Requested snapshot not loaded; no fallback to another revision.", changed["limitations"])
                absent = ac.discover("fictional no-match name", self.records, self.taxonomy)
                self.assertEqual(absent["status"], "unresolved")
                self.assertEqual(absent["matches"], [])


if __name__ == "__main__":
    unittest.main()
