# ScrollArea

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Provide scrollable content with appropriate overflow behavior.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/scroll-area , https://ui.shadcn.com/docs/utils/scroll-fade (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ui.scroll-area`: Provide scrollable content with appropriate overflow behavior. `pattern.scroll-fade`: Scroll-fade: edge hint for more content (conceptual).

## Anatomy

Bounded region with native scroll; optional edge fade.

## Variants

vertical, horizontal, faded edge.

## Sizes

Set by the container.

## States

Demonstrated: default, long. Not applicable: checked/invalid: none.

## Tokens and themes

--line, --surface. Light and dark specimens are in the preview.

## Accessibility

Focusable named region so keyboard users can scroll.

## Keyboard and touch

Arrows, PageUp/Down, touch pan.

## Responsive

Follows container.

## Motion and reduced motion

Fade is a static mask, no animation.

## Usage

Prefer native scrolling; scroll-fade is a visual concept hinting more content.

## Acceptance criteria

Fade never hides focused content permanently.

Preview: `components/ScrollArea/preview.html`.
