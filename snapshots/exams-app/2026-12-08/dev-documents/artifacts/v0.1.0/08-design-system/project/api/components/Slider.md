# Slider

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Adjust a value within a bounded range.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/slider (2026-12-07). Acceptance criteria are targets, not test results.

Official comparison snapshot: https://github.com/shadcn-ui/ui/blob/eb67e232108e581650e3e6c37df42ee346018cb8/apps/v4/registry/bases/base/ui/slider.tsx ; examples: https://github.com/shadcn-ui/ui/blob/eb67e232108e581650e3e6c37df42ee346018cb8/apps/v4/registry/bases/base/examples/slider-example.tsx . Reference only; not pixel or API parity.

## Responsibility

`ui.slider`: Adjust a value within a bounded range.

## Anatomy

Track, fill, independently named thumbs, value output.

## Variants

Single, two-thumb interval, multiple values, vertical interval, disabled.

## Sizes

Control height 24px; 44px touch.

## States

Demonstrated: default, disabled, range, multi, vertical. Not applicable: checked/open: none.

## Tokens and themes

--accent. Light and dark specimens are in the preview.

## Accessibility

Native range; value shown as text.

## Keyboard and touch

Arrows, Home, End, PageUp/Down; drag.

## Responsive

Fills the container.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Approximate bounded values.

## Acceptance criteria

Values remain ordered; current values are visible.

Preview: `components/Slider/preview.html`.
