---
name: archive-cli
description: Use when the Exams Archive CLI is requested, MCP is unavailable, or an authorized independent executor can query historical records, public research, concepts, graphs, or component screenshots without the owner's Windows PC.
---

# Exams Archive CLI

Use the canonical repository checkout at a known revision, not an invented installation command. The entry point is `python plugins/exams-archive-native/scripts/archive_query.py` (run from the repository root). Python 3.12 recommended; the core historical queries use stdlib. Check `--help` and the required runtime/data for each command. Do not require the owner's computer or a persistent server for public reads. Do not claim the browser chat can run a CLI if an executor is unavailable.

## Routing and progressive disclosure

1. Use `mcp-first` to discover actual MCP availability, unless the user explicitly requests CLI. On unavailable MCP, report the blocker and use this skill with an authorized executor. If no executor, use connected GitHub for the same pinned public evidence and label the transport.
2. Historical index: load `archive-search` / `archive-research` for search, images, exact recovery and provenance. `sync` downloads the legacy release index via authenticated gh; distinguish its November 23 coverage from December snapshots. Never publish queries, indexes, credentials or private assets.
3. December snapshot: `recent status`; `recent record issue --number 362`; other record kinds from `recent record --help`. Page with next_offset. No legacy SQLite required; public-only fixed HTTPS fallback is built in. Cite revision, SHA and coverage.
4. Graph/context: `graph ENTITY`, `context QUERY`, `ast PATH`; use archive-research and relevant source references, canonical core scripts and actual prebuilt indexes. Never treat absent indexes as no results.
5. UI fidelity: load `ui-fidelity`, `visual-evidence-discovery` and/or `component-explorer` only as needed. `images` returns metadata, not image bytes. Recover original bytes by verified source SHA/path or export reviewed captures via `components export ID --output FILE`. For QConcursos inspect actual screenshots and question states before changing a preview; separate historical evidence from fixture, design inference and current live UI.
6. Motion: load `ui-motion` for source, triggers, timings, reduced-motion and evidence boundaries.
7. Public research: `research search QUERY --kind visual`, `research audit`, `concept resolve QUERY`, then `concept context ID QUERY --snapshot SNAPSHOT`. These use canonical core scripts and public catalogs, not private history. Load `shared-ux-knowledge` only for relevant cross-plugin work.
8. Other MCP tools: `mcp list` shows the historical server's actual tools and schemas and `mcp call TOOL --args JSON` invokes one (needs MCP SDK 1.x). `content search QUERY` and `vectors search QUERY` query the local lexical and dense indexes directly. The core-server research and concept tools are the commands in item 7.

Use `components --help`, `search --help`, and the nested help for exact arguments. Component render/capture require reviewed source, dependencies and Playwright; no arbitrary historical execution. Do not duplicate the specialized skill bodies here.

## Verification

Keep stdout JSON and source-specific contracts, distinguish MCP responses from CLI responses. The historical index needs its actual snapshot identity and exact SHA/path for recovered bytes; recent records carry source hashes; public concepts use a resolved snapshot. Read and inspect actual PNGs before claiming visual fidelity. Report unavailable sources, inaccessible private bundles, stale index or missing execution environment explicitly. Do not publish private historical queries to public Actions. No auto-sync of installed clients is implied by a GitHub commit.
