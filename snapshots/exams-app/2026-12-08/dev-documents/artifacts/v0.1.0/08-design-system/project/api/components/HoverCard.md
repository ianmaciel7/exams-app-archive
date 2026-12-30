# HoverCard

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Preview contextual details without navigating.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/hover-card (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ui.hover-card`: Preview contextual details without navigating.

## Anatomy

Trigger link and preview card.

## Variants

text preview, entity preview.

## Sizes

max 320px.

## States

Demonstrated: closed, open. Not applicable: disabled: none.

## Tokens and themes

--surface, --shadow-tooltip. Light and dark specimens are in the preview.

## Accessibility

Preview is supplementary; same information reachable at the destination.

## Keyboard and touch

Opens on focus and hover; click toggles for touch.

## Responsive

Full width on narrow.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Peek without navigating.

## Acceptance criteria

Touch users are not blocked.

Preview: `components/HoverCard/preview.html`.
