# TestResults

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Summarize test outcomes and diagnostics.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/ai-elements/base/test-results (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ai.test-results`: Summarize test outcomes and diagnostics.

## Anatomy

Summary counts, per-test rows, failure detail.

## Variants

all passed, with failures.

## Sizes

Fluid; controls follow Button.

## States

Demonstrated: error, success, running. Not applicable: checked: none.

## Tokens and themes

--line, --canvas, --muted, result colours with glyph and text. Light and dark specimens are in the preview.

## Accessibility

Counts in text; glyph per row.

## Keyboard and touch

Disclosure for detail.

## Responsive

Single column; metadata wraps.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Summarise outcomes; values are fictional. Illustrative fixture: no AI capability is implemented or implied.

## Acceptance criteria

Totals match rows.

Preview: `components/TestResults/preview.html`.
