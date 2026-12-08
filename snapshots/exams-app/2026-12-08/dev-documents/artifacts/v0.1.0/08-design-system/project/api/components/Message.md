# Message

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Present an individual conversational message.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/message , https://ui.shadcn.com/docs/ai-elements/base/message (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ui.message`: Present an individual conversational message. `ai.message`: Compose conversational content, roles and relevant message actions.

## Anatomy

Role/author, content (Bubble or plain), time, message actions.

## Variants

user, assistant, system; with actions.

## Sizes

Fluid.

## States

Demonstrated: default, streaming, error. Not applicable: checked: none.

## Tokens and themes

--muted, --accent-soft. Light and dark specimens are in the preview.

## Accessibility

Article per message with author name; actions named.

## Keyboard and touch

Tab to actions; actions never hover only.

## Responsive

Single column.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Individual conversational message; the AI pattern adds roles and actions. Illustrative: no AI in v0.1.0.

## Acceptance criteria

Role identifiable in text.

Preview: `components/Message/preview.html`.
