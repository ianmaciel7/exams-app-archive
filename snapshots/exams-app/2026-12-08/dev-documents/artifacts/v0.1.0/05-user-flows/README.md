# 05 User Flows — Learning Workspace v0.1.0

> **Current revision: v0.1.0-workspace-2026-12-08 — reconciled for #360/#361/#362 (owner review pending).** Historical flows approval below is preserved. Current flows add Home resume, Pin/Unpin + custom section CRUD/reorder/Undo, Settings entry & Back return preserving exam/scroll/answers, Profile/Shortcuts/Help modal dismissal, basic tab close/restore, and Focus Mode Escape exit. Native board checked (`0` findings) and captured in `12-validation/evidence/v0.1.0-workspace-2026-12-08/stages/05-flows-native.png`.

Status: **approved for v0.1.0** on 2026-12-08; see the [approval ledger](../12-validation/README.md#stage-approval-ledger--v010-309) and its limitations.

Native whiteboard: [./board](board) (flowcharts F1-F8, error and edge matrix, FR coverage). Static capture: [board-snapshot.png](evidence/board-snapshot.png). This file is the text companion of the board.

Sources: [Define 0.3](../02-define/spec.md), [approved ideation direction](../03-ideation/README.md), issue #171 and its dated owner decisions. Information architecture [#170](https://github.com/ianmaciel7/exams-app/issues/170) is also recorded as approved in the ledger. Scope: view, answer, correction and feedback, navigate. No new features.

Actor: the owner studying alone. System: the read-only fixture and the in-session state.

## F1 Open the workspace and choose an exam
1. Entry: the app opens a new session with the sidebar open (FR-11).
2. The system reads the preloaded fixture and lists exams with contest, year, role/specialization and actual available count (FR-01).
3. Decision: DATAPREV available? Select it initially. Otherwise select PPSA if available. Otherwise show an explanatory empty state (D-03).
4. The owner keeps that exam or picks another.
5. End: exam header followed directly by its first two questions (FR-02, FR-09).
- Alternative: an invalid or unsupported fixture version is rejected explicitly and valid previous state is kept (FR-15).
- Alternative: a real load failure shows error and retry. Loading, error and retry appear only when data work really happens (FR-13).
- Exam entries support normal, hover, focus, pressed, active and long labels; no essential action needs hover (FR-12).

## F2 Read a question
1. The owner reads number, stable ID, available source and classification, then stimulus, statement, media and options in source order (FR-03, BR-05).
- Alternative: an invalid or malformed item is flagged, never silently dropped (BR-06).
- Alternative: missing metadata is shown as unknown or omitted with an explanation (FR-03).
- Alternative: an unsupported format keeps readable source content with an unsupported notice and no correction (FR-14).
- Alternative: missing media is marked; other questions stay usable (FR-13).

## F3 Select, eliminate and restore options
1. Selecting an available option makes a draft; no correction (FR-04).
2. Selecting another option replaces it; selecting the same one keeps it (BR-02).
3. Eliminating an option (scissors) blocks its selection; if it was selected, the selection is cleared (FR-05).
4. Restoring an option makes it available again without selecting it.
- Keyboard and touch reach the same actions (FR-12).

## F4 Answer and correction
1. Decision: valid selection?
   - No: no submission; accessible guidance (FR-06).
   - Yes: submit once, keeping the chosen option and question revision; duplicate submission is blocked.
2. Result: correct or incorrect (verified key), annulled (with source status), or ungraded (missing, withdrawn or ambiguous key) (FR-07, BR-04).
3. Show key provenance and revision. Show an explanation only when it exists, with its origin. PPSA feedback is labeled matrix-derived (D-04).
4. The question becomes read-only until Retry (FR-08).

## F5 Retry
1. The owner presses Retry on a submitted question, including an ungraded or annulled one (D-04).
2. The system clears that question's response and eliminations only (FR-08).
3. Focus returns to a useful control (AC-08).
4. End: unanswered, editable.

## F6 Navigate pages
1. The owner uses previous, next or a page number within bounds (FR-09).
2. At the first or last page the unavailable direction is disabled. Two complete questions per page, in source order.
3. Responses, eliminations and submissions persist (BR-07).

## F7 Switch exam and return
1. The owner selects another exam in the sidebar; header, breadcrumb, list and count update together (AC-02).
2. An exam already visited in this session restores page, draft or submission, eliminations and reading context by stable IDs; otherwise it shows its first page (FR-10).
3. Selecting an exam does not close the sidebar (BR-08).

## F8 Sidebar open, close and resize
1. Open by default on every viewport. Dock when space allows, overlay drawer otherwise (FR-11).
2. Close: the toggle at the end of the sidebar header; on the drawer also backdrop or Escape.
3. Closed: no track, rail, divider or gap. One reopen toggle sits at the start of the workspace top bar. Focus returns to the proper control.
4. Selection, scroll and state are preserved. Resize, orientation, exam, page and theme changes do not close it or reset state (BR-08).
5. No right panel, and no sidebar toggle in page or question headers.

## Error and edge matrix

| Situation | Result | Ref |
| --- | --- | --- |
| No exam data available | Explanatory empty state | FR-12, D-03 |
| Real load fails | Error with retry; no invented progress | FR-13 |
| Invalid or unknown fixture version | Rejected explicitly; valid state kept | FR-15 |
| Missing metadata | Unknown, or omitted with explanation | FR-03 |
| Missing media or malformed item | Flagged; other questions usable | FR-13, BR-06 |
| Unsupported format | Readable source; no false correction | FR-14 |
| Select the selected option again | Stays selected | BR-02 |
| Select an eliminated option | Blocked | FR-05 |
| Eliminate the selected option | Selection cleared | FR-05 |
| Restore an eliminated option | Enabled; not auto-selected | FR-05 |
| Answer without a valid selection | No submission; accessible guidance | FR-06 |
| Repeated Answer | No duplicate submission | FR-06 |
| Select or eliminate after Answer | No change; Retry required | FR-08 |
| Missing, withdrawn or ambiguous key | Ungraded, never incorrect; Retry allowed | FR-07, D-04 |
| Annulled question | Annulled with source; Retry allowed | BR-04, D-04 |
| First or last page | Unavailable direction disabled | FR-09 |
| Escape or backdrop while docked | Not applicable; sidebar stays | BR-08 |
| Resize, orientation or theme change | State and preference kept | BR-07, BR-08 |
| Reload or close | New session; nothing persisted | BR-07 |

## Coverage

FR-01 F1; FR-02 F1, F7; FR-03 F2; FR-04 F3; FR-05 F3; FR-06 F4; FR-07 F4; FR-08 F4, F5; FR-09 F1, F6; FR-10 F6, F7; FR-11 F1, F8; FR-12 F1, F3, F8; FR-13 F1, F2; FR-14 F2; FR-15 F1.

## Open points

- Define does not say whether a question with missing media can still be answered; the flow only marks the media as missing.
- The issue #171 body names `artifacts/v0.1.0/06-user-flows/`; its title and this work use `05-user-flows/`.

No usability, responsive or accessibility results are claimed; owner approval is required before closing #171.
