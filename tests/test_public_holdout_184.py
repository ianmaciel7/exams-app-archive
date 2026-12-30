"""Fixture and capture-boundary checks only; not a measured holdout retrieval."""
import hashlib
import json
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "tests/evaluation/holdout-184"
sys.path.insert(0, str(ROOT / "scripts"))
from production_retrieval_eval import run, score


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def normalized(query):
    return " ".join(unicodedata.normalize("NFKC", query).casefold().split())


def blob_sha(data):
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()


def test_public_holdout_fixture_is_separate():
    queries = read(FIXTURE / "queries.json")
    labels = read(FIXTURE / "labels.json")
    pins = read(FIXTURE / "provenance.json")
    assert len(queries) == 5
    assert all(set(q) == {"id", "query"} and isinstance(q["query"], str) for q in queries)
    assert set(labels) == set(pins["cases"]) == {q["id"] for q in queries}
    texts = {normalized(q["query"]) for q in queries}
    assert len(texts) == 5
    # Compare only old query text. Do not read old relevance annotations into
    # the capture path; this assertion runs on the fixture/scoring side.
    previous = read(ROOT / "config/gold_set_benchmark.json")["queries"]
    previous += read(ROOT / "tests/evaluation/public-queries.json")
    assert not texts.intersection(normalized(q["query"]) for q in previous)
    assert sum(len(v) for v in labels.values()) == 6
    assert sum(not bool(v) for v in labels.values()) == 1
    for ident, case in pins["cases"].items():
        assert labels[ident] == [f["target_id"] for f in case["required"]]
        assert bool(case["missing_evidence"]) == (not labels[ident])
        for facet in case["required"]:
            assert facet["source_url"].startswith("https://")
            assert facet["criterion"] and facet["evidence_status"]


def test_pinned_catalog_source_target_consistency_when_available():
    pins = read(FIXTURE / "provenance.json")
    catalog = (ROOT / pins["catalog"]["path"]).read_bytes()
    sources = (ROOT / pins["sources"]["path"]).read_bytes()
    # Current source catalogs may evolve. Never treat a newer blob as the
    # pinned baseline; use the provenance revision for actual evaluation.
    if blob_sha(catalog) != pins["catalog"]["git_blob_sha"] or blob_sha(sources) != pins["sources"]["git_blob_sha"]:
        import pytest
        pytest.skip("Catalog revision changed: verify this fixture in its pinned source checkout")
    records = {r["id"]: r for r in json.loads(catalog)["patterns"]}
    registered = {s["id"]: s["url"] for s in json.loads(sources)["sources"]}
    for case in pins["cases"].values():
        for facet in case["required"]:
            prefix = "research:domain-research:"
            assert facet["target_id"].startswith(prefix)
            pattern = records[facet["target_id"][len(prefix):]]
            assert facet["source_id"] in pattern["source_ids"]
            assert registered[facet["source_id"]] == facet["source_url"]
            assert pattern["evidence_status"] == facet["evidence_status"]


def test_capture_runner_receives_only_queries_not_gold_labels():
    queries = read(FIXTURE / "queries.json")
    seen = []
    def retriever(query, **options):
        seen.append((query, options))
        return {"status": "ok", "results": [], "sources_unavailable": []}
    capture = run(queries, retriever)
    assert seen == [(q["query"], {"scope": "public", "limit": 20}) for q in queries]
    # Load labels only after the entire synthetic capture.
    labels = read(FIXTURE / "labels.json")
    scored = score(capture, labels)
    assert scored["mean_recall"] == 0
    assert scored["negative_cases"] == 1
    assert scored["negative_abstention"] == 1
