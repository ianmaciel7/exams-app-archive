# InputGroup

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Combine input with associated adornments or actions.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/input-group (2026-12-07). Acceptance criteria are targets, not test results.

Official comparison snapshot: https://github.com/shadcn-ui/ui/blob/eb67e232108e581650e3e6c37df42ee346018cb8/apps/v4/registry/bases/base/ui/input-group.tsx ; examples: https://github.com/shadcn-ui/ui/blob/eb67e232108e581650e3e6c37df42ee346018cb8/apps/v4/registry/bases/base/examples/input-group-example.tsx . Reference only; not pixel or API parity.

## Responsibility

`ui.input-group`: Combine input with associated adornments or actions.

## Anatomy

Shared border around adornment, input, action.

## Variants

Prefix/suffix, icon and action button, block-start label, block-end character count, textarea composition.

## Sizes

Same height as Input.

## States

Demonstrated: default, filled, disabled, composition, descriptions. Not applicable: checked/open: none.

## Tokens and themes

--control-border, --muted. Light and dark specimens are in the preview.

## Accessibility

Adornment text is linked with aria-describedby; action buttons are named.

## Keyboard and touch

Input then action in tab order.

## Responsive

Input shrinks, adornments do not.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Units, prefixes, clear or search actions.

## Acceptance criteria

Reads as one control; focus ring surrounds the group.

Preview: `components/InputGroup/preview.html`.
