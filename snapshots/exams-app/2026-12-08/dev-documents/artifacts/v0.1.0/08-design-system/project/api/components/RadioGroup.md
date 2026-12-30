# RadioGroup

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Select one option from a mutually exclusive group.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/radio-group (2026-12-07). Acceptance criteria are targets, not test results.

Official comparison snapshot: https://github.com/shadcn-ui/ui/blob/eb67e232108e581650e3e6c37df42ee346018cb8/apps/v4/registry/bases/base/ui/radio-group.tsx ; examples: https://github.com/shadcn-ui/ui/blob/eb67e232108e581650e3e6c37df42ee346018cb8/apps/v4/registry/bases/base/examples/radio-group-example.tsx . Reference only; not pixel or API parity.

## Responsibility

`ui.radio-group`: Select one option from a mutually exclusive group.

## Anatomy

Fieldset, legend, radios with labels.

## Variants

Vertical, horizontal, descriptive choices and radio grid; exam alternatives remain domain AnswerOption.

## Sizes

Row min --row-min on touch.

## States

Demonstrated: selected, invalid, disabled, descriptions, grid. Not applicable: mixed: not possible.

## Tokens and themes

--accent, --control-border. Light and dark specimens are in the preview.

## Accessibility

Native radios sharing a name inside a fieldset.

## Keyboard and touch

Arrows move and select; Tab enters the group once.

## Responsive

Horizontal wraps to vertical.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

One of a few visible options.

## Acceptance criteria

Exactly one selectable; legend names the question.

Preview: `components/RadioGroup/preview.html`.
