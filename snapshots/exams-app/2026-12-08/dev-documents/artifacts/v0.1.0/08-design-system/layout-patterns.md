# Adaptive App-Shell and Reading-Page Patterns

Status: **Draft — pending owner review and approval (#323)**
Stage: `08 Design System` (parent [#279](https://github.com/ianmaciel7/exams-app/issues/279), blocked by `#322`, blocking `#324`)
Scope: v0.1.0 Learning Workspace (`FR-02`, `FR-09`, `FR-10`, `FR-11`, `NFR-02`–`NFR-04`)

## 1. Purpose and source precedence

This specification defines the reusable page-level layout primitives, scroll ownership, single reading alignment axis, sidebar contract, and responsive verification matrix for the v0.1.0 Learning Workspace before component-level visual polish (`#324`).

Source-of-truth order applied here:
1. Owner instructions and approved Define baseline ([`spec.md`](../02-define/spec.md), `FR-01`–`FR-15`, `BR-01`–`BR-09`, `NFR-01`–`NFR-08`).
2. Canonical Design System tokens ([`tokens.json`](project/tokens.json)) — **not modified by this document**; any numeric change below is explicitly marked as a **proposal pending owner review**.
3. Derived guidance ([`DESIGN.md`](../../../DESIGN.md), [`PRODUCT.md`](../../../PRODUCT.md)) and current interactive prototype mirror ([`app.css`](../11-interactive-prototype/css/app.css), [`index.html`](../11-interactive-prototype/index.html), [`browser-results.json`](../11-interactive-prototype/evidence/browser-results.json)).
4. External design-system references (context only; never vendor mandates).

---

## 2. Reusable layout primitives and composition contract

The v0.1.0 workspace uses native CSS Grid, Flexbox, logical properties, and container queries (`container: reading / inline-size`). No application framework, tab strip, right-hand inspector, or collapsed icon rail is permitted.

```text
AppShell (.app)
├── Sidebar (.sidebar)              [docked column at >=1024px; fixed overlay drawer at <=1023px]
│   ├── SidebarHeader               [brand + single close toggle when open]
│   ├── ExamList                    [preloaded exam entries; scrolls locally inside sidebar if tall]
│   └── SidebarFooter               [data source status badge + theme toggle]
├── Backdrop (.backdrop)            [active only in <=1023px open drawer state]
└── Workspace (.workspace)          [grid-template-rows: auto minmax(0, 1fr)]
    ├── TopBar (.topbar)            [fixed chrome outside ScrollArea; reopen toggle when closed + contextual Breadcrumb]
    └── ScrollRegion (.scroll-to-top-region)
        ├── ScrollArea (.scroll)    [sole vertical scroll owner; container: reading / inline-size]
        │   └── ReadingContainer (.page)
        │       ├── PageHeader (.exam-header)
        │       ├── QuestionList    [ordered SharedStimulus + Question blocks (2 complete items/page)]
        │       │   └── Question (.question)
        │       │       ├── QuestionHeader (.q-id, .q-class)
        │       │       ├── Statement (.statement, .q-table, .q-code, .q-figure)
        │       │       ├── AnswerOptions (.options + reserved .cut scissors rail)
        │       │       ├── QuestionActions (.actions: Answer / Retry)
        │       │       ├── FeedbackStatus (.status-slot)
        │       │       └── QuestionFooter (.q-source: provenance, revision, stable ID)
        │       └── Pagination (.pagination)  [page-level footer; visually distinct from QuestionFooter]
        └── ScrollToTop (.scroll-to-top)      [coordinated with #317; pinned inside ScrollRegion, clear of Pagination]
```

### Primitive responsibilities

| Primitive | Prototype selector | Layout role and invariants |
| --- | --- | --- |
| `AppShell` | `.app` | Full-viewport shell (`height: 100vh; height: 100dvh`). Desktop (`>=1024px`) uses `grid-template-columns: var(--sidebar-width) minmax(0, 1fr)` when open and `minmax(0, 1fr)` when closed. Below `1024px`, always `minmax(0, 1fr)`. |
| `Sidebar` | `.sidebar` | Navigation column (`<aside aria-label="Provas">`). Flex column with `min-height: 0; overflow: auto` so long exam lists scroll independently without affecting reading scroll. Separated by a `1px` inline-end hairline (`--line`) when docked, and elevated with `--shadow-drawer` when overlay. |
| `TopBar` | `.topbar` | Non-scrolling workspace header (`min-height: var(--topbar-height)`). Hosts the single reopen toggle (`#sidebar-open`) only when sidebar is closed, followed by contextual `Breadcrumb` (`Provas / Concurso / Ano / Cargo`, non-link informational text per `FR-02`). |
| `ScrollArea` | `.scroll` | `<main>` landmark and **sole vertical scroll owner** for reading content (`min-width: 0; min-height: 0; overflow: auto; overscroll-behavior-y: contain; scrollbar-gutter: stable`). Declares `container: reading / inline-size` so reading typography and inset adapt to available reading width, not viewport width. |
| `ReadingContainer` | `.page` | Constrained reading column inside `ScrollArea` (`width: 100%; max-width: var(--page-max)`). Uses logical inline padding (`--page-inset: clamp(16px, 4cqi, 48px)`) and reserves the inline-start scissors gutter at `@container reading (min-width: 560px)`. |
| `PageHeader` | `.exam-header` | Exam identity (`<h1>`), official/short role, verified available count, and optional dataset/subset note. Precedes `QuestionList` directly with no intermediate overview route (`FR-02`). |
| `QuestionList` | `#page` children | Continuous vertical reading stream of complete items (default 2 items/page per `FR-09`, `D-03`), including associated `SharedStimulus` blocks in authoritative source order (`BR-05`). No decorative card boxes wrapping each question. |
| `Pagination` | `.pagination` | Page-level navigation landmark (`#296` family) placed once at the bottom of `ReadingContainer`, after the final `Question` block. Never placed inside an individual question. |

---

## 3. Evidence-based dimension evaluation (incumbent vs. proposed)

### Current baseline vs. prototype drift vs. proposed evaluation

There is a documented divergence between canonical [`tokens.json`](project/tokens.json) and the current prototype [`app.css`](../11-interactive-prototype/css/app.css):

| Dimension | Canonical [`tokens.json`](project/tokens.json) | Current prototype [`app.css`](../11-interactive-prototype/css/app.css) | Proposed candidate (`#323`) | Decision status |
| --- | --- | --- | --- | --- |
| `sidebar-width` | `280px` (`min(280px, 85%)` drawer) | `280px` (`min(280px, 85%)` drawer) | `256px` (`min(256px, 85%)` drawer) | **Proposal pending owner review** |
| `topbar-height` | `60px` | `60px` | `56px` | **Proposal pending owner review** |
| `page-max` | `1056px` (start-aligned) | `780px` (centered via `margin: 0 auto`) | `720px`–`800px` (`780px` target) | **Proposal pending owner review** |
| `page-inset` | `clamp(16px, 4cqi, 48px)` | `clamp(16px, 4cqi, 48px)` | Retain `clamp(16px, 4cqi, 48px)` | Keep canonical |
| `measure-statement` | `74ch` | `74ch` | Retain `74ch` (~`620px`–`660px` at `16px` IBM Plex Sans) | Keep canonical |
| `measure-options` | `82ch` | `82ch` | Retain `82ch` (~`660px`–`710px` at `15px` IBM Plex Sans) | Keep canonical |

### Tradeoff analysis

1. **Sidebar width: `280px` (incumbent) vs. `256px` (proposed)**
   - *Measured evidence*: At the `1024px` dock breakpoint (`browser-results.json`, `NFR-02`), `280px` leaves `744px` for the workspace (`gridColumns: "280px 744px"`), whereas `256px` yields `768px` (+24px for the reading column and topbar breadcrumb). At `1280px`, `280px` leaves `1000px` vs. `1024px` at `256px`.
   - *Content fit*: Exam entries show a `32px` monogram + `10px` gap + title (`DATAPREV 2026`, `PPSA 2025`) + secondary line (`Analista de TI · 70 questões`) inside `12px` list inset and `8px` row padding (`56px` total horizontal chrome). At `256px`, `166px` remains for text (fits `Analista de TI · 70 questões` on one line, with long illustrative roles wrapping cleanly via `overflow-wrap: anywhere`); at `280px`, `190px` remains.
   - *Recommendation (pending owner review)*: **Adopt `256px` (`--sidebar-width: 256px; --drawer-width: min(256px, 85%)`)** for the `#324` review pass. It reduces shell heaviness on `1024px`–`1280px` laptops, matches the 8px spacing rhythm (`32 × 8px`), and still accommodates Portuguese contest labels without truncation. Keep `280px` in `tokens.json` until owner approval.

2. **TopBar height: `60px` (incumbent) vs. `56px` (proposed)**
   - *Measured evidence*: TopBar contains a single `36px` toggle (`44px` on `pointer: coarse`) and a `13px/20px` breadcrumb. At `56px` (`7 × 8px`), both `36px` desktop (`10px` vertical breathing room) and `44px` coarse touch (`6px` vertical breathing room) fit comfortably while reclaiming `4px` of vertical reading height (especially valuable on `960x432` landscape viewports).
   - *Recommendation (pending owner review)*: **Adopt `56px` (`--topbar-height: 56px`)** for both `.topbar` and `.sidebar-header` so the horizontal header rule aligns across the sidebar/workspace seam. Keep `60px` in `tokens.json` until owner approval.

3. **Reading container width & alignment: `1056px` start-aligned (canonical) vs. `780px` centered (prototype) vs. `720px`–`800px` contained**
   - *Measured evidence*: At `1920x1080` and `1280x800`, `measure-statement` (`74ch`) and `measure-options` (`82ch`) already cap text width around `640px`–`710px`. When `--page-max` is `1056px`, full-width dividers (`.exam-header`, `.question` bottom borders) and right-edge whitespace stretch ~`300px` beyond the prose measure, creating the "overly wide shell with visually displaced reading column" observed in the owner screenshot. Conversely, the prototype's `--page-max: 780px` (inside the `720px`–`800px` band) closely hugs the `74ch`/`82ch` prose measure plus reserved `36px` scissors rail and horizontal insets.
   - *Horizontal alignment tradeoff*: Centering (`margin-inline: auto`) balances `1280px` and `1920px` viewports and eliminates the lopsided right void when the sidebar closes, whereas the 2026-12-03 consolidated reference was start-aligned. Because alignment is a visible owner-gated change (`DESIGN.md` Layout section), **both `page-max: 780px` (or `760px`–`800px`) and centered vs. start-aligned placement require explicit owner sign-off** before updating `tokens.json`.
   - *Recommendation (pending owner review)*: **Standardize `--page-max: 780px` (within `720px`–`800px`) with centered `margin-inline: auto` inside `ScrollArea`**, paired with matched before/after captures against the `1056px` start-aligned canonical baseline in `#324`.

---

## 4. Single reading alignment axis

All primary reading blocks inside `ReadingContainer` must share **one coherent inline-start reading axis** (`X_read`):

1. **`PageHeader`** (`<h1>`, role, count, data note) starts at `X_read`.
2. **`SharedStimulus`** label and stimulus body start at `X_read`.
3. **`QuestionHeader`** (`<h2>` question number + classification badge) and **`Statement`** (paragraphs, lists, figures, tables, code blocks) start at `X_read`.
4. **`AnswerOptions`**:
   - At `@container reading (min-width: 560px)`, the contextual scissors rail (`.cut`, `36px` wide + `8px` gap = `44px`) sits **in the reserved inline-start gutter to the left of `X_read`**, so the option container (`.choice`) starts at `X_read` without shifting text when the scissors appear or animate.
   - At `@container reading (max-width: 559px)`, the gutter collapses (`padding-inline: 16px`) and the scissors button sits inline at the start of each option row (`gap: 4px`) with a `44px` touch target on `pointer: coarse` so narrow `320px`/`390px` viewports preserve readable option width.
5. **`QuestionActions`** (`Responder` / `Refazer`), **`FeedbackStatus`** (`.status-slot`), and **`QuestionFooter`** (`.q-source` provenance disclosure) start at `X_read`.
6. **`Pagination`** starts on the same reading container column (`ReadingContainer`) and spans the same inline measure.

### Observed alignment drift to fix in `#324`

Inspection of [`app.css`](../11-interactive-prototype/css/app.css) reveals two concrete geometry drifts to correct in `#324`:
- At `@container reading (min-width: 560px)`, `.page` adds `calc(var(--page-inset) + var(--rail) + 16px)` (`+52px`) on the left while `.options` pulls left by `calc(-1 * (var(--rail) + 8px))` (`-44px`), and `.choice` applies `padding-inline-start: 10px` (Grok Bot override). The extra `8px` asymmetry in `.page` (`+16px` vs. `+8px` gap) slightly offsets `.choice` and `.letter` from `X_read` and creates unequal left/right margins when `.page` is centered. Aligning the reserved gutter formula to `var(--rail) + var(--space-8)` (or symmetric inline padding with the rail pulled into the inset) restores an exact single axis.
- `.exam-header` currently removes its bottom border in the Grok Bot override (`border-bottom: 0; padding-bottom: 8px`), while `.question` retains `border-bottom: 1px solid var(--line)`.

### Distinguishing page footer (`Pagination`) from question footer (`QuestionFooter`)

To prevent `Pagination` from reading as an extra action belonging to the last question on the page:
- **Question footer (`.q-source`)** stays tightly grouped inside `<article class="question">` above the question's terminating separator, using compact `12px` muted metadata (`Fonte e metadados`, revision, stable ID) immediately after `.actions` / `.status-slot`.
- **Page footer (`<nav class="pagination">`)** sits outside the `<article>` list, separated by a stronger vertical rhythm (`margin-top: 24px`–`32px` and a dedicated full-measure top divider or clean separation from the final question's bottom border), displays the page-level range summary (`Página X de Y · questões A a B de N`), and uses the `#296` circular/pill pagination controls rather than rectangular question buttons.
- **Horizontal alignment of `Pagination`**: Compare start-aligned (matching `X_read` and the 2026-12-03 baseline) against centered-within-`ReadingContainer` in `#324` matched captures; do not replace the approved start-aligned baseline without recorded owner approval.

---

## 5. Scroll ownership and overflow contract

- **Sole vertical scroll owner**: `ScrollArea` (`.scroll`) owns vertical scrolling for the reading workspace (`overflow: auto; overscroll-behavior-y: contain; scrollbar-gutter: stable`). `html` and `body` set `height: 100%; overflow: hidden` so the document itself never scrolls.
- **Fixed chrome outside `ScrollArea`**: `TopBar` is a sibling grid row (`auto`) above `ScrollRegion` (`minmax(0, 1fr)`). It never overlaps reading content, never clips scrolled headings, and does not require sticky-header z-index workarounds.
- **Independent sidebar scroll**: `Sidebar` has `min-height: 0; overflow: auto` so navigating a long exam list never shifts `ScrollArea.scrollTop`.
- **Zero global horizontal overflow**: Every grid/flex ancestor along the reading path (`Workspace`, `ScrollRegion`, `ScrollArea`, `ReadingContainer`, `.choice`, `.choice-text`, `.breadcrumb`) enforces `min-width: 0` and `overflow-wrap: anywhere` where long tokens or URLs appear.
- **Local horizontal scroll only**: Wide source tables (`.q-table { overflow-x: auto; max-width: var(--measure-options); }`) and wide preformatted source blocks may scroll horizontally **within their own box** without expanding `ReadingContainer` or `ScrollArea`.
- **Scroll-edge clipping prevention**: `scrollbar-gutter: stable` on desktop (`auto` on `pointer: coarse` where overlay scrollbars are used) prevents layout shift when content height changes (e.g., expanding `.q-source` or `.solution`), and `ReadingContainer` bottom padding (`>=40px` desktop, `>=36px` narrow) keeps `Pagination` clear of the bottom viewport edge and the `#317` `ScrollToTop` control (`44×44px`, inset `16px` + safe area).

---

## 6. Sidebar contract (`FR-10`, `FR-11`, `BR-08`)

1. **Open by default**: Sidebar starts open across desktop, tablet, and mobile viewports.
2. **Adaptive presentation**:
   - **Desktop (`>=1024px`)**: Docked static grid column (`grid-template-columns: var(--sidebar-width) minmax(0, 1fr)`). `Backdrop` is hidden; `Workspace` is interactive (`inert = false`); `Escape` does nothing while docked.
   - **Tablet / Mobile (`<=1023px`)**: Fixed overlay drawer (`position: fixed; inset-block: 0; inset-inline-start: 0; width: var(--drawer-width); z-index: 20; box-shadow: var(--shadow-drawer)`). When open, `Backdrop` is active (`z-index: 10`), `Workspace` is `inert`, and `Tab` / `Shift+Tab` stay contained inside the drawer.
3. **Zero-track closed state**: Closing the sidebar collapses the grid to `minmax(0, 1fr)` (`sidebarWidth: 0`, `display: none`). **No collapsed icon rail, no residual separator, no right-hand inspector, and no tabs.**
4. **Single toggle per state**:
   - Open: one close button (`#sidebar-close`) at the inline-end of `SidebarHeader`.
   - Closed: one reopen button (`#sidebar-open`) at the inline-start of `TopBar`.
   - Never render both toggles simultaneously or duplicate toggles inside question headers.
5. **Explicit dismissal and continuity**:
   - Only explicit toggle activation, overlay backdrop click, or `Escape` (when overlay) changes the open/closed preference.
   - Selecting an exam, paginating, resizing across `1023px`/`1024px`, rotating orientation, or toggling light/dark theme **must not** implicitly close or reopen the sidebar, and **must not** reset per-exam page, scroll position, draft selection, eliminations, or submitted answers (`FR-10`, `BR-07`, `BR-08`).
   - Closing returns focus to `#sidebar-open`; reopening returns focus to `#sidebar-close`.

---

## 7. Responsive verification matrix (measured baseline)

All baseline measurements below come from [`11-interactive-prototype/evidence/browser-results.json`](../11-interactive-prototype/evidence/browser-results.json) (`msedge.exe`, `2026-12-08T14:04:05.361Z`, **79 pass / 0 fail**, 0 console errors/warnings).

| Matrix case | Viewport / condition | Shell mode | Measured geometry (`browser-results.json`) | Overflow (`doc` / `scroll` / `clipped`) | Status & evidence |
| --- | --- | --- | --- | --- | --- |
| Desktop wide | `1920×1080` (open & closed) | Docked (`>=1024px`) | Closed reading width `1905px`, `pagePaddingLeft: 100px`, 1 toggle/state, zero-track closed | `0 / 0 / 0` | Pass (`09-1920x1080-default-open.png`, `09-1920x1080-closed.png`) |
| Desktop standard | `1280×800` (open & closed) | Docked (`>=1024px`) | Open `gridColumns: "280px 1000px"`, closed `gridColumns: "1280px"`, `readingWidth: 1265px`, `pagePaddingLeft: 100px` | `0 / 0 / 0` | Pass (`01-desktop-1280x800-initial.png`, `07-desktop-sidebar-closed.png`, `09-1280x800-*.png`) |
| Shell breakpoint (dock) | `1024px` | Docked | `gridColumns: "280px 744px"`, `workspaceLeft: 280`, `inert: false`, `backdrop: false` | `0` | Pass (`NFR-02`) |
| Shell breakpoint (drawer) | `1023px` | Overlay drawer | `gridColumns: "1023px"`, `workspaceLeft: 0`, `sidebarWidth: 280`, `position: fixed`, `inert: true`, `backdrop: true`; Escape & backdrop close + focus return | `0` | Pass (`08-drawer-1023x768.png`) |
| Tablet portrait | `768×1024` (open & closed) | Overlay drawer | `readingWidth: 768px`, `pagePaddingLeft: 82.72px`, coarse scissors `44px` (`opacity: 1`), zero-track closed | `0 / 0 / 0` | Pass (`09-768x1024-default-open.png`, `09-768x1024-closed.png`) |
| Mobile landscape | `960×432` (open & closed) | Overlay drawer | `readingWidth: 945px`, `pagePaddingLeft: 89.8px`, zero-track closed | `0 / 0 / 0` | Pass (`09-960x432-default-open.png`, `09-960x432-closed.png`) |
| Mobile standard | `390×844` (open & closed) | Overlay drawer | `readingWidth: 390px`, `pagePaddingLeft: 16px`, coarse scissors `44px` (`opacity: 1`), dark `ScrollToTop` clear of `Pagination` | `0 / 0 / 0` | Pass (`09-390x844-*.png`, `12-dark-390x844-drawer.png`) |
| Mobile narrow | `320×640` (open & closed) | Overlay drawer | `readingWidth: 320px`, `pagePaddingLeft: 16px`, coarse scissors `44px` (`opacity: 1`), zero-track closed | `0 / 0 / 0` | Pass (`09-320x640-default-open.png`, `09-320x640-closed.png`) |
| Container query switch | `@container reading` `559px` vs `560px` | Reading-container driven | At `vw=574` (`readingInline=559`): `padLeft: 16px`, `h1: 23px`. At `vw=575` (`readingInline=560`): `padLeft: 74.4px`, `h1: 26px`. | `0` | Pass (`NFR-02`) |
| Theme & preferences | Light, Dark, Reduced motion, Forced colors | Both modes | Dark bg `rgb(10,10,10)`, Light bg `rgb(247,247,247)`, session state preserved on toggle; reduced motion disables animations/transitions (`0s`/`none`); forced-colors double border marks selection | `0` | Pass (`10-dark-1280x800-feedback.png`, `11-light-after-toggle.png`, `14-forced-colors-selected.png`) |
| Local pilot data (130 items) | DATAPREV (70) + PPSA (60) | Full pagination (35 + 30 pages) | All 130 items rendered in order, 28/28 images loaded, 20 stimulus sections, `0` key leaks before Answer, `worstOverflow: 0` | `0` | Pass (`LOCAL`) |

---

## 8. Remaining limitations and handoff to `#324`

### Untested or unapproved items (do not report as complete)

1. **Owner approval pending**: Proposed `256px` sidebar, `56px` topbar, `780px` canonical `page-max`, and centered vs. start-aligned reading/pagination alignment have **not** been approved or written to [`tokens.json`](project/tokens.json).
2. **Matched before/after visual captures**: The `browser-results.json` baseline captures the current `280px` / `60px` / `780px` prototype; matched before/after captures comparing the proposed `256px` / `56px` shell and tightened single-axis gutter must be produced when applying `#324` (or an approved `#323` CSS batch).
3. **Zoom and real hardware**: `200%` browser zoom / `1280px` zoomed reflow (`WCAG 1.4.10`), physical touch devices (beyond Chromium/Edge `pointer: coarse` emulation), and screen-reader traversal (NVDA/VoiceOver) remain to be validated in `#164` / `#311`.
4. **Pagination visual separation & alignment**: `#324` should fix the `8px` left-gutter asymmetry in `@container reading (min-width: 560px)` and ensure `Pagination` has a clear visual boundary separating it from the final question's `.q-source` footer without introducing a second pagination algorithm (`#296`).
5. **Cross-surface sync**: Once the owner approves any token updates in [`tokens.json`](project/tokens.json), regenerate derived token files (`tokens.css`, sidecars) and sync the interactive prototype mirror under `#312`.

---

## 9. External references

External design systems consulted as reference context (not mandatory measurements):

- [Material Design — Canonical layouts](https://developer.android.com/develop/adaptive-apps/guides/canonical-layouts)
- [Google — Layout basics](https://developer.android.com/design/ui/mobile/guides/layout-and-content/layout-basics)
- [Apple Human Interface Guidelines — Split Views](https://developer.apple.com/design/human-interface-guidelines/split-views)
- [Microsoft Fluent 2 — Layout](https://fluent2.microsoft.design/layout)
- [GitHub Primer — PageLayout](https://primer.style/product/components/page-layout/)
- [Atlassian Design System — Grid](https://atlassian.design/foundations/grid)
- [shadcn/ui — Sidebar](https://ui.shadcn.com/docs/components/sidebar)
- [Grok — Designing Grok Bot](https://grok.com/news/designing-grok-bot)
- [Shoogle](https://shoogle.dev/)
