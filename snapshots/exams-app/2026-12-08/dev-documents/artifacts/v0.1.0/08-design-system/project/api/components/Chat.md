# Chat

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Compose the conversational workspace and message flow.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/ai-elements/base/chat (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ai.chat`: Compose the conversational workspace and message flow.

## Anatomy

Message log, suggestions, prompt input.

## Variants

empty, with conversation.

## Sizes

Fluid; controls follow Button.

## States

Demonstrated: default, empty. Not applicable: checked: none.

## Tokens and themes

--line, --canvas, --muted, result colours with glyph and text. Light and dark specimens are in the preview.

## Accessibility

role="log"; composer labelled.

## Keyboard and touch

Enter sends; Shift+Enter new line.

## Responsive

Single column; metadata wraps.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Conversation composition. Illustrative fixture: no AI capability is implemented or implied.

## Acceptance criteria

Sent text appears in the log; empty input cannot send.

Preview: `components/Chat/preview.html`.
