# Task

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Represent a unit of work and its status.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/ai-elements/base/task (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ai.task`: Represent a unit of work and its status.

## Anatomy

Title, status, optional sub-steps.

## Variants

pending, running, done, failed.

## Sizes

Fluid; controls follow Button.

## States

Demonstrated: pending, running, done, error. Not applicable: user checking: status is reported (use Checkbox for user to-dos).

## Tokens and themes

--line, --canvas, --muted, result colours with glyph and text. Light and dark specimens are in the preview.

## Accessibility

Status in text.

## Keyboard and touch

Disclosure.

## Responsive

Single column; metadata wraps.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

A unit of work. Illustrative fixture: no AI capability is implemented or implied.

## Acceptance criteria

Status never colour only.

Preview: `components/Task/preview.html`.
