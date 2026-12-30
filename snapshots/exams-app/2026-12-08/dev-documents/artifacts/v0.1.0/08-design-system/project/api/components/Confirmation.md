# Confirmation

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Request user approval before a consequential action.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/ai-elements/base/confirmation (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ai.confirmation`: Request user approval before a consequential action.

## Anatomy

Request description, approve and reject, recorded outcome.

## Variants

inline (non-modal). Destructive modal uses AlertDialog.

## Sizes

Fluid; controls follow Button.

## States

Demonstrated: pending, approved, rejected. Not applicable: invalid/loading: none.

## Tokens and themes

--line, --canvas, --muted, result colours with glyph and text. Light and dark specimens are in the preview.

## Accessibility

Group labelled by the request; outcome announced.

## Keyboard and touch

Buttons; no default auto-approve.

## Responsive

Single column; metadata wraps.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Approval before a consequential action. Illustrative fixture: no AI capability is implemented or implied.

## Acceptance criteria

Nothing proceeds without an explicit choice.

Preview: `components/Confirmation/preview.html`.
