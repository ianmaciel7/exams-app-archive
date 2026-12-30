# Capacities semantic gap audit — follow-up 3

2026-12-08. Installed desktop build 1.74.3 / 34355, same local ASAR as prior studies. Baseline Exams App dev 318877260a50ab888204b79cf2dde9fea6d7a6c0. Read-only inspection of targeted executable functions. No original source or private service details reproduced; no runtime testing.

## Original 60-point rubric

Prior 30 D / 23 C / 7 R. This pass resolves 8 further bounded frontend questions: 38 D (63.3%), 15 C (25%), 7 R (11.7%). D = documented semantic evidence, C = remaining candidate, R = runtime/other source/project decision. Not implementation progress or full code audit.

| Milestone | New D | Remaining C | R | D/total |
|---|---|---|---|---:|
| v0.2.0 Discovery | C03 | C02,C05,C06,C07 | R08 | 3/8 |
| v3.0.0 Workspace | none | C17 | R19,R20 | 17/20 |
| v3.1.0 Graph | C02,C04,C06,C07 | C01,C03,C05 | R08 | 4/8 |
| v3.2.0 Reading | C01 | none | R08 | 7/8 |
| v3.3.0 Knowledge | C07 | C01,C02,C04,C05,C06 | R08 | 2/8 |
| v5.0.0 AI | C03 | C01,C02 | R08 | 5/8 |

## Confirmed answers

- Discovery C03: ConvolutionFilterEditor represents a recursive filter tree with AND/OR operators per group, insertion/removal, conversion of a leaf into a group, flattening of groups and removal of empty nested groups. UI limits available nesting actions. This establishes filter-definition composition, not the backend/worker evaluator or exam-specific truth table. QueryDataView has a 150ms debounce with 500ms max wait in selected view-search paths; CommandPalette delegates search state to a composition, with explicit initial/result/highlight limits. Stale-request handling, global text ranking, full pagination and lifecycle remain open.
- Graph C02: GraphView passes space ID, mode (space/object/result), root ID or result definition, hop settings and customization to worker calculation. Object identity changes reset hop settings; hop control accepts 1–5. Reloads can queue pending work; obsolete responses are discarded using a generation counter. This documents frontend scope selection, not graph construction internals.
- Graph C04: local object graph initializes missing coordinates around center, builds valid links by resolving endpoints through node IDs, uses force link/charge/collision/centering and alpha cooling, keeps root centered and updates renderer positions on ticks. Larger/result graphs delegate layout to worker with generation guards, preview and reheat paths; renderer updates positions or rebuilds topology as appropriate. Worker internals remain outside this answer.
- Graph C06: node click derives navigation target by ID, treats date nodes as calendar navigation, passes modifier-derived routing and graph origin; focus-node is separate from opening. Tablet touch can show a contextual preview before opening. This does not establish all selection modes or keyboard accessibility.
- Graph C07: drag reheats local force simulation, fixes coordinates during movement, releases non-root nodes on end and returns root to center. Larger graph drag captures positions and requests relayout. Touch pinch arbitrates camera/drag ownership and clears contacts on pointer cancel/release; generation guards prevent obsolete layout updates. No runtime latency or performance claim. C01 actual graph relation construction, C03 worker filtering, C05 persistent viewport restore remain open. Large space graphs have an in-memory cache keyed by space and customization (two-minute expiry for eligible graphs with >500 finite-position nodes); do not equate with persistent viewport state.
- Reading C01: MediaPDFPage initializes per-entity currentPage/zoom, uses mediaReadingPosition helper with edit permission, compares changed page against last committed, saves through entity-scoped mutation, flushes on teardown, cancels queued update when externally changed page is observed. Targeted navigation clamps requested page and consumes request only when entity ID matches. Zoom writes separately via a 500ms leading/trailing scheduling path. All seven code questions now documented; runtime verification remains.
- Knowledge C07: QueryDataView maintains view-specific configuration, separate local drafts, group configuration and saved view changes; ConvolutionFilterEditor composes filter groups and QueryEditor controls eligible sorts and limits. Group reorder switches group sorting to manual in inspected Kanban path and preserves hidden groups. Distinguish query definition from presentation and local edit state. This is not a requirement to expose advanced query UI in early releases.
- AI C03: ChatInput serializes plain-text and ID-based mention segments, anchors suggestions to caret, distinguishes @/optional # triggers, handles mention removal/paste and IME. AIChat parent deduplicates attached context by entity ID, excludes already mentioned entities from separate context chips and suggestions, removes context by ID. Messages can carry attached-context metadata and content segments separately. No claim about server context truncation or privacy guarantees.

## Partial findings not counted

- Workspace C17: create-space modal validates nonempty trimmed name, guards busy submit, supports basic setup/blank/restart onboarding, and delegates creation to store; store chooses initial destination by device/setup. Space list selection/reorder previously documented. Rename and full space switching state restoration still not traced. Do not count resolved.
- Discovery: view-search debounce and count feedback (visible vs total) confirmed, but global stale cancellation, ranking and pagination remain untraced. Search-named bundles can contain unrelated utilities; use call sites rather than filename assumptions.
- Knowledge: dState distinguishes text/block/entity selection, blocked IDs, editing-context IDs and change/redo stacks. EditorPanel delegates copy/cut/duplicate/delete/group/indent/move/format actions to selection controller. Full block tree operations, cross-block editing, actual drag and undo grouping remain untraced. ImportMenu has staged initiation/config/review/import flow with progress and reset; useImport handles failure and offline/resume. ExportRendering builds printable entity view; complete export validation/error lifecycle still untraced. No source files or imported personal data copied.
- AI C01/C02: draft segments are persisted separately when mentions exist; composer handles IME, desktop Enter send vs mobile behavior, send/stop/pause and busy guards, user-message IDs, content and attachment metadata, and retry entry point. Hydration/schema and complete queue behavior remain open.
- Agentic Workspace remains a separate additional candidate workstream from follow-up 2; not counted in this denominator.

## Remaining queue

15 frontend candidates: space lifecycle 1; discovery 4; graph 3; editor 5; AI 2. Seven other-evidence questions unchanged. Read worker handlers for graph/search/filter evaluation and actual selection/mutation controllers next. No approved scope, milestone status or production implementation changed.
