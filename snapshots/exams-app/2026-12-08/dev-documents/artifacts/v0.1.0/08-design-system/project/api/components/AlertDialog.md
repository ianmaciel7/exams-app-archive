# AlertDialog

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Request explicit confirmation for consequential actions.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/alert-dialog (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ui.alert-dialog`: Request explicit confirmation for consequential actions.

## Anatomy

Backdrop, title, consequence text, cancel and confirm.

## Variants

destructive confirm, neutral confirm.

## Sizes

min(420px, 100% - 32px).

## States

Demonstrated: closed, open. Not applicable: hover/selected: owned by buttons.

## Tokens and themes

--surface, --incorrect, --backdrop. Light and dark specimens are in the preview.

## Accessibility

role="alertdialog" with description; initial focus on cancel.

## Keyboard and touch

Escape cancels; no dismiss by backdrop.

## Responsive

Actions stack when narrow.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Consequential or irreversible actions only.

## Acceptance criteria

Confirm label names the action; cancel is the default focus.

Preview: `components/AlertDialog/preview.html`.
