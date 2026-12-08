# Capacities semantic gap audit — follow-up 4

2026-12-08. Installed desktop build 1.74.3 / 34355, same local ASAR identity as preceding studies. Baseline Exams App dev 425c6146f5332efaa57bdc7630e84f7688504873. Read-only inspection of selected renderer, state-controller and locally shipped worker functions, with independent behavioral summaries. No source code, credentials, private service details or user content reproduced. No runtime interaction tests or security audit.

## Original 60-point rubric

Prior 38 D / 15 C / 7 R. This pass documents 9 further bounded questions: 47 D (78.3%), 6 C (10%), 7 R (11.7%). D = documented semantics within inspected scope; C = remaining code candidate; R = other evidence/decision. Same denominator; this is research coverage, not implementation progress, or exhaustive analysis of the application.

| Milestone | New D | Remaining C | R | D/total |
|---|---|---|---|---:|
| v0.2.0 Discovery | C02,C05,C06 | C07 | R08 | 6/8 |
| v3.0.0 Workspace | none | C17 | R19,R20 | 17/20 |
| v3.1.0 Graph | C01,C03 | C05 | R08 | 6/8 |
| v3.2.0 Reading | none | none | R08 | 7/8 |
| v3.3.0 Knowledge | C05,C06 | C01,C02,C04 | R08 | 4/8 |
| v5.0.0 AI | C01,C02 | none | R08 | 7/8 |

## Discovery

- C02 (worker-query-catalog-K8U8vxsN, worker-sql-DI4GbFtd): normalized query limits length, lowercases, removes/replaces unsupported punctuation, normalizes spacing and handles quoted phrases/prefix/start matches. Local SQLite FTS query filters by space, type, entity and field, returns rank and highlighted snippets. Index rows distinguish title, alias, property, block and media text, with anchor metadata. Catalog aggregates matching rows by entity ID, weights fields, amplifies exact/start/partial tiers, discounts repeated highlights, adjusts by type/recency/completed-task status, filters by collection/tags and sorts by tier then score. This is evidence for lexical ranking, not proof of relevance quality or exact implementation of the optional semantic/vector route. Do not transplant the scoring constants into Exams App.
- C05 (storing34355 search composition): independent title, FTS and optional vector searches use request identities, capture the query before await, discard outdated or cleared responses, and rerun if the query changed. Debounce defaults in this inspected path: title 100ms/max 400ms, full-text 300ms or other mode 100ms/max 1000ms, vector 1000ms/max 6000ms; configuration changes invalidate results and refresh initial suggestions. This is logical stale-result rejection, not proof of transport cancellation. Clearing query resets all three result channels.
- C06: command palette specifies capped initial suggestions/results/highlights (20/50/10 in the inspected call site); state controller fills recent suggestions, structures and other eligible results up to configured initial limit with ID dedupe; catalog caps ranked entity results and per-entity snippets after ranking. Data-view count can display visible/total; query limits support first N or random N. This documents limit/count behavior, not a numbered pagination implementation; no numbered page model established for the command palette. Project pagination remains independent.
- C07 partial: empty input, recent suggestions, loading, reset and error handling are present; FTS worker catches failure and returns empty results. Distinguishing failed vs genuinely empty query results throughout every surface and exact lifecycle still needs work. Do not count it resolved.

## Graph

- C01 (worker-app-BZBNtLed, graph calculation handlers): object mode traverses eligible linked entities, backlinks and collection membership from root, with visited set and hop boundary; initial sparse graph may expand depth within guards. Global mode loads space elements in batches and excludes invalid/ineligible entities; result mode restricts candidates to query-result IDs and backlink edges. Node identity ordinarily uses entity ID, but date entities/daily notes can merge into a date node. Directed edges arise from links, backlinks and collections; invalid/missing/self edges skipped and duplicates prevented by source/target. Relationship property labels may be attached. Reciprocal links are recognized; graph output keyed by IDs. Distinguish domain relation, graph projection and simulation state.
- C03: worker filters templates, unsupported/default-system structures, completed tasks subject to setting, and preview-image links; marks hidden-date/type nodes reduced; can suppress edges from high-degree nodes and tag backlink expansion. If hide-indirect-links enabled, reduced nodes and incident edges are removed; other mode keeps selected contextual connections while discarding reduced-to-reduced edges. Result graph limits backlinks to result set. General query worker separately evaluates recursive AND/OR, can optimize type-only conditions, and yields while processing. Exact topology equivalence and accessibility/performance remain runtime questions.
- C05 remains: transient viewport and graph cache already documented; durable per-view zoom/pan restoration not established.

## Knowledge editor

- C05 (storing34355 change/redo stack, dState, VersionHistoryPanel): editor state has distinct change and redo stacks; captures snapshots of affected components and selection, scroll, created IDs and removed type links. Normal new change clears redo (unless an explicit alternate path); history capped at 50 in inspected handler. Undo/redo moves corresponding snapshots between stacks and restores selection/scroll/content, can restore/delete affected entities and type membership, recalculates affected formulas. Version history is separate, guarded by loaded state/edit permission. Snapshot restoration is not a guarantee of distributed conflict-free undo, transactional rollback or recovery after reload; do not copy size limit as a product requirement.
- C06 (ImportMenu, useImport, worker local export): import flow has initiation/analysis, config, review and import phases, step resets, progress clamped to valid range, error recovery and guarded destination. File processing has size/storage checks, staged progress and offline/resume handling. Local export checks browser storage/quota and valid scope, selects eligible loaded objects, generates Markdown/CSV/archive, reserves unique filenames, maps internal/external references, traverses eligible embedded resources, skips certain failed objects and reports progress. An export can be partial; not all failures are surfaced uniformly. Treat partial-success manifest/feedback as Exams App acceptance decision; no guarantee of perfect roundtrip.
- C01/C02/C04 remain: block tree mutations, full cross-block selection/edit semantics and actual drag/drop transaction paths not fully traced. Selection controller and undo restore references are supporting evidence, not sufficient alone.

## AI

- C01 (AIChat hydration/persistence controller): chat stores UI message IDs, roles, parts and metadata separately from transient display; hydration restores persisted message sequence, filters certain transient system messages, reconstructs attached context with deduplication and repairs saved tool-result representations. Hydration is serialized/coalesced, guarded against active stream/reconnect, and reconciles interrupted tool parts. Dehydration avoids writing while hydration runs, preserves execution metadata, rejects unexpected empty overwrite and checks stored message IDs to avoid overwriting a changed stored chat. State updates are throttled. This is an observed client-side conflict guard, not server-side conflict resolution or guarantee of distributed consistency.
- C02 (ChatInput and AIChat send handlers): draft text/segments/context/attachments tracked separately, send guarded by edit/availability and submission state, prepares attachments before sending, creates user message ID and metadata, clears draft on success, restores draft/context or attachment state on certain failures, cleanup in finally. Composer handles desktop Enter and IME and separate mobile behavior, send/stop and retry. Queue/stream behavior distinguishes busy, pending and pause; no claim of provider delivery guarantee or end-to-end exactly-once. All seven bounded code questions for AI Workspace now documented; runtime and project simulated scope remain.

## Workspace — C17 still partial

State controller accepts only known personal space IDs, resolves destination according to space preference and updates location before setting active space and last-opened-space preference; a today destination invokes calendar navigation. Startup resolves configured/default/last space from readable candidates. Create path and reorder were documented previously. Full rename and per-space restored navigation contract remain untraced. Keep C17 open; do not claim Sidebar is 100% complete.

## Remaining six code candidates

1. v3.0.0 C17 — rename and full switching/restoration lifecycle.
2. v0.2.0 C07 — reset/empty/loading/error distinction.
3. v3.1.0 C05 — durable viewport restore.
4. v3.3.0 C01 — block identity/tree mutations.
5. v3.3.0 C02 — cross-block editing/selection.
6. v3.3.0 C04 — block drag/drop cancellation.

Seven other-evidence points unchanged. Agentic Workspace is still a separate research workstream not included in the 60-question denominator. No production implementation or approved scope changed.
