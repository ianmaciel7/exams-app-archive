# Sheet

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Present supplemental content in an edge-aligned overlay.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/sheet (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ui.sheet`: Present supplemental content in an edge-aligned overlay.

## Anatomy

Backdrop, edge panel, title, content, close.

## Variants

end edge, bottom edge.

## Sizes

min(320px, 85%).

## States

Demonstrated: closed, open. Not applicable: checked: none.

## Tokens and themes

--surface, --shadow-drawer, --backdrop. Light and dark specimens are in the preview.

## Accessibility

Native modal dialog with a title.

## Keyboard and touch

Escape closes; focus returns.

## Responsive

Bottom edge on phones.

## Motion and reduced motion

Entry transition not implemented; none under reduced motion.

## Usage

Supplemental content over the page. v0.1.0 has no right panel.

## Acceptance criteria

Close control always visible.

Preview: `components/Sheet/preview.html`.
