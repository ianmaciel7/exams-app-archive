"""Focused synthetic checks for the existing context-pack accounting stages (#182)."""
from collections import Counter
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import federated_retrieval as fr


def hit(identity, kind, score, path, url=None):
    return {
        "id": identity, "scope": "public", "evidence_type": kind,
        "source_channel": "public_research", "raw_score": score,
        "fused_score": score, "title": identity, "snippet": "Fictional record.",
        "provenance": {"path": path},
        "occurrences": [{"path": path}],
        "metadata": {"source_urls": [url]} if url else {},
    }


class ContextPackEvidenceContractTests(unittest.TestCase):
    def test_occurrences_limit_and_budget_are_distinct(self):
        raw = [
            hit("pointer-A", "source", 6, "catalog-one", "synthetic://manual#rules"),
            hit("pointer-B", "source", 5, "catalog-two", "synthetic://manual#rules"),
            hit("concept-A", "concept", 4, "ontology#a"),
            hit("claim-A-v1", "decision", 3, "rule/v1"),
            hit("claim-A-v2", "decision", 2, "rule/v2"),
            hit("test-A", "test", 1, "tests#a"),
        ]
        unique, duplicates = fr._deduplicate_blobs_preserving_occurrences(raw)
        self.assertEqual((len(raw), len(unique), duplicates), (6, 5, 1))
        pointer = next(x for x in unique if x["id"] == "pointer-A")
        self.assertEqual([o["path"] for o in pointer["occurrences"]], ["catalog-one", "catalog-two"])
        self.assertEqual(len(raw[0]["occurrences"]), 1)
        self.assertEqual(Counter(x["evidence_type"] for x in unique), {"source": 1, "concept": 1, "decision": 2, "test": 1})

        selected = fr._interleave_by_evidence_type(unique, limit=4)
        self.assertEqual([x["id"] for x in selected], ["pointer-A", "concept-A", "claim-A-v1", "test-A"])
        self.assertEqual({x["id"] for x in unique} - {x["id"] for x in selected}, {"claim-A-v2"})
        envelope = {"status": "synthetic"}
        tokens = fr.estimate_tokens(envelope) + sum(fr.estimate_tokens(x) for x in selected[:3])
        returned, omitted, ledger = fr._enforce_budget(selected, envelope_base=envelope, budget_tokens=tokens, max_bytes=None)
        self.assertEqual([x["id"] for x in returned], ["pointer-A", "concept-A", "claim-A-v1"])
        self.assertEqual([(x["id"], x["reason"]) for x in omitted], [("test-A", "budget_tokens_exceeded")])
        self.assertEqual(returned[0]["occurrences"], pointer["occurrences"])
        self.assertEqual(ledger["total_tokens"], tokens)
        self.assertEqual(ledger["remaining_tokens"], 0)

    def test_byte_budget_is_separate_from_token_budget(self):
        item = hit("test-A", "test", 1, "tests#a")
        envelope = {"status": "synthetic"}
        cap = fr.utf8_bytes(envelope) + fr.utf8_bytes(item) - 1
        returned, omitted, ledger = fr._enforce_budget([item], envelope_base=envelope, budget_tokens=10000, max_bytes=cap)
        self.assertEqual(returned, [])
        self.assertEqual([(x["id"], x["reason"]) for x in omitted], [("test-A", "max_bytes_exceeded")])
        self.assertEqual(ledger["total_bytes"], fr.utf8_bytes(envelope))


if __name__ == "__main__":
    unittest.main()
