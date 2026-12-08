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
