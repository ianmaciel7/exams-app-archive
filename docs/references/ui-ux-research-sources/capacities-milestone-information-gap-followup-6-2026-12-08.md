# Capacities runtime validation — milestone gap audit follow-up 6

2026-12-08. Windows desktop installed build 1.74.3, prior ASAR research. Exams App dev baseline fa6003edd55105695329fefedccd261752c99e7a. Non-destructive foreground UI interaction via Windows pointer input and local window captures, 1936×1048 captured window, dark theme. Existing workspace used only for navigation, no domain data created/edited/deleted. Original Calendar route, open sidebar and minimized window restored; navigation history may include the test visits. Personal screenshot labels are not reproduced or committed.

## Coverage

Previous 52/60 documented, 8 outstanding. This pass establishes two bounded runtime answers: workspace R19 and graph C05 (negative persistence evidence for same-tab navigation). New total 54/60 = 90%, six outstanding. Workspace 19/20, graph 7/8, each of discovery, reading, knowledge and AI 7/8. This is the original research rubric, not codebase completeness or implementation completion. The graph answer is specific to tested route lifecycle, not universal persistence certification. Restart, alternate graph modes and space switching remain supplemental untested cases. Motion/accessibility and graph performance gates remain open.

## Sidebar R19 — runtime observations

| Test | Observed |
|---|---|
| Open-state toggle hover | Button in space header; tooltip localized as overview, keyboard shortcut Ctrl+Shift+Left displayed. |
| Click close | Full left region disappears; no narrow icon rail. Main surface expands, right calendar pane remains. Open/create/search commands move into top navigation row. |
| Closed-state left-edge hover | No temporary sidebar reveal after approximately 1 second at tested left edge in Calendar view. |
| Closed-state toggle hover | Tooltip appears; sidebar remains closed after approximately 1.2 seconds. |
| Click open | Sidebar returns with prior grouping and selected destination; commands return to sidebar. First immediate capture (~53ms capture operation, not frame timestamp) still showed closed layout; later capture after 700ms showed open layout. Actual animation duration/easing not measured. |
| Pinned section header hover | Reveals disclosure chevron, item count, contextual menu and add action; Add section action becomes visible in navigation area. |
| Pointer leaves | Normal resting sidebar restored. |

Important distinction: tested desktop behavior is complete hide/reflow with relocated commands, not collapsed icon rail and not hover-triggered peek. The project may intentionally choose a different sidebar pattern. Preserve approved requirements; do not replace them silently. Hovering other edge positions/devices and keyboard shortcut execution, touch, reduced-motion and focus order were not tested here.

## Graph C05 — runtime observations

Space graph displayed 13 items. Initial zoom UI read 100%. Two clicks on zoom-in produced 150%; navigation to Calendar and back to Graph in the same tab reset zoom to 100%, with initial framing. In a second sequence, pointer drag across blank canvas by approximately 250×120 captured-window pixels visibly translated the graph without changing zoom (100%). Calendar → Graph again returned to initial framing. This confirms the tested graph view does not restore its previous camera on same-tab route re-entry. Combined with prior static evidence of transient camera state and cache containing node/edge positions rather than camera, this is sufficient to document a bounded negative answer; other modes, switching spaces, reload and full application restart were not tested. Thirteen-item sample is not representative performance testing. No node was dragged or mutated.

Project implications: keep independent camera vs layout state; explicitly decide whether to restore zoom/pan per tab or reset on route remount. Add tests for navigate-away/re-entry, reload, restart and switch space; do not assume benchmark resets in every case.

## Outstanding six rubric items

- Discovery: exam-specific taxonomy and selection rules (product decision).
- Workspace: measured motion, focus, keyboard, touch and geometry; desktop hover observations do not close this gate.
- Graph: performance and accessibility with representative graph sizes and input modalities.
- Reading: PDF fidelity, annotation alignment and accessibility on representative PDFs.
- Knowledge: project templates/board scope and functional editing/accessibility validation.
- AI: simulated AI contract and functional acceptance.

Agentic Workspace remains a separate research workstream, outside the original denominator. No approved scope changed; issues remain open. No private screenshots committed.
