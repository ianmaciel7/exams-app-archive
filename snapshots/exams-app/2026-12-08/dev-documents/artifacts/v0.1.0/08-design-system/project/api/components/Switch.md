# Switch

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Toggle a binary setting with immediate state feedback.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/switch (2026-12-07). Acceptance criteria are targets, not test results.

Official comparison snapshot: https://github.com/shadcn-ui/ui/blob/eb67e232108e581650e3e6c37df42ee346018cb8/apps/v4/registry/bases/base/ui/switch.tsx ; examples: https://github.com/shadcn-ui/ui/blob/eb67e232108e581650e3e6c37df42ee346018cb8/apps/v4/registry/bases/base/examples/switch-example.tsx . Reference only; not pixel or API parity.

## Responsibility

`ui.switch`: Toggle a binary setting with immediate state feedback.

## Anatomy

Track, thumb, label, state text.

## Variants

Default and small, label and description.

## Sizes

36×20 and 28×16 tracks; touch target 44px.

## States

Demonstrated: unchecked, checked, disabled, sizes, descriptions. Not applicable: mixed/invalid: a switch is always on or off.

## Tokens and themes

--accent, --control-border, --surface. Light and dark specimens are in the preview.

## Accessibility

role="switch" with aria-checked; thumb position plus text.

## Keyboard and touch

Enter/Space flip.

## Responsive

Label wraps.

## Motion and reduced motion

--motion-select thumb slide; instant under reduced motion.

## Usage

Setting applied immediately.

## Acceptance criteria

State readable without colour.

Preview: `components/Switch/preview.html`.
