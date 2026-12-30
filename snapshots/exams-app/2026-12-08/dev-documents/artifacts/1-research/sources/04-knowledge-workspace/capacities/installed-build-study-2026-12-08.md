# Capacities Desktop 1.74.3 — installed-build research (2026-12-08)

## Evidence and boundaries
Source: authorized local Windows installation, Capacities desktop 1.74.3, Electron `resources/app.asar`, build suffix 34355. Package SHA-256: `5fbf1d0ab509263500b961a45093382c9f2c30ebb5b5f349a6080c0a7a558388`. Official product: https://capacities.io/ ; documentation starting point: https://docs.capacities.io/ (links for subsequent review, not fetched during this audit).

The ASAR index enumerated 1,031 entries: 513 JS, 41 CSS, 23 JSON, 5 HTML, 3 source maps, 61 PNG, 57 SVG, 41 WOFF2, 38 WOFF, 24 TTF, 11 GIF, and other resources. A read-only sequential scan read all 582 JS/CSS/JSON/HTML entries (63,635,831 bytes), searching case-insensitive terms; a second pass inspected targeted module/indicator combinations. This is **static inventory and lexical inspection**, not a semantic line-by-line audit, source recovery, runtime test, or license grant. Names and hits can arise from shared bundled dependencies, minification, substring collisions or dead code. Source maps were counted, not reconstructed. No proprietary source, assets, font binaries, user data, credentials, or authenticated endpoints are reproduced. No app changes were made.

## Architecture evidence
- Package manifest: Electron main entry in electron-dist; renderer bundles in dist; declared Vue, Vue Router, Vue I18n, Vite integration, Tailwind CSS Vite integration, Floating UI Vue, VueUse gesture/motion, Vue Draggable Plus, Iconify/Phosphor icons. Dependency declaration does not establish usage in every view.
- Document/media: CodeMirror 6, Markdown tooling, KaTeX, PDF.js, DOMPurify and Readability declared; editor, block list, PDF page/transcript and web-resource reader modules present.
- Data/visualization: SQLite WASM, SQLocal, IndexedDB wrapper, Kysely, Fuse.js, D3/D3-force, Vue Flow, PixiJS, Mermaid declared; query, graph, filter, sync and offline modules present. Do not infer storage schema, persistence behavior, security or server architecture from this list.
- Mobile integrations: Capacitor dependencies and a distinct mobile shell module; mobile native application not inspected.
- AI SDK/Vue, AI chat, message, query builder, budget and error modules; no claims about providers, prompts or private service internals.
- Desktop support: updater, window state, context menu and logging dependencies. No Electron IPC security audit performed.

## Reusable patterns and candidate validation
| Concept / alias | Evidence from installed bundle | Independent design implication and test (proposed, not observed runtime) |
|---|---|---|
| ui.layout.app-shell / adaptive workspace | SpaceLayout JS/CSS, SpaceLayoutMobile JS/CSS; desktop lexical signals include ResizeObserver, pointer events, collapse, sidebar, panel, tab, aria-expanded, focus-visible | Separate desktop/mobile composition; test narrow widths, zoom, RTL, keyboard, touch, no duplicate controls. |
| Panel chrome / contextual toolbar | PanelChrome, Button, Group, Slot, Toolbar, usePanelChrome, usePanelChromeResponsive; responsive module mentions ResizeObserver, resize, animation | Separate content from shared panel controls; overflow by priority, preserve focus and accessible names; verify independent scroll and width changes. |
| Sidebar / progressive disclosure | SpaceLayout mentions hover, pin, collapsed, tooltip, drag, keyboard, sidebar; CSS mentions transition, reduced motion | Specify expanded, collapsed, temporary reveal, pinned, keyboard and touch modes independently; actual state machine, delay, geometry and pin semantics require runtime confirmation. |
| Tabs / navigation history | SpaceLayout, useNavigation, embeddingNavigation, whiteboardNavigation; tab/panel signals | Distinguish global destination, document tab and supporting panel; define tab identity, close, history, restore and focus; test duplicate-open prevention. |
| Responsive resizing / gesture arbitration | SpaceLayout and GraphView mention pointerdown/move/up, ResizeObserver; dragEdgeScroll module | Test drag cancellation, min/max content widths, overflow, keyboard alternative and scroll arbitration; no assumed thresholds. |
| Object-centric information architecture | ObjectStudioModal, AddPropertyMenu, QueryEditor, QueryDataView, FilterSystem, smallCardPropertyMenu | Keep object type, instance, property and view concept separate; test property editing and filter empty states only for applicable scope. |
| Search and command palette | CommandPalette, SearchBar, SearchInput, searchSnippetText, quickCaptureSearch; keydown in palette and reduced-motion in CSS | Separate searchable content and executable commands; test keyboard activation, no-result state, escape and focus return. |
| Document and media workspace | EditorPanel, BlockList, useEditorSelectionChrome, MediaPDFContentView, MediaPDFPage, MediaPDFTranscriptView, usePdfAnnotations, MediaWebResourceReader | Treat selection chrome, contextual editing, reading positions and PDF navigation as separate responsibilities; test text selection, overflow, keyboard and document changes. |
| Graph / calendar / daily notes | GraphView, graphViewLayout, graphThemeColor, CalendarView, dailyNotes | Preserve list alternative for graph, labels and keyboard, avoid assuming all graph gestures; test density and date/time boundaries. |
| AI and offline feedback | AIChat, AIMessage, AIErrorBox, AIBudgetUsageCard, useAiQueryBuilder, OfflineBanner, SyncStatus | Separate response pending/error/cancel, connectivity and sync status; test reconnect, retries, no destructive silent loss. |
| Design foundations and motion | themes, main CSS, SpaceLayout CSS, PanelChrome CSS; reduced-motion, transition, focus-visible, hover terms | Derive original semantic tokens for Exams App; test light/dark, contrast, focus, reduced motion and interruption; do not copy proprietary visual tokens, assets or timing. |
| Import/export and lifecycle | ImportMenu, ExportRendering, quickCapture, VersionHistoryPanel, AppSettings, onboarding, notifications | Catalog capabilities for future research, not requirements. Test recovery, validation and scope when selected. |

## Static evidence counters
Number of scanned files containing terms (not feature counts): sidebar 39; inspector 20; resize 71; drag 89; tooltip 109; hover 120; transition 103; animation 88; reduced-motion 27; aria-label 44; aria-expanded 14; focus-visible 27; keydown 67. Search is substring-based, not semantic parsing.

## Application to Exams App
Prioritize shell navigation, responsive pane chrome, focus/hover alternatives and predictable tabs for the learning workspace; follow the current milestone/issue scope and DESIGN.md. Do not transfer Capacities' full knowledge-management, AI, graph, import, editor or offline architecture into the first milestone merely because it exists. Keep the Exams App React/Next stack; evaluate equivalent primitives by task fit rather than changing frameworks. This study is a reference, not a design approval.

## Follow-up evidence gates
1. Capture actual desktop expanded/collapsed/peek/pinned sidebar, tabs, inspector, responsive resize, menus and keyboard focus; record build and viewport. Test actual transitions with runtime evidence, including interruption and reduced motion.
2. Inspect targeted code semantics locally where useful; do not publish source or reconstruct restricted assets. Compare official docs and existing archive references; resolve contradictory claims with provenance.
3. Verify native board navigation and add a link using Open Artifact native operations if available; do not edit managed element files directly.
4. Record measured findings, accessibility and regression criteria separately. No runtime or backend coverage claimed.

## Shared research record
Canonical cross-project record: https://github.com/ianmaciel7/exams-app-archive/blob/main/docs/references/ui-ux-research-sources/capacities-desktop-1.74.3-study-2026-12-08.md . Related boards: 04 Knowledge Workspace, 06 App Shell Navigation, 07 Components Interaction, 09 Motion Animation and 10 Design Systems. No native board mutation performed.

## Issue crosswalk and targeted static inspection (2026-12-08)

Compared the 114 issue records retrieved from the project (70 open) by title/state/milestone; inspected the relevant shell, object, graph, reading, knowledge and AI contracts. v0.1.0 had only #312 open (Claude native artifact recreation); its design and prototype issues are closed. Do not reopen them or expand the milestone based on this reference alone. Eleven open issues received an additive installed-build evidence section, preserving existing requirements and approval state:

| Issue | Evidence / informational gap addressed |
|---|---|
| [#177](https://github.com/ianmaciel7/exams-app/issues/177) | Current evidence baseline and ownership across the later releases |
| [#178](https://github.com/ianmaciel7/exams-app/issues/178) | Shared panel chrome anatomy and ownership of controls/scroll |
| [#179](https://github.com/ianmaciel7/exams-app/issues/179) | Container measurement, continuous resize, cancellation and restoration |
| [#181](https://github.com/ianmaciel7/exams-app/issues/181) | Independent width/overflow measurement and focus preservation |
| [#182](https://github.com/ianmaciel7/exams-app/issues/182) | Desktop/mobile shell separation, input-state evidence |
| [#184](https://github.com/ianmaciel7/exams-app/issues/184) | Motion evidence vs measured behavior, reduced-motion and interruption tests |
| [#194](https://github.com/ianmaciel7/exams-app/issues/194) | Type/schema, instance, presentation and query responsibility matrix |
| [#195](https://github.com/ianmaciel7/exams-app/issues/195) | Graph layout/render/selection separation and gesture recovery |
| [#216](https://github.com/ianmaciel7/exams-app/issues/216) | Reader, transcript, annotation anchors and reading-position responsibilities |
| [#219](https://github.com/ianmaciel7/exams-app/issues/219) | Block selection, edit chrome, history and import/export boundaries |
| [#235](https://github.com/ianmaciel7/exams-app/issues/235) | Conversation/composer, scroll-follow, response and failure lifecycle |

Existing #180 (tab identity/history) and #183 (UI persistence/accessibility) already cover stable identities, reuse, focus, keyboard, touch, and state recovery; no duplicated requirements added. #312 is unrelated to this benchmark. No new issue was required.

Additional targeted static observations: SpaceLayout JS includes ResizeObserver, getBoundingClientRect, requestAnimationFrame, setPointerCapture, pointercancel, aria-expanded and focus-visible; usePanelChromeResponsive includes ResizeObserver, geometry and animation-frame terms. SpaceLayoutMobile includes aria-selected, scrollIntoView, scrollTop and focus-visible. GraphView includes pointercancel, drag and geometry indicators. MediaPDFTranscriptView includes scrollIntoView, scrollTop, requestAnimationFrame and AbortController. BlockList includes pointercancel, dragstart and AbortController. AIChat includes resize, keyboard, scroll and reduced-motion indicators. CSS duration literals: SpaceLayout 150/220/240/300/420/640/680/2400 ms; PanelChrome 70/220/340/400 ms; mobile SpaceLayout 140 ms; CommandPalette 225 ms. These values are unassigned declaration literals, NOT measured timings or recommendations; no direct source text or assets reproduced.

Board 04 Knowledge & Workspace was updated through native Open Artifact data operations (318 to 320 elements, check 0 problems, no existing elements replaced). Project commit: [b8445e15](https://github.com/ianmaciel7/exams-app/commit/b8445e15). Runtime behavior and visual inspection of the actual Capacities UI remain unverified; do not conflate file evidence with functional validation.

## Live desktop visual comparison with the Exams App (2026-12-08)

A local Capacities 1.74.3 window was temporarily restored, captured at 1936×1048 in dark mode on its Calendar view, and returned to its original minimized state. Observed: distinct desktop menu row; global back/forward, one document tab and add-tab action; grouped left sidebar with create/search, primary destinations, pins, object types, utilities, help and bottom account/settings/theme controls; selected-row background; main reading surface and task-specific calendar supporting pane. The right surface did not visibly contain a generic document-tab bar in this view. This is one visual state; it does not establish interaction semantics, motion, resizing, pinning, accessibility or mobile behavior. Native UI Automation exposed only 13 nodes (native panes/buttons), not the renderer's interactive controls. The screenshot contains local workspace labels and was not copied into either repository.

Exam App dev prototype inspected: `artifacts/v0.1.0/11-interactive-prototype/index.html`, `js/app.js`, `js/state.js`, `css/app.css`, and committed synthetic screenshot `evidence/09-1920x1080-default-open.png`. Source and screenshot last changed at 7f45e375. Observed: two-region focused learning shell, compact brand/toggle, exam list and theme/data footer; breadcrumb topbar; centered question content, metadata, pagination/display settings; no general document tab bar, right inspector, global search, object groups or drag resizing. These omissions are mostly approved release boundaries, not defects. State test `node --test tests/state.test.mjs` passed 28/28 on the local dev checkout; no fresh browser suite executed. The comparison uses different themes and approximate viewports and is not pixel-parity validation.

Informational refinements added to issues #178 (role-specific supporting pane vs document tabs), #182 (observed sidebar grouping), #184 (runtime vs static evidence and visual QA). No new issue or release expansion. Further runtime validation needs an authorized way to inspect renderer interactions or a controlled UI test; no exact timing or behavior claims from screenshots.


## Follow-up: semantic workspace inspection

[Semantic sidebar and workspace logic study](sidebar-workspace-logic-2026-12-08.md) — selected executable state handlers, per-space preferences, pin eligibility and ordering, tab navigation, contextual panes and responsive chrome. Issues #179–#184 were supplemented with the findings. Runtime interaction validation remains separate.
