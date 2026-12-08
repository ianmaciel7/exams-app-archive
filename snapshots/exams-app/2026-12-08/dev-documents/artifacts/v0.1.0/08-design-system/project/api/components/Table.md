# Table

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Present structured data in rows and columns.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/table (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ui.table`: Present structured data in rows and columns.

## Anatomy

Caption, header row, body rows.

## Variants

plain, numeric.

## Sizes

--text-small.

## States

Demonstrated: default, empty. Not applicable: pressed: rows are not controls.

## Tokens and themes

--line, --muted. Light and dark specimens are in the preview.

## Accessibility

caption and scope headers; scroll container is focusable.

## Keyboard and touch

Arrow scroll when focused.

## Responsive

Horizontal scroll, never squashed to illegibility.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Static tabular data.

## Acceptance criteria

Headers associated with cells.

Preview: `components/Table/preview.html`.
