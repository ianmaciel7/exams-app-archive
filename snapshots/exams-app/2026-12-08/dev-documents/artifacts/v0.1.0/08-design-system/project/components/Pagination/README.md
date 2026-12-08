# Pagination

Navigate discrete pages of a collection with predictable slot counts, container-aware responsiveness, and WCAG 2.2 AA accessibility.

Consolidates the former `Pagination` (App Domain) and `PaginationRange` (UI) entries into a single `Pagination` family under `UI · Navigation`. Historical evidence and audits referencing `PaginationRange` are preserved verbatim.

## Anatomy

Standardized composition (modeled on shadcn/ui without imposing framework lock-in):

- `Pagination` — Semantic `<nav>` landmark with accessible name (`aria-label`), optional `dir="ltr" | "rtl"`, and `isLoading` (`aria-busy`). Avoids `container-type: inline-size` on `<nav>` itself so `w-auto` flex compositions keep intrinsic width; container responsiveness is driven by `ResizeObserver` on the surrounding container.
- `PaginationContent` — Unordered `<ul>` list (`flex-nowrap`, `tabular-nums`) holding pagination items on a single horizontal line.
- `PaginationItem` — List item `<li>` wrapper (`shrink-0`).
- `PaginationLink` — Renders semantic `<a>` when `href` is provided (URL navigation) or native `<button type="button">` when `href` is omitted (local state change). Reuses `Button` (`default` for current page only; `ghost` for inactive items).
- `PaginationPrevious` / `PaginationNext` — Directional controls reusing `PaginationLink`, icons (`rtl:rotate-180`), and `Tooltip` in `iconOnly` mode.
- `PaginationEllipsis` — Non-interactive visual overflow indicator (`<span>` with `aria-label` and `sr-only` text); never focusable or clickable.

## Variants and interactive examples

- **Default** (`pagination-default`): Full USWDS 7-slot numeric navigation with live collection presets (`0`, `1`, `2`, `7`, `8`, `60`, `1000`, `Unknown total`), continuous container-width slider (`260–720px`), LTR/RTL interface direction toggle, and loading toggle.
- **Simple** (`pagination-simple`): Numbered sequence without ellipsis for short collections (`1–5`).
- **Icons Only** (`pagination-icons-only`): Previous/Next icon controls with accessible labels, tooltips, and rows-per-page `Select`.
- **With Ellipsis** (`pagination-ellipsis`): Multi-page collection (`60` pages) demonstrating leading and trailing non-interactive ellipses and direct jumps to first/last pages.
- **Compact** (`pagination-compact`): Narrow/mobile layout (`Previous` | `Page X of Y` with accessible direct page `Select` | `Next`) plus unknown-total mode.
- **Data Table** (`pagination-data-table`): Composition reusing `Table`, `Select`, and `Pagination` without duplicating pagination logic.
- **Exams App specimen** (`local`): Explicit visual state matrix + external domain composition (2 items/page, preserving selected answers and eliminated options across page transitions with no auto-grading).

RTL is demonstrated as an interface direction (`dir="rtl"`), not as a separate component.

## Behavior

- **Bounded collections (known `totalPages`)**:
  - `0` pages: renders empty status without inventing page 1; navigation disabled.
  - `1` page: renders `[1]` with Previous and Next disabled.
  - `2–7` pages: renders all page numbers directly with no ellipsis.
  - `>= 8` pages: fixed USWDS **7-slot** layout (excluding Previous/Next) so width stays stable while navigating. First (`1`), last (`totalPages`), current, and adjacent pages are reachable; ellipses appear only in slot 2 and/or slot 6; no duplicate numbers.
  - Shrinking `totalPages` clamps `currentPage` safely (`clampPage`).
- **Unbounded collections (`totalPages` unknown, Carbon `pagesUnknown` / USWDS unbounded)**:
  - Never invents a last page. Uses `hasMore` to control Next and shows a trailing non-interactive ellipsis when more pages exist.

## Responsiveness

Adapts to real container width (`ResizeObserver` + CSS `@container/pagination`):

- **Desktop (`>= 520px`)**: Full 7-slot numeric navigation with text + icon directional controls.
- **Intermediate (`360–519px`)**: Progressive reduction to 5 slots (`1 … current … N`) with icon-only Previous/Next + tooltips.
- **Mobile / narrow panel (`< 360px`)**: Compact variant (`Previous` | `Page X of Y` with direct jump `Select` | `Next`). Zero horizontal overflow or broken wrapping.

## States

- **Demonstrated**: `Default`, `Hover`, `Pressed`, `Focus Visible`, `Current` (`aria-current="page"`), `Disabled`, `Loading` (`aria-busy="true"`).
- **Not applicable**: `Invalid` (navigation controls are not form inputs), `Indeterminate`, `Multi-select`.

## Accessibility (WCAG 2.2 AA)

- Semantic `<nav aria-label="Pagination">` landmark (omits redundant word "navigation" in custom labels per CMS/USWDS).
- `aria-current="page"` exclusively on the active page, paired with weight + primary fill + ring (never color alone).
- Semantic `<a>` for URL routes (`aria-disabled="true"`, `tabIndex={-1}` when disabled) and `<button type="button">` with native `disabled` for local state.
- Hit targets: `40 × 40 px` minimum on pointer devices; `44 × 44 px` minimum on coarse/touch pointers (`@media (pointer: coarse)`).
- Respects `prefers-reduced-motion` (`motion-reduce:transition-none`).
- Announces page updates via polite status (`role="status"` / `aria-live="polite"`) without stealing focus unpredictably.

## Domain integration contract (Question lists)

`Pagination` has zero knowledge of exams, contests, or questions. Question views compose `Pagination` externally while keeping domain rules outside:

- Items per page governed by the approved specification (v0.1.0 default: 2 complete questions per page).
- Selected answers and eliminated options preserved in external exam session state across page changes.
- Current position within the exam communicated externally; no automatic grading on navigation.

## References and divergences

- **Shadcn/ui** (`base/pagination`): Adopted 7-part anatomy; extended `PaginationLink` to support native `<button>` in addition to `<a>`, added `iconOnly` + `Tooltip`, `disabled` limit guards, and `isLoading`.
- **USWDS**: Adopted 7-slot bounded rule, non-interactive ellipsis with accessible label, single-line rule, and unbounded trailing ellipsis.
- **GOV.UK**: Adopted landmark semantics, `aria-current="page"`, accessible numeric labels, and progressive narrow-screen reduction; omitted block-style chapter pagination as out of scope for v0.1.0.
- **Carbon**: Adopted `pagesUnknown` / unbounded handling without inventing a last page.
- **CMS**: Adopted responsive auto-collapse to compact `Page X of Y` with explicit compact mode and non-redundant `<nav>` labeling.
- **WCAG 2.2 AA**: Verified contrast (`tools/contrast.py`), keyboard navigation, focus visibility, reflow, and 44×44 px touch targets.
