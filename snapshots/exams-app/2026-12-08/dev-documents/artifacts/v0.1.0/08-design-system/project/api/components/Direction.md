# Direction

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Support appropriate reading and layout direction.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/direction (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ui.direction`: Support appropriate reading and layout direction.

## Anatomy

Container with a reading direction; logical start/end layout.

## Variants

ltr, rtl.

## Sizes

n/a, layout only.

## States

Demonstrated: default, rtl. Not applicable: Interaction states: this is a layout property.

## Tokens and themes

No tokens of its own. Light and dark specimens are in the preview.

## Accessibility

dir attribute (and lang) set on content.

## Keyboard and touch

Arrow semantics should mirror in rtl (not implemented).

## Responsive

Applies at any width.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Support right-to-left content. The product ships in Portuguese (ltr).

## Acceptance criteria

Order and alignment mirror; numbers stay readable.

Preview: `components/Direction/preview.html`.
