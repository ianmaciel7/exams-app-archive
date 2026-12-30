# Tool

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Present tool invocation, result, status and relevant controls.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/ai-elements/base/tool (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ai.tool`: Present tool invocation, result, status and relevant controls.

## Anatomy

Tool name, status, input and result disclosures, controls.

## Variants

pending, running, succeeded, failed.

## Sizes

Fluid; controls follow Button.

## States

Demonstrated: running, done, error, pending. Not applicable: checked: none.

## Tokens and themes

--line, --canvas, --muted, result colours with glyph and text. Light and dark specimens are in the preview.

## Accessibility

Status text; sections labelled.

## Keyboard and touch

Disclosure; retry button.

## Responsive

Single column; metadata wraps.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Show a tool invocation. Illustrative fixture: no AI capability is implemented or implied.

## Acceptance criteria

Input and result are distinguishable.

Preview: `components/Tool/preview.html`.
