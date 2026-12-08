# Plan

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Present planned steps and their status.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/ai-elements/base/plan (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ai.plan`: Present planned steps and their status.

## Anatomy

Title, ordered steps each with status.

## Variants

collapsible, flat.

## Sizes

Fluid; controls follow Button.

## States

Demonstrated: running, done, error. Not applicable: checked by user: steps are reported, not toggled.

## Tokens and themes

--line, --canvas, --muted, result colours with glyph and text. Light and dark specimens are in the preview.

## Accessibility

Ordered list; status text.

## Keyboard and touch

Disclosure.

## Responsive

Single column; metadata wraps.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Planned steps and their status. Illustrative fixture: no AI capability is implemented or implied.

## Acceptance criteria

Exactly one status per step.

Preview: `components/Plan/preview.html`.
