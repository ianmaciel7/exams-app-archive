# Compact Question-List Toolbar and Display Options

Status: **Draft — pending owner review (#333)**
Stage: `08 Design System` (parent [#279](https://github.com/ianmaciel7/exams-app/issues/279), extends [#328](https://github.com/ianmaciel7/exams-app/issues/328) and closed [#296](https://github.com/ianmaciel7/exams-app/issues/296), hands off to [#334](https://github.com/ianmaciel7/exams-app/issues/334))
Scope: v0.1.0 Learning Workspace reading stream (`FR-02`, `FR-09`, `FR-10`, `BR-05`, `BR-07`, `NFR-02`–`NFR-04`)

---

## 1. Purpose, references, and source precedence

This specification defines a single, content-first **Question-List Toolbar** and its anchored **`Display Options` (`Exibição`) popover** for the v0.1.0 Learning Workspace. It gives the student immediate visibility of their position in the exam, fast top-of-list paging, and on-demand control over page density and question/alternative ordering without turning the reading stream into a dashboard or duplicating pagination primitives.

### Source precedence applied

1. Owner instructions and approved Define baseline ([`spec.md`](../02-define/spec.md), `FR-01`–`FR-15`, `BR-01`–`BR-09`, `NFR-01`–`NFR-08`).
2. Canonical Design System tokens ([`tokens.json`](project/tokens.json)) — **not modified by this document**. Every color, type, spacing, radius, size, elevation, and motion reference below maps to existing canonical tokens; any candidate adjustment is explicitly labeled as pending owner review.
3. Sibling Design System specifications:
   - Adaptive layout and single reading axis (`X_read`): [`layout-patterns.md`](layout-patterns.md) (`#323`).
   - Unified `Pagination` family: [`project/components/Pagination/README.md`](project/components/Pagination/README.md) (`#296`).
   - Display-options functional extension: `#328`.
   - Derived guidance: [`DESIGN.md`](../../../DESIGN.md), [`PRODUCT.md`](../../../PRODUCT.md).
4. External reference patterns (structural inspiration only; never copied assets or vendor mandates):
   - [Linear — Display options](https://linear.app/docs/display-options): compact `Display` trigger opening a calm, grouped popover for view density and ordering while keeping the primary canvas uncluttered.
   - [PatternFly — Compact pagination](https://www.patternfly.org/components/pagination/): compact top toolbar pairing item range summary with streamlined `Previous / Page X of Y / Next` navigation synchronized with a full bottom pagination bar.

### Explicit non-goals

- No separate dashboard, score summary, timer, search bar, filter chips, or collection/tag controls (out of scope for v0.1.0 per [`PRODUCT.md`](../../../PRODUCT.md)).
- No second pagination algorithm or divergent page-range math; top and bottom pagination share one state and one `#296` contract.
- No automatic grading, key reveal, or clearing of user answers/eliminations when changing display options (`BR-07`).

---

## 2. Placement and single-axis composition

The toolbar sits **directly between `ExamHeader` (`.exam-header`) and `QuestionList`** inside `ReadingContainer` (`.page`), aligned strictly to the single reading alignment axis (`X_read` defined in [`layout-patterns.md`](layout-patterns.md) `#323`):

```text
ReadingContainer (.page)                   [max-width: var(--page-max), inline axis X_read]
├── ExamHeader (.exam-header)              [h1, role, verified total count, optional data note]
├── QuestionListToolbar (.ql-toolbar)      [NEW: compact single-row utility bar on X_read]
│   ├── Left slot (.ql-toolbar-start)      [range summary + non-default indicator badge]
│   └── Right slot (.ql-toolbar-end)       [Exibição popover trigger + compact top Pagination]
├── QuestionList                           [ordered SharedStimulus + Question blocks]
└── Pagination (.pagination)               [full #296 bottom pagination footer, synchronized]
```

### Geometry and visual restraint ("The Quiet Exam Desk")

- **Single reading axis (`X_read`)**: The toolbar starts at `X_read` and spans the same inline measure as `ExamHeader` and `QuestionList` (bounded by `ReadingContainer` inner width; never bleeds into the reserved inline-start scissors gutter at `@container reading (min-width: 560px)`).
- **Flat by default**: Transparent background on `--surface` (no filled card box, no drop shadow at rest). Separated from `ExamHeader` above and the first `Question` / `SharedStimulus` below by a `1px solid var(--line)` hairline (`border-block: 1px solid var(--line)` or `border-bottom: 1px solid var(--line)` when `ExamHeader` already carries its own bottom divider — coordinate in `#334` so two adjacent hairlines never double up).
- **Compact vertical footprint**: `padding-block: var(--space-10)` (`10px`) on desktop, `gap: var(--space-8) var(--space-12)` (`8px` row gap, `12px` column gap), keeping total single-row height around `48px`–`56px` on pointer devices so the first question remains visible above the fold.
- **No sticky/fixed chrome**: The toolbar scrolls naturally with `ReadingContainer` inside `ScrollArea` (`.scroll`). `TopBar` remains the sole non-scrolling chrome row (`#323` §5).

---

## 3. Toolbar anatomy (left and right slots)

```text
┌────────────────────────────────────────────────────────────────────────────┐
│ Questões 1–2 de 70  [Personalizado]     [≡ Exibição •]  ‹  Página 1 de 35 › │
└────────────────────────────────────────────────────────────────────────────┘
  └── Left slot (.ql-toolbar-start) ──┘   └──── Right slot (.ql-toolbar-end) ──┘
```

### 3.1 Left slot (`.ql-toolbar-start`)

1. **Range summary (`.ql-range`)**:
   - Displays the active visible item slice in localized Portuguese (Brazil) with `font-variant-numeric: tabular-nums` so numbers do not jitter when paging.
   - Copy patterns:
     - Standard multi-item slice: `Questões 1–2 de 70` (en-dash `–`, no spaces around dash).
     - Single-item slice (e.g., last page of an odd total, or 1-item exam): `Questão 70 de 70` (or `Questão 1 de 1`).
     - Empty exam (`0` items): `0 questões` (no invented page 1, matching `#296`).
     - Unbounded / unknown total (if ever composed per `#296`): `Questões 1–2` (never invents a total).
   - Typography: `small` (`13px / 20px`, weight `500`, color `--ink` for range numerals or `--muted` for surrounding text, maintaining `>= 4.5:1` contrast).
2. **Non-default display indicator badge (`.ql-modified-badge`)**:
   - Rendered **only** when any display setting deviates from defaults:
     - `pageSize !== 2`, OR
     - `questionOrder !== 'original'`, OR
     - `alternativeOrder !== 'original'`.
   - Hidden (`hidden`) when all settings are at defaults (`2` per page, `Original` question order, `Original` alternative order).
   - Visual treatment: Compact pill (`border-radius: var(--radius-pill)`, `padding: 2px 8px`, `background: var(--accent-soft)`, `color: var(--accent)`, `border: 1px solid color-mix(in srgb, var(--accent) 30%, transparent)`), typography `meta` (`12px / 18px`, weight `600`).
   - Content: Concise localized label `Exibição alterada` (or compact summary when space allows, e.g., `Personalizado`), paired with an accessible description via `title`/screen-reader text listing active overrides (never color alone). Clicking the badge is optional; if kept non-interactive (`<span>`), avoid nested interactive redundancy with the `Exibição` button.

### 3.2 Right slot (`.ql-toolbar-end`)

Contains two compact, clearly grouped control clusters separated by `var(--space-8)` (and an optional subtle vertical hairline `1px × 20px` in `--line` on wide containers):

1. **`Exibição` popover trigger (`.ql-display-trigger`)**:
   - Native `<button type="button">` using compact secondary/ghost button styling (`min-height: 36px` desktop / `44px` on `pointer: coarse`; `padding: 6px 12px`; `border-radius: var(--radius-control)`; `border: 1px solid var(--control-border)`; `background: var(--surface)`; `color: var(--ink)`).
   - Content: `16px` (`--icon-sm`) sliders/options icon (`aria-hidden="true"`) + visible text label `Exibição` + optional small non-default indicator dot (`6px × 6px` in `--accent`, `aria-hidden="true"`, mirrored by accessible state text when non-default).
   - Open state (`aria-expanded="true"`): `background: var(--selected)`, `border-color: var(--ink)` (or `--accent` in high-contrast/draft emphasis), keeping `>= 3:1` boundary contrast.
2. **Compact top pagination (`.ql-pagination-compact`)**:
   - Reuses the `#296` `Pagination` **Compact** variant (`<nav aria-label="Paginação superior">`) without introducing a second pagination algorithm:
     - `Anterior` button: icon-only chevron-left (`16px`) on compact/narrow widths with `aria-label="Página anterior"` (and optional visible `Anterior` text on wide containers if room allows; icon-only keeps the bar single-line across `768px`–`1280px`). Disabled (`disabled`) on page `1` or when `totalPages <= 1`.
     - Page indicator: `Página X de Y` (`font-variant-numeric: tabular-nums`, `13px / 20px`, `color: var(--muted)`, with `X` in `color: var(--ink); font-weight: 600`). For `0` items, renders `0 páginas` with both directional buttons disabled.
     - `Próxima` button: icon-only chevron-right (`16px`) with `aria-label="Próxima página"`. Disabled (`disabled`) on page `totalPages` or when `totalPages <= 1`.
   - **Strict synchronization with bottom `#296` `Pagination`**:
     - Both controls read from and dispatch to the exact same exam page state (`currentPage`, `pageSize`, `totalItems`, `totalPages = Math.ceil(totalItems / pageSize)`).
     - Activating `Anterior` / `Próxima` in the top toolbar updates the bottom `#296` `Pagination` immediately, resets `ScrollArea.scrollTop` to the top of the new page (preserving per-exam scroll semantics on exam switch per `FR-10`), and announces the new page/range once via the shared polite live region.
     - Activating any page button in the bottom `#296` `Pagination` updates the top toolbar's range summary and `Página X de Y` immediately.
     - Shrinking `totalPages` (for example, increasing `Questões por página` from `2` to `20`) clamps `currentPage` via the shared `clampPage` rule (`#296`).

---

## 4. `Display Options` (`Exibição`) popover anatomy

The popover is a **non-modal anchored dialog** (`role="dialog"`) aligned to the inline-end edge of the `Exibição` trigger (`top: calc(100% + var(--space-8))`; clamped within the viewport). Width: `320px` target (`width: min(320px, calc(100vw - 32px))`).

```text
┌──────────────────────────────────────────────┐
│ Exibição                                  ×  │  ← Header (title + optional close btn)
├──────────────────────────────────────────────┤
│ Questões por página                          │
│ [ 2 ] [ 5 ] [ 10 ] [ 20 ] [ 50 ]             │  ← Segmented radiogroup (default: 2)
├──────────────────────────────────────────────┤
│ Ordem das questões                           │
│ [ Original ] [ Inversa ] [ Aleatória ]       │  ← Segmented radiogroup (default: Original)
│ [ ↻ Reembaralhar questões ]                  │  ← Shown/enabled only when Aleatória
├──────────────────────────────────────────────┤
│ Ordem das alternativas                       │
│ [ Original ] [ Aleatória ]                   │  ← Segmented radiogroup (default: Original)
│ [ ↻ Reembaralhar alternativas ]              │  ← Shown/enabled only when Aleatória
│ ℹ Itens com referência à ordem ou textos     │  ← Accessible inline note (always clear
│   compartilhados preservam a ordem original. │    when Aleatória or when items guarded)
├──────────────────────────────────────────────┤
│ [ Restaurar padrão ]                         │  ← Footer action (disabled when default)
└──────────────────────────────────────────────┘
```

### 4.1 Popover sections and controls

1. **Header (`.ql-popover-header`)**:
   - Heading (`<h3 id="display-options-title">` or `<p>`): `Exibição` (`14px / 20px`, weight `600`, `--ink`).
   - Close button (`<button type="button" aria-label="Fechar opções de exibição">`): `32×32px` desktop (`44×44px` on `pointer: coarse`), `×` icon (`16px`).
2. **Section 1 — `Questões por página`**:
   - Group label: `Questões por página` (`12px / 18px`, weight `600`, `--muted`).
   - Options: **`2`**, **`5`**, **`10`**, **`20`**, **`50`** (default: **`2`**, matching approved `FR-09` / `D-03`).
   - Presentation: 5-column segmented control (`display: grid; grid-template-columns: repeat(5, minmax(0, 1fr))`, `gap: var(--space-4)`, `padding: 3px`, `background: var(--canvas)`, `border-radius: var(--radius-control)`, `border: 1px solid var(--line)`).
   - Active segment: `background: var(--surface)` (or `var(--primary)` with `color: var(--on-primary)` — see §7 token mapping), `font-weight: 600`, `border: 1px solid var(--control-border)` (or primary fill) so active state is unmistakable without relying on color alone.
   - Page anchoring rule: When changing page size, preserve the first currently visible question's index in the active order (`newPage = Math.floor(firstVisibleIndex / newPageSize) + 1`, clamped to `[1, newTotalPages]`) so the student does not lose their place.
3. **Section 2 — `Ordem das questões`**:
   - Group label: `Ordem das questões`.
   - Options: **`Original`** (default), **`Inversa`**, **`Aleatória`**.
   - Presentation: 3-column segmented control (`grid-template-columns: repeat(3, minmax(0, 1fr))`).
   - Explicit **`Reembaralhar questões`** action:
     - Rendered and enabled **only when `Ordem das questões` is `Aleatória`** (hidden via `hidden` when `Original` or `Inversa` to avoid disabled clutter).
     - Native `<button type="button" class="ql-reshuffle-btn">` with compact refresh/shuffle icon (`16px`) + `Reembaralhar questões`.
     - Generates a fresh deterministic/seeded permutation of the exam's question order (distinct from the immediately preceding permutation when `totalItems > 1`), resets to page `1` (or documents consistent top-of-stream reset), and announces the update in the live region.
     - **Shared-stimulus grouping invariant**: Questions sharing a `SharedStimulus` block (`BR-05`) keep their stimulus association intact; if a group must stay contiguous in source order, the group moves as a unit or remains ordered within its stimulus block rather than splitting a passage from its questions.
4. **Section 3 — `Ordem das alternativas`**:
   - Group label: `Ordem das alternativas`.
   - Options: **`Original`** (default), **`Aleatória`**.
   - Presentation: 2-column segmented control (`grid-template-columns: repeat(2, minmax(0, 1fr))`).
   - Explicit **`Reembaralhar alternativas`** action:
     - Rendered and enabled **only when `Ordem das alternativas` is `Aleatória`** (hidden when `Original`).
     - Native `<button type="button" class="ql-reshuffle-btn">` with icon + `Reembaralhar alternativas`.
     - Re-permutes eligible alternatives across the exam while keeping each option's stable source key/ID intact so draft selections, eliminations, and verified answer-key grading remain 100% accurate.
   - **Accessible inline source-fidelity note (`.ql-order-note`)**:
     - Visible when `Ordem das alternativas` is `Aleatória` (or when `Ordem das questões` is `Aleatória` and the current exam contains grouped/shared-stimulus items).
     - Uses an info icon (`16px`, `aria-hidden="true"`) + readable `12px / 18px` muted/ink text inside a subtle `--canvas` container (`padding: 8px 10px`, `border-radius: var(--radius-control)`, `border: 1px solid var(--line)`):
       > *Alternativas dependentes de ordem (ex.: "todas as anteriores") e questões agrupadas por texto compartilhado preservam a ordem original.*
     - Linked via `aria-describedby` to the `Ordem das alternativas` radiogroup so assistive technology surfaces the safeguard automatically without blocking interaction.
5. **Footer — `Restaurar padrão`**:
   - Separated by `border-top: 1px solid var(--line)`, `padding-top: var(--space-10)`.
   - Native `<button type="button" class="ql-reset-btn">Restaurar padrão</button>`.
   - **Disabled** (`disabled`) when all settings are already at defaults (`pageSize === 2`, `questionOrder === 'original'`, `alternativeOrder === 'original'`).
   - **Behavior**: Resets `pageSize` to `2`, `questionOrder` to `'original'`, and `alternativeOrder` to `'original'`. **Must not** clear or modify any question's selected draft option, eliminated options, submitted answer, or correction feedback (`BR-07`, `FR-10`).

---

## 5. Responsive behavior and viewport matrix

The toolbar and popover must maintain **zero horizontal overflow (`0px`)** across all required viewports (`1920×1080`, `1280×800`, `768×1024`, `960×432`, `390×844`, `320×640`) in both sidebar-open and sidebar-closed states, and at `200%` zoom (`WCAG 1.4.10`).

| Viewport / container | Reading width (`@container reading`) | Toolbar layout | Compact pagination | Popover geometry | Touch targets |
| --- | --- | --- | --- | --- | --- |
| `1920×1080` & `1280×800` (open/closed) | `>= 560px` (`780px` max container) | Single horizontal row: left slot (`justify-content: space-between`) + right slot (`Exibição` + compact pagination). | `‹` `Página 1 de 35` `›` inline on the right. | Anchored below `Exibição`, aligned to trigger inline-end (`width: 320px`). | `36px`–`40px` desktop (`--button-min: 40px` for pagination/primary controls). |
| `768×1024` (tablet) | `>= 560px` (closed) / drawer overlay (open) | Single horizontal row when space permits; wraps cleanly to 2 rows only if non-default badge + long range exceed line width. | `‹` `Página 1 de 35` `›`. | Anchored below `Exibição`, clamped `>= 16px` from viewport edges. | `>= 44×44px` on `@media (pointer: coarse)`. |
| `960×432` (mobile landscape) | `>= 560px` (short height `432px`) | Single horizontal row. | `‹` `Página 1 de 35` `›`. | Viewport-clamped with `max-height: calc(100dvh - 32px); overflow-y: auto` so `Restaurar padrão` stays reachable. | `>= 44×44px` on `@media (pointer: coarse)`. |
| `390×844` (mobile standard) | `< 560px` (`358px` inner width) | Clean 2-row flex wrap (`flex-wrap: wrap`): Row 1 = range summary + non-default badge; Row 2 = `Exibição` trigger on start + compact pagination on end (`justify-content: space-between`). | `‹` `1 / 35` or `Página 1 de 35` (tabular-nums, `white-space: nowrap`). | Clamped to `width: min(320px, calc(100vw - 32px))`, shifted horizontally so neither edge clips outside `16px` viewport inset. | `>= 44×44px` for trigger, `Anterior`, `Próxima`, segmented options, reshuffle, close, and reset. |
| `320×640` (mobile narrow) | `< 560px` (`288px` inner width) | Clean 2-row wrap with `min-width: 0`; if Row 2 tightens, compact pagination uses `1 / 35` (`aria-label="Página 1 de 35"`) so `Exibição` + `‹ 1 / 35 ›` fit without overflow. | `‹` `1 / 35` `›` (`aria-label` retains full `Página 1 de 35`). | Full inner width (`calc(100vw - 24px)`, `296px`), scrollable if taller than viewport; segmented labels wrap cleanly or use `font-size: 12px` without clipping. | `>= 44×44px` on all interactive controls (`@media (pointer: coarse)`). |

### Clamping and z-index rules

- **Popover z-index**: `z-index: 15` (above reading content and `ScrollToTop`, and below the `<= 1023px` overlay `Sidebar` drawer at `z-index: 20` in [`app.css`](../11-interactive-prototype/css/app.css); opening the overlay sidebar should also close any open `Exibição` popover so it never competes with the drawer backdrop at `z-index: 10`).
- **Viewport clamping**: In `#334`, compute popover `inset-inline-start` / `inset-block-start` (or CSS `right: 0` with runtime flip/clamp against `window.innerWidth` and `window.innerHeight` with `12px`–`16px` margin) so the popover never overflows left, right, or bottom edges on `320px` or `960×432`.

---

## 6. Semantic HTML, ARIA, keyboard, and live announcements

### 6.1 Reference markup structure

```html
<div class="ql-toolbar" role="region" aria-label="Exibição e paginação da lista de questões">
  <div class="ql-toolbar-start">
    <p class="ql-range" id="ql-range">Questões 1–2 de 70</p>
    <span class="ql-modified-badge" id="ql-modified-badge" hidden>Personalizado</span>
  </div>

  <div class="ql-toolbar-end">
    <div class="ql-display-wrap">
      <button
        type="button"
        class="ql-display-trigger"
        id="ql-display-trigger"
        aria-haspopup="dialog"
        aria-expanded="false"
        aria-controls="ql-display-popover"
      >
        <svg class="icon" aria-hidden="true" viewBox="0 0 24 24">...</svg>
        <span>Exibição</span>
        <span class="ql-trigger-dot" aria-hidden="true" hidden></span>
      </button>

      <div
        class="ql-popover"
        id="ql-display-popover"
        role="dialog"
        aria-modal="false"
        aria-labelledby="ql-display-title"
        hidden
      >
        <div class="ql-popover-header">
          <h3 id="ql-display-title">Exibição</h3>
          <button type="button" class="ql-popover-close" aria-label="Fechar opções de exibição">×</button>
        </div>

        <div class="ql-group">
          <span class="ql-group-label" id="ql-pagesize-label">Questões por página</span>
          <div class="ql-segmented ql-segmented-5" role="radiogroup" aria-labelledby="ql-pagesize-label">
            <button type="button" role="radio" aria-checked="true" tabindex="0" data-page-size="2">2</button>
            <button type="button" role="radio" aria-checked="false" tabindex="-1" data-page-size="5">5</button>
            <button type="button" role="radio" aria-checked="false" tabindex="-1" data-page-size="10">10</button>
            <button type="button" role="radio" aria-checked="false" tabindex="-1" data-page-size="20">20</button>
            <button type="button" role="radio" aria-checked="false" tabindex="-1" data-page-size="50">50</button>
          </div>
        </div>

        <div class="ql-group">
          <span class="ql-group-label" id="ql-qorder-label">Ordem das questões</span>
          <div class="ql-segmented ql-segmented-3" role="radiogroup" aria-labelledby="ql-qorder-label">
            <button type="button" role="radio" aria-checked="true" tabindex="0" data-question-order="original">Original</button>
            <button type="button" role="radio" aria-checked="false" tabindex="-1" data-question-order="reverse">Inversa</button>
            <button type="button" role="radio" aria-checked="false" tabindex="-1" data-question-order="random">Aleatória</button>
          </div>
          <button type="button" class="ql-reshuffle-btn" id="ql-reshuffle-questions" hidden>
            <svg class="icon" aria-hidden="true" viewBox="0 0 24 24">...</svg>
            <span>Reembaralhar questões</span>
          </button>
        </div>

        <div class="ql-group">
          <span class="ql-group-label" id="ql-aorder-label">Ordem das alternativas</span>
          <div class="ql-segmented ql-segmented-2" role="radiogroup" aria-labelledby="ql-aorder-label" aria-describedby="ql-order-note">
            <button type="button" role="radio" aria-checked="true" tabindex="0" data-alt-order="original">Original</button>
            <button type="button" role="radio" aria-checked="false" tabindex="-1" data-alt-order="random">Aleatória</button>
          </div>
          <button type="button" class="ql-reshuffle-btn" id="ql-reshuffle-alternatives" hidden>
            <svg class="icon" aria-hidden="true" viewBox="0 0 24 24">...</svg>
            <span>Reembaralhar alternativas</span>
          </button>
          <p class="ql-order-note" id="ql-order-note" hidden>
            Alternativas dependentes de ordem e questões agrupadas por texto compartilhado preservam a ordem original.
          </p>
        </div>

        <div class="ql-popover-footer">
          <button type="button" class="ql-reset-btn" id="ql-reset-display" disabled>Restaurar padrão</button>
        </div>
      </div>
    </div>

    <nav class="ql-pagination-compact" aria-label="Paginação superior">
      <button type="button" class="pg ql-pg-btn" aria-label="Página anterior" disabled>‹</button>
      <span class="ql-pg-indicator" aria-label="Página 1 de 35">Página <strong>1</strong> de 35</span>
      <button type="button" class="pg ql-pg-btn" aria-label="Próxima página">›</button>
    </nav>
  </div>

  <div class="sr" id="ql-live" role="status" aria-live="polite" aria-atomic="true"></div>
</div>
```

*(Note: Native `<fieldset><legend>` with `<input type="radio">` is an equally valid semantic implementation in `#334` as long as roving/arrow-key navigation, visible `:focus-visible` ring, and `aria-checked`/checked state parity are preserved.)*

### 6.2 Keyboard and dismissal contract

| Interaction | Expected behavior |
| --- | --- |
| Activate `Exibição` (`Enter`, `Space`, click) | Toggles popover open/closed, updates `aria-expanded`. On open, moves focus to the first interactive control inside the popover (or the checked option in `Questões por página`). |
| `Escape` while popover is open | Closes popover immediately (`hidden`, `aria-expanded="false"`), stops propagation so an overlay drawer or other listener is unaffected, and **returns focus to `#ql-display-trigger`**. |
| Click / pointer-down outside popover and trigger | Closes popover without moving focus back to trigger (preserving the user's clicked target) and without clearing state. |
| `Tab` / `Shift+Tab` inside popover | Moves sequentially through the close button, the 3 `role="radiogroup"` controls (one tab stop per group via roving `tabindex`), visible reshuffle buttons, and `Restaurar padrão`. Tabbing past the last control closes the popover naturally or wraps cleanly (document chosen behavior in `#334` tests; non-modal tab-out dismissal matches Linear/WAI-ARIA disclosure patterns). |
| `ArrowLeft` / `ArrowRight` / `ArrowUp` / `ArrowDown` inside a `role="radiogroup"` | Moves selection and updates `aria-checked="true"` + roving `tabindex="0"` immediately (standard WAI-ARIA APG Radio Group pattern). |
| `Anterior` / `Próxima` in top compact pagination | Navigates one page backward/forward, updates both top and bottom pagination, and keeps focus predictable (if a boundary button becomes `disabled`, do not lose focus to `<body>`). |

### 6.3 Live-region announcements (`role="status"` / `aria-live="polite"`)

Announce state changes concisely in Portuguese (Brazil) inside the single polite live region (`#ql-live`), replacing prior text cleanly:

- Page change: `Página 2 de 35. Questões 3 a 4 de 70.`
- Page size change: `Exibindo 10 questões por página. Questões 1 a 10 de 70.`
- Question order change: `Ordem das questões: Aleatória. Questões 1 a 2 de 70.`
- Question reshuffle: `Questões reembaralhadas. Página 1 de 35.`
- Alternative order change: `Ordem das alternativas: Aleatória.`
- Alternative reshuffle: `Alternativas reembaralhadas.`
- Reset defaults: `Exibição restaurada para o padrão: 2 questões por página, ordem original.`

---

## 7. Canonical token mapping (light & dark) and motion

All styling uses existing canonical tokens from [`project/tokens.json`](project/tokens.json). No new canonical tokens are added by this draft.

| Element / state | Property | Canonical token | Light value | Dark value | Contrast / rule |
| --- | --- | --- | --- | --- | --- |
| Toolbar container | `background`, `border-block` | `--surface`, `--line` | `#FDFDFD`, `#EBEBEB` | `#1A1A1A`, `#2E2E2E` | Flat by default; decorative divider only |
| Range summary text | `color` | `--ink` / `--muted` | `#111111` / `#5F5F5F` | `#ECECE8` / `#A3A3A3` | `>= 4.5:1` on `--surface` |
| Non-default badge | `background`, `color` | `--accent-soft`, `--accent` | `#ebf1ff`, `#1d56e8` | `#15233A`, `#6e9bff` | Paired with text label (never color alone) |
| `Exibição` trigger (rest) | `background`, `border-color`, `color` | `--surface`, `--control-border`, `--ink` | `#FDFDFD`, `#808080`, `#111111` | `#1A1A1A`, `#777777`, `#ECECE8` | `>= 3:1` control boundary, `>= 4.5:1` text |
| `Exibição` trigger (hover / open) | `background` | `--hover` / `--selected` | `#EEEEEE` / `#E2E2E2` | `#252525` / `#2C2C2C` | Clear tonal state |
| Popover surface | `background`, `border`, `box-shadow` | `--surface`, `--control-border` (or `--line`), `--shadow-tooltip` | `#FDFDFD`, `#808080`, `0 2px 8px rgba(10,10,10,0.18)` | `#1A1A1A`, `#777777`, `0 2px 8px rgba(0,0,0,0.6)` | Floating layer shadow only; high-contrast border in dark mode |
| Segmented track | `background`, `border` | `--canvas`, `--line` | `#F7F7F7`, `#EBEBEB` | `#0A0A0A`, `#2E2E2E` | Subtle recessed track |
| Segmented option (selected) | `background`, `color`, `border` | `--primary`, `--on-primary` (or `--surface` + `--control-border`) | `#070707`, `#FFFFFF` | `#FFFFFF`, `#111111` | Unambiguous active state in both themes + `aria-checked="true"` |
| Reshuffle / Reset buttons | `background`, `border`, `color` | `--surface`, `--control-border`, `--ink` | `#FDFDFD`, `#808080`, `#111111` | `#1A1A1A`, `#777777`, `#ECECE8` | Disabled uses `--muted` text, `opacity` avoided on enabled controls |
| Inline order-fidelity note | `background`, `border`, `color` | `--canvas`, `--line`, `--muted` | `#F7F7F7`, `#EBEBEB`, `#5F5F5F` | `#0A0A0A`, `#2E2E2E`, `#A3A3A3` | Readable `>= 4.5:1` muted text on `--canvas` |
| Focus ring (all controls) | `outline` | `--accent` | `2px solid #1d56e8` | `2px solid #6e9bff` | `outline-offset: 2px`, `:focus-visible` |
| Forced colors | `border`, `outline` | `CanvasText`, `Highlight` | System | System | Active radio uses `Highlight` / `2px solid` border |

### Motion and `prefers-reduced-motion`

- Follows Tier 1 Restrained Functional motion from [`MOTION.md`](../../../MOTION.md) and [`tokens.json`](project/tokens.json):
  - Hover / press transitions: `--motion-hover` (`120ms`), `--motion-pressed` (`80ms`), `--ease-standard` (`cubic-bezier(0.2, 0, 0, 1)`).
  - Popover enter: opacity `0 -> 1` and subtle `translateY(calc(-1 * var(--motion-distance-sm))) -> 0` (`-6px -> 0`) over `--motion-expand` (`220ms`) with `--ease-decelerate`.
  - Popover exit: opacity `1 -> 0` over `--motion-collapse` (`200ms`) with `--ease-accelerate` (or immediate hide when dismissed by `Escape` / outside click so focus return feels crisp).
- **`@media (prefers-reduced-motion: reduce)`**: All popover and button transitions/animations resolve to `0s` / `none` (instant show/hide, no vertical translation).

---

## 8. Handoff to `#334` (Interactive Prototype implementation)

When implementing this specification in [`11-interactive-prototype/`](../11-interactive-prototype/) under `#334`:

1. **State model (`js/state.js`)**:
   - Store per-exam (or workspace-scoped, matching `#328`) display state: `pageSize` (`2 | 5 | 10 | 20 | 50`, default `2`), `questionOrder` (`'original' | 'reverse' | 'random'`, default `'original'`), `questionSeed` / permutation array, `alternativeOrder` (`'original' | 'random'`, default `'original'`), and `alternativeSeed` / per-question permutation map.
   - Keep answers, eliminations, and submission states keyed by stable `question.id` and `option.id` (never by rendered index) so reordering, reshuffling, changing page size, or clicking `Restaurar padrão` never clears or corrupts session state.
   - Respect order-dependent alternative guards and shared-stimulus grouping (`BR-05`) before applying alternative/question randomization.
2. **UI & synchronization (`js/app.js`, `css/app.css`)**:
   - Render `.ql-toolbar` between `.exam-header` and the first stimulus/question inside `#page`.
   - Bind both `.ql-pagination-compact` and the bottom `.pagination` to the same page-change handler and `#296` `clampPage` helper.
   - Clamp `#ql-display-popover` inside the viewport on open and on window resize; close it when the overlay sidebar opens.
3. **Verification gates to run in `#334` (and `#164`/`#311`)**:
   - Unit tests (`node --test tests/state.test.mjs`): page-size transitions (`2/5/10/20/50`), page clamping, `Original`/`Inversa`/`Aleatória` question order, `Original`/`Aleatória` alternative order, explicit reshuffles, order-dependent/grouped preservation, and `Restaurar padrão` preserving answers/eliminations.
   - Browser verification (`node tests/browser-verify.mjs`): light/dark captures at `1920×1080`, `1280×800`, `768×1024`, `960×432`, `390×844`, `320×640` with `0` horizontal overflow, top/bottom pagination sync, keyboard `Escape` + focus return, click-outside dismissal, `>= 44×44px` coarse touch targets, `prefers-reduced-motion`, and `0` answer-key leaks (`node scripts/leak-scan.mjs`).
   - Do not modify canonical `tokens.json` or claim owner approval without explicit sign-off on `#333` and `#279`.
