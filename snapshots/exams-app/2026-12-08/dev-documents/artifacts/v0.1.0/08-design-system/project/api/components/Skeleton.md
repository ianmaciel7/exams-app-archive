# Skeleton

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Reserve content geometry while loading.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/skeleton , https://ui.shadcn.com/docs/utils/shimmer (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ui.skeleton`: Reserve content geometry while loading. `pattern.shimmer`: Shimmer: loading sheen motion (conceptual).

## Anatomy

Blocks matching final geometry; optional shimmer sheen.

## Variants

text, avatar, card; static or shimmer.

## Sizes

Matches the content it reserves.

## States

Demonstrated: loading, streaming. Not applicable: Interaction states: placeholder only.

## Tokens and themes

--selected, --hover. Light and dark specimens are in the preview.

## Accessibility

Region aria-busy with a text status; blocks hidden from readers.

## Keyboard and touch

None.

## Responsive

Percent widths.

## Motion and reduced motion

Shimmer 1600ms linear (proposed, not tokenised); removed under reduced motion.

## Usage

Reserve space while loading. Shimmer is a motion concept, not a package.

## Acceptance criteria

No layout shift when content arrives (not measured).

Preview: `components/Skeleton/preview.html`.
