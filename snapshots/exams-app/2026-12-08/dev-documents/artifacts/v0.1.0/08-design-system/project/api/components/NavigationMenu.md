# NavigationMenu

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Navigate between grouped destinations.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/navigation-menu (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ui.navigation-menu`: Navigate between grouped destinations.

## Anatomy

nav, top-level destinations, grouped links panel.

## Variants

flat, grouped.

## Sizes

min --button-min.

## States

Demonstrated: default, open. Not applicable: checked/invalid: none.

## Tokens and themes

--accent, --hover. Light and dark specimens are in the preview.

## Accessibility

nav landmark with links; aria-current on destination (not menu roles).

## Keyboard and touch

Tab through links; Enter; Escape closes group.

## Responsive

Groups stack.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Navigate grouped destinations.

## Acceptance criteria

Current destination marked by weight and aria-current.

Preview: `components/NavigationMenu/preview.html`.
