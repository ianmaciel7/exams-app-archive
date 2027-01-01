"""Regression checks for public concept grouping, using no archive data."""
import copy
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import concept_packs as packs
import federated_retrieval as retrieval


def fixture():
    records = [
        {"id": "curated", "kind": "pattern", "title": "Sidebar", "product": "Alpha",
         "record": {"definition": "Navigation panel", "keywords": ["barra lateral"]}},
        {"id": "visual", "kind": "visual", "title": "Sidebar", "product": "Beta",
         "record": {"blob_sha": "f" * 40, "keywords": ["interface"]}},
        {"id": "visual-copy", "kind": "visual", "title": "Sidebar", "product": "Alpha",
         "record": {"blob_sha": "f" * 40, "keywords": ["interface"]}},
        {"id": "unrelated", "kind": "source", "title": "Miscellaneous", "product": "Alpha",
         "record": {"keywords": ["sidebar"]}},
    ]
    taxonomy = {"concepts": [
        {"id": "navigation", "en": "Navigation", "pt": "Navegação", "parent": None,
         "aliases": [], "members": []},
        {"id": "sidebar", "en": "Sidebar", "pt": "Barra lateral", "parent": "navigation",
         "aliases": ["painel"], "members": ["curated"]},
        {"id": "side-panel", "en": "Side panel", "pt": "Painel lateral", "parent": "navigation",
         "aliases": [], "members": []},
    ]}
    return records, taxonomy


def public_read(query, product=None):
    records, taxonomy = fixture()
    return retrieval._search_public_research_and_concepts(
        query, records=records, taxonomy=taxonomy, snapshot_rev="a" * 64, product=product
    )


class PublicConceptOptimizationTests(unittest.TestCase):
    def test_grouping_normalizes_once_per_concept_and_preserves_local_aliases(self):
        records, taxonomy = fixture()
        with patch.object(packs, "labels", wraps=packs.labels) as counted:
            concepts, groups = packs.group_records(records, taxonomy)
        self.assertEqual(counted.call_count, len(concepts))
        self.assertEqual(groups["sidebar"], {"curated": "curated", "visual": "lexical-candidate",
                                               "visual-copy": "lexical-candidate"})
        self.assertEqual(groups["side-panel"], {})
        self.assertEqual(packs.resolve("NAVEGAÇÃO", concepts), ["navigation"])
        self.assertEqual(packs.resolve("painel lateral e sidebar", concepts), ["side-panel", "sidebar"])
        changed = copy.deepcopy(taxonomy)
        changed["concepts"][1]["aliases"].append("zeta unique")
        self.assertEqual(packs.resolve("zeta unique", packs.validate(changed, records)), ["sidebar"])
        self.assertNotIn("sidebar", packs.resolve("zeta unique", concepts))

    def test_public_read_groups_once_and_retains_membership_filter_and_audit(self):
        for query, product, expected in [
            ("sidebar", None, {"curated": "curated", "visual": "lexical-candidate", "visual-copy": "lexical-candidate"}),
            ("barra lateral", "Alpha", {"curated": "curated", "visual-copy": "lexical-candidate"}),
            ("side panel and sidebar", None, {"curated": "curated", "visual": "lexical-candidate", "visual-copy": "lexical-candidate"}),
            ("zeta unique", None, {}),
        ]:
            with self.subTest(query=query, product=product):
                with patch.object(packs, "group_records", wraps=packs.group_records) as counted:
                    hits, audits = public_read(query, product)
                self.assertEqual(counted.call_count, 1)
                grouped = [hit for hit in hits if hit["source_channel"] == "concept_packs"]
                self.assertEqual({hit["id"].rsplit(":", 1)[1]: hit["metadata"]["classification"]
                                  for hit in grouped}, expected)
                self.assertEqual(len(grouped), len(expected))
                self.assertEqual([entry.hits for entry in audits if entry.channel == "concept_packs"], [len(expected)])
                self.assertTrue(all(h["scope"] == "public" for h in hits))
                self.assertEqual([entry.channel for entry in audits], ["concept_packs", "public_research"])


if __name__ == "__main__":
    unittest.main()
