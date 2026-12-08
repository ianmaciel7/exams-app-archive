# Native Open Artifact conformance

Issue #358. Runtime: official @open-artifact/cli 0.17.0 (npm package SHA-512 pinned in CI). Run from the repository root:

    python scripts/open-artifact-conformance.py --vendor <path-to-runtime-0.17.0/vendor>

The script discovers tracked native artifacts, checks their upstream schemas, checks runtime-state hygiene, compares Markdown and native Define table row counts, validates static Page references and JavaScript. It does not establish visual fidelity, owner approval or private-data correctness. Historical source archives are not active editing targets.

## Runtime state and historical preservation

The 13 Foundation board IDs are in boards/board-ids.json under artifacts/1-research. Keep native db/project/doc content and referenced uploads. Ignore local registration, agent and history metadata in active artifacts. The removed tracked files remain recoverable from the exact pre-remediation commit a627799209ab2c4797441f841e3da88371ecb562. Before adopting this change in an existing working checkout, preserve any local runtime metadata and restore ignored copies if Git removes them during checkout. Never overwrite runtime metadata from another machine. A new checkout may require native registration and reconciliation of artifact links; the stable ID registry is not itself a daemon registration.

The retired original research board is preserved as historical evidence. Its original upload references and 1,082 elements are not rewritten. To reconstruct a standalone copy, use the original archive's blob-coverage.csv to copy matching upload bytes from active boards into an isolated copy, or recover the pre-migration Git objects. The native 800-element display limit still applies; use the 13 thematic boards for active work. Do not change or delete archival content to silence a validator.

## Define mirrors

The four Markdown-only Define drafts now have native Docs mirrors created from their existing specifications via the official CLI. The v0.1.0 mirror includes the already documented #332 change request. The v0.4.0 mirror restores the seven empty tables from the corresponding Markdown tables without replacing their existing block IDs. These are format repairs, not approval of new requirements. The Markdown files are unchanged.

## Page runtime

The interactive prototype uses the native Page format, with index.html and local resources. A Page has no standalone type-server schema check in 0.17.0. When registering/updating the private native Page, declare db, assets and user through Artifact publish (see installed Page skill); do not commit .artifact.json, private uploaded blobs, pilot data or user progress. window.claude is the documented alias for window.openArtifact. The synthetic browser harness can verify local behavior without real questions: node artifacts/v0.1.0/11-interactive-prototype/tests/browser-verify.mjs --no-local --evidence-dir <temporary-folder>. Testing an actual native runtime requires a private synthetic test artifact, not the owner's real exam dataset.
