# v0.1.0 Component Anatomy Contracts & Reference Mapping

Status: **Draft — pending owner review (#328)**  
Release: `v0.1.0 Learning Workspace` (Milestone #1) · Stage: `08 Design System` · Issue: `#328` (`0i4xhj0lk`)

> **Scope & Governance Boundary**
> - This document specifies the normative anatomy, state, accessibility, sizing, token, and reference contracts for the **12 release-critical components** used in v0.1.0 so separate agents render the same UI.
> - It complements `#279` (Design System parent), `#323` (adaptive app-shell & reading-page layout), `#324` (prototype integration), `#296` (closed Pagination family), and `#317` (ScrollToTop).
> - It does **not** rebuild the 102-card gallery, redo the `#296` Pagination family, duplicate canonical tokens in `project/tokens.json` or `project/catalog/catalog-manifest.json`, or approve pending owner gates (`#300` color, `#308` brand, `#309` design stage, `#329` motion, `#311` cross-surface validation).
> - **Source-of-truth precedence:** Owner instruction > Approved Define (`02-define/spec.md`, FR-01..15, BR-01..09, NFR-01..08) > Canonical tokens (`project/tokens.json`) & component contracts > Derived snapshots (`DESIGN.md`, `MOTION.md`, `.impeccable/design.json`) > Historical/external references.
> - **Contrast baseline:** All token pairings referenced below inherit canonical light/dark values from `project/tokens.json` (verified by `tools/contrast.py`: 116/116 pairs pass — light minimum `4.72:1` text / `3.05:1` UI boundary; dark minimum `4.87:1` text / `3.12:1` UI boundary). Color is **never** the sole indicator of state (WCAG 2.2 SC 1.4.1).

---

## 1. Release-Critical Component Inventory

| # | Component | Canonical DS Path | Prototype Implementation Path | Owner / Stage |
| --- | --- | --- | --- | --- |
| 1 | **Sidebar & SidebarToggle** (incl. Drawer `<1024px`) | `project/components/Sidebar/README.md`, `SidebarToggle/README.md`, `Drawer/README.md` | `11-interactive-prototype/index.html` (`#sidebar`, `#sidebar-close`, `#sidebar-open`, `#backdrop`), `js/app.js` (`applyShell`, `setSidebar`, `trapDrawerFocus`), `css/app.css`, `css/native-components.css` | 08 DS (`#279`, `#323`, `#328`) · 11 Prototype (`#324`, `#312`) |
| 2 | **ExamNavigationItem** | `project/components/ExamNavigationItem/README.md` | `11-interactive-prototype/js/app.js` (`renderSidebar`, `examMonogram`), `css/app.css` (`.exam`, `.monogram`), `css/native-components.css` | 08 DS (`#279`, `#328`) · 11 Prototype (`#324`) |
| 3 | **Breadcrumb / BreadcrumbLinks** | `project/components/Breadcrumb/README.md`, `BreadcrumbLinks/README.md` | `11-interactive-prototype/index.html` (`nav.breadcrumb`, `#breadcrumb`), `js/app.js` (`renderBreadcrumb`), `css/app.css`, `css/native-components.css` | 08 DS (`#279`, `#328`) · 11 Prototype (`#324`) |
| 4 | **ExamHeader (Page Header)** | `project/components/ExamHeader/README.md` | `11-interactive-prototype/js/app.js` (`renderPage` → `header.exam-header`, `dataNote`), `css/app.css`, `css/native-components.css` | 08 DS (`#279`, `#323`, `#328`) · 11 Prototype (`#324`) |
| 5 | **Question Header & Metadata** | `project/components/Question/README.md` | `11-interactive-prototype/js/app.js` (`renderQuestion` → `.q-id`, `relationChips`, `openRel`), `css/app.css`, `css/native-components.css` | 08 DS (`#279`, `#328`) · 11 Prototype (`#324`) |
| 6 | **AnswerOption / RadioGroup** | `project/components/AnswerOption/README.md`, `RadioGroup/README.md` | `11-interactive-prototype/js/app.js` (`renderQuestion` → `fieldset.options`, `.opt`, `label.choice`, `syncQuestion`), `css/app.css`, `css/native-components.css` | 08 DS (`#279`, `#328`) · 11 Prototype (`#324`) |
| 7 | **Contextual Scissors (Elimination Control)** | `project/components/AnswerOption/README.md`, `Toggle/README.md` | `11-interactive-prototype/js/app.js` (`button.cut`, `onEliminate`, `syncQuestion`), `css/app.css` (`.cut`, `@keyframes cut-a/b`), `css/native-components.css` | 08 DS (`#279`, `#328`) · 09 Motion (`#329`) · 11 Prototype (`#324`) |
| 8 | **QuestionActions (Answer / Retry / Explanation)** | `project/components/QuestionActions/README.md`, `Button/README.md`, `Solution/README.md` | `11-interactive-prototype/js/app.js` (`.actions`, `[data-act="answer"|"retry"|"explain"]`, `onAnswer`, `onRetry`, `toggleExpl`, `.solution`), `css/app.css`, `css/native-components.css` | 08 DS (`#279`, `#328`) · 11 Prototype (`#324`) |
| 9 | **FeedbackStatus & Source Disclosure** | `project/components/FeedbackStatus/README.md`, `Question/README.md` | `11-interactive-prototype/js/app.js` (`statusBox`, `feedback`, `provenanceText`, `details.q-source`), `css/app.css`, `css/native-components.css` | 08 DS (`#279`, `#328`) · 11 Prototype (`#324`) |
| 10 | **Pagination** | `project/components/Pagination/README.md` (`#296` family) | `11-interactive-prototype/js/app.js` (`renderPagination`, `goPage`), `js/state.js` (`pageCount`, `pageWindow`), `css/app.css`, `css/native-components.css` | 08 DS (`#296` closed, `#279`) · 11 Prototype (`#324` integration) |
| 11 | **Tooltip** | `project/components/Tooltip/README.md` | `11-interactive-prototype/js/app.js` (`dismissTips`, `.has-tip`), `css/app.css` (`.tip`), `css/native-components.css` (`[data-domain-tooltip]`) | 08 DS (`#279`, `#328`) · 09 Motion (`#329`) · 11 Prototype (`#324`) |
| 12 | **ScrollToTop** | `project/components/ScrollToTop/README.md` (`#317`) | `11-interactive-prototype/index.html` (`.scroll-to-top-region`, `button.scroll-to-top`), `js/scroll-to-top.js`, `css/scroll-to-top.css` | 08 DS (`#317`, `#279`) · 11 Prototype (`#317`, `#324` reuse only) |

> All paths under `project/` are relative to `artifacts/v0.1.0/08-design-system/`; prototype paths are relative to `artifacts/v0.1.0/`.

---

## 2. Component Anatomy & Behavioral Contracts

> **2026-12-08 (#354):** section 2.1 below describes the previous zero-track sidebar. It is superseded by Sidebar 1.1.0: see `project/components/Sidebar/README.md` and `sidebar-annotated-spec.html` (264px / 56px rail / drawer, localized labels `Recolher sidebar`, `Expandir sidebar`, `Abrir navegação`).

### 2.1 Sidebar & SidebarToggle (with Drawer `<1024px`)

- **Paths & Owner:** DS `project/components/{Sidebar,SidebarToggle,Drawer}/README.md` · Prototype `index.html`, `js/app.js`, `css/app.css` · Owner: 08 DS (`#279`, `#323`, `#328`) / 11 Prototype (`#324`).
- **Anatomy & Slots:**
  - `Sidebar` (`<aside id="sidebar">`): `header` (`min-height: var(--topbar-height)`), `brandSlot` (static 28px logo SVG + `Exams` wordmark when expanded), `closeTrigger` (`SidebarToggle`, right-aligned `PanelLeft` 22px stroke `1.6`), `sectionLabel` (`<h2>` "Provas"), `examList` (`<ul aria-labelledby="exams-label">`), `footer` (`dataBadge` provenance indicator + `themeToggle` button).
  - `Backdrop` (`<button class="backdrop" tabindex="-1">`): rendered only in narrow overlay mode (`<=1023px`) when open.
  - `CollapsedOpenTrigger` (`#sidebar-open` in TopBar): `logo-swap` container layering 28px Exams logo (rest) and 22px `PanelLeft` icon (hover/focus-visible) in the same box with `0px` layout shift, plus right-aligned Tooltip.
- **Variants:**
  - `docked` (`>=1024px`): in-flow grid column (`--sidebar-width: 280px`; `256px` under `#323` evaluation only, not yet approved).
  - `drawer` (`<=1023px`): fixed overlay (`--drawer-width: min(280px, 85%)`) with `--shadow-drawer` and `--backdrop`.
  - `closed`: **zero track** (`0px`, `display: none`). No collapsed icon rail, no divider, no right panel (FR-11, BR-08).
- **Sizing & Touch Targets:**
  - Header min-height: `--topbar-height` (`60px`; `56px` under `#323` evaluation).
  - Toggle hit target: `--rail` (`36×36px`) on fine pointer; **`44×44px`** on `@media (pointer: coarse)`.
  - Theme button min-height: `--button-min` (`40px` fine; **`44px`** coarse).
- **State Matrix:**
  - *Applicable:* `expanded-docked`, `expanded-drawer`, `collapsed` (zero track + single TopBar reopen control), `toggle-hover`, `toggle-pressed`, `toggle-focus-visible`, `empty-list`, `error-list`.
  - *Not applicable:* `icon-rail` (prohibited by FR-11), `indeterminate`, `multi-select`, `invalid`.
- **Semantic HTML & ARIA:**
  - `<aside id="sidebar" aria-label="Provas">`; dynamically `role="complementary"` when docked, `role="dialog" aria-modal="true"` when overlay drawer. While drawer is open, `#workspace` sets `inert`.
  - Exactly **one visible toggle per state**: `#sidebar-close` (`aria-controls="sidebar" aria-expanded="true"`) when open; `#sidebar-open` (`aria-controls="sidebar" aria-expanded="false"`) when closed (`hidden` when open).
  - *Localization alignment note (`#324`/`#311`):* Current prototype uses English `Close sidebar` / `Open sidebar` on toggles while the UI is `pt-BR`; verify localized labels or explicit bilingual policy before `#311` sign-off.
- **Keyboard, Focus & Touch:**
  - Starts **open** on all viewports; only explicit toggle, backdrop click, or `Escape` (drawer) closes it. Selecting an exam, resizing, or toggling theme **never** closes it (BR-08).
  - Closing moves focus to `#sidebar-open`; opening moves focus to `#sidebar-close` (with `preventScroll: true`).
  - Narrow drawer traps `Tab` / `Shift+Tab` inside `#sidebar`; `Escape` dismisses drawer and restores focus to `#sidebar-open`.
  - Touch (`pointer: coarse`): tapping collapsed logo opens directly without hover swap; tooltip hidden on coarse pointer.
- **Long-Label, Disabled & Error States:**
  - Sidebar scrolls vertically (`overflow: auto`, `min-height: 0`) if exam list grows; `data-badge` wraps with `overflow-wrap: anywhere` and switches to `.is-error` (`--incorrect` on `--incorrect-soft`) on local load failure.
  - Empty/error dataset renders an explicit Portuguese notice inside `#exam-list` without inventing placeholder exams.
- **WCAG AA Contrast Tokens:** Surface `--canvas` (or `color-mix` nav tint), text/icon `--ink`, muted labels `--muted`, divider `--line` (decorative only), focus ring `2px solid var(--accent)` (`outline-offset: 2px`), error badge `--incorrect` on `--incorrect-soft`.

---

### 2.2 ExamNavigationItem

- **Paths & Owner:** DS `project/components/ExamNavigationItem/README.md` · Prototype `js/app.js` (`renderSidebar`, `examMonogram`), `css/app.css` (`.exam`), `css/native-components.css` · Owner: 08 DS (`#279`, `#328`) / 11 Prototype (`#324`).
- **Anatomy & Slots:**
  - `<li>` wrapper containing `<button type="button" class="exam" data-exam="<id>">` with:
    1. `monogram` (`span.monogram`, `aria-hidden="true"`, `data-tone="0..5"`, single uppercase initial).
    2. `textStack` (`span.exam-text`): `name` (`span.exam-name`, contest + year), `meta` (`span.exam-meta`, shortRole + available count), optional `srFullRole` (`span.sr` when `role !== shortRole`).
- **Variants:** `default` (unselected), `current` (`aria-current="page"`). Monogram color tones `0..5` are decorative entity identity only—never correctness or status.
- **Sizing & Touch Targets:**
  - Width `100%`, `min-height: 54px–56px` (exceeds `44×44px` on all pointers), `gap: 10px`, padding `8px`–`10px 8px`, monogram `32×32px` (`--monogram`).
  - Radius: canonical `--radius-control` (`10px`) for row, `--radius-monogram` (`11px`) for monogram. *(Note: prototype Grok Bot override uses `14px` row / `50%` monogram; reconcile under `#324`/`#308`.)*
- **State Matrix:**
  - *Applicable:* `default`, `hover` (`--hover`), `pressed` (`--selected`, `--scale-pressed`), `current` (`--selected` fill + weight `600` + `aria-current="page"`), `focus-visible` (`2px solid var(--accent)`), `current+focus`, `disabled/unavailable`.
  - *Not applicable:* `checked`, `invalid`, `indeterminate`, `expanded`.
- **Semantic HTML & ARIA:** Native `<button type="button">` inside `<ul><li>`; `aria-current="page"` on active exam; `title` carries full contest + full role + count for pointer hover; `span.sr` exposes full official role name when `shortRole` is displayed. No decorative chevron or permanent outline.
- **Keyboard, Focus & Touch:** `Tab` moves across items; `Enter`/`Space` activates and updates breadcrumb, header, count, and question list atomically while preserving per-exam page/scroll/responses (FR-10) and retaining focus on the activated item.
- **Long-Label, Disabled & Error States:** `min-width: 0; overflow-wrap: anywhere` allows multi-line wrapping; row grows vertically, never truncating role or count. Unavailable count distinguishes actual available vs official total (`N de M questões disponíveis`, BR-06).
- **WCAG AA Contrast Tokens:** `--ink` on `--canvas`/`--hover`/`--selected`; `--muted` for metadata; `--tile-ink` (`#0A0A0A`) on `--tile-*` (`>=4.87:1` in dark/light); `--accent` focus ring.

---

### 2.3 Breadcrumb / BreadcrumbLinks

- **Paths & Owner:** DS `project/components/Breadcrumb/README.md`, `BreadcrumbLinks/README.md` · Prototype `index.html` (`nav.breadcrumb`), `js/app.js` (`renderBreadcrumb`), `css/app.css` · Owner: 08 DS (`#279`, `#328`) / 11 Prototype (`#324`).
- **Anatomy & Slots:**
  - `<nav class="breadcrumb" aria-label="Contexto">` → `<ol id="breadcrumb">` → `<li><span>...</span></li>` separated by CSS `::before` literal `/` (`content: "/" / ""` so screen readers skip decorative slashes).
  - Canonical v0.1.0 trail: `Provas / Concurso / Ano / Cargo`.
- **Variants:**
  - `contextual-static` (**canonical for v0.1.0**, `Breadcrumb`): plain `<span>` items, **no links** because no authorized parent/collection route exists (FR-02).
  - `linked` / `collapsed` (`BreadcrumbLinks`): DS reference specimen for future releases only when real routes exist.
- **Sizing & Touch Targets:** Typography `--text-small` (`13px/20px`); gap `4px 8px`; TopBar `min-height: var(--topbar-height)`. Touch target is *not applicable* in v0.1.0 (non-interactive). If future `BreadcrumbLinks` are introduced, interactive links must meet `>=44×44px` hit area on coarse pointers.
- **State Matrix:**
  - *Applicable (v0.1.0):* `default` (ancestors `--muted` weight `400`), `current` (`aria-current="page"`, `--ink` weight `500–600`), `no-exam-loaded` (`Provas` only), `missing-metadata` (`Ano não informado` / `Cargo não informado`).
  - *Not applicable (v0.1.0):* `hover`, `pressed`, `focus`, `disabled`, `invalid`, `collapsed-menu` (all apply only to future `BreadcrumbLinks`).
- **Semantic HTML & ARIA:** `<nav aria-label="Contexto">` (omits redundant "navigation"); `<ol>` conveys hierarchy; final `<span>` carries `aria-current="page"`. Natural Portuguese capitalization; acronyms stay uppercase.
- **Keyboard, Focus & Touch:** Non-focusable in v0.1.0 (zero phantom tab stops).
- **Long-Label, Disabled & Error States:** `flex-wrap: wrap; min-width: 0; overflow-wrap: anywhere` wraps gracefully without dropping context or causing horizontal overflow at `320px`.
- **WCAG AA Contrast Tokens:** Ancestors `--muted` on `--surface`; current item `--ink` on `--surface`; separator muted-tinted decorative glyph.

---

### 2.4 ExamHeader (Page Header)

- **Paths & Owner:** DS `project/components/ExamHeader/README.md` · Prototype `js/app.js` (`renderPage` → `header.exam-header`), `css/app.css` · Owner: 08 DS (`#279`, `#323`, `#328`) / 11 Prototype (`#324`).
- **Anatomy & Slots:**
  - `<header class="exam-header">` scrolling inside `.page` (never sticky):
    1. `title` (`<h1 id="exam-title" tabindex="-1" data-scroll-to-top-focus>`): contest + year.
    2. `role` (`<p class="role">`): official role name or explicit fallback (`Cargo não informado na fonte`).
    3. `count` (`<p class="count">`): actual available count (`N questões` or `N de M questões disponíveis`, `font-variant-numeric: tabular-nums`).
    4. `dataNote` (`<p class="hint data-note">`): honest personal-use / synthetic provenance note.
- **Variants:** `default` (`>=560px` reading container) and `narrow` (`<560px` container). No extra "Questões" heading, filters, tabs, or score widgets (FR-02, NFR-08).
- **Sizing & Touch Targets:**
  - Title: `--text-exam-title` (`26px/32px`, weight `600`, `text-wrap: balance`); narrow `--text-exam-title-narrow` (`23px/28px`). *(Note: prototype `@container reading (min-width: 800px)` had a stale `36px` rule overridden by line 349 `26px`; keep canonical `26px/32px` until owner approves any scale change.)*
  - Role `14px/20px`, count `12px/18px`, bottom spacing `24px` (`20px` narrow) with `1px solid var(--line)` divider (or clean vertical rhythm per `#323`). Non-interactive; touch target not applicable.
- **State Matrix:**
  - *Applicable:* `default`, `subset-count`, `missing-role`, `local-data-note`, `synthetic-data-note`, `programmatic-focus` (from `ScrollToTop`).
  - *Not applicable:* `hover`, `pressed`, `selected`, `disabled`, `invalid`, `loading` (loading/error replaces `.page` via `SystemState`).
- **Semantic HTML & ARIA:** Single `<h1>` per page; `tabindex="-1"` + `data-scroll-to-top-focus` allows `ScrollToTop` to hand off focus cleanly without adding a Tab stop (`h1:focus { outline: none }` or subtle focus indicator on programmatic jump).
- **Keyboard, Focus & Touch:** Programmatic focus destination for `ScrollToTop`; no interactive controls inside header.
- **Long-Label, Disabled & Error States:** `overflow-wrap: anywhere` prevents horizontal overflow for long Brazilian contest/role titles. When `availableCount === 0`, header stays rendered and is followed by an explicit empty `SystemState` (`role="status"`).
- **WCAG AA Contrast Tokens:** `--ink` on `--surface` for `<h1>`; `--muted` on `--surface` for role, count, and data note.

---

### 2.5 Question Header & Metadata

- **Paths & Owner:** DS `project/components/Question/README.md` · Prototype `js/app.js` (`renderQuestion` → `.q-id`, `relationChips`, `openRel`), `css/app.css`, `css/native-components.css` · Owner: 08 DS (`#279`, `#328`) / 11 Prototype (`#324`).
- **Anatomy & Slots:**
  - `<article class="question" id="q-<id>" aria-labelledby="q-<id>-h">` in continuous vertical stream (no individual cards, `padding: 24px 0`, `border-bottom: 1px solid var(--line)`):
    1. `headerRow` (`.q-id`): `<h2 id="q-<id>-h" tabindex="-1">Questão N</h2>` + `metadataGroup` (`.q-rel` related-object chips for Discipline / Exam / Role, or explicit fallback `Classificação não informada na fonte`).
    2. `previewPopover` (`.rel-pop`, optional on chip click): `role="dialog"`, displays entity type, name, and live session counts from loaded data only (never navigates to a new screen).
    3. `statement` (`.statement`, `max-width: var(--measure-statement)` `74ch`): ordered source blocks (`text`, `code`, `table`, `image`, or `unsupported` fallback). Shared stimulus (`<section class="stimulus">`) precedes its associated questions in source order.
- **Variants:** `standard-classified`, `unclassified` (omits fabricated taxonomy), `with-shared-stimulus`, `missing-media` (inline `unavailable` banner before statement), `unsupported-format` (read-only options + `unsupported` notice).
- **Sizing & Touch Targets:**
  - `<h2>`: canonical `--text-question-title` (`20px/28px`, weight `600`; narrow `18px/26px`). *(Prototype line 356 overrides to `17px/24px`; align to canonical token in `#324`.)*
  - Interactive metadata chips (`.rel`): currently `min-height: 28px` (`36px` `<=560px`). **Contract requirement (`#324`):** interactive chips must reach **`>=44×44px`** hit target on `@media (pointer: coarse)` (or remain non-interactive plain text metadata if popovers are omitted).
- **State Matrix:**
  - *Applicable:* `default`, `chip-hover`, `chip-pressed`, `chip-expanded` (`aria-expanded="true"`), `chip-focus-visible`, `missing-classification`, `missing-media`, `unsupported-format`.
  - *Not applicable:* `selected`, `checked`, `invalid`, `loading`.
- **Semantic HTML & ARIA:**
  - `<article aria-labelledby="...">` with `<h2>` (`tabindex="-1"` so pagination can place focus on the first question heading on page change).
  - Related-object chips: `role="group" aria-label="Objetos relacionados"`, each `<button type="button" aria-expanded="false" aria-haspopup="dialog">`. Popover uses `role="dialog" aria-label="<Type>: <Name>"`.
  - Wide tables wrapped in `<div class="q-table" tabindex="0" role="region" aria-label="...">` for keyboard horizontal scroll; code rendered as `<pre><code>` text nodes only (BR-05: never `innerHTML` from source data).
- **Keyboard, Focus & Touch:** `Enter`/`Space` toggles chip popover; `Escape`, outside click, scroll, or resize closes it (`Escape` returns focus to trigger). Narrow viewports (`<=560px`) anchor popover to bottom sheet edge (`left/right/bottom: 8px`).
- **Long-Label, Disabled & Error States:** `overflow-wrap: anywhere` on heading, chips, code, and popover title. Missing media or unsupported block types render inline `FeedbackStatus` boxes without blocking other questions (FR-13, FR-14).
- **WCAG AA Contrast Tokens:** `--ink` on `--surface` for heading/statement; `--muted` on `--hover`/`--selected` for chips (switches to `--ink` on hover/expanded); `--accent` focus ring; `--canvas` code surface.

---

### 2.6 AnswerOption / RadioGroup

- **Paths & Owner:** DS `project/components/AnswerOption/README.md`, `RadioGroup/README.md` · Prototype `js/app.js` (`renderQuestion` → `fieldset.options`, `syncQuestion`), `css/app.css`, `css/native-components.css` · Owner: 08 DS (`#279`, `#328`) / 11 Prototype (`#324`).
- **Anatomy & Slots:**
  - `<fieldset class="options">` with `<legend class="sr">Alternativas da questão N</legend>` (or `<ol class="options">` when read-only/unsupported).
  - Each option row (`.opt[data-opt="<id>"]`, flex row, `gap: 8px` / `4px` narrow):
    1. `scissorsRail` (`button.cut` — see §2.7, reserved fixed width `--rail`).
    2. `choiceLabel` (`<label class="choice">`, CSS Grid `var(--letter) minmax(0, 1fr) auto`, `column-gap: 12px` / `8px` narrow):
       - Visually hidden native `<input type="radio" name="r-<exam>-<q>" value="<optId>">`
       - `letterBox` (`span.letter`, `aria-hidden="true"`, e.g. `A`–`E`)
       - `optionText` (`span.choice-text`, includes `span.sr` `"Alternativa X: "` + ordered source blocks + optional `span.opt-tag.sr` `"(eliminada)"`)
       - `markSlot` (`span.mark-slot`, post-submission text tag `"Sua resposta"` / `"Gabarito"` / `"Marcação da matriz"` + check/cross SVG icon).
- **Variants:** `editable-single-choice` (v0.1.0 active), `readonly-fallback` (unsupported format or missing mandatory media).
- **Sizing & Touch Targets:**
  - Row `min-height: var(--row-min)` (`44px` on all pointers); `max-width: calc(var(--measure-options) + var(--rail) + 8px)` (`82ch` text measure).
  - Letter box: `30×30px` (`--letter`), `28×28px` (`--letter-narrow` `<560px`), `1px solid var(--control-border)`.
  - **Rest geometry (reconciliation target for `#324`):** Neutral surface at rest (`transparent`/`--surface`) with restrained `--radius-control` (`10px`) or `--radius-surface-narrow` (`14px`)—**not** heavy filled `20px` capsules for multi-line options (see `DESIGN.md` Proportional Shape Rule & §4).
- **State Matrix:**
  - *Applicable:* `rest`, `hover` (`--hover`), `pressed` (`--selected`), `focus-visible` (`2px solid var(--accent)`, `outline-offset: -2px`), `draft-selected` (`--accent-soft` row + `--accent`/`--on-accent` letter; **never reveals correctness**), `eliminated` (dashed letter, line-through text, `--muted`, `input.disabled = true`), `submitted-correct` (`--correct-soft` + `--correct`/`--on-correct` letter + `check` icon + text tag), `submitted-incorrect` (`--incorrect-soft` + `--incorrect`/`--on-incorrect` letter + `cross` icon + text tag), `submitted-ungraded` / `submitted-annulled` (neutral selected style + `"Sua resposta"`, **never** green/red), `locked` (post-submission `input.disabled = true`), `readonly` (dotted letter, non-interactive).
  - *Not applicable:* `multi-select`, `indeterminate`, `invalid` (missing selection is handled at `Responder` submission, not per-option red error).
- **Semantic HTML & ARIA:** Native `<input type="radio">` grouped by shared `name` inside `<fieldset><legend>`; screen-reader prefix `"Alternativa A: "` avoids duplicate letter reading; post-submission result always pairs text tag + icon + color (WCAG 1.4.1). Under `@media (forced-colors: active)`, selected letter uses `3px double Highlight` border and rows gain `1px solid CanvasText`.
- **Keyboard, Focus & Touch:** `Tab` enters the radio group once (to checked radio or first enabled radio); `ArrowUp`/`ArrowDown`/`ArrowLeft`/`ArrowRight` move and select among non-eliminated options (browser-native roving tabindex); `Space` selects focused radio. Clicking the already-selected option keeps it selected (BR-02).
- **Long-Label, Disabled & Error States:** Multi-line stems, inline code, and option images (`max-width: min(100%, 320px)`) wrap cleanly inside `minmax(0, 1fr)`; narrow containers (`<560px`) stack `.mark-slot` below `.choice-text` in column 2 (`white-space: normal`) to prevent crowding.
- **WCAG AA Contrast Tokens:** `--ink` on `--surface`/`--hover`/`--accent-soft`; `--on-accent` on `--accent`; `--correct` & `--on-correct` on `--correct-soft`/`--correct`; `--incorrect` & `--on-incorrect` on `--incorrect-soft`/`--incorrect`; `--muted` for eliminated; `--control-border` (`>=3.05:1`) for letter borders.

---

### 2.7 Contextual Scissors (Elimination Control)

- **Paths & Owner:** DS `project/components/AnswerOption/README.md`, `Toggle/README.md` · Prototype `js/app.js` (`button.cut`, `onEliminate`, `syncQuestion`), `css/app.css` (`.cut`) · Owner: 08 DS (`#279`, `#328`) / 09 Motion (`#329`) / 11 Prototype (`#324`).
- **Anatomy & Slots:**
  - `<button type="button" class="cut has-tip" data-opt="<id>" aria-pressed="false|true" aria-label="Eliminar|Restaurar alternativa X">` positioned in the dedicated leading rail left of `.choice`.
  - Contains two-blade inline SVG (`icon('scissors')`, `16×16px`, `.blade-a` and `.blade-b` pivoted at `12px 12px`) and `.tip.start` Tooltip (`Eliminar alternativa` / `Restaurar alternativa`).
- **Variants:** `active-unpressed` (revealed on row hover or `focus-within`), `eliminated-pressed` (always visible, `--accent`), `locked-after-submit` (hidden via `visibility: hidden` if unpressed, or visible disabled `--muted` if pressed—preserving rail width with **zero layout shift**), `readonly-placeholder` (`<span class="cut" aria-hidden="true">` on unsupported questions).
- **Sizing & Touch Targets:**
  - Fine pointer: `36×36px` (`--rail`), `16px` glyph.
  - Coarse pointer (`@media (pointer: coarse)`): **`44×44px`**, **always visible** (`opacity: 1`, never hover-gated), hit-box transform disabled (`transform: none`) so touch target never shifts while blades animate.
- **State Matrix:**
  - *Applicable:* `idle-hidden` (desktop unhovered, still in tab order), `revealed` (row hover or `:has(:focus-visible)` / `:focus-within`), `hover`, `pressed-active`, `eliminated` (`aria-pressed="true"`), `focus-visible`, `disabled-locked` (post-submission).
  - *Not applicable:* `selected`, `invalid`, `loading`.
- **Semantic HTML & ARIA:** Native `<button type="button">` with `aria-pressed="true|false"` and explicit option-scoped `aria-label` (`Eliminar alternativa A` / `Restaurar alternativa A`). Tooltip text is `aria-hidden="true"` to avoid duplicate announcements.
- **Keyboard, Focus & Touch:**
  - Reachable via `Tab` even when visually faded at rest; focusing reveals the control immediately (`opacity: 1`).
  - `Enter`/`Space` toggles elimination: eliminating a selected option **clears selection** and disables that radio; restoring re-enables the radio **without auto-selecting** (FR-05, BR-02).
  - Motion: two-blade cut/restore rotation (`--motion-expand`, bouncy spring) respects `@media (prefers-reduced-motion: reduce)` by disabling animation cleanly.
- **Long-Label, Disabled & Error States:** Fixed rail width (`flex: none`) guarantees long option text never compresses the scissors button. Locked state (`disabled`) blocks mutation until `Refazer` (BR-04).
- **WCAG AA Contrast Tokens:** `--ink` default, `--accent` when `aria-pressed="true"`, `--muted` when disabled-eliminated, `--hover`/`--selected` backgrounds, `--accent` focus outline.

---

### 2.8 QuestionActions (Answer / Retry / Explanation)

- **Paths & Owner:** DS `project/components/QuestionActions/README.md`, `Button/README.md`, `Solution/README.md` · Prototype `js/app.js` (`.actions`, `onAnswer`, `onRetry`, `toggleExpl`, `.solution`), `css/app.css`, `css/native-components.css` · Owner: 08 DS (`#279`, `#328`) / 11 Prototype (`#324`).
- **Anatomy & Slots:**
  - `<div class="actions" data-scroll-to-top-avoid>` aligned on the **same reading axis** directly below `.options`:
    1. `primary` (`[data-act="answer"]`, `"Responder"`): visible before submission.
    2. `secondary` (`[data-act="retry"]`, `"Refazer"`): visible only after submission.
    3. `ghostDisclosure` (`[data-act="explain"]`, `"Ver comentário"` + chevron icon): rendered **only** if `q.explanation` exists, visible only after submission.
    4. `inlineHint` (`<span class="hint" data-hint>`): persistent guidance when no option is selected (`Selecione uma alternativa para responder.`).
  - Associated `Solution` panel (`<div class="solution" id="q-<id>-sol" hidden>`): inserted only after submission, with mandatory origin label (`Comentário · origem não oficial` or synthetic equivalent) + commentary text.
- **Variants:** `pre-submission` (Answer + hint), `post-submission` (Retry + optional Explanation toggle), `readonly` (entire `.actions` bar omitted on unsupported/missing-media questions).
- **Sizing & Touch Targets:**
  - Flex wrap, `gap: 8px 16px` (`4px 12px` narrow); button `min-height: var(--button-min)` (`40px` fine; **`44px`** coarse), padding `8px 16px`, typography `600 14px/22px`.
  - Radius: canonical `--radius-control` (`10px`, per `DESIGN.md` frontmatter `button-primary`) vs prototype `--radius-pill` (`999px`) — reconcile consistently under `#324`.
- **State Matrix:**
  - *Applicable:* `default`, `hover`, `pressed` (`--scale-pressed`), `focus-visible`, `aria-disabled="true"` (Answer before selection — stays focusable so keyboard users receive guidance), `hidden` (mutually exclusive Answer vs Retry), `expanded/collapsed` (Explanation disclosure, chevron rotates `180deg`).
  - *Not applicable:* `loading` (local synchronous state commit), `invalid`, `selected`.
- **Semantic HTML & ARIA:**
  - Native `<button type="button">` for all actions.
  - `Responder` uses `aria-disabled="true"` (not native `disabled`) when unselected so activating it announces `"Nenhuma alternativa selecionada. Selecione uma alternativa antes de responder."` in the live region without relying on a tooltip.
  - Explanation button uses `aria-expanded="false|true"` and `aria-controls="q-<id>-sol"`.
  - `data-scroll-to-top-avoid` prevents `ScrollToTop` from overlapping action buttons.
- **Keyboard, Focus & Touch:**
  - `Responder` (valid selection): commits submission, locks options, hides Answer, reveals Retry, and moves focus to `[data-act="retry"]` (blocks duplicate submission, FR-06).
  - `Refazer`: resets **only** this question's selection and eliminations (FR-08), hides Retry/Explanation, and moves focus to the first enabled radio `input:not(:disabled)`.
  - `Ver comentário`: toggles `hidden` on `.solution` without moving focus.
- **Long-Label, Disabled & Error States:** Flex-wrap prevents overflow on `320px` screens; disabled guidance remains visible inline (never tooltip-only). Never fabricates commentary when `q.explanation` is absent (FR-07).
- **WCAG AA Contrast Tokens:** Primary `--on-primary` on `--primary` / `--primary-hover`; soft-disabled `--muted` on `--canvas` with `--line` border; Secondary `--ink` on `--surface` with `1px solid var(--control-border)`; Ghost `--accent` on transparent/`--hover`; Solution `--ink` / `--muted` on `--canvas`.

---

### 2.9 FeedbackStatus & Source Disclosure

- **Paths & Owner:** DS `project/components/FeedbackStatus/README.md`, `Question/README.md` · Prototype `js/app.js` (`statusBox`, `feedback`, `provenanceText`, `details.q-source`), `css/app.css`, `css/native-components.css` · Owner: 08 DS (`#279`, `#328`) / 11 Prototype (`#324`).
- **Anatomy & Slots:**
  - `StatusRegion` (`<div class="status-slot" role="status" aria-live="polite" data-status>`): mounted empty **before** submission so assistive tech announces injected feedback reliably.
  - `StatusBox` (`<div class="status <kind>">`): leading `16px` semantic icon + `<strong>` title + concise body sentence + optional `<span class="origin">` provenance/key-revision line.
  - `SourceDisclosure` (`<details class="q-source">`): `<summary>` (`Fonte: p. X` + rotating `›` chevron), expanded `<p class="q-meta">` (exam, source pages, revision) and `<p class="identifier">` (mono stable ID with `span.sr` `"ID estável "`).
- **Variants (FeedbackStatus):**
  1. `correct`: verified key match (`--correct-soft`, `--correct` icon/title, `check` icon, key provenance + revision).
  2. `incorrect`: verified key mismatch (`--incorrect-soft`, `--incorrect` icon/title, `cross` icon, states chosen letter + reference letter + provenance).
  3. `annulled`: source annulled (`--warning-soft`, `--warning`, `annulled` icon; never marks a correct option).
  4. `ungraded`: no verified key (`--canvas`, `1px solid var(--control-border)`, `ungraded` icon; explicitly states not marked incorrect).
  5. `unsupported`: unsupported interaction type (`--surface`, `1px dashed var(--control-border)`, `unsupported` icon).
  6. `unavailable` / `error`: missing media or data rejection (`--warning-soft`/`--incorrect-soft`, dashed `--warning`/`--incorrect` border, `unavailable` icon).
- **Sizing & Touch Targets:**
  - Status box: `max-width: var(--measure-options)` (`82ch`), padding `8px 12px`, `gap: 8px`, `14px/22px`, radius `--radius-control` / `--radius-surface-narrow`.
  - Source `<summary>`: `min-height: 32px` fine; **`44px`** on `@media (pointer: coarse)`.
- **State Matrix:**
  - *Applicable:* `empty` (`:empty { display: none }`), 6 status variants above, `source-collapsed`, `source-expanded`, `summary-focus-visible`.
  - *Not applicable:* `disabled`, `selected`, `pressed`, `loading`.
- **Semantic HTML & ARIA:**
  - Live region (`role="status" aria-live="polite"`) exists in DOM prior to text insertion; page-level load/rejection notices use `role="alert"`.
  - Native `<details><summary>` for source provenance keeps stable ID and revision inspectable (FR-03) without competing with the statement.
  - Matrix-derived keys explicitly state `"Marcação da matriz pública da prova (não é gabarito individual do candidato)"` (FR-07).
- **Keyboard, Focus & Touch:** `StatusBox` is non-focusable (announced via live region); `<summary>` toggles natively via `Enter`/`Space` and tap.
- **Long-Label, Disabled & Error States:** `overflow-wrap: anywhere` on `.identifier` prevents long hashes/IDs from overflowing narrow viewports; content hashes truncate visually to 8 hex chars in provenance text while full stable ID remains in `<details>`.
- **WCAG AA Contrast Tokens:** `--correct` on `--correct-soft`, `--incorrect` on `--incorrect-soft`, `--warning` on `--warning-soft`, `--ink`/`--muted` on `--canvas`/`--surface`, `--control-border` (`>=3.05:1`) on ungraded/unsupported borders.

---

### 2.10 Pagination (Referencing `#296` Family — Do Not Redo)

- **Paths & Owner:** DS `project/components/Pagination/README.md` (canonical closed family `#296`) · Prototype `js/app.js` (`renderPagination`, `goPage`), `js/state.js` (`pageCount`, `pageWindow`), `css/app.css` · Owner: 08 DS (`#296` closed, `#279`) / 11 Prototype (`#324` integration).
- **Anatomy & Slots (from `#296`, reused verbatim):**
  - `Pagination` (`<nav class="pagination" aria-label="Paginação das questões" data-scroll-to-top-avoid>`):
    - `PaginationContent` (`<ul>`) → `PaginationItem` (`<li>`) containing:
      - `PaginationPrevious` / `PaginationNext` (`button.pg`, directional chevron icon, disabled at boundaries)
      - `PaginationLink` (`button.pg`, `tabular-nums`, `aria-current="page"` on active page)
      - `PaginationEllipsis` (`li.pg-gap`, `…`, `aria-hidden="true"` or `sr-only` label — **never focusable or clickable**)
    - External range status (`<p class="pg-status">`, e.g. `Página 1 de 35 · questões 1 a 2 de 70`).
- **Variants:** Reuses `#296` family (`Default` 7-slot USWDS, `Simple` `<=7` pages, `With Ellipsis` `>=8` pages, `Compact` `<360px` container, `Unbounded` if total unknown). **No second pagination algorithm** may be introduced.
- **Sizing & Touch Targets:**
  - Buttons: `min-width: 40px; height: 40px` fine; **`44×44px`** on `@media (pointer: coarse)`.
  - Placed as a **collection-level footer** on the reading axis (centered or start-aligned per `#323`/`#324` owner decision—never visually attached to the last question).
- **State Matrix:**
  - *Applicable:* `default`, `hover`, `pressed`, `focus-visible`, `current` (`aria-current="page"`, `--primary` fill + `--on-primary` text + weight `600`), `disabled` (boundary Prev/Next, `--muted`, dashed or ghost border), `0-page` (empty state, no invented page 1), `1-page` (`[1]` with Prev/Next disabled), `loading` (`aria-busy="true"` in DS family).
  - *Not applicable:* `invalid`, `indeterminate`, `multi-select`.
- **Semantic HTML & ARIA:** `<nav aria-label="Paginação das questões">` (no redundant word "navegação"); native `<button type="button">` for local state pagination; `aria-label="Página X, atual"` + `aria-current="page"` on current page; `disabled` on boundary arrows.
- **Keyboard, Focus & Touch:** `Tab` moves across enabled page controls; `Enter`/`Space` navigates to target page, scrolls `.scroll` to `0`, preserves all draft/submitted/eliminated state (FR-09, FR-10), and moves focus to the first question `<h2>` (`preventScroll: true`) so keyboard users land at the new page's content.
- **Long-Label, Disabled & Error States:** Responsive 7-slot → 5-slot (`360–519px`) → Compact (`<360px`) prevents multi-row wrapping or overflow on 70/60-question exams and 1000-page collections.
- **WCAG AA Contrast Tokens:** Current `--on-primary` on `--primary`; inactive `--ink` on transparent/`--hover`/`--selected` with `--control-border` where outlined; disabled `--muted`; focus `2px solid var(--accent)`.

---

### 2.11 Tooltip

- **Paths & Owner:** DS `project/components/Tooltip/README.md` · Prototype `js/app.js` (`dismissTips`), `css/app.css` (`.has-tip`, `.tip`), `css/native-components.css` (`[data-domain-tooltip]`) · Owner: 08 DS (`#279`, `#328`) / 09 Motion (`#329`) / 11 Prototype (`#324`).
- **Anatomy & Slots:**
  - `Trigger` (`.has-tip` focusable `<button>` with its own independent `aria-label`).
  - `Bubble` (`<span class="tip [start|end|right]" aria-hidden="true">` for redundant icon-label hints, or `role="tooltip"` + `aria-describedby` when adding supplementary context).
- **Variants:** Bottom-centered (default), bottom-start (`.tip.start`), bottom-end (`.tip.end`, used on `#sidebar-close`), right-aligned (`.tip.right`, used on `#sidebar-open`), and floating managed (`[data-domain-tooltip]` for scroll-safe viewport clamping).
- **Sizing & Touch Targets:**
  - Compact pill/control bubble (`padding: 4px 8px`, `border-radius: var(--radius-control)`, `font: 500 12px/16px`, `z-index: 30` / `1000` managed).
  - Non-interactive overlay; **hidden on `@media (pointer: coarse)`** (`display: none`) because touch has no hover and essential functionality must never depend on tooltips (FR-12).
- **State Matrix:**
  - *Applicable:* `closed` (`opacity: 0; visibility: hidden`), `open` (hover or `:focus-visible:not(.from-pointer)` after `--motion-tooltip-delay: 400ms`), `dismissed` (`.tip-dismissed`, stays closed after `Escape` or scroll until hover and focus both clear).
  - *Not applicable:* `disabled`, `selected`, `pressed`, `invalid`, `loading` (tooltip has no independent state).
- **Semantic HTML & ARIA:**
  - Trigger **always** carries an independent accessible name (`aria-label`).
  - When tooltip text duplicates `aria-label` (e.g., `Close sidebar`, `Open sidebar`, `Back to top`), mark bubble `aria-hidden="true"` to prevent double screen-reader announcement.
  - When tooltip provides *additional* description, use `role="tooltip"` linked via `aria-describedby`.
- **Keyboard, Focus & Touch:**
  - Meets WCAG 2.2 SC 1.4.13 (Content on Hover or Focus): **Dismissible** (`Escape` closes without moving focus), **Hoverable** (pointer can move over managed bubble without closing), **Persistent** (remains visible until hover/focus clears or dismissed).
  - Dwell delay (`--motion-tooltip-delay: 400ms`) is **preserved** under `prefers-reduced-motion: reduce`, while opacity/transform fade is disabled.
- **Long-Label, Disabled & Error States:** Short labels stay `white-space: nowrap` when room exists; managed tooltips wrap (`white-space: normal; overflow-wrap: anywhere`) and clamp inside viewport bounds to avoid clipping. Never place required instructions or error recovery inside a tooltip.
- **WCAG AA Contrast Tokens:** Inverted high-contrast surface `--surface` text on `--ink` background (`>15:1` light and dark) with `--shadow-tooltip` (one of only two allowed shadows in `tokens.json`).

---

### 2.12 ScrollToTop (`#317`)

- **Paths & Owner:** DS `project/components/ScrollToTop/README.md` (`#317`) · Prototype `index.html` (`.scroll-to-top-region`, `button.scroll-to-top`), `js/scroll-to-top.js`, `css/scroll-to-top.css` · Owner: 08 DS (`#317`, `#279`) / 11 Prototype (`#317`, `#324` reuse only — no duplicate implementation).
- **Anatomy & Slots:**
  - `Region` (`<div class="scroll-to-top-region">`, `position: relative`) wrapping `<main class="scroll" id="scroll" tabindex="-1">` and one sibling `<button type="button" class="scroll-to-top">`.
  - Button contains: `20×20px` upward arrow inline SVG (`stroke-width: 2`, `aria-hidden="true"`) + `.scroll-to-top-tip` visual tooltip (`Back to top`, `aria-hidden="true"`).
- **Variants:** Single circular floating navigation control per independent scroll region. Configurable scroll threshold via `data-threshold` (default `1`, i.e. strictly `> 1×` scroll-container viewport height). Progress-ring variant is out of v0.1.0 scope.
- **Sizing & Touch Targets:**
  - Fixed **`44×44 CSS px`** (`inline-size: 44px; block-size: 44px`, `border-radius: var(--radius-pill)`), meeting `>=44×44px` on both fine and coarse pointers.
  - Positioned bottom-right of `.scroll-to-top-region` respecting `max(16px, env(safe-area-inset-right/bottom))` plus dynamic `--scroll-to-top-lift` to clear `[data-scroll-to-top-avoid]` obstacles (`.actions`, `.pagination`) by `>=8px`; hides if insufficient vertical room remains (`top < area.top + 8`).
- **State Matrix:**
  - *Applicable:* `hidden` (`data-hidden` + `inert`, `opacity: 0; pointer-events: none` at top, on non-scrollable content, or when obstructed), `visible`, `hover` (`--hover`), `pressed` (`--selected`), `focus-visible` (`2px solid var(--accent)`), `tip-dismissed` (`data-tip-dismissed` on `Escape`).
  - *Not applicable:* `selected`, `checked`, `disabled` (uses `inert` + `data-hidden` when unavailable), `invalid`, `loading`.
- **Semantic HTML & ARIA:**
  - `<button type="button" class="scroll-to-top" aria-label="Back to top" aria-controls="scroll" data-hidden inert>`. *(Localization note: `#317` currently specifies `lang="en"` + `Back to top`; reconcile with `pt-BR` policy if requested during `#311` review.)*
  - Tooltip is `aria-hidden="true"` to avoid duplicate announcements.
- **Keyboard, Focus & Touch:**
  - `Enter`/`Space` or pointer/touch tap scrolls **only** `#scroll` to `top: 0` (`behavior: 'smooth'`, or `'instant'` under `prefers-reduced-motion: reduce`), preserving selected exam, page, answers, and eliminations.
  - **Deliberate focus handoff:** When activated while focused (or when disappearing while focused), moves focus to `[data-scroll-to-top-focus]` (`#exam-title`) or `#scroll` with `{ preventScroll: true }` so focus is never lost to `<body>`.
  - `Escape` dismisses visible tooltip without moving focus.
- **Long-Label, Disabled & Error States:** Icon-only control with fixed 3-word tooltip; short/empty/error pages keep `scrollHeight <= clientHeight`, so control stays `data-hidden` + `inert`.
- **WCAG AA Contrast Tokens:** `--ink` icon on `--surface` with `1px solid var(--control-border)` (`>=3.05:1`), `--hover` / `--selected` interactive fills, `--accent` focus ring, `--surface` on `--ink` tooltip.

---

## 3. Sensitive Component Reference Mapping

> **Policy:** Every URL below is an official, inspectable primary reference (no invented links). [Shoogle](https://shoogle.dev/) is used strictly for visual discovery, **never** as a normative authority. [Designing Grok Bot](https://grok.com/news/designing-grok-bot) is a neutral-surface aesthetic reference only, not a requirement or asset source. No proprietary assets, trademarked icons, or third-party runtime dependencies are copied into v0.1.0.

### 3.1 Sidebar & SidebarToggle (with Drawer `<1024px`)

| Reference | Official URL | Pattern to Adopt | Divergence for Exams App | Source & License Notes |
| --- | --- | --- | --- | --- |
| **shadcn/ui — Sidebar** | https://ui.shadcn.com/docs/components/sidebar | Semantic sidebar anatomy (header, content list, footer), responsive desktop/mobile collapse, single trigger with `aria-expanded` / `aria-controls`. | No collapsed icon-only rail (`collapsible="icon"` is prohibited by FR-11); closed state is `0px` zero track; no React/Radix runtime dependency. | Open-source registry (MIT). Reference behavior/anatomy only. |
| **Apple HIG — Split Views** | https://developer.apple.com/design/human-interface-guidelines/split-views | Clear primary-navigation vs detail-reading hierarchy, persistent desktop column transitioning to modal overlay on compact widths. | Sidebar starts open on all widths (including mobile) and never auto-closes on exam selection (BR-08); no macOS/iOS chrome or translucent materials. | Apple proprietary documentation. Principles only; no Apple assets. |
| **GitHub Primer — PageLayout** | https://primer.style/product/components/page-layout/ | Container-aware pane + content grid, `minmax(0, 1fr)` overflow safety, independent reading surface inside shell. | Single left pane only (no right inspector pane in v0.1.0); zero-track closed mode. | Open-source docs/system (MIT). Structural reference only. |
| **WAI-ARIA APG — Dialog (Modal)** | https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/ | Modal overlay semantics (`role="dialog"`, `aria-modal="true"`), `inert` background, `Tab` focus trap, `Escape` dismissal, focus return to trigger. | Applied **only** when viewport `<=1023px` (drawer mode); desktop `>=1024px` switches back to non-modal `role="complementary"`. | W3C WAI-ARIA APG (W3C Software & Document License). Normative a11y pattern. |

### 3.2 RadioGroup / AnswerOption

| Reference | Official URL | Pattern to Adopt | Divergence for Exams App | Source & License Notes |
| --- | --- | --- | --- | --- |
| **WAI-ARIA APG — Radio Group** | https://www.w3.org/WAI/ARIA/apg/patterns/radio/ | Native `<input type="radio">` inside `<fieldset><legend>`, single Tab stop, arrow-key navigation across enabled radios, mutually exclusive selection. | Paired with an adjacent independent elimination button (`.cut`) outside the `<label>` so eliminating does not trigger radio selection; skipped options become `disabled`. | W3C WAI-ARIA APG (W3C Software & Document License). Normative a11y pattern. |
| **GOV.UK Design System — Radios** | https://design-system.service.gov.uk/components/radios/ | Never pre-select a radio option; position indicator at the leading edge of the label; full-row hit target; `<fieldset>` + `<legend>` question association. | Replaces circular radio dot with source-faithful letter box (`A`–`E`) and adds post-submission locked result states (`correct`, `incorrect`, `annulled`, `ungraded`) with text tags + icons. | UK Government Digital Service (MIT / Open Government Licence v3.0). |
| **shadcn/ui — Radio Group** | https://ui.shadcn.com/docs/components/radio-group | Clean neutral surface states, keyboard focus ring discipline, restrained border/radius hierarchy. | Native HTML `<input type="radio">` without Radix/Base UI runtime; multi-block rich option content (paragraphs, code, images) rather than single-line form labels. | Open-source registry (MIT). Reference only. |
| **WCAG 2.2 — Target Size & Use of Color** | https://www.w3.org/TR/WCAG22/ | SC 1.4.1 (non-color state cues: letter fill, icon, text tag, dashed/dotted borders), SC 1.4.11 (`>=3:1` control boundary), SC 2.5.8 (`>=44px` coarse touch target). | Exceeds 24px AA minimum by enforcing `44px` minimum row height across all pointers. | W3C Recommendation (W3C Document License). Normative standard. |

### 3.3 Contextual Scissors (Elimination Control)

| Reference | Official URL | Pattern to Adopt | Divergence for Exams App | Source & License Notes |
| --- | --- | --- | --- | --- |
| **WAI-ARIA APG — Button (Toggle Button)** | https://www.w3.org/WAI/ARIA/apg/patterns/button/ | Two-state toggle button using native `<button type="button">` with `aria-pressed="true|false"` and `Enter`/`Space` activation. | Updates `aria-label` verb (`Eliminar` / `Restaurar alternativa X`) alongside `aria-pressed` for explicit Portuguese clarity; verify during `#311` AT testing whether static label + `aria-pressed` is preferred. | W3C WAI-ARIA APG (W3C Software & Document License). Normative a11y pattern. |
| **shadcn/ui — Toggle** | https://ui.shadcn.com/docs/components/base/toggle | Compact ghost icon toggle button with clear pressed state, hover fill, and focus-visible ring. | Domain-specific progressive disclosure (fades in on row hover/`focus-within` on fine pointers, stays permanently visible on `pointer: coarse` and when `aria-pressed="true"`), fixed leading rail prevents layout shift. | Open-source registry (MIT). Reference only. |
| **NN/g — Ten Usability Heuristics** | https://www.nngroup.com/articles/ten-usability-heuristics/ | Heuristic #3 (User Control and Freedom): reversible elimination and restore without penalty; Heuristic #1 (Visibility of System Status): strike-through + dashed letter + persistent active scissors. | Domain-specific Brazilian exam-study workflow (benchmarked against QConcursos/ExamTopics in `08-design-system/ux-review.md`, without copying third-party UI). | Nielsen Norman Group editorial reference. Principles only. |
| **WCAG 2.2 — Target Size & Focus** | https://www.w3.org/TR/WCAG22/ | `44×44px` coarse touch target with stable hit box (`transform: none` on coarse pointers), keyboard focusability even when visually faded at rest. | Animates only inner SVG blades (`.blade-a`/`.blade-b`), never the hit box; disabled under `prefers-reduced-motion: reduce`. | W3C Recommendation (W3C Document License). |

### 3.4 Pagination (Inherits `#296` Family — Summary Mapping)

| Reference | Official URL | Pattern to Adopt | Divergence for Exams App | Source & License Notes |
| --- | --- | --- | --- | --- |
| **USWDS — Pagination** | https://designsystem.digital.gov/components/pagination/ | Fixed 7-slot bounded range algorithm (`1 … cur-1 cur cur+1 … N`), non-interactive ellipsis, single-line stability, unbounded trailing ellipsis. | Composed externally with 2 complete questions per page and in-session answer continuity (no auto-grading on page change). | U.S. Web Design System (CC0 / Public Domain). |
| **GOV.UK Design System — Pagination** | https://design-system.service.gov.uk/components/pagination/ | Semantic `<nav>` landmark, `aria-current="page"` on active page, progressive narrow-viewport reduction, clear numeric labels. | Omits chapter-style prev/next block pagination (out of scope for v0.1.0); uses `<button>` for local state rather than `<a>` route links. | UK GDS (MIT / OGL v3.0). |
| **shadcn/ui — Pagination** | https://ui.shadcn.com/docs/components/pagination | 7-part composable anatomy (`Pagination`, `Content`, `Item`, `Link`, `Previous`, `Next`, `Ellipsis`) reusing `Button` primitives. | Extended in `#296` with native `<button>` support, boundary `disabled` guards, `isLoading`, and `ResizeObserver` container-aware compact mode. | Open-source registry (MIT). |
| **IBM Carbon — Pagination** | https://www.carbondesignsystem.com/building-blocks/core/components/pagination/guidelines | Honest `pagesUnknown` / unbounded handling without fabricating a last page; tabular numerals for item range. | No rows-per-page selector in v0.1.0 prototype (fixed 2 questions/page per FR-09). | IBM Carbon (Apache 2.0). |

### 3.5 Tooltip

| Reference | Official URL | Pattern to Adopt | Divergence for Exams App | Source & License Notes |
| --- | --- | --- | --- | --- |
| **WAI-ARIA APG — Tooltip** | https://www.w3.org/WAI/ARIA/apg/patterns/tooltip/ | Non-focusable popup shown on hover/focus, `Escape` dismisses without moving focus, `role="tooltip"` + `aria-describedby` for supplementary help. | Redundant icon-label tooltips (matching `aria-label`) use `aria-hidden="true"` to prevent duplicate AT announcements; touch hides hover tooltips entirely. | W3C WAI-ARIA APG (W3C Software & Document License). |
| **WCAG 2.2 — SC 1.4.13 (Content on Hover or Focus)** | https://www.w3.org/TR/WCAG22/ | Dismissible (`Escape`), hoverable (pointer can enter managed bubble), persistent until hover/focus clears or explicitly dismissed. | Preserves `400ms` dwell delay (`--motion-tooltip-delay`) even under `prefers-reduced-motion: reduce` while removing fade/translate motion. | W3C Recommendation (W3C Document License). |
| **shadcn/ui — Tooltip** | https://ui.shadcn.com/docs/components/base/tooltip | High-contrast inverted compact bubble (`--ink` background, `--surface` text), directional offsets, restrained shadow. | Pure CSS/vanilla JS implementation (`.has-tip` / `[data-domain-tooltip]`) without Radix/Base UI portal dependency. | Open-source registry (MIT). |
| **NN/g — Ten Usability Heuristics (Help & Recognition)** | https://www.nngroup.com/articles/ten-usability-heuristics/ | Brief contextual labels for icon-only controls (`PanelLeft`, scissors, `ScrollToTop`); never hide vital instructions or error recovery in tooltips. | Disabled `Responder` guidance is always rendered inline (`[data-hint]`), never inside a tooltip. | Nielsen Norman Group editorial reference. Principles only. |

### 3.6 ScrollToTop (`#317`)

| Reference | Official URL | Pattern to Adopt | Divergence for Exams App | Source & License Notes |
| --- | --- | --- | --- | --- |
| **Red Hat Design System — Back to top** | https://ux.redhat.com/elements/back-to-top/guidelines/ | Hidden at top and on short pages; appears after scrolling past threshold; predictable bottom-right placement inside reading context. | Scoped to `.scroll-to-top-region` (local `#scroll` pane, not `window`) with dynamic obstacle avoidance (`data-scroll-to-top-avoid`) over `.actions` and `.pagination`. | Red Hat Design System (MIT / CC BY 4.0). |
| **NN/g — Back-to-Top Button Design Guidelines** | https://www.nngroup.com/articles/back-to-top/ | Single uncluttered control on long pages, bottom-right placement, clear upward arrow, never competes with primary content or footer actions. | Strict `44×44px` circular token surface; hides completely if avoiding obstacles would push it above the top safe margin. | Nielsen Norman Group editorial reference. Principles only. |
| **Ant Design — FloatButton.BackTop** | https://ant.design/components/float-button/ | Circular floating button with configurable scroll visibility threshold and smooth return to top. | Omits optional progress-ring variant and multi-button floating action groups (out of v0.1.0 scope); vanilla JS/CSS without React dependency. | Ant Design (MIT). |
| **Mantine — Affix** | https://mantine.dev/core/affix/ | Safe-area-aware floating positioning and restrained fade transition respecting reduced motion. | Anchored to `.scroll-to-top-region` via `position: absolute` (supporting future independent panels) with explicit keyboard focus handoff to `[data-scroll-to-top-focus]` / `#scroll`. | Mantine (MIT). |

---

## 4. Interaction, Visual Hierarchy & Observed Anti-Patterns

### 4.1 Grounded Principles (Nielsen Heuristics & Gestalt Laws)

| Principle | Grounding | Normative Application in Exams App v0.1.0 |
| --- | --- | --- |
| **Visual Hierarchy** | Gestalt *Figure–Ground* & *Size/Weight Contrast* | One quiet reading surface (`--surface`) recedes behind content: `ExamHeader h1` (`26px`) > `Question h2` (`20px`) > `Statement` (`16px`, `74ch`) > `AnswerOption` (`15px`, `82ch`) > `Actions` (`14px`) > `Metadata/Source` (`12–13px`, `--muted`). Chrome (sidebar/topbar) stays tonal and flat. |
| **Proximity & Grouping** | Gestalt *Law of Proximity* & *Common Region* | Every question forms one cohesive vertical block: Header + Statement + Options + Actions + Feedback + Source sit inside `<article class="question">` separated by `1px solid var(--line)` and `24px` padding—never wrapped in nested cards. Pagination sits *below* the question list divider as a collection-level footer, never hugging the last question's actions. |
| **Consistency & Standards** | Nielsen Heuristic #4 (*Consistency and Standards*) & Gestalt *Similarity* | Identical control radii (`--radius-control`), focus rings (`2px solid var(--accent)`), hit targets (`>=44px` coarse), and semantic color roles across DS specimens and prototype. One `Pagination` family (`#296`) and one `ScrollToTop` (`#317`) across the workspace. |
| **Recognition Over Recall** | Nielsen Heuristic #6 (*Recognition Rather Than Recall*) | Contextual breadcrumb (`Provas / Concurso / Ano / Cargo`), active exam highlight (`aria-current="page"` + weight `600`), visible available counts, inline `Responder` guidance, and post-submission option tags (`Sua resposta` / `Gabarito`) keep state visible without memory load. |
| **Visibility of System Status & Feedback** | Nielsen Heuristic #1 (*Visibility of System Status*) & #3 (*User Control and Freedom*) | Draft selection uses `--accent-soft` and never reveals the key; submission commits explicit `FeedbackStatus` with icon + title + key provenance; elimination is visually unmistakable (strike-through + dashed letter + active scissors) and immediately reversible until submission, then resettable per question via `Refazer`. |
| **Affordance & Signifiers** | Nielsen Heuristic #5 (*Error Prevention*) & Gestalt *Continuity* | Interactive controls use clear signifiers (letter boxes with `>=3:1` `--control-border`, `Responder` primary fill, `Refazer` bordered secondary, `<details>` disclosure chevron). Non-interactive breadcrumbs and read-only fallback options intentionally omit link/hover affordances so users never click dead targets. |

### 4.2 Concrete Anti-Patterns Observed in Existing Evidence

| Anti-Pattern | Observed Evidence / Tracking Issue | Root Cause | Required Correction Contract |
| --- | --- | --- | --- |
| **1. Excess capsules on long rows & metadata** | `#324`, `DESIGN.md` (Proportional Shape Rule); `11-interactive-prototype/css/app.css` L361 (`border-radius: 20px; background: var(--hover)` on `.choice`) and L357/L380 (`999px` pill chips); `native-components.css` L294. | Late "Grok Bot direction" CSS overrides applied heavy filled pill/capsule geometry to multi-line answer options and metadata, making long alternatives feel like giant buttons and visually competing with the statement. | Keep answer rows **neutral at rest** (`transparent`/`--surface`) with restrained corner geometry (`--radius-control: 10px` or `--radius-surface-narrow: 14px`); reserve `--radius-pill` (`999px`) for compact circular/capsule controls (e.g., `ScrollToTop`, pagination buttons) only where approved. |
| **2. Arbitrary outlines, double-framing & misused `--line`** | `#323`, `#324`, `tokens.json` (`line`: "Decorative dividers only; never the sole boundary of a control"); `app.css` L363 (`inset 0 0 0 1px var(--accent)`) vs `native-components.css` L16/L21 nested `.shell`/`.scroll` borders. | Layering DS specimen borders with prototype overrides caused double-framed reading surfaces and inconsistent focus/selection outlines. | Follow **Flat By Default** (`DESIGN.md`): use tonal separation (`--canvas` vs `--surface`) at rest, `--control-border` (`>=3:1`) for control boundaries, `2px solid var(--accent)` exclusively for `:focus-visible`, and shadows only on true overlays (`--shadow-drawer`, `--shadow-tooltip`). |
| **3. Misaligned gutters & reading-axis drift** | `#323` (owner screenshot: displaced reading column & clipped scroll edge), `#275`; `tokens.json` (`--page-max: 1056px` start-aligned) vs `app.css` L46/L148 (`--page-max: 780px; margin: 0 auto`); scissors negative-margin mismatch (`app.css` L268 `-1 * (var(--rail) + 8px)` vs `native-components.css` L25 `-1 * (var(--rail) + 16px)`). | Unreconciled overrides between canonical tokens, layered `native-components.css`, and unlayered `app.css` shifted the options gutter relative to `ExamHeader`, `Statement`, and `Actions`. | Enforce **Single Reading Axis**: align `ExamHeader`, `Stimulus`, `Question`, `AnswerOption` letter column, `Actions`, `FeedbackStatus`, `Source`, and `Pagination` to one shared gutter math; reserve the scissors rail outside the reading axis on `>=560px` containers with identical offset formulas across DS and prototype. |
| **4. Duplicate controls & conflicting shell rules** | `#275` (conflicting legacy 56px icon rail vs zero-track decision), `#317`, `#324`; FR-11 & BR-08. | Legacy milestone specs referenced a collapsed 56px rail and auto-closing drawer; uncoordinated additions risked duplicate sidebar toggles or duplicate scroll-to-top buttons. | Maintain **zero track** when closed, **one visible sidebar toggle per state**, **one `ScrollToTop`** per scroll region (`#317`), and no extra header "Questões" title, tabs, or right panel. |
| **5. Detached pagination & disconnected question footer** | `#323`, `#324`, `#275`; `app.css` L148/L259 vs `#296` `Pagination/README.md`. | Wide shell and uncoordinated bottom spacing made pagination appear detached from the reading measure or ambiguously attached to the last question; prototype pagination also diverged from the `#296` responsive 7-slot/compact family. | Integrate the closed `#296` `Pagination` family directly on the reading axis with clear separation from the final question's bottom divider and keep `Actions`, `FeedbackStatus`, and `Source` tightly grouped inside each `<article class="question">`. |
| **6. Coarse-pointer & localization drift** | `native-components.css` L313/L324 (`.rel` chips `min-height: 28px`/`36px` `<44px`); `index.html` L16/L31/L44 (English `Close sidebar`, `Open sidebar`, `Back to top` inside `lang="pt-BR"` page). | Incremental prototypes added interactive chips and English-spec controls without a final cross-surface audit pass. | Enforce `>=44×44px` on all interactive controls under `@media (pointer: coarse)` (including `.rel` chips if kept interactive) and resolve UI copy localization consistently before `#311` validation sign-off. |
