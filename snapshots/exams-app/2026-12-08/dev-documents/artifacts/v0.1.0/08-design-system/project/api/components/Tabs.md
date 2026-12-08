# Tabs

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Switch between related views or panels.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/tabs (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ui.tabs`: Switch between related views or panels.

## Anatomy

Tab list, tabs, panels.

## Variants

underline. Not workspace tabs (out of scope).

## Sizes

Tab min --button-min.

## States

Demonstrated: selected. Not applicable: invalid: none.

## Tokens and themes

--accent, --line. Light and dark specimens are in the preview.

## Accessibility

tablist/tab/tabpanel with aria-selected and aria-controls.

## Keyboard and touch

Left/Right arrows move and activate; Tab enters panel.

## Responsive

List scrolls horizontally.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Switch related views in place.

## Acceptance criteria

One panel visible; selection shown by weight and rule.

Preview: `components/Tabs/preview.html`.
