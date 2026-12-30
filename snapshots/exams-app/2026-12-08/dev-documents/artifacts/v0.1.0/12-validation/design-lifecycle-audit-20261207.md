# v0.1.0 Design Lifecycle, Stage Numbering & Wireframes Audit

- **Issue:** [#275](https://github.com/ianmaciel7/exams-app/issues/275) (`[u7m4k9q2p] [Design Audit] Correct v0.1.0 stage responsibilities, duplicate stage 03 and wireframes`)
- **Date:** 2026-12-07
- **Baseline:** Milestone [#1](https://github.com/ianmaciel7/exams-app/milestone/1) (`v0.1.0 - Learning Workspace`, closed), GitHub Project [#6](https://github.com/users/ianmaciel7/projects/6), released tag [`v0.1.0`](https://github.com/ianmaciel7/exams-app/releases/tag/v0.1.0), and `dev` SHA `02d2b340cb4f8db6e0657fb32c621ff44a8e0a16` (PR [#274](https://github.com/ianmaciel7/exams-app/pull/274)).
- **Scope boundary:** Corrective audit and wireframe revision on isolated branch `ai/u7m4k9q2p-design-lifecycle-audit`. Does **not** alter tag `v0.1.0`, reopen Milestone #1, modify `11-interactive-prototype/` (owned by sibling [#276](https://github.com/ianmaciel7/exams-app/issues/276)), or start `v0.2.0`.

---

## Reconciliation with current dev (2026-12-07)

This report preserves historical observations at its stated baseline. The current canonical repository standard is [STAGES.md](../../STAGES.md): one folder per numbered stage, shared Foundation/Research, cross-stage audits under 12-validation. The previous root-level wireframe notes now live at [06-wireframes/README.md](../06-wireframes/README.md). PRs #278 and #280 have merged technical remediation for real-data startup and Design System interactions; PR #302 merged color parity and scissors touch-target corrections, with 20/20 state and 66/66 synthetic browser checks. These do not establish current native playback, PDF fidelity or owner visual approval. Earlier observations about stage paths, token counts and defects below remain historical; verify unresolved Project metadata and native library names when access is available. No process or brand approval is implied.

## 1. Stage Numbering & Duplicate-03 Root Cause Diagnosis (P0)

### 1.1 Exact Root Causes of the "Duplicate Stage 03" and Shifted Numbering

Direct inspection of GitHub Project #6, Milestone #1, all v0.1.0 issues, the local Open Artifact registry, and the `dev` filesystem confirmed **no duplicate `03-*` stage directory on disk**, but identified **five concrete metadata and naming conflicts** that create the appearance of duplicate stage 03 and off-by-one/off-by-two paths:

| # | Severity | Source | Observed Conflict (Concrete Evidence) | Root Cause |
| --- | --- | --- | --- | --- |
| 1 | **P0** | GitHub Project #6 (`Etapa` field) | Both `#159` (`[Design - 03-10] Design the v0.1.0 experience`, epic) **and** `#167` (`[a98ddd2a8] [03 Ideation] Explore v0.1.0 solutions`) are assigned `Etapa = P03`. Additionally, `#167` has `Task ID = empty` in Project #6 despite `[a98ddd2a8]` in its title. | Epic `#159` spans stages `03–10` but was placed in single-value field `P03` alongside child stage `#167`. |
| 2 | **P0** | Open Artifact Library (`list`) | Two whiteboards begin with `03`: `03 Ideation - Learning Workspace` (`artifacts/v0.1.0/03-ideation`) and `03 — Learning & Assessment` (`artifacts/1-research/boards/03-learning-assessment`). All other v0.1.0 artifacts are titled `v0.1.0 <Stage>` without a numeric prefix. | A thematic research board (`03-learning-assessment`) and a release stage (`03-ideation`) share the `03` prefix in a flat library list. |
| 3 | **P0** | Milestone #1 body | The top section ("Organização dos artefatos") still lists legacy 1-digit paths (`1. 02-define/`, `2. 2-ideation/`, `3. 3-information-architecture/`, ..., `10. 10-interactive-prototype/`), contradicting the 2026-12-07 stage order at the bottom of the same milestone (`03 Ideation (#167) -> 04 Information Architecture (#170)`). | Only `02-define/` was edited in-place when Foundation `01` was added; the remaining items kept old 1-digit numbers where IA was `3-`. |
| 4 | **P1** | Issue bodies `#170–#176`, `#160–#163`, `#168` | Every issue body from `#170` onward is shifted **+1** relative to `dev`: `#170` names `05-information-architecture/` (`dev`: `04-`), `#171` names `06-user-flows/` (`dev`: `05-`), `#172` names `07-wireframes/` (`dev`: `06-`), `#173` names `08-brand-exploration/` (`dev`: `07-`), `#174` names `09-design-system/` (`dev`: `08-`), `#175` names `10-motion-design/` (`dev`: `09-`), `#176` names `11-high-fidelity/` (`dev`: `10-`), `#160–#163/#168` name `12-interactive-prototype/` (`dev`: `11-`). | Research (`#166`) was originally numbered stage `03` before the 2026-12-07 decision consolidated Research into Foundation `#246` as a continuous shared activity. Supporting files on disk (`03-ideation.md`, `03-ideation-evidence/`) belong to stage `03`, not extra stages. |
| 5 | **P1** | Successor milestones `#2–#20` & `artifacts/v0.6.0/` | All **19 open successor milestones (`#2–#20`)** still carry the stale 1-digit template (`1-define/` through `10-interactive-prototype/`). On disk, `artifacts/v0.6.0/` already has `1-define/` while `v0.2.0`–`v0.5.0` and `v1.0.0` use `02-define/`. | Milestone descriptions were copied from the pre-Foundation template and never updated after the 2026-12-07 two-digit convention. |

### 1.2 Complete 13-Stage Canonical Inventory & Source-of-Truth Map

Per the 2026-12-07 owner decision, **Research is continuous and shared** (not a numbered stage); `#166` is preserved as archived evidence. Two-digit numbering starts at `01` (never `00`).

| Stage | Issue(s) | Project #6 `Etapa` | Task ID (Project #6) | Issue Body Path (Legacy) | Actual `dev` Path | Native Open Artifact (Type / Title) | Scope Type |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **01 Foundation** | `#246` (consol. `#166`) | `P01` | `dobwvko2z` | `artifacts/1-research/` | `artifacts/1-research/` | 7 thematic `whiteboard`s (`01`–`07`) | **Shared** (do not repeat per release) |
| **02 Define** | `#158`, `#197`, `#245` | `P02` | `gtjqxss5w`, `ulucc2f09`, `m7ohkyrpv` | `02-define/` | `artifacts/v0.1.0/02-define/` | `docs` (`spec.md`) + `data-fixtures/` | Release-specific (`#197` cumulative ref) |
| **03 Ideation** | `#167` (epic `#159` also `P03`) | `P03` (**collision**) | **missing** (`a98ddd2a8` in title) | `03-ideation/` (+ legacy `04-ideation/`) | `artifacts/v0.1.0/03-ideation/` (+ `.md`, `-evidence/`) | `whiteboard` — `03 Ideation - Learning Workspace` | Release-specific (when needed) |
| **04 Information Architecture** | `#170` | `P04` | `adlb2zegm` | `05-information-architecture/` (+1) | `artifacts/v0.1.0/04-information-architecture/` | `whiteboard` — `v0.1.0 Information Architecture` | Release-specific |
| **05 User Flows** | `#171` | `P05` | `ngxb2arzq` | `06-user-flows/` (+1) | `artifacts/v0.1.0/05-user-flows/` | `whiteboard` — `v0.1.0 User Flows` | Release-specific |
| **06 Wireframes** | `#172` (audit `#275`) | `P06` | `0k438ita2` | `07-wireframes/` (+1) | `artifacts/v0.1.0/06-wireframes/` (+ `.md`) | `design` — `v0.1.0 Wireframes` | Release-specific |
| **07 Brand Exploration** | `#173` | `P07` | `8imfonkgo` | `08-brand-exploration/` (+1) | `artifacts/v0.1.0/07-brand-exploration/` (+ `.md`) | `design` — `v0.1.0 Brand Exploration` | **Shared / Delta** (only when brand evolves) |
| **08 Design System** | `#174` | `P08` | `8ryb2913g` | `09-design-system/` (+1) | `artifacts/v0.1.0/08-design-system/` (+ `.md`, audit) | `design-system` — `v0.1.0 Design System` | **Cumulative** (delta per release) |
| **09 Motion Design** | `#175` | `P09` | `kfdn39jcv` | `10-motion-design/` (+1) | `artifacts/v0.1.0/09-motion-design/`, `09-motion-film/` | `design` — `v0.1.0 Motion Design`; `motion` — `v0.1.0 Motion Reel` | **Cumulative** (delta per release) |
| **10 High-Fidelity** | `#176` | `P10` | `xgtej0no2` | `11-high-fidelity/` (+1) | `artifacts/v0.1.0/10-high-fidelity/` (+ `.md`) | `design` — `v0.1.0 High Fidelity` | Release-specific |
| **11 Interactive Prototype** | `#168`, `#160–#163` (`#276`) | `P11` | `dix61phhg` (`r4p7k2m9v`) | `12-interactive-prototype/` (+1) | `artifacts/v0.1.0/11-interactive-prototype/` (+ `.md`) | `page` — `v0.1.0 Interactive Prototype` | **Cumulative** |
| **12 Validation** | `#164` | `P12` | `gzeelq33n` | `02-define/` (no own dir) | `artifacts/v0.1.0/12-validation.md` | Markdown evidence record | Release-specific gate |
| **13 Release** | `#169`, epic `#165` | `P13` | — | — | Tag `v0.1.0` / GitHub Release | GitHub Release | Release-specific gate |

*Supporting non-stage issues:* `#166` (`Archived - Consolidated into Foundation #246`, `Etapa = P01`), `#159` (`[Design - 03-10]` epic, currently `Etapa = P03`).

### 1.3 Proposed Responsibility Model & Optional Consolidated Grouping (For Owner Approval)

Comparing the 13-stage sequence against canonical UX methodology — **Design Council Double Diamond** (*Framework for Innovation*, Discover/Define/Develop/Deliver), **NN/g** (*UX Ideation*, *UX Deliverables Glossary*, *Wireflows*, *Usability 101*), and **Google Design Sprint** (*Overview*, *Solution Sketch*) — confirms that **no universal mandatory 13-folder waterfall exists**. Research, IA, flows, interaction design, and wireframes iterate together; brand and design systems evolve cumulatively rather than restarting every minor release.

**Proposed grouping for `v0.2.0+` (preserving all existing v0.1.0 IDs and paths):**

| Group | Owns (Core Responsibility) | Does Not Own | Deliverables / Child Tasks | Permissible Parallelism |
| --- | --- | --- | --- | --- |
| **Shared Foundations** (`01`) | Cross-release research, domain sources, glossary, repo governance, cumulative Question Type System (`#197`). | Release-specific scope or UI approval. | `artifacts/1-research/`, root docs. | Continuous across releases. |
| **Define** (`02`) | Release scope, FR/BR/NFR, acceptance criteria, data/fixture contracts. | Visual design, component library, animation. | `02-define/spec.md`, fixture scripts (parallel after contract lock). | Data fixture prep runs in parallel once contract locks. |
| **Ideation** (`03`) | Divergent conceptual sketches (thumbnails, solution sketches) exploring layout/interaction hypotheses. | Pixel-accurate UI or final copy. | `03-ideation/` (whiteboard; optional on incremental releases). | Can overlap late Define. |
| **UX Design** (`04–06`) | **Information Architecture** (`04`), **User Flows** (`05`), explicit **Interaction Design** (state machines, triggers, guards, errors, focus/keyboard/touch, cancellation, continuity), and **Low-Fidelity Wireframes / Wireflows** (`06`). | Brand palette, typography styling, motion timing curves, production CSS. | `04-information-architecture/`, `05-user-flows/`, `06-wireframes/`. | IA, Flows, Interaction Design, and Wireframes iterate together. |
| **UI Design** (`07–10`) | Visual direction/Brand (`07`, only when changing), cumulative Design System (`08`), Motion Design (`09`, temporal behavior & reduced motion), High-Fidelity (`10`, final presentation). | Functional scope changes, backend architecture. | `07-brand-exploration/` (optional), `08-design-system/`, `09-motion-design/`, `10-high-fidelity/`. | Brand/tokens can start once wireframes stabilize; DS evolves with Hi-Fi. |
| **Prototyping** (`11`) | Integrating functional behavior, real/synthetic fixtures, accessibility semantics, and state continuity into the native Open Artifact `page`. | Independent release sign-off. | `11-interactive-prototype/`. | Automated checks run continuously during build. |
| **Validation** (`12`) | Independent verification against Define ACs, privacy/leak scan, rendered review, and explicit recording of untested/owner-only gates. | Silently waiving unmet criteria. | `12-validation.md`. | Pre-validation probes can start early; final gate runs on frozen candidate. |
| **Release** (`13`) | Owner approval verification, tagging, release notes, milestone closure. | Late feature edits. | GitHub Release + tag. | Strictly after owner sign-off. |

### 1.4 Safe Reconciliation Plan (No Destructive Moves)

1. **GitHub Project #6:** Clear `Etapa` on epic `#159` (or set an epic-level marker instead of `P03`) so only `#167` holds `P03`; populate `#167`'s missing `Task ID` field with `a98ddd2a8` (already in its title).
2. **Open Artifact Library:** Rename `03 Ideation - Learning Workspace` title metadata to `v0.1.0 Ideation` (matching `v0.1.0 Information Architecture`, `v0.1.0 Wireframes`, etc.) without moving `artifacts/v0.1.0/03-ideation/` or changing `art_0mxdbkzwo62475bba7189ed14`.
3. **Historical v0.1.0 issues & Milestone #1:** Do **not** rewrite historical bodies destructively; append a single canonical path-reconciliation note if desired, preserving all historical links and tag `v0.1.0`.
4. **Successor milestone templates (`#2–#20`) & `artifacts/v0.6.0/1-define/`:** After owner approval of the canonical two-digit convention, update descriptions of open milestones `#2–#20` from `1-define/`..`10-interactive-prototype/` to `02-define/`..`11-interactive-prototype/` (explicitly marking `03-ideation/` and `07-brand-exploration/` optional for incremental releases) and rename `artifacts/v0.6.0/1-define/` -> `artifacts/v0.6.0/02-define/` in a dedicated cleanup commit.

---

## 2. Wireframes Visual & Methodological Audit + Revision (P0)

### 2.1 Canonical Reference Basis

- **NN/g — *UX Deliverables Glossary*** (`https://www.nngroup.com/articles/ux-deliverables-glossary/`): Separates **sketches** (rapid divergent ideation), **wireframes** (low-fidelity structural layout, hierarchy, and region relationships), **mockups** (static visual polish/brand), and **prototypes** (interactive behavior). Fidelity varies independently across **visual design, content, and interactivity** — desaturating a polished UI to grayscale does not produce a good low-fidelity wireframe.
- **NN/g — *Wireflows*** (`https://www.nngroup.com/articles/wireflows/`): Combines structural wireframes with explicit state transitions/triggers for dynamic workflows; appropriate for documenting exams-workspace interaction states (draft, eliminate, submit, retry, drawer).
- **NN/g — *UX Ideation*** (`https://www.nngroup.com/articles/ux-ideation/`) & **Google Design Sprint — *Solution Sketch*** (`https://designsprintkit.withgoogle.com/methodology/phase3-sketch/solution-sketch`): Keeps exploratory conceptual sketches in Ideation (`03`) separate from structured, annotated wireframes (`06`).
- **NN/g — *Usability 101*** (`https://www.nngroup.com/articles/usability-101-introduction-to-usability/`): Distinguishes static visual/structural wireframe review and automated checks from actual usability testing with users.

### 2.2 Observed Defects in Original `06-wireframes` (Before) vs. Audit Revision (After)

Direct headless Chrome rendering and visual inspection of `artifacts/v0.1.0/06-wireframes/project/` (`Main.dc.html` + 20 wrapper artboards) revealed **6 concrete defects**, all corrected in this PR:

| Defect | Observed Evidence (Before) | Root Cause | Fix Applied (After) |
| --- | --- | --- | --- |
| **1. Grayscale Hi-Fi Impersonation** | `D01`, `D04`, `D06` used floating rounded white cards (`12px` radius on `#ececec`) and solid `#222` filled dark buttons/badges (`Responder`, page `1`, letter `B`), reading as a desaturated final mockup rather than a structural wireframe. | Styling copied hi-fi card chrome in monochrome instead of wireframe notation. | Flat monochrome linework (`1px`–`2px` solid/dashed borders, `#fff`/`#f7f7f7` zones), monospace zone captions (`SIDEBAR · 280PX (DOCKED)`, `TOPBAR · BREADCRUMB`, `CABEÇALHO DA PROVA`, `PAGINAÇÃO`), crossed-box logo and diagonal-cross missing-figure placeholders. |
| **2. Answer Layout Shift (MI02/MI18)** | `D06-Incorrect` rendered `Sua resposta` and `Gabarito` as block elements under option text, expanding row height and pushing `Refazer` down. | Wireframe predated the 2026-12-07 inline `.mark-slot` fix in `08-design-system` / `11-interactive-prototype`. | Moved `Eliminada`, `Sua resposta`, and `Gabarito` wireframe badges inline into the right-hand mark slot; zero vertical shift on Answer. |
| **3. Inline Meta-Clutter & Out-of-Scope Control** | Topbar showed a fake `Conteúdo ilustrativo` pill; sidebar footer showed an out-of-scope `Tema (se houver)` box; Option A in `D04` injected `hover/foco: tesoura visível` inside option text; stems used `[Enunciado ilustrativo]` brackets. | Canvas annotations and open questions were mixed directly into UI chrome and copy. | Removed `Tema (se houver)`, removed topbar pill and inline hover meta text, and replaced bracketed prefixes with clean realistic synthetic Portuguese copy (keeping synthetic notice in `canvas.json` header). |
| **4. Unbalanced Closed-Sidebar Layout (`D02`)** | Closing the sidebar left `max-width: 1056px; margin: 0` pinned left, leaving a ~350 px blank void on the right of `1280×800`. | Left-pinned reading column did not recenter when sidebar track collapsed to `0px`. | Centered reading column (`margin: 0 auto`, `max-width: 920px`) when sidebar is closed while preserving `0px` zero track and single topbar reopen toggle. |
| **5. Clipped Scroll Indicator (`D10`, `M10`)** | `↑ conteúdo anterior rolado para fora da vista` overlay + gradient sliced Option D in half in `D10`. | Absolute-positioned scroll banner overlapped clipped content. | Replaced with a non-overlapping `··· conteúdo anterior acima (rolagem da lista) ···` continuation strip above Question 2. |
| **6. Contradictory System-State Frame (`D09`, `M09`)** | Stacked `Carregando`, `Erro`, and `Vazio` together while the sidebar still showed `Concurso Alfa 2026` selected, contradicting "A lista lateral também fica vazia". | Multi-state panel lacked explicit mutual-exclusion framing and sidebar correspondence. | Added `Estados de sistema mutuamente exclusivos (apenas um ativo por vez)` banner and a matching sidebar note for `Estado C · Vazio`. |

**Verification evidence:**
- Manifest check: 21/21 `.dc.html` artboards match `canvas.json` 1-to-1; 0 residual out-of-scope Theme boxes, inline hover annotations, or `[Enunciado ilustrativo]` brackets.
- Rendered inspection: Before/after headless Chrome renders at native artboard sizes (`D01`, `D02`, `D04`, `D06`, `D09`, `D10` at 1280×800; `M01`, `M04` at 390×844; `T01` at 768×1024) were visually inspected and verified. Full artboard coverage table is updated in [06-wireframes.md](../06-wireframes/README.md).

---

## 3. Design System, Conflicting Rules & Status Reconciliation (P1)

### 3.1 Three-Tier Separation of `08-design-system/` (#174)

To preserve the owner's full component inventory without misinterpreting catalog specimens as approved or implemented v0.1.0 scope:

| Tier | Contents in `08-design-system/` | Current Status | Explicit Boundary |
| --- | --- | --- | --- |
| **1. Reference Catalog (Future & Cross-Product Inventory)** | 99 catalog entries (64 UI, 21 AI patterns, 3 compositions, 1 `form`, 7 charts, 3 conceptual patterns). | **Draft reference only** (`DS01` partial, `DS03` shallow, `DS06` **not met**). 60 probed, 38 static, 1 file-checked. | **Not** functional/a11y approval. **Does not** select shadcn/Base UI or authorize implementing AI, charts, or future patterns in v0.1.0. |
| **2. Approved Reusable Components** | None formally approved as standalone cross-release DS components yet (`#173` brand direction B "Prumo" and `#174` remain provisional drafts). | **Pending owner formal DS sign-off** (tokens & 88/88 contrast pairs passed; MI02/MI18 & reduced-motion fixes applied 2026-12-07). | Requires explicit owner approval + `DS06` regression snapshot process before treating as frozen cross-release DS. |
| **3. Components Actually Used in v0.1.0 Prototype** | 15 domain components (`Sidebar`, `ExamNavigationItem`, `SidebarToggle`, `Breadcrumb`, `ExamHeader`, `Question`, `AnswerOption`, `QuestionActions`, `FeedbackStatus`, `Solution`, `Pagination`, `Drawer`, `SystemState`, `Icons`, `PageLayout`) + `tokens.css` / `bundle.css`. | **Active in v0.1.0 prototype** (`11-interactive-prototype/`), released under PR `#274` owner approval with documented prototype limitations. | Cumulative baseline for `v0.2.0+` non-regression; font stack falls back to system fonts offline (Google Fonts not vendored). |

### 3.2 Conflicting Rules Resolution Ledger

| Topic | Legacy / Conflicting Source | Authoritative Latest Owner Decision | Current Implementation Status |
| --- | --- | --- | --- |
| **Closed sidebar track** | Earlier milestone text mentioned a `56 px` collapsed icon rail. | **2026-12-04 owner decision & Define FR-11:** `0 px` zero-width closed track; no icon rail; single reopen toggle at start of topbar. | Followed in `06-wireframes` (revised), `08-design-system`, `09-motion-design`, and `11-interactive-prototype`. |
| **Exam selection while drawer open** | One legacy milestone line said selecting an exam closes the drawer. | **2026-12-03 owner decision & Define BR-08:** Selecting an exam does **not** implicitly close the drawer; only explicit toggle, backdrop, or `Esc` closes it. | Followed in `06-wireframes`, `08-design-system`, `09-motion-design`, and `11-interactive-prototype`. |
| **Heading font weight** | Milestone layout reference requested `650`. | Discrete IBM Plex Sans weights (`600` semibold / `700` bold). | `600` used in `08-design-system` / `11-interactive-prototype`; `700` in system-font wireframes. |

### 3.3 Historical Issue & Markdown Status Reconciliation

Issues `#170–#176`, `#160–#164`, `#168`, and `#169` were closed when Milestone #1 and tag `v0.1.0` were published after owner approval recorded in PR [#274](https://github.com/ianmaciel7/exams-app/pull/274) (`02d2b340`), yet their historical issue bodies still contain unchecked checkboxes (e.g., `#164` has 58 unchecked boxes, `#174` has 23, `#175` has 20) and `06–12` Markdown headers still read `draft, not approved`. **Interpretation rule:** Owner approval in PR `#274` authorized **closing Milestone #1 and releasing the `v0.1.0` prototype with stated limitations** — it did **not** retroactively certify untested screen-reader, touch-hardware, Firefox/Safari, `DS06`, or `MI06/MI17` gates as passed. Historical notes are preserved as evidence; superseded sections are labelled explicitly.

---

## 4. Traceable Acceptance & Gate Ledger (v0.1.0)

Status vocabulary: `pass` (verified by automated/DOM/rendered check), `partial` (automated part passed, owner/manual part open), `fail` (known defect), `not tested`, `explicitly accepted limitation` (deferred for `v0.1.0` prototype per PR `#274` owner approval), `not applicable`.

| Criterion / Gate | Source ID | Artifact / Element | Verification Evidence & Revision | Status | Owner Approval Ref | Follow-Up |
| --- | --- | --- | --- | --- | --- | --- |
| Workspace open, sidebar & header | `AC-01` | `11-interactive-prototype/` | Independent CDP probe + harness (`60/60` pass, `02d2b340`). | `pass` | PR `#274` | None for v0.1.0. |
| Exam switch & state restore | `AC-02` | `11-interactive-prototype/` | CDP probe confirmed breadcrumb/h1/count sync + page/scroll/response restore. | `pass` | PR `#274` | None for v0.1.0. |
| 130-item source-to-render PDF fidelity | `AC-03` | `11-interactive-prototype/` + `#245` | Structural counts only (130 items, 28 images, 0 pre-answer key leaks); **no item-by-item visual PDF diff**; residual paragraph merges & 2 source spacing quirks open. | `explicitly accepted limitation` (`partial`) | PR `#274` | Owner PDF spot-check + `#276` real-PDF gate. |
| Draft selection & Answer guard | `AC-04` | `11-interactive-prototype/` | CDP probe + harness; no pre-answer correctness. | `pass` | PR `#274` | None. |
| Eliminate & restore option | `AC-05` | `11-interactive-prototype/` | CDP probe: clears selection, disables radio, restores unselected, isolates question. | `pass` | PR `#274` | None. |
| Correct/incorrect lock & no dup | `AC-06` | `11-interactive-prototype/` | CDP probe + MI02/MI18 inline-tag fix verified `02d2b340`. | `pass` | PR `#274` | None. |
| Annulled / ungraded / unsupported | `AC-07` | `11-interactive-prototype/` | CDP probe + real counts (69 final, 1 annulled, 60 matrix, 0 ungraded). | `pass` | PR `#274` | None. |
| Local Retry & focus return | `AC-08` | `11-interactive-prototype/` | CDP probe: clears target question only; focus to option. | `pass` | PR `#274` | None. |
| Bounded pagination & counts | `AC-09` | `11-interactive-prototype/` | CDP probe + harness (single, empty, 65-page real dataset). | `pass` | PR `#274` | None. |
| Cross-interaction state continuity | `AC-10` | `11-interactive-prototype/` | CDP probe across switch, resize, theme, toggle. | `pass` | PR `#274` | None. |
| Responsive sidebar/drawer/zero-track | `AC-11` | `11-interactive-prototype/` | Harness (`320–1920px`, `1023/1024`) + CDP drawer focus trap & `Esc` return. | `pass` | PR `#274` | None. |
| Keyboard, touch, screen reader, contrast | `AC-12` | `11-interactive-prototype/`, `08-design-system/` | Keyboard & `88/88` token contrast pass; **real touch hardware, NVDA/Narrator/VoiceOver, 200% zoom, Firefox/Safari untested**. | `explicitly accepted limitation` (`partial`) | PR `#274` | Carry into v0.2.0 / dedicated a11y pass. |
| Long labels, media, malformed items | `AC-13` | `11-interactive-prototype/` | Synthetic harness pass + real-data 0 overflow; real tables/code rendered as text/image without code indentation. | `partial` | PR `#274` | Track table/code fidelity in `#245` / `#276`. |
| Invalid fixture rejection | `AC-14` | `11-interactive-prototype/`, `02-define/data-fixtures/` | `18/18` state unit tests + `?data=reject-demo` + `32/32` Python fixture tests. | `pass` | PR `#274` | None. |
| Deterministic schema conversion | `AC-15` | `02-define/data-fixtures/fixture_upgrade.py` | `32/32` Python tests pass (v0→v1). | `pass` | PR `#274` | None. |
| Scope integrity & privacy/leak scan | `AC-16` | `11-interactive-prototype/` | 0 foreign requests, 0 excluded modules, `leak-scan.mjs` 0 hits (35 files, 2,271 needles). | `pass` | PR `#274` | Note: `leak-scan.mjs` skips `<32` char slices. |
| Performance, reduced motion, themes | `AC-17` / `NFR-07` | `11-interactive-prototype/`, `09-motion-design/` | Reduced motion & dark mode verified; headless p95 `16.8 ms` is frame-wait bounded, **not** representative-device NFR-07 timing. | `partial` (`not tested` on real hardware) | PR `#274` | Measure p95 & long tasks on real device in next validation. |
| Wireframes visual & structural quality | `#172` / `#275` | `06-wireframes/` | Original draft rejected by owner; **revised in this PR** and verified via headless Chrome renders across desktop/tablet/mobile. | `partial` (pending owner visual review) | Pending (`#275`) | Owner visual review of revised `06-wireframes/`. |
| Design System catalog & governance | `DS01–DS06` (`#174`) | `08-design-system/` | `99/99` specimens drafted (38 static); `DS01` partial, `DS03` shallow, **`DS06` not met**; catalog a11y untested. | `partial` (`DS06`: `fail` / unmet) | None standalone | Separate catalog vs approved DS; define `DS06` snapshot gate. |
| Motion instrumentation & external refs | `MI06`, `MI13`, `MI17`, `MI18`, `MI21` (`#175`) | `09-motion-design/`, `09-motion-film/` | Native checks 0 problems; MI02/MI18 layout shift & reduced-motion tooltip wait fixed `02d2b340`; frame-pacing traces, `pointercancel`, and external motion refs **not tested**. | `not tested` / `partial` | None standalone | Defer full frame-pacing trace to real-device validation. |
| Native Open Artifact `page` host | `#164` / `#168` | `11-interactive-prototype/` | Reserved port `58890` cleared; owner confirmed live at `http://127.0.0.1:4800/a/art_0mxdioq62298507210649cce4`. | `pass` | PR `#274` | None. |

---

## 5. Explicit Owner Decisions Required Before Closing #275

1. **Approve revised `06-wireframes/`:** Confirm whether the revised low-fidelity structural wireframes in [`06-wireframes/project/Main.dc.html`](../06-wireframes/project/Main.dc.html) meet the expected wireframe fidelity and screen anatomy.
2. **Authorize GitHub Project #6 & Open Artifact title cleanup:** Approve removing `Etapa = P03` from epic `#159`, populating `#167`'s `Task ID = a98ddd2a8`, and renaming Open Artifact title `03 Ideation - Learning Workspace` -> `v0.1.0 Ideation`.
3. **Adopt canonical two-digit process & grouping for `v0.2.0+`:** Confirm whether to adopt the proposed grouped lifecycle (`Shared Foundations; Define; Ideation; UX Design; UI Design; Prototyping; Validation; Release`) with explicit Interaction Design inside UX Design, keeping Foundation (`01`) and Research shared rather than repeated per release.
4. **Authorize successor milestone template migration:** Approve updating open milestones `#2–#20` from stale `1-define/`..`10-interactive-prototype/` paths to `02-define/`..`11-interactive-prototype/` and renaming `artifacts/v0.6.0/1-define/` -> `artifacts/v0.6.0/02-define/`.
5. **Confirm Brand & Design System governance (`#173`/`#174`):** Confirm whether provisional brand direction B ("Prumo") and the 15 v0.1.0 domain components are formally approved as the cumulative `v0.2.0` baseline, while keeping the 99-item catalog strictly as a non-binding reference inventory.
