# PromptInput

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Compose, edit and submit a user request.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/ai-elements/base/prompt-input (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ai.prompt-input`: Compose, edit and submit a user request.

## Anatomy

Labelled textarea, attachments area, submit/stop.

## Variants

idle, submitting.

## Sizes

Fluid; controls follow Button.

## States

Demonstrated: default, running, disabled. Not applicable: checked: none.

## Tokens and themes

--line, --canvas, --muted, result colours with glyph and text. Light and dark specimens are in the preview.

## Accessibility

Labelled; busy state announced.

## Keyboard and touch

Ctrl+Enter submits; Enter inserts line.

## Responsive

Single column; metadata wraps.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Compose and submit a request. Illustrative fixture: no AI capability is implemented or implied.

## Acceptance criteria

Empty request cannot be submitted.

Preview: `components/PromptInput/preview.html`.
