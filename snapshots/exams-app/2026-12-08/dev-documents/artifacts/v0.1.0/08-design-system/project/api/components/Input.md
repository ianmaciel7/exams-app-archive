# Input

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Accept single-line user input.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/input (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ui.input`: Accept single-line user input.

## Anatomy

Bordered single-line field, optional placeholder.

## Variants

text, number, email, search, password, file.

## Sizes

min --button-min; 44px touch.

## States

Demonstrated: default, focus, invalid, readonly, disabled. Not applicable: selected/checked: not a choice control.

## Tokens and themes

--control-border, --surface, --accent focus. Light and dark specimens are in the preview.

## Accessibility

Always labelled; placeholder is not a label.

## Keyboard and touch

Native editing; correct input type for touch keyboards.

## Responsive

Fills its field.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Short free text.

## Acceptance criteria

Boundary meets 3:1; readonly remains selectable.

Preview: `components/Input/preview.html`.
