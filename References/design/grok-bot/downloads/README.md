# Grok Bot evidence archive (public only)

The [ZIP](grok-bot-design-system.zip) contains 14 own documentation/PNG files, no user data or original third-party media. SHA-256: `72e6317d9fbc3a0eb9e21df2b6ed38b2f62441cd5d529f897255a4b9ecdf67c2`.

For local history MCP, use `scripts/ingest_grok_public_evidence.py` with an existing SQLite DB and the canonical archive `scripts` directory:

```text
python scripts/ingest_grok_public_evidence.py --zip <zip> --canonical-scripts <archive>/scripts --mirror <archive-cache>/bundles/grok-bot-public-evidence-2026-12-19.git --db <history.sqlite>
```

Without `--apply`, it stages and verifies only. Before applying, back up the actual SQLite index locally; never upload or replace the private history index. Applying inserts a new source only; it won't overwrite a different existing mirror or source. A fresh temporary Git commit is built with the exact public blobs, so that Git commit differs from the remote archive evidence branch.

Verify via `archive_search` with `query="grok"`, `repo="grok-bot-public-evidence-2026-12-19"`, and `kind="image"` (the two PNGs) or `kind="file"` (including the ZIP). Use `archive_image(repo,path,blob)` with a result's values for supported raster previews; for a GIF the output is a static PNG first frame, the indexed source remains GIF. Image source and output size limits still apply. The ZIP itself is a file, not an image; use the GitHub link or retrieve its exact Git blob locally.
