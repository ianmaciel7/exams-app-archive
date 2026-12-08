# Subagent

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Present delegated work and its observable status.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/ai-elements/base/subagent (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ai.subagent`: Present delegated work and its observable status.

## Anatomy

Delegate name, task, status, result disclosure.

## Variants

running, done, failed.

## Sizes

Fluid; controls follow Button.

## States

Demonstrated: running, done, error. Not applicable: checked: none.

## Tokens and themes

--line, --canvas, --muted, result colours with glyph and text. Light and dark specimens are in the preview.

## Accessibility

Status as text; live only while running.

## Keyboard and touch

Disclosure.

## Responsive

Single column; metadata wraps.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Observable status of delegated work. Illustrative fixture: no AI capability is implemented or implied.

## Acceptance criteria

No claim of work not observed.

Preview: `components/Subagent/preview.html`.
