# StackTrace

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Display structured diagnostic call-stack information.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/ai-elements/base/stack-trace (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ai.stack-trace`: Display structured diagnostic call-stack information.

## Anatomy

Error title, frames list, expand.

## Variants

collapsed frames, full.

## Sizes

Fluid; controls follow Button.

## States

Demonstrated: error, empty. Not applicable: checked/loading: none.

## Tokens and themes

--line, --canvas, --muted, result colours with glyph and text. Light and dark specimens are in the preview.

## Accessibility

Error text first; frames in a list.

## Keyboard and touch

Disclosure; scroll region focusable.

## Responsive

Single column; metadata wraps.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Structured diagnostic call stack. Illustrative fixture: no AI capability is implemented or implied.

## Acceptance criteria

Message visible without expanding.

Preview: `components/StackTrace/preview.html`.
