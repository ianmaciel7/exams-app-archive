# Card

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Group related content and actions into a coherent surface.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/card (2026-12-07). Acceptance criteria are targets, not test results.

Official comparison snapshot: https://github.com/shadcn-ui/ui/blob/eb67e232108e581650e3e6c37df42ee346018cb8/apps/v4/registry/bases/base/ui/card.tsx ; examples: https://github.com/shadcn-ui/ui/blob/eb67e232108e581650e3e6c37df42ee346018cb8/apps/v4/registry/bases/base/examples/card-example.tsx . Reference only; not pixel or API parity.

## Responsibility

`ui.card`: Group related content and actions into a coherent surface.

## Anatomy

Surface, header/title/description, body, footer, optional media.

## Variants

Default, small, edge-to-edge media, divided header/footer, interactive, loading.

## Sizes

Fluid; padding --space-16.

## States

Demonstrated: default, hover, loading, composition, compact, image, bordered. Not applicable: checked/open: none.

## Tokens and themes

--surface, --line, --radius-surface; flat (no shadow). Light and dark specimens are in the preview.

## Accessibility

Heading names the card; interactive card has a single target.

## Keyboard and touch

Tab to inner actions.

## Responsive

Single column.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Group related content. Do not box every question.

## Acceptance criteria

No nested interactive targets.

Preview: `components/Card/preview.html`.
