"""Synthetic acceptance for #181's stable component identity and source occurrence edges.

Only the existing graph API is used. No historical archive, connector, or external data.
"""
import sqlite3
from contextlib import closing
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import evidence_graph as graph


class CanonicalIdentityEvidenceTests(unittest.TestCase):
    def test_bilingual_identity_keeps_two_source_occurrences_and_typed_edges(self):
        with closing(sqlite3.connect(":memory:")) as conn:
            conn.row_factory = sqlite3.Row
            conn.executescript(graph.DB_SCHEMA)
            sources = [
                ("synthetic-alpha", "main", "a" * 40, "ui/sidebar.tsx"),
                ("synthetic-beta", "revision", "b" * 40, "ui/barra-lateral.tsx"),
            ]
            fixture = "export function Sidebar() { return <aside>Navigation</aside>; }"
            expected_files = {f"file:{repo}:{path}" for repo, _, _, path in sources}
            expected_edges = {
                (f"file:{repo}:{path}", "component:sidebar", "CONTAINS", repo, ref, sha)
                for repo, ref, sha, path in sources
            }
            for repo, ref, sha, path in sources:
                graph.ingest_tsx_file(conn, path, fixture, repo=repo, ref=ref, commit_sha=sha)

            def occurrences():
                files = {
                    (row["repo"], row["ref"], row["commit_sha"], row["path"])
                    for row in conn.execute("SELECT * FROM graph_nodes WHERE node_type = 'File'")
                }
                edges = {
                    tuple(row) for row in conn.execute(
                        "SELECT src_id, dst_id, edge_type, repo, ref, commit_sha "
                        "FROM graph_edges WHERE dst_id = 'component:sidebar' AND edge_type = 'CONTAINS'"
                    )
                }
                return files, edges

            self.assertEqual(occurrences(), (set(sources), expected_edges))
            self.assertEqual(
                [r["node_id"] for r in conn.execute("SELECT node_id FROM graph_nodes WHERE node_type = 'Component'")],
                ["component:sidebar"],
            )
            for query in ("sidebar", "barra lateral"):
                result = graph.traverse_evidence_graph(conn, query, hops=1, token_budget=4000)
                bundle = result["evidence_bundle"]
                self.assertEqual({row["node_id"] for row in bundle["component"]}, {"component:sidebar"})
                self.assertEqual({row["node_id"] for row in bundle["files"]}, expected_files)

            # Re-ingesting the same source occurrence preserves the relation IDs, not a duplicate.
            edge_ids = {
                row["edge_id"] for row in conn.execute(
                    "SELECT edge_id FROM graph_edges WHERE dst_id = 'component:sidebar' AND edge_type = 'CONTAINS'"
                )
            }
            self.assertEqual(len(edge_ids), 2)
            repo, ref, sha, path = sources[0]
            graph.ingest_tsx_file(conn, path, fixture, repo=repo, ref=ref, commit_sha=sha)
            self.assertEqual(occurrences(), (set(sources), expected_edges))
            self.assertEqual(edge_ids, {
                row["edge_id"] for row in conn.execute(
                    "SELECT edge_id FROM graph_edges WHERE dst_id = 'component:sidebar' AND edge_type = 'CONTAINS'"
                )
            })


if __name__ == "__main__":
    unittest.main()
