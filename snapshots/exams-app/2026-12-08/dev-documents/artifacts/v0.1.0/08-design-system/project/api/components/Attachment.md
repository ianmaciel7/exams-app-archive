# Attachment

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Represent attached files or media and relevant actions.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/attachment (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ui.attachment`: Represent attached files or media and relevant actions.

## Anatomy

Type glyph, name, size or progress, actions.

## Variants

file, image thumbnail.

## Sizes

min --row-min.

## States

Demonstrated: default, loading, error. Not applicable: checked: none.

## Tokens and themes

--control-border, --incorrect. Light and dark specimens are in the preview.

## Accessibility

Actions include the file name in their accessible name.

## Keyboard and touch

Tab to open and remove.

## Responsive

Name wraps, actions stay.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Represent attached files. Fixture only: no upload exists.

## Acceptance criteria

Remove acts only on its own item.

Preview: `components/Attachment/preview.html`.
