# Field

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Associate controls with labels, descriptions and validation.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/field , https://ui.shadcn.com/r/styles/base-nova/registry.json (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ui.field`: Associate controls with labels, descriptions and validation. `add.form`: Compose fields into a submittable form (registry-only item, not in the issue baseline).

## Anatomy

Label, control, description, validation message; a form is a sequence of fields plus submit.

## Variants

stacked, inline (checkbox/switch), fieldset group, form composition.

## Sizes

Follows the control.

## States

Demonstrated: default, invalid, filled, disabled. Not applicable: pressed/selected: owned by the control.

## Tokens and themes

--incorrect, --muted, --control-border. Light and dark specimens are in the preview.

## Accessibility

Description and error linked by aria-describedby; aria-invalid; error is text.

## Keyboard and touch

Tab order follows reading order; Enter submits.

## Responsive

Single column below 560px.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Wrap any input that needs help or validation.

## Acceptance criteria

Error is announced and does not rely on colour.

Preview: `components/Field/preview.html`.
