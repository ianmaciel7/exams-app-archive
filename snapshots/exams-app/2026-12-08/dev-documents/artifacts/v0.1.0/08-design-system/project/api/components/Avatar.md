# Avatar

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Represent a person, account or entity visually.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/avatar (2026-12-07). Acceptance criteria are targets, not test results.

Official comparison snapshot: https://github.com/shadcn-ui/ui/blob/eb67e232108e581650e3e6c37df42ee346018cb8/apps/v4/registry/bases/base/ui/avatar.tsx ; examples: https://github.com/shadcn-ui/ui/blob/eb67e232108e581650e3e6c37df42ee346018cb8/apps/v4/registry/bases/base/examples/avatar-example.tsx . Reference only; not pixel or API parity.

## Responsibility

`ui.avatar`: Represent a person, account or entity visually.

## Anatomy

Circular generic avatar, inline image specimen, initials fallback, status badge, overlapping group and count; domain monogram unchanged.

## Variants

image, initials fallback, stacked group. Exams use the domain monogram.

## Sizes

24, 32 (default), 40px.

## States

Demonstrated: default, loading, image, grouped. Not applicable: hover/pressed: not interactive by itself.

## Tokens and themes

--accent-soft, --accent, --radius-monogram. Light and dark specimens are in the preview.

## Accessibility

Name as alt or aria-label; decorative when the name is adjacent.

## Keyboard and touch

None.

## Responsive

Fixed size.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Person, account or entity.

## Acceptance criteria

Fallback appears when no image exists.

Preview: `components/Avatar/preview.html`.
