# Menubar

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Provide persistent access to grouped menus.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/menubar (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ui.menubar`: Provide persistent access to grouped menus.

## Anatomy

Bar of menu triggers, menus.

## Variants

text triggers.

## Sizes

min --button-min.

## States

Demonstrated: closed, open. Not applicable: checked/invalid: none.

## Tokens and themes

--line, --selected. Light and dark specimens are in the preview.

## Accessibility

role="menubar" with menuitems.

## Keyboard and touch

Left/Right between triggers; Enter opens; arrows inside; Escape.

## Responsive

Collapses into one DropdownMenu below 560px (not demonstrated).

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Persistent grouped commands; not used by v0.1.0.

## Acceptance criteria

Only one menu open.

Preview: `components/Menubar/preview.html`.
