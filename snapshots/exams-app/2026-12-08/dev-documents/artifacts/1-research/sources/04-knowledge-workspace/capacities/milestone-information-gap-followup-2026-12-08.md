# Capacities semantic gap audit — follow-up 2

2026-12-08. Source: installed build 1.74.3, 34355, same ASAR identity as prior research. Exam App baseline dev dd867786db3ca1e23923eb3e941f6f1e4a8aca89. Read-only targeted inspection of executable branches; no proprietary source text, personal data or service details reproduced. No runtime interaction tests in this pass.

## Status against the original 60-question rubric

D=semantically documented within the inspected frontend scope; C=still a candidate (partial findings do not qualify as fully documented); R=needs other evidence or project decision. Prior baseline 15 D / 38 C / 7 R. This pass adds 15 D, for 30 D / 23 C / 7 R. Same denominator, not an implementation progress metric. Candidate status does not guarantee that source will answer all questions. A new agentic workstream is separately recorded below, not silently added to the denominator.

| Milestone | New D | Still C | R | Total D / total |
|---|---|---|---|---|
| v0.2.0 Question Discovery | C01, C04 | C02,C03,C05,C06,C07 | R08 | 2/8 |
| v3.0.0 Object-Based Workspace | C16,C18 | C17 | R19,R20 | 17/20 |
| v3.1.0 Connected Knowledge | none | C01–C07 | R08 | 0/8 |
| v3.2.0 Reading & Research | C02,C03,C04,C05,C06,C07 | C01 | R08 | 6/8 |
| v3.3.0 Knowledge Workspace | C03 | C01,C02,C04,C05,C06,C07 | R08 | 1/8 |
| v5.0.0 AI-Native Workspace | C04,C05,C06,C07 | C01,C02,C03 | R08 | 4/8 |

## Source-derived answers and partial findings

### v3.0.0 — shell
- C16: SpaceHeader in SpaceLayout measures the actual tab rail via resize observation, reserves add-control space and gaps, computes equal widths capped at 200 CSS px and a minimum of 60 CSS px for main tabs; cramped state can move add control outside the rail. When all tabs cannot fit, visible range is a contiguous slice containing the active tab, not an explicit pinned-first allocation. TabListDropdown filters unresolved/error targets, maps stable tab IDs to labels/icons, fuzzy-searches, highlights current item and disables reorder during nonempty search. Reorder maps the visible eligible subset back into original slots, preserving omitted entries. Close affordance depends on closable item count; pinned-tab protection occurs downstream. Sidepanel tab rail has a different computation and supporting entries. This is a benchmark difference from the project allocation policy; preserve project decision.
- C17 partial: SpacesMenu searches, excludes designated space IDs, marks active space by ID, emits select/create/blur, and optionally loads data. Reordering preserves omitted spaces after ordered visible subset. Tablet popover vs phone sheet; creation only in eligible root-space context. Rename and full switch lifecycle not traced; keep C.
- C18: ObjectStudio tracks template keys already installed; prevents duplicate selection and busy submission. Cross-space import constructs dependency closure of related object types and can reuse existing types by template identity or normalized names; reference IDs are remapped and unsupported relationships removed. View and schema configuration are distinct: AddPropertyMenu prevents duplicate singleton kinds, confirms extra content field, and supports relationship properties; QueryDataView resolves view from entry context, last-opened and default settings and writes per-entry/sidepanel selection rather than globally overwriting all views. No need to import cross-space type import into v3.0.0.

### v0.2.0 — discovery
- C01: SearchInput keeps input value, focus state, optional input-vs-change update behavior, clear and focus/select operations. SearchBar emits query updates and previous/next/close/refocus commands; Escape closes and Ctrl/Cmd+F refocuses. This answers the input/command contract, not search engine internals.
- C04: QueryEditor derives eligible sort options from view config, distinguishes property/type keys, excludes already-selected sort definitions, supports no-sort, and gates manual sorting by permissions, a valid host and non-random limits. Limit choices distinguish first N vs random N. Actual ranking and result pagination not established.
- C02 partial: searchSnippetText strips common Markdown structures while preserving highlighted match markers. The ranking/normalization pipeline not traced; search-named bundle contains unrelated utilities. C03 filter composition remains unresolved; FilterSystem bundle contains graphics utilities and cannot be assumed to implement knowledge filters.

### v3.1.0 — graph (all still C)
GraphViewLayout confirms zoom anchoring, fit-to-bounds, finite-value guards and automatic refit suppression after manual viewport adjustment. Density modes switch label display in larger non-object graphs; GraphView uses distinct object/space/result modes and include/exclude object-type menu IDs. Two-finger pinch owns camera; contact map and release cleanup; pinch cancels drag and prevents competing panning. These are partial findings for C02–C07. Edge generation, filtering semantics, simulation update/stabilization, selection/navigation and viewport persistence still need tracing. Do not claim D for the combined questions until complete.

### v3.2.0 — reading
- C02: PDFViewer separates page object from rendering/text layer, tracks render state, failures, canvas resource accounting and lazy retrieval; after repeated page-load errors marks failure. Render cancellation releases task/text-layer resources; document readiness and permissions gate content.
- C03: MediaPDFContentView routes search to active PDF or transcript view, only if searchable. Transcript search uses match index/count, cyclic next/previous and scroll-to-active match, focuses and selects search input when opened, clears query when closed.
- C04: MediaPDFPage initializes from document current page and stored zoom, with page-fit fallback; page input is bounded by document page count. Viewer maintains page/scale/zoom mode and scrolling/zooming state separately. Content view carries page context into transcript view.
- C05: usePdfAnnotations merges note-backed and embedded highlights by stable ID; stores PDF entity ID, page, position/rectangles, quote context, color, source view, creation date and linked notes. Snapshot annotations store file reference plus page/rectangles. Creation/update/delete gated by edit/capability checks. Ordering is by page then text position or geometry; Markdown comment conversion has a plain-text fallback. This documents model/logic, not real-world anchor accuracy.
- C06: transcript preserves scrollTop around redraws including next animation frame, unless explicit page jump is pending. Jump waits for content and maps requested page to section; selection/annotation handling and search match scrolling are distinct. Viewer maintains separate text-layer permission and render lifecycle.
- C07: PDFViewer cancels active page/text render tasks and releases resources; transcript installs event listeners with AbortController signal. Exact retry schedule and all async races not proven, but cancellation/error responsibilities are established.
- C01 partial: mediaReadingPosition supplies normalized fraction/clamping, minimum-change checks and debounced writes (800ms default), explicit flush/cancel with permission guard. Page and zoom initialize from document data; full document-change identity/restore/persist wiring not traced. Keep C01.

### v3.3.0 — editor
- C03: useEditorSelectionChrome selects panel or window chrome depending on selection container, registers prioritized slots for style, width, grid, alignment, interface, text and more; responsive state compacts stats or collapses actions into menus. Selection rail phases shown/leaving/off with cleanup, not a universal toolbar mounted in every editor. Existing responsive chrome architecture reused.
- C05 partial: VersionHistoryPanel contains version timeline selection and restore function checking edit permission and loaded component before applying a snapshot. Undo grouping/redo, concurrent save and conflict behavior are not established. Other editor C points remain.

### v5.0.0 — AI
- C04: follow-scroll helper derives bottom distance; default 12px resume threshold, pauses on intentional upward wheel/touch/keyboard navigation, resumes near bottom or explicit follow, observes content growth, avoids smooth scrolling under reduced motion. Per-message scroll target logic separate.
- C05: chat lifecycle distinguishes submitted/streaming status; stop invalidates pending work/approvals, asks stream to stop, stops local chat, records interrupted outcome and handles incomplete tool outputs. Reconnect/resume state exists. Server guarantee not established.
- C06: AIErrorBox distinguishes budget-exceeded UI from general errors, maps recognized error codes to localized messages, offers docs and retry only if retryable; resets local dismissal when error changes.
- C07: AIMessage renders distinct role-specific message/actions, copy, append-to-object subject to permission and content availability, and query-result embed with result count/open action. Not a recommendation to grant unrestricted tools.
- C01–C03 remain: full conversation hydration/schema, composer submission/queue lifecycle and context selection/deduplication not fully traced.

## New benchmark opportunity — v5.2.0 Agentic Workspace (#240/#241/#242)

Contrary to prior inventory-level assumption, AIChat/AIMessage contain client-side tool call execution and mutation preview. Evidence: per-tool-call ID pending and in-flight tracking; duplicate guard; approval/denial events; validated-input preview with changed properties/blocks; approval checks active assistant turn and existing execution metadata; abort checks before/after execution; results linked to call ID; failure attempts rollback; certain successful operations retain a specific undo function/snapshot; undo failure feedback; explicit turn interruption. Some operations intentionally exclude undo. This is valuable comparative evidence for #240, NOT proof of backend authorization, security, transactionality, all permissions or exactly-once execution. Additional investigation: action schemas, capability gating, confirmation expiry, partial failure, resume and audit event model. Do not copy tool instructions or endpoints. Keep these findings outside the original 60-point denominator until a separate rubric is approved.

## Remaining work

23 candidates in the original rubric, 7 other-evidence points. Priority: finish C17 space lifecycle; search 5 remaining; graph 7; reader 1; editor 6; AI 3. Seven other evidence points unchanged; runtime and project approval remain separate. No approved requirement changed.
