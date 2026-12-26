"""Narrow read-only MCP bridge to approved public research catalogs.

No caller-supplied filesystem path, network access, historical index or arbitrary
SQL. The module and canonical checkout are trusted local configuration.
"""
import hashlib
import json
from pathlib import Path
import sqlite3
from contextlib import closing

KINDS = frozenset({"pattern","source","visual","view","output","flow","contract","availability","creation-option"})

def _check_catalog_path(root, rel):
    path = root / rel
    if not path.is_relative_to(root / "docs/references") or path.resolve(strict=True) != path or not path.is_file():
        raise ValueError("Unsafe or missing approved public catalog")

def _catalog_paths(index):
    paths = {"docs/references/" + rel for _, rel, _, _ in index.CATALOGS}
    paths.update("docs/references/ui-ux-research-sources/" + name
                 for _, name, _, _ in index.SUPPLEMENTAL_CATALOGS)
    paths.update("docs/references/ui-ux-research-sources/" + name
                 for _, name, _ in index.DISCOVERY_CATALOGS)
    paths.add("docs/references/" + index.MOTION_CATALOG)
    paths.add("docs/references/interface-pattern-library/ai-product-knowledge-graph.json")
    return sorted(paths)

def _load_verified(index):
    try:
        root = Path(index.ROOT).resolve(strict=True)
        for path in _catalog_paths(index):
            _check_catalog_path(root, path)
        rows = index.load_records(base=root / "docs/references")
        proof = index.verify_record_provenance(rows, root=root, require_complete=True)
        if not proof.get("integrity_passed") or proof.get("checked") != len(rows):
            raise ValueError("Public research provenance check failed")
        # Deterministic fingerprint of approved catalog bytes, not a historical
        # SQLite checksum or a claim about upstream links.
        snapshot = sorted({(r["catalog_path"], r["catalog_sha256"]) for r in rows})
        digest = hashlib.sha256(json.dumps(snapshot, separators=(",", ":")).encode()).hexdigest()
        return rows, proof, digest
    except (OSError, ValueError, KeyError, TypeError) as exc:
        # Do not leak local filesystem paths or parse excerpts to remote clients.
        raise RuntimeError("Approved public research catalogs unavailable or failed integrity checks") from None

def _bounded(value, maximum=150):
    if not isinstance(value, str) or not value.strip() or len(value) > maximum:
        raise ValueError("Invalid public research query or filter")
    return value.strip()

def search(index, query, kind=None, product=None, availability=None, limit=20):
    query = _bounded(query, 240)
    if not index.query_expr(query):
        raise ValueError("Invalid public research query")
    if kind is not None and kind not in KINDS:
        raise ValueError("Invalid public research kind")
    if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= 30:
        raise ValueError("Public research limit must be 1..30")
    product = _bounded(product) if product is not None else None
    availability = _bounded(availability) if availability is not None else None
    rows, proof, digest = _load_verified(index)
    with closing(sqlite3.connect(":memory:")) as db:
        index.build(db, rows)
        result = index.search(db, query, kind, limit, product=product, availability=availability)
    return {"ok": True, "mode": "public_research_fts5", "scope": "approved public catalogs only",
            "catalog_checksum": digest, "checksum_type": "sha256-catalog-set",
            "coverage": {"catalog_records": len(rows), "provenance_checked": proof["checked"]},
            "result": result}

def audit(index):
    rows, proof, digest = _load_verified(index)
    return {"ok": True, "mode": "public_research_audit", "scope": "approved public catalogs only",
            "catalog_checksum": digest, "checksum_type": "sha256-catalog-set",
            "coverage": index.audit(rows), "record_provenance": proof}
