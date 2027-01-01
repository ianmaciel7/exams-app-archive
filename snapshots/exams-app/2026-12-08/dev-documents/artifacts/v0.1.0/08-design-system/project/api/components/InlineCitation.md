# InlineCitation

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Link a claim to its supporting source.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/ai-elements/base/inline-citation (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ai.inline-citation`: Link a claim to its supporting source.

## Anatomy

Claim, numbered marker, source preview.

## Variants

single, multiple sources.

## Sizes

Fluid; controls follow Button.

## States

Demonstrated: closed, open, error. Not applicable: invalid: none.

## Tokens and themes

--line, --canvas, --muted, result colours with glyph and text. Light and dark specimens are in the preview.

## Accessibility

Marker named with the source number and title.

## Keyboard and touch

Enter opens; Escape closes.

## Responsive

Single column; metadata wraps.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Link a claim to support. Illustrative fixture: no AI capability is implemented or implied.

## Acceptance criteria

Every marker resolves to a listed source.

Preview: `components/InlineCitation/preview.html`.
