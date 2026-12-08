# Capacities benchmark — milestone informational gap audit

2026-12-08. Baseline Exams App dev b509731252774e56d49ff9827739a488102040c7; 114 issue records, 70 open, 21 milestones. Installed Capacities Desktop 1.74.3, build 34355. Prior installed-build and semantic sidebar reports are evidence. This is a deliberately bounded, analyst-defined checklist of comparable research questions, not a GitHub completion percentage, a count of all issue requirements, or an exhaustive semantic audit. Each question has equal weight within this checklist. Categories: D = already documented with a sufficiently specific semantic code explanation; C = open candidate for a further semantic read of installed frontend code (not guaranteed answer); R = remaining question requiring runtime evidence, other source, or an Exams App domain/owner decision. Lexical/module-name evidence alone does not qualify as D. Do not translate third-party behavior into approved scope without review.

| Milestone | Related issues | D | C | R | Total |
|---|---|---:|---:|---:|---:|
| v0.2.0 Question Discovery | #198–200 | 0 | 7 | 1 | 8 |
| v3.0.0 Object-Based Workspace | #177–184, #194 | 15 | 3 | 2 | 20 |
| v3.1.0 Connected Knowledge | #195, #214–215, #188 | 0 | 7 | 1 | 8 |
| v3.2.0 Reading & Research | #216, #218, #189 | 0 | 7 | 1 | 8 |
| v3.3.0 Knowledge Workspace | #219–220, #190 | 0 | 7 | 1 | 8 |
| v5.0.0 AI-Native Workspace | #235–236, #192 | 0 | 7 | 1 | 8 |
| TOTAL | | 15 | 38 | 7 | 60 |

Strict semantic coverage 15/60 = 25%; remaining 45/60 = 75%; further frontend-code candidates 38/60 = 63.3 percentage points, or 38/45 = 84.4% of the remaining checklist; other evidence/decisions 7/60 = 11.7%. These are rubric counts, not statistical estimates or promises. A failed investigation can move a candidate from C to R; only evidence moves C to D. Zero D for a milestone means no question in this strict checklist has yet been resolved semantically; it does not imply no research or requirements exist.

## Auditable question register

### v0.2.0 — Question Discovery (8)
C01: query entry and input state (SearchBar/SearchInput/search); C02: text normalization/ranking/snippets (search/searchSnippetText); C03: combination of filter conditions (FilterSystem/QueryEditor); C04: sort handling (QueryDataView); C05: asynchronous search debounce/stale cancellation (SearchInput/search); C06: result count and pagination/limit handling (QueryDataView/search); C07: reset/empty/loading/error lifecycle (SearchBar/FilterSystem). R08: exact exam-specific taxonomy and selection rules are project-owned.

### v3.0.0 — Object-Based Workspace (20)
D01 per-space overview visibility; D02 phone dashboard route and mobile expansion state; D03 sidebar sizing and reset; D04 section disclosure state; D05 object pin eligibility and permission checks; D06 manual/alphabetical ordering guards; D07 external drop source types and eligibility; D08 duplicate/unresolved reference handling; D09 single/multiple section pin menus; D10 calendar/tasks modifier navigation; D11 tab identity, typed targets and history lifecycle; D12 pinned-tab protection; D13 per-tab supporting-pane ownership; D14 drag-triggered right-panel reveal; D15 responsive chrome measurement and hysteresis. C16 exact tab overflow allocation/menu behavior (SpaceLayout/TabOverflowMenu/TabListDropdown); C17 space switcher/create/rename/reorder/selection lifecycle (SpacesMenu/storing/SyncStatus); C18 object type configuration, properties and object view selection (ObjectStudioModal/AddPropertyMenu/QueryDataView). R19 actual left-sidebar hover/peek state and transitions, if present; R20 runtime motion/focus/keyboard/touch measurements and validation of visual geometry. See semantic sidebar-workspace logic study; D points remain static semantics, not runtime certification.

### v3.1.0 — Connected Knowledge (8)
C01 graph node/edge identity and source construction; C02 global/local graph scope; C03 relation and filter resolution; C04 layout/simulation and stabilization; C05 zoom/pan and viewport restoration; C06 selection, focus and opening targets; C07 drag/pointer lifecycle and graph update behavior. Candidate modules GraphView, graphViewLayout, graphThemeColor, storing. R08 actual graph responsiveness, accessibility and performance on representative data.

### v3.2.0 — Reading & Research (8)
C01 document identity and reading-position restoration; C02 page rendering/lifecycle; C03 in-document search and result navigation; C04 page navigation/zoom state; C05 selection and annotation anchor representation; C06 transcript/text-layer interaction; C07 stale task cancellation/error handling. Candidate modules MediaPDFContentView, MediaPDFPage, PDFViewer, MediaPDFTranscriptView, mediaReadingPosition, pdfAnnotations, usePdfAnnotations, MediaSearchOverlay. R08 actual PDF fidelity, annotation alignment and keyboard/touch accessibility on target documents.

### v3.3.0 — Knowledge Workspace (8)
C01 block identity and tree operations; C02 selection and cross-block editing; C03 contextual editor chrome; C04 block drag/drop and cancellation; C05 undo/history/version boundaries; C06 import/export validation and feedback; C07 query/data-view configuration and filtering. Candidate modules BlockList, EditorPanel, useEditorSelectionChrome, VersionHistoryPanel, ImportMenu/useImport, ExportRendering, QueryEditor/QueryDataView/FilterSystem. R08 project-specific templates, board scope, and runtime editing/accessibility acceptance.

### v5.0.0 — AI-Native Workspace (8)
C01 message/conversation state; C02 composer/send lifecycle; C03 context selection/reference UI; C04 scroll-follow and history; C05 cancel/retry/pending behavior; C06 error/budget feedback; C07 rendering of message content and actions. Candidate modules AIChat, AIMessage, AIErrorBox, AIBudgetUsageCard, useAiQueryBuilder. R08 project-owned simulated AI contract and runtime acceptance; private backend/provider behavior is not needed for the prototype.

## Other milestones (15; not scored)

v0.1.0: 45 issues, one open (#312 native artifact recreation); not a Capacities-specific information gap. v0.3.0 Daily Practice, v0.4.0 Assessment, v0.5.0 Agendado, v0.6.0 Learning Analytics, v1.0.0 Integrated Learning: calendar/tasks, filters and shell can supply indirect patterns but question-specific scoring, spaced repetition and learning session rules need educational/product evidence. v2.0.0 External Integration: public API/CLI/MCP interoperability and authorization are independent contracts, not inferable from a distributed frontend. v4.0.0–v4.4.0: reuse object/dashboard UI patterns; official exam/contest schemas, historical scores and projections remain domain-specific. v5.1.0 AI Learning: inherit chat patterns but generated-question/explanation provenance is domain-specific. v5.2.0 Agentic Workspace: no verified comparable agent execution/authorization implementation in the inspected build; do not infer tools/permissions from AI chat or query builder. v5.3.0 Integrated Prototype: cumulative integration and project validation, not a separate benchmark. N/A here means not directly comparable under this checklist, not that these milestones have no gaps.

## Priority and cautions

Finish remaining v3.0.0 candidates first, then v0.2.0 search/filter, v3.1.0 graph, v3.2.0 reader, v3.3.0 editor/query, v5.0.0 AI. Link a precise source locator and independent semantic summary to each resolved question; record implementation recommendations separately. Do not reproduce proprietary code or personal content. Runtime QA and project approval remain separate gates. Spot-check found existing prototype issue path strings using old versions (#218, #220, #236, #241); this is a separate project-governance gap, not counted in this benchmark or changed by this audit. All original issue states preserved.
