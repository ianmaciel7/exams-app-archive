# DatePicker

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Select and display a date or date range.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/date-picker (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`comp.date-picker`: Select and display a date or date range.

## Anatomy

Trigger with formatted value, popover containing Calendar.

## Variants

single date, range.

## Sizes

Trigger as Input.

## States

Demonstrated: closed, range, disabled. Not applicable: loading/mixed: none.

## Tokens and themes

As Calendar and Popover. Light and dark specimens are in the preview.

## Accessibility

Trigger name includes the chosen date.

## Keyboard and touch

Enter opens; Escape closes and returns focus. Selecting a single date or a complete range updates the trigger, closes the popup and returns focus. Range selection remains open until both endpoints are chosen.

## Responsive

Popover becomes full width below 360px.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Date entry where context helps.

## Acceptance criteria

Chosen date appears in the trigger as text.

Preview: `components/DatePicker/preview.html`.
