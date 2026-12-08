# Toast

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Present transient, non-blocking feedback.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/toast , https://ui.shadcn.com/r/styles/base-nova/registry.json (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ui.toast`: Present transient, non-blocking feedback. `ui.sonner`: Reference pattern for transient notifications; map to the shared toast responsibility.

## Anatomy

Message, optional action (undo), dismiss.

## Variants

neutral, success, error, with action; stacked.

## Sizes

max 360px.

## States

Demonstrated: default, success, error. Not applicable: checked/invalid: none.

## Tokens and themes

--ink, --surface, --shadow-tooltip. Light and dark specimens are in the preview.

## Accessibility

Polite live region (alert for errors); does not take focus; no auto-dismiss while it holds an action.

## Keyboard and touch

Dismiss and action are buttons.

## Responsive

Full width at the bottom on narrow.

## Motion and reduced motion

No slide implemented; neutral notices expire after five seconds unless hovered or focused.

## Usage

Transient non-blocking feedback. Reference name sonner is an alias of this.

## Acceptance criteria

Undo shown only when undo really exists (here simulated).

Preview: `components/Toast/preview.html`.
