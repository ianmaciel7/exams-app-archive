# Typography

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Define semantic text roles, hierarchy and readability.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/typography , https://ui.shadcn.com/docs/typeset (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`comp.typography`: Define semantic text roles, hierarchy and readability. `pattern.typeset`: Typeset: consistent styling of rendered long content (conceptual).

## Anatomy

Semantic roles; a typeset container styling rendered long content.

## Variants

title, question title, statement, option, body, small, meta, identifier, code; typeset flow.

## Sizes

Existing type tokens; narrow variants below 560px.

## States

Demonstrated: default, long. Not applicable: Interaction states: text roles only.

## Tokens and themes

All --text-* roles from tokens.css (unchanged). Light and dark specimens are in the preview.

## Accessibility

Use real headings; reflow at 200% zoom (not tested).

## Keyboard and touch

Links inside are focusable.

## Responsive

Measure 74ch; narrow roles below 560px.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Typeset is a concept: consistent size, leading and flow for generated or imported HTML.

## Acceptance criteria

Hierarchy visible without colour.

Preview: `components/Typography/preview.html`.
