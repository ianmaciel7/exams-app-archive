# Toggle

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Change the pressed or active state of a control.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/toggle (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ui.toggle`: Change the pressed or active state of a control.

## Anatomy

Button, icon or label, pressed fill.

## Variants

ghost, outlined; icon-only (needs a name).

## Sizes

min --button-min; 44px touch.

## States

Demonstrated: unchecked, checked, focus, disabled. Not applicable: invalid/loading: a toggle changes local state immediately.

## Tokens and themes

--selected, --accent, --control-border. Light and dark specimens are in the preview.

## Accessibility

aria-pressed reflects state; label does not change with state.

## Keyboard and touch

Enter/Space flip.

## Responsive

Intrinsic width.

## Motion and reduced motion

--motion-select fill.

## Usage

On/off of a view option. Persistent settings use Switch.

## Acceptance criteria

State is conveyed by weight and border as well as fill.

Preview: `components/Toggle/preview.html`.
