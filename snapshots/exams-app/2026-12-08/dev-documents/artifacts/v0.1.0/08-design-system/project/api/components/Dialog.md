# Dialog

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Present a focused overlay interaction.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/dialog (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ui.dialog`: Present a focused overlay interaction.

## Anatomy

Backdrop, surface, title, body, actions, close.

## Variants

form, informational.

## Sizes

min(420px, 100% - 32px).

## States

Demonstrated: closed, open. Not applicable: hover/checked: owned by contents.

## Tokens and themes

--surface, --backdrop, --shadow-drawer. Light and dark specimens are in the preview.

## Accessibility

Native modal dialog labelled by its title.

## Keyboard and touch

Escape closes; focus trapped by the platform and returned to trigger.

## Responsive

Near full width on phones.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Focused task that interrupts.

## Acceptance criteria

Background inert while open.

Preview: `components/Dialog/preview.html`.
