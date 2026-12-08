# 04 Information Architecture — Learning Workspace v0.1.0

> **Current revision: v0.1.0-workspace-2026-12-08 — reconciled for #360/#361/#362 (owner review pending).** Historical IA approval below is preserved. Current v0.1.0 IA adds `Início` (Home), collapsible `Fixados` and custom shortcut sections above/below `Provas`, basic session tabs + Back/Forward history, dedicated `Configurações` view, and footer `Perfil` menu (`Perfil`, `Atalhos de teclado`, `Ajuda e sobre`); future modules remain deferred (`v0.2.0`–`v3.x`). Native board checked (`0` findings) and captured in `12-validation/evidence/v0.1.0-workspace-2026-12-08/stages/04-ia-native.png`.

Status: **approved for v0.1.0** on 2026-12-08; see the [approval ledger](../12-validation/README.md#stage-approval-ledger--v010-309) and its limitations. Sources: [Define 0.3](../02-define/spec.md) and the approved [ideation direction](../03-ideation/README.md).

Scope guard: only viewing, answering, correction and feedback, and navigation between questions. No filters, search, tabs, statistics, timer, CRUD, right panel, or other destinations. This document defines structure and access paths, not interaction steps (#171), layouts (#172), brand, components or motion.

Native whiteboard: [`./board`](board) is the native Open Artifact `whiteboard` for this stage (`open-artifact://artifact/art_0mxdhoq2b7df45fa5c28f94e9`), with a static capture in [`board-snapshot.png`](evidence/board-snapshot.png). It presents the content of this file as diagrams and tables.

## 1. Conceptual model

| Entity | Role | Stable identity |
| --- | --- | --- |
| Source document | Manifest entry: source location, hash, revision, verification and rights status (the fixture declares its schema version) | source ID and revision |
| Exam | Contest + year + role/specialization (booklet or matrix version), with the actual available question count | exam ID |
| Question | One conceptual entity (not an object engine); statement, options, media, optional classification, provenance | stable question ID and revision, separate from display number |
| Shared stimulus | Support material associated with several questions, in source order | stimulus ID |
| Media asset | Source-derived figure with its description | media ID |
| Option | Alternative with source label | option ID |
| Answer key | Verified key with provenance and revision; status may be missing, withdrawn, annulled or ambiguous | key revision |
| Session response | Draft selection, eliminations, submission; lives only in the session | exam ID + question ID, records question and key revision |

Relations: Exam 1—1..N Source document (DATAPREV uses the booklet and the final answer key); Exam 1—N Question (ordered); Shared stimulus 0..1—N Question; Question or Shared stimulus 1—0..N Media asset; Question 1—N Option; Question 1—0..1 Answer key; Question 1—0..1 Session response. Source content is read-only; session state never mutates it (BR-09).

## 2. Content inventory

| Group | Content | Requirement |
| --- | --- | --- |
| Exam identity | Contest, year, role/specialization, available count (official total distinguished when known) | FR-01, BR-06 |
| Question context | Number, stable ID, available classification, source and provenance; unknown shown explicitly or omitted with explanation | FR-03 |
| Question body | Shared stimulus, statement, code/tables/figures, options, in source order | FR-03, BR-05 |
| Response controls | Select, scissors (eliminate/restore), Answer, Retry | FR-04–FR-06, FR-08 |
| Outcome | Correct, incorrect, ungraded, annulled; key provenance and revision (final key for DATAPREV, matrix-marked for PPSA); explanation only if available, with its origin | FR-07 |
| Item exceptions | Unsupported interaction (source content stays readable), unavailable item, missing media | FR-13, FR-14 |
| Navigation | Previous/next, explicit page, bounded page list, current page | FR-09 |
| Workspace chrome | Sidebar with exam list, one sidebar toggle per state, informative breadcrumb; theme control stays in the sidebar if present | FR-02, FR-11, FR-12 |
| System states | Loading/error/retry only when real data work occurs; empty/unavailable; invalid or unsupported fixture version rejected explicitly | FR-12, FR-13, FR-15 |

## 3. Hierarchy

```
Shell
├── Sidebar (exam list; open by default; docked or overlay drawer)
│   ├── Header, with the close toggle at its end
│   ├── Exam entries (contest, year, role, available count; active entry marked)
│   └── Theme control (only if present)
└── Workspace
    ├── Topbar (reopen toggle at its start only when the sidebar is closed; breadcrumb)
    └── Scroll
        └── Page
            ├── Header (exam name, year, role, count)
            ├── Question list (two complete questions per page, source order)
            │   └── Question: identification → classification/source → stimulus/statement/media → options → actions → outcome
            └── Pagination (previous, next, bounded pages)
```

Breadcrumb: `Exams / Contest / Year / Role` (UI wording `Provas / Concurso / Ano / Cargo`), updated with the active exam, with natural capitalization such as `Analista de TI`. It is informative only.

Rules: the exam header always precedes its questions; no intermediate card route; no redundant "Questions" title. A closed sidebar has no track, no icon rail, no divider and no gap.

## 4. Navigation map and access paths

| From | To | Path |
| --- | --- | --- |
| App open (new session) | Exam page | DATAPREV if available, otherwise PPSA, otherwise empty state (D-03) |
| Sidebar entry | Exam page | Select exam; its page and session state are restored by stable IDs |
| Exam page | Another page of the same exam | Previous, next or page number; bounded |
| Sidebar open, docked (enough width) | Sidebar closed | Toggle in the sidebar header |
| Sidebar open, overlay drawer (narrow width) | Sidebar closed | Toggle, backdrop or Escape |
| Sidebar closed | Sidebar open | Single reopen toggle at the start of the topbar |

Docked, drawer and closed are three states of the same navigation. Available width chooses docked or drawer; only an explicit action changes open or closed. Selecting an exam does not close the sidebar (BR-08). Focus returns to the appropriate control after explicit dismissal.

Boundaries: there are no destinations beyond the exam list and the exam page. The sidebar is the only entry to other exams; the pagination controls are the only way to change page.

## 5. State persistence by context (session only)

| Event | Preserved |
| --- | --- |
| Page change | Drafts, eliminations, submissions |
| Exam switch and return | Page, drafts, eliminations, submissions, reading context |
| Sidebar toggle, exam selection, resize, orientation, theme | Session state and the sidebar preference |
| Reload or close | Nothing; new session with the sidebar open (no durable storage in this release) |

## 6. Grouping decisions and limits

- Response controls and outcome stay inside their own question; Retry affects only that question.
- Ungraded, annulled, unsupported and unavailable are distinct statuses and never shown as incorrect.
- The milestone's older "Page Layout consolidado" reference mentions a 56px collapsed rail and closing the drawer on exam selection. The later owner decision recorded in #170 and Define (D-09, FR-11, BR-08) supersedes both.

Capacities concepts requested by #170, mapped to v0.1.0 ([Views](https://docs.capacities.io/reference/views), [Page layouts](https://docs.capacities.io/reference/page-layouts), [Object types](https://docs.capacities.io/reference/content-types)):

| Concept | In v0.1.0 |
| --- | --- |
| Object type | Exam and Question as fixed conceptual entities; no type system or customization |
| Object view, including Page View | Exam has one fixed page view (the exam page); Question has none and renders inline in the list |
| Page layout | The fixed layout of that exam page; no per-type customization |
| Data view | None configurable; the question list is a fixed ordered list inside the exam page |
| Object dashboard | None |
| Graph view | None |

Concepts or capabilities absent here are references for later releases, subject to their own Define.

## 7. Open points

- #171/#172: exact reading-position restore across page changes.
- #171/#172: long exam names in the sidebar.
- #171/#172: placement of provenance for long explanations.
- #171: an overlay drawer that stays open after exam selection covers the content; the path to reading must be clear.
- Tracking: the #170 body still names `artifacts/v0.1.0/05-information-architecture/`, from before the stage renumbering; this deliverable is in `04-information-architecture/`.

Evidence limitation: this is a structural document; no usability, responsive or accessibility results are claimed. Owner approval is required before closing #170.
