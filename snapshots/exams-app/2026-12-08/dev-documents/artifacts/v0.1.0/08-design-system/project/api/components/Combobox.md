# Combobox

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Search and select from available options.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/combobox (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ui.combobox`: Search and select from available options.

## Anatomy

Search input, filtered listbox, empty message.

## Variants

single selection.

## Sizes

As Input.

## States

Demonstrated: open, empty, disabled. Not applicable: mixed: none.

## Tokens and themes

--control-border, --selected, --shadow-tooltip. Light and dark specimens are in the preview.

## Accessibility

input role="combobox" with aria-expanded and aria-controls; result emptiness announced.

## Keyboard and touch

Type to filter; ArrowDown enters list; Enter selects.

## Responsive

List follows input width.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Choice from a long set.

## Acceptance criteria

Filtering is case insensitive and shows an empty message.

Preview: `components/Combobox/preview.html`.
