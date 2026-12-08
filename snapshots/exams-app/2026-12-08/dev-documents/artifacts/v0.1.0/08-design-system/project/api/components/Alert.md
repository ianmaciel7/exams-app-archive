# Alert

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Present contextual information, warnings or errors.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/alert (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ui.alert`: Present contextual information, warnings or errors.

## Anatomy

Glyph, title, description.

## Variants

info, success, warning, error.

## Sizes

One size.

## States

Demonstrated: info, success, warning, error. Not applicable: hover/pressed/disabled: not interactive.

## Tokens and themes

--canvas, --correct-soft, --warning-soft, --incorrect-soft. Light and dark specimens are in the preview.

## Accessibility

role="alert" only for urgent errors, otherwise role="status" or none; glyph plus title word.

## Keyboard and touch

No focus; any action inside is a normal button.

## Responsive

Text wraps.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Persistent contextual message. Transient uses Toast.

## Acceptance criteria

Meaning survives greyscale.

Preview: `components/Alert/preview.html`.
