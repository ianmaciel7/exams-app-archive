# Textarea

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Accept multiline text input.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/textarea (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ui.textarea`: Accept multiline text input.

## Anatomy

Multiline field, optional counter.

## Variants

plain, with counter.

## Sizes

min 3 lines; user-resizable vertically.

## States

Demonstrated: default, filled, invalid, disabled. Not applicable: selected/checked: none.

## Tokens and themes

--control-border, --text-body. Light and dark specimens are in the preview.

## Accessibility

Labelled; counter linked by aria-describedby.

## Keyboard and touch

Enter inserts a line; Tab leaves.

## Responsive

Full width.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Longer free text.

## Acceptance criteria

Never clips content horizontally.

Preview: `components/Textarea/preview.html`.
