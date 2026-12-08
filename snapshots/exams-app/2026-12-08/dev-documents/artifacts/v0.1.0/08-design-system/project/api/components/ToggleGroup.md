# ToggleGroup

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Group related toggle controls and selection states.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/toggle-group (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ui.toggle-group`: Group related toggle controls and selection states.

## Anatomy

Named group, toggle items.

## Variants

single selection, multiple selection.

## Sizes

Inherits Toggle.

## States

Demonstrated: selected, disabled. Not applicable: error/loading: none.

## Tokens and themes

--selected, --accent, --control-border. Light and dark specimens are in the preview.

## Accessibility

role="group"; each item aria-pressed.

## Keyboard and touch

Arrows move focus within the group; Enter/Space press.

## Responsive

Wraps.

## Motion and reduced motion

--motion-select fill.

## Usage

Small set of view modes.

## Acceptance criteria

Single mode never has two pressed items.

Preview: `components/ToggleGroup/preview.html`.
