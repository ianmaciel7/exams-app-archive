# DropdownMenu

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Offer a menu of actions from a trigger.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/dropdown-menu (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ui.dropdown-menu`: Offer a menu of actions from a trigger.

## Anatomy

Trigger, menu, items, separators, shortcuts.

## Variants

actions, checkable items. Submenus not demonstrated.

## Sizes

Item min 36px; 44px touch.

## States

Demonstrated: closed, open, disabled. Not applicable: invalid: none.

## Tokens and themes

--surface, --selected, --shadow-tooltip. Light and dark specimens are in the preview.

## Accessibility

aria-haspopup and aria-expanded; role menu/menuitem.

## Keyboard and touch

Arrows, Home, End; Enter; Escape returns focus.

## Responsive

Width follows content.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Actions from a trigger.

## Acceptance criteria

Disabled items cannot activate.

Preview: `components/DropdownMenu/preview.html`.
