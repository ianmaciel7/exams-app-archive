# BreadcrumbLinks

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Show hierarchical location and navigation.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/breadcrumb (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ui.breadcrumb`: Show hierarchical location and navigation. Variant specimens of the existing `Breadcrumb` component.

## Anatomy

nav, ordered list, links, current item.

## Variants

linked, collapsed middle. The domain Breadcrumb (informational, no links) stays canonical for v0.1.0.

## Sizes

--text-small.

## States

Demonstrated: default, collapsed. Not applicable: selected/invalid: none.

## Tokens and themes

Reuses .breadcrumb unchanged; --accent for links. Light and dark specimens are in the preview.

## Accessibility

nav with label; aria-current on last item.

## Keyboard and touch

Tab through links.

## Responsive

Wraps; middle items may collapse behind a button.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Generic hierarchical navigation reference.

## Acceptance criteria

Collapsed levels remain reachable.

Preview: `components/BreadcrumbLinks/preview.html`.
