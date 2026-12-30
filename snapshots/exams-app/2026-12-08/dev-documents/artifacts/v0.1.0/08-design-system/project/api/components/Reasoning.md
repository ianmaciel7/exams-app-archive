# Reasoning

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Display available user-facing reasoning summaries or progress.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/ai-elements/base/reasoning (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ai.reasoning`: Display available user-facing reasoning summaries or progress.

## Anatomy

Status line, disclosure with user-facing summary.

## Variants

in progress, finished.

## Sizes

Fluid; controls follow Button.

## States

Demonstrated: running, done, error. Not applicable: invalid: none.

## Tokens and themes

--line, --canvas, --muted, result colours with glyph and text. Light and dark specimens are in the preview.

## Accessibility

Progress in a polite status.

## Keyboard and touch

Enter toggles.

## Responsive

Single column; metadata wraps.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Available user-facing progress or summary. Illustrative fixture: no AI capability is implemented or implied.

## Acceptance criteria

Never shows hidden reasoning.

Preview: `components/Reasoning/preview.html`.
