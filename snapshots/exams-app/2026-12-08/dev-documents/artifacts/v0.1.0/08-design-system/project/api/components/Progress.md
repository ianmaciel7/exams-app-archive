# Progress

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Communicate measurable completion or ongoing progress.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/progress (2026-12-07). Acceptance criteria are targets, not test results.

Official comparison snapshot: https://github.com/shadcn-ui/ui/blob/eb67e232108e581650e3e6c37df42ee346018cb8/apps/v4/registry/bases/base/ui/progress.tsx ; examples: https://github.com/shadcn-ui/ui/blob/eb67e232108e581650e3e6c37df42ee346018cb8/apps/v4/registry/bases/base/examples/progress-example.tsx . Reference only; not pixel or API parity.

## Responsibility

`ui.progress`: Communicate measurable completion or ongoing progress.

## Anatomy

Label, bar, value text.

## Variants

Determinate, indeterminate, labeled and controlled progress.

## Sizes

8px bar.

## States

Demonstrated: default, loading, done, variants, controlled. Not applicable: hover/focus/disabled: not interactive.

## Tokens and themes

--accent, --selected. Light and dark specimens are in the preview.

## Accessibility

Native progress with label; value also as text.

## Keyboard and touch

None.

## Responsive

Fills width.

## Motion and reduced motion

Indeterminate animation stops under reduced motion; text remains.

## Usage

Measurable completion.

## Acceptance criteria

Value readable without the bar.

Preview: `components/Progress/preview.html`.
