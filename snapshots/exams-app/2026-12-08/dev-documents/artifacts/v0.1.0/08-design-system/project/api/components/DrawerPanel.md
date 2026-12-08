# DrawerPanel

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Reveal a sliding panel for contextual content or actions.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/drawer (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ui.drawer`: Reveal a sliding panel for contextual content or actions. Variant specimens of the existing `Drawer` component.

## Anatomy

Backdrop, sliding panel, title, content, actions.

## Variants

bottom (contextual content). The domain Drawer (sidebar overlay) stays canonical for v0.1.0.

## Sizes

Up to 60% height.

## States

Demonstrated: closed, open. Not applicable: checked/invalid: none.

## Tokens and themes

--surface, --backdrop, --shadow-drawer, --motion-expand. Light and dark specimens are in the preview.

## Accessibility

Native modal dialog with title.

## Keyboard and touch

Escape closes; focus returns. Swipe to close not implemented.

## Responsive

Full width.

## Motion and reduced motion

--motion-expand slide on open; none under reduced motion.

## Usage

Contextual content or actions in a sliding panel.

## Acceptance criteria

Close always available without gestures.

Preview: `components/DrawerPanel/preview.html`.
