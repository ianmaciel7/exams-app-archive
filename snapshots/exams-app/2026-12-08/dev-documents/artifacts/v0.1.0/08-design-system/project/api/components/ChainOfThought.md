# ChainOfThought

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Present an explicitly shareable explanation or reasoning summary, never private model reasoning.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/ai-elements/base/chain-of-thought (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ai.chain-of-thought`: Present an explicitly shareable explanation or reasoning summary, never private model reasoning.

## Anatomy

Disclosure titled as a summary, ordered explanation steps.

## Variants

collapsed, expanded.

## Sizes

Fluid; controls follow Button.

## States

Demonstrated: collapsed, open, streaming. Not applicable: invalid: none.

## Tokens and themes

--line, --canvas, --muted, result colours with glyph and text. Light and dark specimens are in the preview.

## Accessibility

Ordered list; status per step in text.

## Keyboard and touch

Enter toggles.

## Responsive

Single column; metadata wraps.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Shareable explanation summary only; never private model reasoning. Illustrative fixture: no AI capability is implemented or implied.

## Acceptance criteria

Labelled as a summary, not internal thought.

Preview: `components/ChainOfThought/preview.html`.
