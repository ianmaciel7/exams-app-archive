# Pagination

Navigate discrete pages of a collection with USWDS 7-slot truncation, container-aware responsiveness, and WCAG 2.2 AA accessibility.

- **Group**: `UI · Navigation` (consolidated from `Pagination` and `PaginationRange`)
- **Preview**: `project/components/Pagination/preview.html`
- **Source**: `shadcn/src/components/ui/pagination.tsx`, `shadcn/src/lib/pagination.ts`

## Exports

| Symbol | Element | Role / Behavior |
|---|---|---|
| `Pagination` | `<nav>` | Navigation landmark (`aria-label="Pagination"`), preserves intrinsic flex width, supports `dir` and `isLoading` (`aria-busy`). |
| `PaginationContent` | `<ul>` | Single-line `flex-nowrap` list with `tabular-nums`. |
| `PaginationItem` | `<li>` | Non-shrinking list item wrapper. |
| `PaginationLink` | `<a>` or `<button>` | Uses `<a>` when `href` is set, `<button type="button">` otherwise. `isActive` sets `aria-current="page"` and `default` variant; inactive uses `ghost`. |
| `PaginationPrevious` | `PaginationLink` | Previous page control with RTL-aware chevron (`rtl:rotate-180`), optional `iconOnly` + `Tooltip`. |
| `PaginationNext` | `PaginationLink` | Next page control with RTL-aware chevron (`rtl:rotate-180`), optional `iconOnly` + `Tooltip`. |
| `PaginationEllipsis` | `<span>` | Non-interactive overflow indicator with `aria-label` and `sr-only` text. |
| `getPaginationRange` | Function | Pure USWDS 7-slot & unknown-total slot generator (`clampPage`, `getResponsiveMode`). |

## Examples

- `pagination-default` (Default: presets `0, 1, 2, 7, 8, 60, 1000, unknown`, continuous container width slider, LTR/RTL toggle, loading toggle)
- `pagination-simple` (Simple: 5 pages without ellipsis)
- `pagination-icons-only` (Icons Only: icon controls with tooltips + rows per page)
- `pagination-ellipsis` (With Ellipsis: 60 pages, fixed 7-slot USWDS range)
- `pagination-compact` (Compact: narrow/mobile `Page X of Y` + direct jump `Select` + unknown-total toggle)
- `pagination-data-table` (Data Table: composition with `Table`, `Select`, and `Pagination`)
- `local` (Exams App specimen: full state matrix + domain-agnostic question-list composition)

## States

- **Supported**: Default, Hover, Pressed, Focus Visible, Current, Disabled, Loading.
- **Not applicable**: Invalid, Indeterminate, Multi-select.
