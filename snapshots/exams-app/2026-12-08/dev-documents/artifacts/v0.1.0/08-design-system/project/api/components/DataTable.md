# DataTable

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Present tabular data with applicable sorting, filtering, selection and pagination patterns.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/data-table (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`comp.data-table`: Present tabular data with applicable sorting, filtering, selection and pagination patterns.

## Anatomy

Filter input, sortable table, row selection, pagination, summary.

## Variants

sorting, filtering, selection, pagination.

## Sizes

Follows Table.

## States

Demonstrated: default, empty, selected, loading. Not applicable: invalid: none.

## Tokens and themes

As Table, Input, Checkbox and Pagination. Light and dark specimens are in the preview.

## Accessibility

aria-sort on sorted header; selection boxes named by row; counts announced.

## Keyboard and touch

Header buttons sort; Space selects.

## Responsive

Horizontal scroll.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Reference composition only; no v0.1.0 screen uses it.

## Acceptance criteria

Sort, filter and paging compose without losing selection.

Preview: `components/DataTable/preview.html`.
