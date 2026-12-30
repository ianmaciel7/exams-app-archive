# ContextMenu

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Expose actions relevant to a selected target.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/context-menu (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ui.context-menu`: Expose actions relevant to a selected target.

## Anatomy

Target area, menu, items.

## Variants

secondary click, explicit button fallback.

## Sizes

As DropdownMenu.

## States

Demonstrated: closed, open. Not applicable: invalid/loading: none.

## Tokens and themes

--surface, --selected, --shadow-tooltip. Light and dark specimens are in the preview.

## Accessibility

Every command also reachable by a visible button.

## Keyboard and touch

Context-menu key or Shift+F10; arrows; Escape.

## Responsive

Touch uses the button; long press not implemented.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Actions about one target.

## Acceptance criteria

No action exists only in the context menu.

Preview: `components/ContextMenu/preview.html`.
