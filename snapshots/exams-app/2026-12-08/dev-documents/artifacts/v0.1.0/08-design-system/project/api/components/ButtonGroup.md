# ButtonGroup

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Group closely related actions.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/button-group (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ui.button-group`: Group closely related actions.

## Anatomy

Group container, adjacent buttons, shared border.

## Variants

horizontal; split (action plus menu trigger); vertical.

## Sizes

Inherits Button.

## States

Demonstrated: default, disabled. Not applicable: loading/error: belong to the individual button.

## Tokens and themes

--control-border, --radius-control. Light and dark specimens are in the preview.

## Accessibility

role="group" with an accessible name.

## Keyboard and touch

Each button is its own tab stop; Enter/Space.

## Responsive

Stacks vertically when the container is too narrow.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Closely related actions only; not for choosing a value (ToggleGroup).

## Acceptance criteria

Group is named; no double borders; focus ring not clipped.

Preview: `components/ButtonGroup/preview.html`.
