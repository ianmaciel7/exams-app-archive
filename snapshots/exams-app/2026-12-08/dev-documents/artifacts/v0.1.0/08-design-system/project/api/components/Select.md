# Select

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Select an option from a defined set.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/select (2026-12-07). Acceptance criteria are targets, not test results.

Official comparison snapshot: https://github.com/shadcn-ui/ui/blob/eb67e232108e581650e3e6c37df42ee346018cb8/apps/v4/registry/bases/base/ui/select.tsx ; examples: https://github.com/shadcn-ui/ui/blob/eb67e232108e581650e3e6c37df42ee346018cb8/apps/v4/registry/bases/base/examples/select-example.tsx . Reference only; not pixel or API parity.

## Responsibility

`ui.select`: Select an option from a defined set.

## Anatomy

Trigger showing the value, listbox, options.

## Variants

Single custom select, grouped custom select, native size specimens and multi-choice popup with checkbox controls.

## Sizes

Trigger as Input.

## States

Demonstrated: closed, open, disabled, invalid, grouped, sizes, multiple. Not applicable: mixed: none.

## Tokens and themes

--control-border, --selected, --shadow-tooltip. Light and dark specimens are in the preview.

## Accessibility

Trigger aria-haspopup="listbox" and aria-expanded; options role="option" with aria-selected.

## Keyboard and touch

Enter opens; arrows move; Enter selects; Escape closes and returns focus.

## Responsive

On narrow screens prefer NativeSelect.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Styled single choice from a defined set.

## Acceptance criteria

Selection updates the trigger and closes the list.

Preview: `components/Select/preview.html`.
