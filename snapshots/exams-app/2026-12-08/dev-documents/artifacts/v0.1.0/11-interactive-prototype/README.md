# 11 Interactive Prototype — Learning Workspace v0.1.0

> **Current revision: v0.1.0-workspace-2026-12-08 — implemented and verified for #360/#361/#362 (owner approval pending).** Integrates byte-identical Sidebar `1.2.0`, `Início` (Home), `Fixados` & custom shortcut sections (pin/unpin, create/rename/remove, manual/alpha sort, drag/keyboard reorder, Undo toast), dedicated `Configurações` view with Back return preserving answers/scroll, `Perfil`/`Atalhos de teclado`/`Ajuda e sobre` dialogs, basic tabs + Back/Forward history, capability-gated Fullscreen, and keyboard shortcuts (`Ctrl/Cmd+B`, `Alt+Shift+F`, `Alt+H`, `Alt+,`, `?`). Verified: `28/28` state tests, `92/92` browser checks, `leak-scan.mjs` clean, `31` synthetic screenshots in `12-validation/evidence/v0.1.0-workspace-2026-12-08/prototype/`.

Status: **approved for v0.1.0 with documented limitations**; see the [approval ledger](../12-validation/README.md#stage-approval-ledger--v010-309). Built for [#168](https://github.com/ianmaciel7/exams-app/issues/168) as a native Open Artifact `page`.

Artifact: [`11-interactive-prototype/`](./) (`open-artifact://artifact/art_0mxdioq62298507210649cce4`). Plain HTML, CSS and JavaScript; no framework, build step, dependency or runtime network access. IBM Plex Sans and JetBrains Mono are supplied as local font files.

Inputs used: [Define 0.3](../02-define/spec.md), the [fixture guide](../02-define/data-fixtures/README.md), milestone #1 and the related owner decisions, issues #160–#164 and #245, Design System tokens and component CSS, and user flows. Stage approvals and remaining limitations are recorded in the ledger.

Conflicts resolved by the newest owner decision:

| Older text | Newer decision applied |
| --- | --- |
| Milestone: collapsed sidebar is a 56 px rail | Closed means a zero-width track with no rail. Only one reopen toggle appears, at the start of the top bar (#163, 04 Dec). |
| Milestone: drawer closes when an exam is selected | Selecting an exam never closes the sidebar (BR-08, owner decision of 03 Dec). |
| Define 0.3 FR-11/BR-08 and the rows above: no rail, drawer never auto-closes | **Sidebar 1.1.0** (owner specification, 2026-12-08, #354): 264px sidebar with a 56px icon rail, drawer below 1024px closed by default and closing on navigation, one toggle per state. The component is `08-design-system/project/components/Sidebar` (`css/sidebar.css`, `js/sidebar.js` are byte copies). Only controls that exist in v0.1.0 are rendered; see `08-design-system/sidebar-annotated-spec.html`. UI preferences (sidebar, group, appearance) use `localStorage` keys `exams.ui.*`; this needs owner confirmation against BR-07. |
| Issues name `12-interactive-prototype/` | The current stage numbering (07 Dec) and this task use `11-interactive-prototype/`. |

## How to open

- **Recommended local startup (real PDF questions by default):** from `artifacts/v0.1.0/11-interactive-prototype/`, run:

  ```powershell
  node scripts/start-local.mjs
  ```

  This validates the private source fixture against `artifacts/v0.1.0/02-define/data-fixtures/generation-summary.json`, atomically builds or reuses the gitignored `data/pilot.local.js`, and serves the prototype on `127.0.0.1` using an OS-assigned free port (or `--port <n>`) without modifying OS port settings. Override the input path with `--input <path>` or the `EXAMS_PRIVATE_FIXTURE` environment variable (default: `%LOCALAPPDATA%\ExamsApp\private-fixtures\pilot-v1-final-ordered.json`).
- **Open Artifact:** open the artifact URL above in the Open Artifact library (`http://127.0.0.1:4800/a/art_0mxdioq62298507210649cce4`). On initial build, port `58890` fell inside a Windows-reserved TCP range; the host was subsequently cleared and confirmed live (see [12-validation/README.md](../12-validation/README.md)). Run `node scripts/build-local-data.mjs` in the served checkout to populate the gitignored `data/pilot.local.js` for real-data practice; exported or committed previews remain synthetic-only via `?data=synthetic`.
- **Any local static server:** serve `11-interactive-prototype/` and open `index.html`. The verification harness starts its own server on a free port.
- **Data modes:**
  - **Default (`index.html`):** requires the verified private runtime file `data/pilot.local.js`. If missing, malformed, incomplete, or invalid, the page shows an explicit actionable error state with regeneration/startup instructions, a Retry button, and an explicit link to `?data=synthetic` — it **never** silently falls back to synthetic questions or mixes datasets.
  - `?data=synthetic` opens the explicit illustrative/demo mode (and automated tests), clearly marked in the sidebar badge and page banner.
  - `?data=reject-demo` shows the explicit rejection of an unknown schema version (FR-15) against the synthetic fixture.

Opening `index.html` directly from disk (`file://`) is untested.

## Data and privacy

- **Committed data:** only `data/synthetic.js`. It is a schema v1 fixture that is entirely invented and labelled as illustrative in the file, in the sidebar badge and on every exam page. It covers correct and incorrect answers against a final key, a matrix-marked key, annulled, ungraded (no key) and unsupported-interaction items, a table, code, images and image alternatives, missing media, a shared stimulus across a page break, a long role name and long unbroken text, a single-question exam and an empty exam.
- **Real data:** stays local and is gitignored. To build/verify it directly without starting the server, run from `11-interactive-prototype/`:

  ```powershell
  node scripts/build-local-data.mjs           # default input: %LOCALAPPDATA%\ExamsApp\private-fixtures\pilot-v1-final-ordered.json
  node scripts/build-local-data.mjs --check   # verify freshness against manifest, source hashes and media hashes
  ```

  The script:
  - refuses to write unless Git ignores `data/pilot.local.js`;
  - verifies canonical source PDF SHA-256 hashes, page counts, `visual_status`, item/option/stimulus/media counts (130 / 590 / 8 / 21), and answer provenance distribution (69 final-key, 1 annulled, 60 matrix) against `02-define/data-fixtures/generation-summary.json`;
  - validates every media asset against path traversal, raster MIME allowlist, and expected SHA-256 before embedding as a data URI (rejecting the build on any media failure rather than silently dropping required assets);
  - removes machine-local path fields (`local_path`, `canonical_path`);
  - validates the result with `js/state.js` (`requireReal: true`);
  - writes atomically via a sibling temp file + rename so last-known-good `data/pilot.local.js` is preserved if a build fails.

  To regenerate the private source bundle and reviewed media manifest from the canonical PDFs, follow [02-define/data-fixtures/README.md](../02-define/data-fixtures/README.md).
- **Ignored files:** `.gitignore` excludes `data/pilot.local.js`, `data/*.local.*`, `data/.*.local.*`, `_agent/`, `history/`, `.artifact*`, `.sharing.json`, `comments.json`, `db/`, `_blobs/` and `evidence/local/`.
- **Rendering:** the page shows only the reviewed `content_blocks` line ranges, always as text nodes. Raw HTML is never rendered. Image URLs are validated at runtime against an inline raster `data:image/` allowlist (`svg+xml` allowed only in synthetic mode).
- **Answer key:** the key is read only when the user submits. Before Answer, the DOM carries no key class, attribute or label. PPSA public-matrix marks never appear before Answer, and afterwards they are labelled as a public matrix mark, not an individual answer key.
- **Privacy gate:** `node scripts/leak-scan.mjs` scans all Git-trackable files under `artifacts/v0.1.0/` plus active `git diff` (staged and unstaged) for 24-character overlapping text slices, 16–23 character short strings, answer-key option IDs, private item/option/stimulus/media UUIDs, embedded media base64 payload signatures, forbidden tracked local files, and machine-specific user paths. It prints counts and file paths only, never protected content.
  - Latest result (#276): 942 trackable files, 6,571 24-char needles, 64 short needles, 129 key option IDs, 749 private UUIDs, 21 media payload signatures — **0 hits** across all categories; `pilotLocalIgnored: true`.
- **Screenshots:** the harness refuses to take screenshots outside synthetic mode. The real-data pass records only counts and DOM checks.

## Structure

| Path | Role |
| --- | --- |
| `index.html` | Shell: sidebar, backdrop, top bar with breadcrumb, reading surface. |
| `css/app.css` | Draft DS tokens (light/dark) and layers: Shell > Sidebar > Topbar > Scroll > Page > Question > Options/Actions > Status > Pagination > container/viewport rules. |
| `js/state.js` | Pure state and fixture module (UMD, no DOM/storage): validation, selection, elimination, submission, outcome, retry, pagination, exam switch, sidebar and theme preference. |
| `js/app.js` | DOM controller; patches each question in place so focus and animations survive. |
| `data/synthetic.js` | Committed illustrative fixture. |
| `scripts/build-local-data.mjs`, `scripts/start-local.mjs`, `scripts/leak-scan.mjs` | Atomic local fixture builder/validator; reproducible localhost startup; strengthened privacy gate. |
| `tests/state.test.mjs` | node:test unit tests (synthetic only). |
| `tests/browser-verify.mjs` | Dependency-free CDP harness (Node 22 WebSocket + installed Edge/Chrome, headless). |
| `evidence/` | Synthetic screenshots and `browser-results.json`. |

State is held in memory for the session only. There is no `localStorage` or database. A reload starts a new session (BR-07, D-05).

## Verification

Commands, run from `11-interactive-prototype/` on 2026-12-07 with Node 22.19.0 and Microsoft Edge (headless, Windows 11):

| Check | Result |
| --- | --- |
| `node --test tests/state.test.mjs` | 20/20 pass (including #276 `requireReal` and `isSafeMediaUrl` checks) |
| `node tests/browser-verify.mjs` | 71/71 pass, 24 synthetic screenshots (including #276 missing/empty-global/malformed error states, Retry recovery, Logo Hover Toggle, drawer focus containment, and 130-item real-data pass) |
| `node scripts/build-local-data.mjs` | 130 items, 21 media, 0 problems (manifest/hash verified, atomic write) |
| `node scripts/start-local.mjs --check-only` | Ready (`reusedFresh: true`, 130 questions, 21 media verified) |
| `node scripts/leak-scan.mjs` | 942 trackable files + git diff: 0 text/short/key/UUID/media/machine-path hits |

`node --test tests/` (directory form) fails to resolve on this Node/Windows setup; run the file directly.

The browser run covered:
- 1280×800, the 1024/1023 boundary, the responsive matrix (390×844 and 320×640 with touch emulation, 960×432, 768×1024 with touch, 1280×800, 1920×1080) and the 559/560 container-query boundary (switches at a reading width of 560 px).
- Keyboard: arrows, Enter, Shift+Tab, Space and Escape.
- Dark scheme from the system, the theme toggle, and reduced motion.
- Console messages:
  - No errors, warnings or exceptions in the synthetic, reject-demo and local-data runs.
  - The default URL without the private file (simulated by a 404) logs the expected `Failed to load resource: 404 … /data/pilot.local.js` and renders an explicit actionable error state with Retry and `?data=synthetic` opt-in (0 synthetic questions rendered). Empty-global and malformed scripts also render explicit error states with zero synthetic fallback, and Retry recovers cleanly when `data/pilot.local.js` becomes available.
- A real-data pass on all 65 pages:
  - DATAPREV is selected first (D-03); the h1, breadcrumb and entries read "DATAPREV 2026", "… / 2026 / Analista de TI", "Analista de TI · 70 questões" and "· 60 questões";
  - all 130 items render in order and all images load;
  - 0 key or matrix marks appear before Answer, and there is no horizontal overflow;
  - outcomes by provenance: DATAPREV 69 final-key and 1 annulled, PPSA 60 matrix, 0 ungraded.

## FR evidence

Pass means it passed the automated checks above. It is not owner or #164 acceptance.

| FR | Status | Evidence |
| --- | --- | --- |
| FR-01 Exams with contest, year, role, actual count | Pass | Entry shows "EXEMPLO ALFA 2030 / Analista de TI · 7 questões"; the empty exam shows "0 de 10 … disponíveis"; real data 70/70 and 60/60. The full role is in the header and the accessible name. |
| FR-02 Header then full list; breadcrumb | Pass | Header precedes the list; breadcrumb is "Provas / Concurso / Ano / Analista de TI" and updates on switch (`01`, `05`). |
| FR-03 Number, stable ID, provenance, classification, content and media | Pass (structural) | Number + ID grouped, source section, page and revision. Missing classification reads "não informada". Shared stimuli repeat on each page with their range. Visual fidelity against the PDFs is **untested** (#164). Paragraph breaks in real long passages are reconstructed from line lengths (see [12-validation/README.md](../12-validation/README.md)). |
| FR-04 Draft selection without correction | Pass | Select A then B leaves only B, with no status or key in the DOM; selecting again keeps it. |
| FR-05 Reversible elimination | Pass | Eliminating clears and blocks the selection; restoring does not select; struck through; articulated blade animation on cut and restore (#161). |
| FR-06 Explicit Answer, no duplicates | Pass | Without a selection, no submission and the guidance is in a live region. A repeated Answer leaves the state unchanged and focus moves to Refazer. |
| FR-07 Verified-key feedback and provenance | Pass | Correct and incorrect use text and icon with key origin, page and revision. Matrix-marked items are labelled as a public matrix. Annulled and missing-key items are never shown as incorrect. The explanation appears only after Answer and is labelled non-official. |
| FR-08 Read-only until Retry; Retry is local | Pass | Radios and scissors lock after Answer. Retry clears only that item and focuses an option. |
| FR-09 Bounded pagination, two per page | Pass | Prev and next are disabled at the bounds; `aria-current`; windowed list (1 … n−1 n n+1 … last); one-page and empty exams; no lost or duplicated items across 65 real pages. |
| FR-10 Per-exam session continuity | Pass | Switching exam and back restores the page, the scroll offset and the responses. Toggle, resize and theme do not reset them. |
| FR-11 Sidebar open by default; dock or drawer; zero track | Pass | Open on every size tested. Docked at ≥1024 px; drawer with backdrop and inert workspace at ≤1023 px. Closed has no visible sidebar, a single grid track and no rail. Exactly one visible toggle per state. Escape and the backdrop close only the drawer, and focus returns to the reopen toggle. |
| FR-12 Entry states, long labels, touch | Partial | Long roles wrap. Hover, pressed, current and focus styles come from the DS draft. On touch the scissors are always visible with a 44 px target. Hover, pressed and focus styling of entries was only **inspected visually**. Real touch hardware is **untested**. |
| FR-13 Loading/error only for real work; partial availability | Pass | A loading state appears while `data/pilot.local.js` loads. Missing, malformed, empty-global, or invalid/incomplete real data shows an explicit actionable error state with Retry and explicit `?data=synthetic` opt-in (never silent synthetic fallback). Missing media in synthetic fixtures is flagged per item while keeping the item answerable; `build-local-data.mjs` rejects missing/hash-mismatched required media during real-data builds. |
| FR-14 Unsupported format | Pass | Content and options are readable, with an explicit notice and no radios, Answer or result. |
| FR-15 Schema version and validation | Pass | Unknown version, duplicate IDs, dangling references, invalid key option and missing arrays are rejected without mutating the input (unit tests). `?data=reject-demo` shows the rejection and keeps the earlier data. The model is frozen. |

## Defects, limits and untested items

- **Native Open Artifact host:** initial build was blocked by Windows-reserved port `58890`; subsequently cleared and confirmed live at `http://127.0.0.1:4800/a/art_0mxdioq62298507210649cce4` (see [12-validation/README.md](../12-validation/README.md)).
- **Fixed in #164 validation, real-data paragraphs** (see [12-validation/README.md](../12-validation/README.md); the description below is the original finding). One visual look at three real pages (a DATAPREV text item, the PPSA 1–10 shared stimulus, and the PPSA 52 image alternatives) was viewed in the browser pane, not saved to the repository, and only described here.
  - The image alternatives render cleanly.
  - Long passages lose their source paragraph breaks: the 10-question stimulus renders as one block.
  - A few joins leave a stray space before punctuation.
  - Fixing this needs paragraph boundaries in the fixture or a reviewed rule (#245/#164); the renderer does not guess them.
- **Leak scan coverage (#276):** strengthened to scan all Git-trackable files under `artifacts/v0.1.0/` and `git diff` with 24-char overlapping slices, 16–23 char short strings, key option IDs, private UUIDs, media base64 payload signatures, and machine-specific paths. Strings shorter than 16 characters remain outside automated text-slice matching.
- **Text reconstruction.** Extracted lines are PDF hard wraps. `joinLines` joins them into paragraphs and starts a new one at enumerations, after `:` or `;`, and after a short sentence-final line (line-length rule, see [12-validation/README.md](../12-validation/README.md)). Code indentation, emphasis, formula glyphs and exact paragraph breaks in real items are **not verified**; #164 owns fidelity against the PDFs. The real fixture has no explicit `table` or `code` block types, so source tables and code are rendered as text or image.
- **Not measured:** WCAG contrast (taken from the DS draft), screen readers, real touch devices, 200 % browser zoom (approximated only by the 320–768 px widths), p95 interaction latency (NFR-07), tooltip clipping during scroll or resize, and Firefox/Safari.
- **Font:** system fallback; the milestone h1 weight of 650 is rendered as 600, as in the DS draft.
- **Drawer:** fixed in #164 validation. The workspace is `inert` while the drawer is open, Tab and Shift+Tab cycle inside the sidebar, and focus moves to the close toggle if a resize turns the dock into a drawer while focus is in the workspace.
- **Answer button:** `aria-disabled` keeps it focusable so it can explain why it cannot submit. This differs from the DS preview, which uses `disabled`.
- **Design inputs:** brand symbol, monograms, tokens and motion timings evolved from earlier drafts (#173–#175); see the approval ledger for the current stage status. The theme toggle is a demonstration control, not a new module.

## Color update (2026-12-07)

Brand "Corte" (round 6, #375; decided by Claude, pending Ian's review) replaces the Answer sheet symbol and the earlier accent: accent `#1D56E8` / `#6E9BFF`, hover `#1747C2` / `#8AAEFF`, soft `#EBF1FF`. Neutrals, primary action, typography and result colors are unchanged.

- Rerun after the change: `tests/state.test.mjs` 20 of 20 and `tests/browser-verify.mjs --no-local` 66 of 66; `evidence/` holds the new captures. Real exam data was not loaded in this run.


## Learning Workspace shell refinement (proposal)

The prototype uses an exact offline copy of the canonical native Design System's
[domain component bundle](../08-design-system/project/components/bundle.css).
The browser verifier checks the copy byte for byte. Refresh
`css/native-components.css` from the canonical file when that bundle changes.
The layout layer composes the native ExamNavigationItem, SidebarToggle,
Breadcrumb, ExamHeader, AnswerOption, QuestionActions, FeedbackStatus,
Solution and Pagination styles. It retains the prototype's separate runtime
controller for drawer focus, question selection, elimination, grading and
navigation; visual-only gallery specimens do not replace it. No React adoption,
remote fonts, new exam data, or changed rules are introduced.

Research-to-interface decisions (visual reference, not feature or asset adoption):

- [Grok Bot home](../../1-research/sources/08-visual-foundations-brand/grok-bot/project-references/grok-bot-home-dark.png):
  close neutral surfaces and color restricted to recognizable object marks.
- [Capacities object page](../../1-research/sources/04-knowledge-workspace/capacities/visual-reference/capacities_live_object_page_anatomy.png):
  a narrow object navigation and one coherent reading surface with a visible object title.
- [Linear historical visual gallery](../../1-research/sources/04-knowledge-workspace/linear/visual-reference/gallery-001.jpg)
  and [UI refresh](https://linear.app/now/behind-the-latest-design-refresh):
  lighter separators and clear contrast between navigation, metadata and actions.
- [QConcursos question](../../1-research/sources/03-learning-assessment/qconcursos/visual-reference/qconcursos_live_question_initial_state.png)
  and [ExamTopics question](../../1-research/sources/03-learning-assessment/examtopics/visual-reference/examtopics_az104_question_card.png):
  locate metadata before reading, keep options and explicit answer action together.
  No promo band, discussion, extra tabs, inspector or simulated progress added.

The screenshots are generated with the synthetic fixture. Open Artifact host
rendering, physical devices and the owner's private PDF bundle are not part of
the cloud acceptance run.


## UX principles and gallery compatibility

[Design System PR #306](https://github.com/ianmaciel7/exams-app/pull/306) documents the 30 Laws of UX concepts and ten usability heuristics against the learning flow, including where they do not apply. The canonical and vendored stylesheets use the same box-sizing rule so the prototype and component gallery can be combined without drifting. Re-ran 20 state tests and 66 Chromium checks using synthetic fixtures. This is not an approval of the brand or verification of private exam fixtures.


### Question reading refinement

The reading view uses an editorial heading, a softly rounded supporting-text surface,
and nested radii from the same Design System tokens. Narrow answer rows keep
feedback beneath the option text rather than competing for its line width.
The question order, source text, response state, grading, and local-data contract
are unchanged.


### Component token parity and forced colors

Shadows, radius roles (including pill pagination), and question typography are
exported from the canonical Design System into `css/component-tokens.css`.
Run `node scripts/sync-component-tokens.mjs` after changing those source tokens;
browser verification rejects an outdated copy. Font families are shared stacks,
not bundled webfonts. In forced colors, a double border identifies selection
before grading without overriding the user's color palette.


## Claude artifact runtime (private data, no Git)

When opened as a Claude artifact (`window.claude` present) the prototype reads the reviewed pilot bundle from the artifact itself: `db` document `pilot/meta` holds the asset id of the bundle JSON, whose figure paths point to uploaded assets (`/_blob/<id>`, accepted by `isSafeMediaUrl`). Responses are saved per person in `db` at `data/users/<id>/progress` and restored on open. The bundle and images are never committed; outside Claude the prototype still uses the gitignored `data/pilot.local.js` and keeps answers only for the session.
