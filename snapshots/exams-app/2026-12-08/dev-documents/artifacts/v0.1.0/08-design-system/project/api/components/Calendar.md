# Calendar

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Display dates and enable date selection.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/calendar (2026-12-07). Acceptance criteria are targets, not test results.

Official comparison snapshot: https://github.com/shadcn-ui/ui/blob/eb67e232108e581650e3e6c37df42ee346018cb8/apps/v4/registry/bases/base/ui/calendar.tsx ; examples: https://github.com/shadcn-ui/ui/blob/eb67e232108e581650e3e6c37df42ee346018cb8/apps/v4/registry/bases/base/examples/calendar-example.tsx . Reference only; not pixel or API parity.

## Responsibility

`ui.calendar`: Display dates and enable date selection.

## Anatomy

Month header with previous/next, weekday row, day grid.

## Variants

Single, range, multiple selected dates, and fixed-date presets for the synthetic December 2026 fixture.

## Sizes

Cells 36px; 44px touch.

## States

Demonstrated: default, range, disabled, multiple, presets. Not applicable: loading: dates are local.

## Tokens and themes

--accent, --accent-soft, --control-border. Light and dark specimens are in the preview.

## Accessibility

role="grid"; each day has a full date name; aria-selected.

## Keyboard and touch

Arrows move by day/week across month boundaries; Home/End move within the week; Page Up/Down change month; Enter selects; month buttons retain focus. Selection and disabled date bounds persist across navigation.

## Responsive

Seven columns fit 320px.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Pick a date in context.

## Acceptance criteria

Keyboard reaches every day; disabled days are not selectable.

Preview: `components/Calendar/preview.html`.
