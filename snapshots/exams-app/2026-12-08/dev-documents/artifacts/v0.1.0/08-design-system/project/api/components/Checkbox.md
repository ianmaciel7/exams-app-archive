# Checkbox

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Toggle an independent binary or mixed selection.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/checkbox (2026-12-07). Acceptance criteria are targets, not test results.

Official comparison snapshot: https://github.com/shadcn-ui/ui/blob/eb67e232108e581650e3e6c37df42ee346018cb8/apps/v4/registry/bases/base/ui/checkbox.tsx ; examples: https://github.com/shadcn-ui/ui/blob/eb67e232108e581650e3e6c37df42ee346018cb8/apps/v4/registry/bases/base/examples/checkbox-example.tsx . Reference only; not pixel or API parity.

## Responsibility

`ui.checkbox`: Toggle an independent binary or mixed selection.

## Anatomy

Box, check or dash glyph, label.

## Variants

Single, description, group with synchronized indeterminate parent, table selection.

## Sizes

18px box; row is the target (44px touch).

## States

Demonstrated: unchecked, checked, mixed, invalid, disabled, descriptions, grouped, table. Not applicable: loading/open: none.

## Tokens and themes

--accent, --control-border. Light and dark specimens are in the preview.

## Accessibility

Native input; indeterminate set as a property and exposed as mixed.

## Keyboard and touch

Space toggles; label click toggles.

## Responsive

Label wraps beside the box.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Independent choices.

## Acceptance criteria

Mixed state is visible and announced.

Preview: `components/Checkbox/preview.html`.
