# Spinner

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Indicate indeterminate activity.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/spinner (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ui.spinner`: Indicate indeterminate activity.

## Anatomy

Ring plus status text.

## Variants

inline, centred.

## Sizes

--icon-sm; 24px.

## States

Demonstrated: loading. Not applicable: All interaction states: it is not a control.

## Tokens and themes

--control-border. Light and dark specimens are in the preview.

## Accessibility

Ring aria-hidden; adjacent role="status" text.

## Keyboard and touch

None.

## Responsive

Fixed.

## Motion and reduced motion

800ms rotation; static under reduced motion.

## Usage

Indeterminate short waits.

## Acceptance criteria

Never the only sign of activity.

Preview: `components/Spinner/preview.html`.
