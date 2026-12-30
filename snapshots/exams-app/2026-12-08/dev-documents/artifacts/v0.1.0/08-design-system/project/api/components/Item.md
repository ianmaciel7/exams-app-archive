# Item

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Represent a structured list item with content and actions.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/item (2026-12-07). Acceptance criteria are targets, not test results.

Official comparison snapshot: https://github.com/shadcn-ui/ui/blob/eb67e232108e581650e3e6c37df42ee346018cb8/apps/v4/registry/bases/base/ui/item.tsx ; examples: https://github.com/shadcn-ui/ui/blob/eb67e232108e581650e3e6c37df42ee346018cb8/apps/v4/registry/bases/base/examples/item-example.tsx . Reference only; not pixel or API parity.

## Responsibility

`ui.item`: Represent a structured list item with content and actions.

## Anatomy

Item group, header/footer, leading media, title, description, trailing actions.

## Variants

Default, outline, muted; media and header/footer.

## Sizes

Default and small.

## States

Demonstrated: default, hover, selected, disabled, variants, media, composition. Not applicable: invalid: not a form control.

## Tokens and themes

--hover, --selected, --line. Light and dark specimens are in the preview.

## Accessibility

List semantics; actions are separate named buttons.

## Keyboard and touch

Tab through actions.

## Responsive

Actions wrap under the text.

## Motion and reduced motion

--motion-hover fill.

## Usage

Structured list rows. Exams use ExamNavigationItem.

## Acceptance criteria

Row selection and row action do not conflict.

Preview: `components/Item/preview.html`.
