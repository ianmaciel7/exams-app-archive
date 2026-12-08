# Interaction & Motion State Contracts — Exams App v0.1.0

**Status:** Draft — pending owner review ([#329](https://github.com/ianmaciel7/exams-app/issues/329))

**Scope:** Authoritative event, state-commit, timing, interruption, focus-ownership, touch/keyboard-parity, and reduced-motion contracts for all v0.1.0 interactive surfaces. Reconciles [MOTION.md](../../../MOTION.md), [DESIGN.md](../../../DESIGN.md), [02 Define](../02-define/spec.md), [08 Design System tokens.json](../08-design-system/project/tokens.json), [09 Motion Design](README.md), and the [11 Interactive Prototype](../11-interactive-prototype/README.md).

**Source precedence:** Owner instruction > approved release requirements ([02 Define](../02-define/spec.md)) & linked issue (#329) > canonical [`tokens.json`](../08-design-system/project/tokens.json) > derived `MOTION.md` / `DESIGN.md` / prototype CSS > external references. This document specifies contracts; it does not approve pending brand, palette, or motion-token changes ([#300](https://github.com/ianmaciel7/exams-app/issues/300), [#308](https://github.com/ianmaciel7/exams-app/issues/308), [#309](https://github.com/ianmaciel7/exams-app/issues/309), [#279](https://github.com/ianmaciel7/exams-app/issues/279), [#311](https://github.com/ianmaciel7/exams-app/issues/311)).

---

## 1. Non-Negotiable Invariants

1. **Zero-delay functional state (`0ms`):** Selecting an option, eliminating/restoring an option, submitting an answer, retrying, switching exams, changing pages, toggling the sidebar, scrolling to top, and switching theme commit authoritative state and accessible semantics in frame 0 (`--motion-delay-none: 0ms`). Visual motion follows state and never gates input or grading.
2. **Never grade on select:** Draft radio selection updates `selection` only; verification and key reveal occur exclusively on explicit `Responder` submission.
3. **Interruptible and reversible:** Every motion reverses cleanly from its current visual value; latest valid input wins; stale transitions/animations are cancelled on retry, navigation, `pointercancel`, Escape, resize, or disposal.
4. **No layout shift or hidden focus:** Essential controls are never hover-only; contextual rails (scissors) reserve fixed width (`--rail`); focus is never left inside an `inert`, `hidden`, or off-screen subtree.
5. **Reduced-motion fidelity:** `@media (prefers-reduced-motion: reduce)` removes travel, scale, rotation, shake, and nonessential transitions immediately (`0ms`) while preserving semantic state, contrast, focus indicators, and the `400ms` tooltip dwell wait (dwell is delay, not movement).

---

## 2. Two-Tier Motion Policy (Functional vs. Expressive)

| Tier | Scope | Allowed Motion & Physics | Prohibited | Approval Gate |
|---|---|---|---|---|
| **Tier 1 — Restrained Functional Motion** | Sidebar, mobile drawer, tooltips, option hover/press/draft selection, pagination, explanation disclosure, ScrollToTop, theme toggle | `0ms` state commit; simple CSS transitions using canonical baseline durations (`80–220ms`) and `--ease-standard` (`cubic-bezier(0.2, 0, 0, 1)`); subtle press micro-scale (`--motion-scale-press: 0.975`, disabled on coarse touch for 44px targets); opacity reveals; interruptible reversal | Overshoot/bounce on layout containers; idle loops; animated theme flash; motion that delays input or shifts reading copy | Baseline durations preserved; expanded curves/springs pending owner approval (#309/#329) |
| **Tier 2 — Expressive Brand & Animated Iconography** | Two-blade scissors cut/restore, graded check/cross feedback, provisional brandmark and exam monogram tile tap/hover | Part-level SVG pivot rotation (`--motion-origin-pivot: 12px 12px`, `±10deg` anticipation / `∓34deg` cut); finite check stroke-draw + `--motion-scale-pop` (`1.04`); finite incorrect horizontal shake (`--motion-shake: 280ms`, `±3px`); calibrated `spring-bouncy` settle | Continuous/infinite loops on reading screens; mascots, eyes, faces, or autonomous characters in v0.1.0; third-party motion libraries | **Pending owner approval** (#309/#329); fallback to Tier 1 instant/opacity states if unapproved |

---

## 3. Interaction & Motion State Contracts

All 8 required v0.1.0 interactions are specified below. Canonical token names refer to [`08-design-system/project/tokens.json`](../08-design-system/project/tokens.json).

| # | Interaction | Event | Immediate State Commit (`0ms`) | Visual Response & Canonical Token | Interruption / Reversal Behavior | Focus Ownership | `prefers-reduced-motion: reduce` Fallback |
|---|---|---|---|---|---|---|---|
| **1** | **Sidebar open / close / reopen** (Docked desktop `>=1024px` & Overlay mobile drawer `<=1023px`) | Click / `Enter` / `Space` on `#sidebar-close` or `#sidebar-open`; backdrop click or `Escape` (overlay only); viewport crossing `1024px` | `sidebarOpen` toggles at `0ms`; `.app.is-open` / `.app.is-closed`, `#sidebar-open[hidden]`, `aria-expanded` update immediately. Closed track is `0px` (no rail). Overlay mode (`<=1023px` & open) sets `role="dialog"`, `aria-modal="true"`, and `workspace.inert = true`. Exam switch never auto-closes drawer (Define BR-08). Viewport resize never mutates `sidebarOpen`. | **Docked:** `width` `280px <-> 0px` (`--motion-expand: 220ms` open / `--motion-collapse: 200ms` close, `--ease-standard`). **Overlay:** `transform: translateX(-100%) <-> 0` + backdrop `opacity` (`--motion-expand: 220ms` / `--motion-collapse: 200ms`, `--ease-standard`; proposed `spring-smooth` in studies). Toggle press: `--motion-pressed: 80ms`, `--motion-scale-press: 0.975`. | Mid-flight toggle reverses from current width/transform without jump; latest trigger wins. `Escape` or backdrop click cancels open travel immediately. Crossing `1024px` switches layout mode cleanly without toggling `sidebarOpen`. | Close -> `#sidebar-open` (`preventScroll: true`); Open -> `#sidebar-close` (`preventScroll: true`). Pointer triggers tag `.from-pointer` to suppress spurious keyboard focus rings/tooltips. Overlay traps `Tab`/`Shift+Tab` inside `#sidebar`; if workspace held focus when resizing into open drawer, focus moves immediately to `#sidebar-close`. | Instant open/close (`0ms`), no width/slide/backdrop fade, no press scale. `inert`, `aria-modal`, and focus handoff unchanged. |
| **2** | **Hover / focus tooltips** (Sidebar toggles, scissors `.cut`, and `ScrollToTop`) | `pointerenter` (fine hover pointer); `:focus-visible` (keyboard, not `.from-pointer`); `Escape`; `pointerleave`; `blur`; click; container scroll | Accessible name (`aria-label` / visible text) exists unconditionally at `0ms` independent of tooltip. `Escape` or scroll applies `.tip-dismissed` / `[data-tip-dismissed]` at `0ms`. | Dwell `--motion-tooltip-delay: 400ms`, then reveal `opacity` + subtle lift (`--motion-distance-sm: 6px` or `4px`) over `--motion-hover: 120ms` (`--ease-standard`). Exit is `0ms`. Suppressed on `@media (pointer: coarse)`. *(Runtime drift note: `scroll-to-top.css` currently omits the `400ms` dwell; align in #324.)* | `pointerleave`, `blur`, `Escape`, click, or `.scroll` scroll cancels pending dwell timer or hides visible tooltip at `0ms`. Re-entering pointer or re-focusing clears dismissed flag. | Tooltip is decorative (`aria-hidden="true"`, `pointer-events: none`) and never receives or steals focus. `Escape` dismisses tooltip while keeping focus on the trigger (in overlay drawer, `Escape` also dismisses drawer). | **Preserve `400ms` dwell (`--motion-tooltip-delay`)**; remove fade and travel (`transition: opacity 0s var(--motion-tooltip-delay), visibility 0s var(--motion-tooltip-delay)`). |
| **3** | **Scissors elimination & restore** | Row hover / `:focus-visible` (reveal); click / `Enter` / `Space` / tap on `.cut` (toggle); question submit (lock) | `S.toggleEliminate` commits at `0ms`: `aria-pressed` flips, `aria-label` updates (`Eliminar`/`Restaurar alternativa <X>`), `.opt.is-eliminated` toggles, radio `input.disabled = elim \|\| !!sub`. Eliminating a draft-selected option clears `selection` at `0ms`; restoring never re-selects. Never fires radio `change`. | Reveal in reserved `--rail` (`36px` / `44px` touch): `opacity` `0 -> 1` over `--motion-hover: 120ms` (`--ease-standard`), zero layout shift; always `opacity: 1` when `aria-pressed="true"` or `@media (pointer: coarse)`. Press: `--motion-pressed: 80ms` (`--motion-scale-press: 0.975`, disabled on coarse touch). **Tier 2 gesture:** `.blade-a`/`.blade-b` pivot at `--motion-origin-pivot: 12px 12px`, open `--motion-rotate-blade-open: ±10deg` -> cut `--motion-rotate-blade-cut: ∓34deg` over `--motion-expand: 220ms` (reversed on restore). | Rapid re-click removes `.is-cutting`/`.is-restoring`, resets animation, and plays in the new direction matching committed state; `e.repeat` ignored. Submitting the question immediately disables `.cut` and cancels active blade motion. | Focus remains on `.cut` button throughout eliminate/restore; never jumps to the radio or workspace. | Instant opacity, strikethrough, and dashed-letter swap (`0ms`); no blade rotation, no press scale. |
| **4** | **Radio option draft selection & elimination interaction** | Click / tap / Arrow keys / `Space` on enabled `.choice` or `input[type="radio"]` | `S.select` commits `selection = optionId` at `0ms`; `input.checked = true`, `Responder` sets `aria-disabled="false"`, empty-selection hint clears. **No grading or key reveal on selection.** Eliminated rows have `input.disabled = true` and cannot be selected. | Hover fill (`--hover`): `--motion-hover: 120ms`; press (`--selected`): `--motion-pressed: 80ms`; draft selection (`--accent-soft` row + `--accent` letter badge): `--motion-select: 150ms` (`--ease-standard`). | Rapid option switching commits latest selection at `0ms` and retargets CSS fill transition without lag. `pointercancel` or drag-out cancels hover/press without committing selection. | Native roving radio focus remains on the selected `input[type="radio"]` with `:focus-visible` outline (`2px solid var(--accent)`). Native arrow navigation skips disabled/eliminated radios. | Instant background, border, and letter-badge update (`0ms`); no press scale. |
| **5** | **Explicit Answer submission & Retry** | Click / `Enter` / `Space` on `Responder` (`[data-act="answer"]`) or `Refazer` (`[data-act="retry"]`); optional `Ver comentário` (`[data-act="explain"]`) | **No-selection submit:** rejected at `0ms`; polite `role="status"` live region and hint prompt selection. **Valid submit:** `S.submit` commits `submitted` (`correct` / `incorrect` / `annulled` / `ungraded`) at `0ms`; radios & `.cut` disable; `Responder` hides; `Refazer` (and `Ver comentário` if present) shows; semantic row classes, text tags (`Sua resposta`, `Gabarito` / `Marcação da matriz`), icons, and provenance box render immediately. **Retry:** `S.retry` clears `submitted` and `selection` at `0ms`, removes explanation and status box, unlocks options, restores `Responder`. | Semantic row fill (`--correct-soft` / `--incorrect-soft`) and status reveal: `--motion-select: 150ms` / `--motion-hover: 120ms` (`--ease-standard`). Explanation disclosure: `--motion-expand: 220ms` open / `--motion-collapse: 200ms` close + chevron `--motion-rotate-chevron: 180deg`. **Tier 2 (pending approval):** check stroke-draw + `--motion-scale-pop: 1.04` (`spring-bouncy`); incorrect finite horizontal shake `--motion-shake: 280ms` (`±3px`). | Retry immediately cancels any in-flight feedback, shake, stroke-draw, or explanation transition (`0ms`). Double-clicking `Responder` is idempotent because the button hides at `0ms`. | Accepted submit -> focus moves to `Refazer` (`[data-act="retry"]`). Rejected no-selection submit -> focus stays on `Responder`. Retry -> focus moves to first enabled radio `input:not(:disabled)` in that question. | Instant semantic color, text tag, icon, status box, and explanation show/hide (`0ms`); no shake, no stroke-draw, no scale pop, no chevron rotation. |
| **6** | **Pagination navigation** | Click / `Enter` / `Space` on `Página anterior`, page number (`1..N`), or `Próxima página` | `S.setPage` commits target page at `0ms` (no-op at boundaries `page <= 1` / `page >= total` or current page); question list and pagination bar re-render with `aria-current="page"` and updated range text; `el.scroll.scrollTop = 0` executes at `0ms`. Ellipsis (`…`) is non-interactive (`aria-hidden="true"`). | Button hover `--motion-hover: 120ms`, press `--motion-pressed: 80ms` (`--motion-scale-press: 0.975`). Optional restrained list opacity refresh (`--motion-hover: 120ms`, `--ease-standard`; non-blocking). | Rapid page clicks commit latest valid page at `0ms` and cancel any prior list fade; no queued transitions. | Focus hands off immediately (`0ms`) to the first rendered question heading (`.question h2[tabindex="-1"]`) with `{ preventScroll: true }` after `scrollTop = 0`. | Instant page render and scroll reset (`0ms`); no opacity fade, press scale, or chevron nudge. |
| **7** | **ScrollToTop ([#317](https://github.com/ianmaciel7/exams-app/issues/317))** | `.scroll` scroll or `ResizeObserver` crossing threshold (`scrollTop > clientHeight * threshold`, default `1`); obstacle reflow (`[data-scroll-to-top-avoid]`); click / `Enter` / `Space` on `.scroll-to-top`; `Escape` on focused button | On next `rAF`, `visible` commits `data-hidden` and `button.inert = !visible`, and updates `--scroll-to-top-lift` to avoid overlapping actions/pagination (hides if lifted above `area.top + 8`). Click invokes `scroller.scrollTo({ top: 0, behavior })` at `0ms`. `Escape` sets `data-tip-dismissed` at `0ms`. | Show/hide `opacity` `0 <-> 1` over `--motion-hover: 120ms` (`--ease-standard`). Scroll uses native `behavior: 'smooth'` when motion is allowed. Hover `--hover` / active `--selected`. | Manual wheel/touch/keyboard scroll interrupts native smooth scroll immediately. Re-crossing threshold mid-fade reverses opacity cleanly. Obstacle collision hides button before clipping. | Click while focused -> focus moves at `0ms` to `[data-scroll-to-top-focus]` (`#exam-title`, fallback `.scroll`, `preventScroll: true`). Becoming hidden while focused -> focus moves to `.scroll` (`preventScroll: true`) *before* `button.inert = true` so focus is never trapped. | `scroller.scrollTo({ top: 0, behavior: 'instant' })`; `.scroll-to-top { transition: none; }` (instant show/hide, `0ms`). |
| **8** | **Light / Dark theme toggle** | Click / `Enter` / `Space` on `#theme-btn` (`Tema escuro`), or OS `prefers-color-scheme: dark` change (when session override is unset) | `S.setTheme` commits `'light'` or `'dark'` in session state at `0ms` (never persisted across reloads per Define BR-07); `document.documentElement` updates `data-theme`; `#theme-btn[aria-pressed]` updates at `0ms`. | **Instant swap (`--motion-delay-none: 0ms`)** across all color tokens — no cross-fade or animated theme flash. `#theme-btn` hover/press uses standard `--motion-hover: 120ms` / `--motion-pressed: 80ms`. | Rapid toggles swap `data-theme` atomically at `0ms`; latest click wins with zero queued transitions. OS change applies immediately only when user has not explicitly chosen a theme in the session. | Focus remains on `#theme-btn` with `:focus-visible` outline rendered in the active theme's `--accent`. | Identical (`0ms` instant swap). |

---

## 4. Canonical Motion Tokens & Prototype Drift Reconciliation

### 4.1 Canonical Token Reference (`08-design-system/project/tokens.json`)

Canonical numeric values live exclusively in [`artifacts/v0.1.0/08-design-system/project/tokens.json`](../08-design-system/project/tokens.json). Do not edit derived snapshots in place.

| Category | Canonical Token | Canonical Value | Approval Status | Contract Role |
|---|---|---|---|---|
| **Delay** | `--motion-delay-none` | `0ms` | Baseline | Immediate functional state commit & theme swap |
| **Duration** | `--motion-pressed` | `80ms` | Baseline | Tactile press feedback |
| **Duration** | `--motion-hover` | `120ms` | Baseline | Hover fill, scissors reveal, status/tooltip/ScrollToTop fade |
| **Duration** | `--motion-select` | `150ms` | Baseline | Draft radio selection & semantic answer fill |
| **Duration** | `--motion-collapse` | `200ms` | Baseline | Sidebar, drawer, and explanation close |
| **Duration** | `--motion-expand` | `220ms` | Baseline | Sidebar, drawer, explanation open & scissors cut/restore |
| **Delay** | `--motion-tooltip-delay` | `400ms` | Baseline | Tooltip dwell wait (preserved under reduced motion) |
| **Duration** | `--motion-shake` | `280ms` | **Pending** (#309/#329) | Tier 2 finite horizontal shake on incorrect feedback |
| **Duration** | `--motion-morph` | `360ms` | **Pending** (#309/#329) | Brand/geometric path morph studies (not on reading screens) |
| **Stagger / Hold** | `--motion-stagger-fast` / `base` / `--motion-hold-short` | `25ms` / `35ms` / `180ms` | **Pending** (#309/#329) | Compact icon/playground stagger and multi-phase hold |
| **Easing** | `--ease-standard` / `decelerate` / `accelerate` | `cubic-bezier(0.2, 0, 0, 1)` / `(0, 0, 0.2, 1)` / `(0.3, 0, 1, 1)` | **Pending** (#309/#329) | Primary, enter, and exit CSS curves |
| **Distance** | `--motion-distance-sm` / `md` | `6px` / `16px` | **Pending** (#309/#329) | Tooltip/chevron small travel; panel entrance travel |
| **Scale** | `--motion-scale-press` / `pop` | `0.975` / `1.04` | **Pending** (#309/#329) | Tactile press micro-scale (Tier 1) & check settle (Tier 2) |
| **Rotation** | `--motion-rotate-chevron` / `blade-open` / `blade-cut` | `180deg` / `10deg` / `34deg` | **Pending** (#309/#329) | Disclosure chevron and individual scissors blade angles |
| **Origin** | `--motion-origin-center` / `pivot` | `50% 50%` / `12px 12px` | **Pending** (#309/#329) | Center origin and scissors hinge pivot |
| **Overshoot** | `--motion-overshoot-functional` / `expressive` | `0%` / `12%` | **Pending** (#309/#329) | Tier 1 vs. Tier 2 overshoot budgets |
| **Springs** | `spring-smooth` (`320/30/1`), `spring-snappy` (`480/30/1`), `spring-bouncy` (`420/22/1`), `spring-gentle` (`220/26/1`) | `k / c / m` | **Pending** (#309/#329) | Physics presets for playground & WAAPI/JS studies |

**Physics terminology reconciliation (per [MOTION.md](../../../MOTION.md)):** Damping ratio is `ζ = c / (2 * sqrt(k * m))`; critical damping is strictly `ζ = 1.0`. Under the current `tokens.json` parameters, `spring-smooth` (`ζ ≈ 0.84`), `spring-snappy` (`ζ ≈ 0.68`), `spring-bouncy` (`ζ ≈ 0.54`), and `spring-gentle` (`ζ ≈ 0.88`) are all mathematically underdamped. The `tokens.json` usage note labeling `spring-smooth-damping` as `"critically damped"` is inaccurate and should be reconciled in a Design System token PR ([#279](https://github.com/ianmaciel7/exams-app/issues/279)) rather than silently promoting values here. Until owner sign-off, Tier 1 runtime transitions use the monotonic baseline CSS curve and durations.

### 4.2 Prototype Drift Surfaced by `#330` (`token-parity.mjs`)

Running `node artifacts/v0.1.0/08-design-system/tools/token-parity.mjs` surfaces the following motion-related drift in `artifacts/v0.1.0/11-interactive-prototype/css/`:

| File | Token / Reference | Canonical (`tokens.json`) | Prototype Actual | Drift Kind | Reconciliation & Owner |
|---|---|---|---|---|---|
| `app.css` | `--motion-pressed` | `80ms` | `90ms` | Value mismatch | **Pending:** Align prototype to canonical `tokens.json` in [#324](https://github.com/ianmaciel7/exams-app/issues/324) (do not promote prototype drift silently). |
| `app.css` | `--motion-hover` | `120ms` | `160ms` | Value mismatch | Align to `120ms` in [#324](https://github.com/ianmaciel7/exams-app/issues/324); also fixes `scroll-to-top.css` fade fallback. |
| `app.css` | `--motion-select` | `150ms` | `220ms` | Value mismatch | Align to `150ms` in [#324](https://github.com/ianmaciel7/exams-app/issues/324). |
| `app.css` | `--motion-collapse` | `200ms` | `240ms` | Value mismatch | Align to `200ms` in [#324](https://github.com/ianmaciel7/exams-app/issues/324). |
| `app.css` | `--motion-expand` | `220ms` | `320ms` | Value mismatch | Align to `220ms` in [#324](https://github.com/ianmaciel7/exams-app/issues/324). |
| `app.css` | `--ease-standard` | `cubic-bezier(0.2, 0, 0, 1)` | `cubic-bezier(0.22, 1.04, 0.36, 1)` | Value mismatch (adds overshoot to Tier 1) | Align to monotonic `cubic-bezier(0.2, 0, 0, 1)` in [#324](https://github.com/ianmaciel7/exams-app/issues/324). |
| `app.css` | `--motion-stagger` | *(none; canonical is `--motion-stagger-base: 35ms`)* | `35ms` | Extra non-canonical token | Replace with canonical `--motion-stagger-base` or remove if unused in [#324](https://github.com/ianmaciel7/exams-app/issues/324). |
| `app.css` | `--scale-pressed` | *(none; canonical is `--motion-scale-press: 0.975`)* | `0.975` | Extra non-canonical token | Replace with canonical `--motion-scale-press` in [#324](https://github.com/ianmaciel7/exams-app/issues/324). |
| `app.css` | `--ease-spring-snappy`, `--ease-spring-bouncy` | *(none; canonical uses `spring-*` k/c/m tokens)* | `cubic-bezier(0.22, 1.18, 0.36, 1)`, `cubic-bezier(0.34, 1.42, 0.64, 1)` | Extra non-canonical tokens | Keep out of Tier 1 functional transitions; reconcile Tier 2 CSS approximations vs. canonical tokens in [#324](https://github.com/ianmaciel7/exams-app/issues/324) / [#279](https://github.com/ianmaciel7/exams-app/issues/279). |
| `native-components.css` | `var(--motion-scale-press, 0.975)` (L270), `var(--motion-distance-sm, 6px)` (L319) | `0.975`, `6px` | Unresolved var (fallback-only) | Missing canonical root definition in prototype | Import/define canonical motion tokens in prototype token layer during [#324](https://github.com/ianmaciel7/exams-app/issues/324). |

**Handoff:** Runtime CSS/JS alignment (including `scroll-to-top.css` tooltip dwell and `app.css` token parity) is handed off to **[#324](https://github.com/ianmaciel7/exams-app/issues/324)**; integrated cross-surface verification and physical device/telemetry evidence are handed off to **[#311](https://github.com/ianmaciel7/exams-app/issues/311)**.

---

## 5. Touch & Keyboard Parity Matrix

| Requirement / Edge Case | Keyboard Behavior | Fine Pointer (Mouse/Trackpad) | Coarse Touch (`pointer: coarse`) | Acceptance Guardrail |
|---|---|---|---|---|
| **No hover-only essential controls** | Scissors `.cut` reveals on `:focus-visible` within `.opt`; tooltips show on `:focus-visible` after `400ms` dwell | Scissors reveals on `.opt:hover` (`120ms`); tooltips show on `:hover` after `400ms` dwell | Scissors always visible (`opacity: 1`); tooltips hidden (`display: none`), accessible names remain on buttons | Zero functionality requires hover. |
| **Target size & stability** | `:focus-visible` outline (`2px solid var(--accent)`, `offset: 2px` / `-2px`) never shifts layout | `--rail: 36px`, `--row-min: 44px`, `--button-min: 40px` | `.toggle`, `.cut`, `.btn`, `.pg`, `.theme-btn`, `.scroll-to-top` >= `44×44px`; `.cut` press scale disabled (`transform: none`) | No hit-target shrink or motion-induced layout shift. |
| **No hidden focus / no duplicate toggle** | Exactly one sidebar toggle is visible/focusable per open/closed state (`#sidebar-open[hidden]`). Overlay drawer sets `workspace.inert = true` and traps `Tab`/`Shift+Tab`. `ScrollToTop` moves focus to `.scroll` before `button.inert = true`. | Clicking `#sidebar-close` / `#sidebar-open` / backdrop transfers focus with `.from-pointer` suppression | Tap targets match open/closed state; backdrop tap dismisses overlay cleanly | Focus is never inside an `inert` or `hidden` element; never two visible sidebar toggles. |
| **Rapid repeat & cancellation** | Key repeat (`e.repeat`) ignored on scissors; rapid Arrow/Enter/Page commits latest state at `0ms` | Rapid clicks reverse/retarget transitions; `pointercancel` / drag-out aborts press without committing | Rapid taps reverse scissors/drawer without queuing; scroll cancels smooth ScrollToTop | Latest valid input wins; no animation queue buildup. |
| **Resize & viewport crossing (`1024px`)** | Preserves `sidebarOpen`; if open drawer becomes active while focus is in workspace, moves focus to `#sidebar-close` | Preserves `sidebarOpen`, per-exam page, and `scrollTop`; closes open relation popover | Orientation change recalculates `ScrollToTop` threshold and obstacle lift via `ResizeObserver` | No lost reading scroll, page, or focus context. |
| **Escape & backdrop** | `Escape` dismisses visible tooltips (`0ms`), open relation popover (focus returns to chip), and overlay drawer (focus returns to `#sidebar-open`) | Backdrop click dismisses overlay drawer; outside click dismisses relation popover | Backdrop tap dismisses overlay drawer without activating underlying options | Predictable dismissal order; no accidental underlying click. |
| **Live preference change** | `prefers-reduced-motion` and `prefers-color-scheme` media queries update immediately while session is running | Same — instant theme swap when session theme is unset; reduced motion disables smooth scroll and transitions immediately | Same — OS accessibility/theme toggles take effect without reload | No stale cached preference state. |

---

## 6. High-Risk Interruption State Diagrams

### 6.1 AnswerOption: Draft, Eliminated, and Submitted States

```mermaid
stateDiagram-v2
    [*] --> Unselected : Render question

    Unselected --> DraftSelected : Radio select (0ms commit, 150ms fill)
    Unselected --> Eliminated : Scissors click (0ms commit, 220ms cut)

    DraftSelected --> DraftSelected : Select another option (0ms, latest wins)
    DraftSelected --> Eliminated : Scissors on selected (0ms clears selection)
    DraftSelected --> Submitted : Explicit "Responder" click (0ms grade)

    Eliminated --> Unselected : Scissors restore (0ms, does NOT re-select)
    Eliminated --> Submitted : "Responder" with another option selected (0ms)

    Submitted --> Unselected : "Refazer" click (0ms clear, cancels feedback)
```

### 6.2 Mobile Drawer (`<= 1023px`): Open, Escape, Backdrop, and Resize

```mermaid
stateDiagram-v2
    [*] --> DockedOpen : Viewport >= 1024px (sidebarOpen=true)
    [*] --> OverlayOpen : Viewport <= 1023px (sidebarOpen=true, workspace.inert=true)

    OverlayOpen --> OverlayClosed : Close btn / Backdrop / Escape (0ms state, focus -> #sidebar-open)
    OverlayClosed --> OverlayOpen : Open btn (0ms state, 220ms slide, focus -> #sidebar-close)

    OverlayOpen --> DockedOpen : Resize >= 1024px (workspace.inert=false, keep sidebarOpen=true)
    DockedOpen --> OverlayOpen : Resize <= 1023px (workspace.inert=true, rescue focus -> #sidebar-close)

    OverlayClosed --> DockedClosed : Resize >= 1024px (keep sidebarOpen=false)
    DockedClosed --> OverlayClosed : Resize <= 1023px (keep sidebarOpen=false)
```

---

## 7. References

- [Apple Human Interface Guidelines — Motion](https://developer.apple.com/design/human-interface-guidelines/motion) (purposeful, interruptible, reduced-motion-safe feedback)
- [Designing Grok Bot](https://grok.com/news/designing-grok-bot) (expressive craft reference for Tier 2 iconography — no mascot/asset copying)
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/) (2.2.2 Pause, Stop, Hide; 2.3.3 Animation from Interactions; 2.4.3 Focus Order; 2.5.8 Target Size; 1.4.13 Content on Hover or Focus)
- [MDN — `prefers-reduced-motion`](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion)
- Internal canonical sources: [MOTION.md](../../../MOTION.md), [02 Define](../02-define/spec.md), [08 Design System `tokens.json`](../08-design-system/project/tokens.json), [09 Motion Design README](README.md), [Decision Report](decision-report.md).
