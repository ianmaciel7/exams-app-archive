# Terminal

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Present terminal-style output and supported interactions.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/ai-elements/base/terminal (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ai.terminal`: Present terminal-style output and supported interactions.

## Anatomy

Header, output log, copy/clear.

## Variants

output only (no command entry).

## Sizes

Fluid; controls follow Button.

## States

Demonstrated: default, running, error. Not applicable: checked/invalid: none.

## Tokens and themes

--line, --canvas, --muted, result colours with glyph and text. Light and dark specimens are in the preview.

## Accessibility

role="log"; focusable; errors prefixed in text.

## Keyboard and touch

Scroll with arrows; buttons.

## Responsive

Single column; metadata wraps.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Terminal-style output. Illustrative fixture: no AI capability is implemented or implied.

## Acceptance criteria

Does not imply real execution.

Preview: `components/Terminal/preview.html`.
