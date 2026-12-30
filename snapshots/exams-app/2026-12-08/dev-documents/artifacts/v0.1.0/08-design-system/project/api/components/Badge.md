# Badge

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Communicate compact status, category or metadata.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/badge (2026-12-07). Acceptance criteria are targets, not test results.

Official comparison snapshot: https://github.com/shadcn-ui/ui/blob/eb67e232108e581650e3e6c37df42ee346018cb8/apps/v4/registry/bases/base/ui/badge.tsx ; examples: https://github.com/shadcn-ui/ui/blob/eb67e232108e581650e3e6c37df42ee346018cb8/apps/v4/registry/bases/base/examples/badge-example.tsx . Reference only; not pixel or API parity.

## Responsibility

`ui.badge`: Communicate compact status, category or metadata.

## Anatomy

Compact label, optional glyph.

## Variants

Default, secondary, destructive, outline, ghost, link; icons, spinner, linked badge, domain status colors.

## Sizes

One size, --text-meta.

## States

Demonstrated: default, success, warning, error, long, variants, icons, links. Not applicable: hover/focus/pressed/disabled: not interactive.

## Tokens and themes

--selected, result soft fills. Light and dark specimens are in the preview.

## Accessibility

Text carries the meaning.

## Keyboard and touch

None.

## Responsive

Never truncates; wraps the row.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Status or category metadata.

## Acceptance criteria

Contrast 4.5:1 in both themes (not measured per specimen).

Preview: `components/Badge/preview.html`.
