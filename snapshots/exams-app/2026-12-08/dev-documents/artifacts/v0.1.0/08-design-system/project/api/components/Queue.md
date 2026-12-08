# Queue

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Present pending items and their lifecycle.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/ai-elements/base/queue (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ai.queue`: Present pending items and their lifecycle.

## Anatomy

Ordered pending items with status and remove.

## Variants

pending, active, done.

## Sizes

Fluid; controls follow Button.

## States

Demonstrated: pending, done, empty. Not applicable: checked: none.

## Tokens and themes

--line, --canvas, --muted, result colours with glyph and text. Light and dark specimens are in the preview.

## Accessibility

List with count in heading.

## Keyboard and touch

Remove buttons named per item.

## Responsive

Single column; metadata wraps.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Pending items lifecycle. Illustrative fixture: no AI capability is implemented or implied.

## Acceptance criteria

Removing one keeps order of the rest.

Preview: `components/Queue/preview.html`.
