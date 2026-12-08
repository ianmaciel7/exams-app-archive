# Popover

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Reveal contextual content or controls anchored to a trigger.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/popover (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ui.popover`: Reveal contextual content or controls anchored to a trigger.

## Anatomy

Trigger and anchored panel.

## Variants

text, controls.

## Sizes

max 320px.

## States

Demonstrated: closed, open. Not applicable: loading: none.

## Tokens and themes

--surface, --control-border, --shadow-tooltip. Light and dark specimens are in the preview.

## Accessibility

Trigger aria-expanded; focus order continues into panel.

## Keyboard and touch

Enter opens; Escape closes and returns focus.

## Responsive

Panel width follows container. Floating panel clamps to the viewport; tested separately.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Non-modal contextual controls.

## Acceptance criteria

Essential actions are not only inside it.

Preview: `components/Popover/preview.html`.
