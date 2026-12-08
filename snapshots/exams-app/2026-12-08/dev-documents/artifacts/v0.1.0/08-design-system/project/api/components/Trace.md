# Trace

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Present observable execution events and their relationships.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/trace (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ui.trace`: Present observable execution events and their relationships.

## Anatomy

Event list with time, name, duration, status and nesting.

## Variants

flat, nested.

## Sizes

--text-small.

## States

Demonstrated: done, running, error. Not applicable: checked/invalid: none.

## Tokens and themes

--line, result colours with glyph and text. Light and dark specimens are in the preview.

## Accessibility

Nested lists express relationships; status as text.

## Keyboard and touch

Expand with Enter.

## Responsive

Meta wraps under the name.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Observable execution events; fixture only.

## Acceptance criteria

Parent/child is perceivable without indentation alone.

Preview: `components/Trace/preview.html`.
