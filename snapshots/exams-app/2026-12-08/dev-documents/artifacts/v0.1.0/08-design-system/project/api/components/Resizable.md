# Resizable

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Adjust the relative dimensions of adjacent regions.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/resizable (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ui.resizable`: Adjust the relative dimensions of adjacent regions.

## Anatomy

Two regions and a separator handle.

## Variants

Side-by-side and vertically stacked resizable panes.

## Sizes

Panes 20%-80%.

## States

Demonstrated: default, vertical, focus. Not applicable: checked/invalid: none.

## Tokens and themes

--control-border, --line. Light and dark specimens are in the preview.

## Accessibility

Focusable separator with aria-valuenow/min/max.

## Keyboard and touch

Arrows along the resize axis move 5%; Home/End reach the bounds; drag with pointer or touch.

## Responsive

Side-by-side panes stack without a resize handle below 480px viewport width. Vertical resizing remains available.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Adjacent regions; not used by v0.1.0.

## Acceptance criteria

Limits respected by keyboard and pointer.

Preview: `components/Resizable/preview.html`.
