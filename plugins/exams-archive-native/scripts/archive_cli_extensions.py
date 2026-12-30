"""Shared command routing for the packaged CLI; use the MCP's existing implementations."""
from __future__ import annotations

import argparse
import json
import sqlite3

RECORD_KINDS = (
    "issue", "pull_request", "timeline", "project", "project_items", "project_fields",
    "public_project", "issue_field_definitions", "issue_field_values", "local_commits",
    "local_refs", "ci_runs", "snapshot_manifest", "recovery_gaps",
)
RESEARCH_KINDS = ("pattern", "source", "visual", "view", "output", "flow", "contract", "availability")


def add_commands(sub):
    p = sub.add_parser("recent", help="Pinned December snapshot and verified release records")
    s = p.add_subparsers(dest="operation", required=True)
    s.add_parser("status")
    r = s.add_parser("record")
    r.add_argument("kind", choices=RECORD_KINDS)
    r.add_argument("--number", type=int)
    r.add_argument("--offset", type=int, default=0)
    r.add_argument("--limit", type=int, default=12000)
    p = sub.add_parser("research", help="Public research catalog (canonical checkout)")
    s = p.add_subparsers(dest="operation", required=True)
    r = s.add_parser("search")
    r.add_argument("query")
    r.add_argument("--kind", choices=RESEARCH_KINDS)
    r.add_argument("--product")
    r.add_argument("--availability")
    r.add_argument("--limit", type=int, default=20)
    s.add_parser("audit")
    p = sub.add_parser("concept", help="Resolve and retrieve pinned public concept context")
    s = p.add_subparsers(dest="operation", required=True)
    r = s.add_parser("resolve")
    r.add_argument("query")
    r = s.add_parser("context")
    r.add_argument("concept_id")
    r.add_argument("query")
    r.add_argument("--snapshot", required=True)
    r.add_argument("--product")
    r.add_argument("--limit", type=int, default=12)
    r.add_argument("--max-bytes", type=int, default=12000)


def checked(value):
    value = value.strip()
    if not value or len(value) > 500 or value.startswith("-"):
        raise ValueError("Expected a nonempty query, at most 500 characters")
    return value


def dispatch(args, load_core):
    if args.command == "recent":
        import archive_recent
        if args.operation == "status":
            return archive_recent.status()
        return archive_recent.record(args.kind, args.number, args.offset, args.limit)

    research = load_core("research_index")
    records = research.load_records()
    if args.command == "research":
        if args.operation == "audit":
            result = research.audit(records)
            result["record_provenance"] = research.verify_record_provenance(records, require_complete=True)
            return result
        with sqlite3.connect(":memory:") as db:
            research.build(db, records)
            return research.search(db, checked(args.query), args.kind,
                                   max(1, min(args.limit, 50)), product=args.product,
                                   availability=args.availability)
    if args.command == "concept":
        context = load_core("archive_context")
        taxonomy = load_core("concept_packs").load_taxonomy()
        if args.operation == "resolve":
            return context.discover(checked(args.query), records, taxonomy)
        return context.retrieve(checked(args.concept_id), checked(args.query), records, taxonomy,
                                revision=checked(args.snapshot), product=args.product,
                                limit=args.limit, max_bytes=args.max_bytes)
    raise ValueError("Unsupported CLI command")


def main(argv, load_core):
    parser = argparse.ArgumentParser(prog="archive_query.py")
    add_commands(parser.add_subparsers(dest="command", required=True))
    result = dispatch(parser.parse_args(argv), load_core)
    print(json.dumps(result, ensure_ascii=False, indent=2))
