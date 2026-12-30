# FileTree

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Navigate hierarchical files and folders.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/ai-elements/base/file-tree (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ai.file-tree`: Navigate hierarchical files and folders.

## Anatomy

Nested folders as disclosures, file buttons.

## Variants

folder, file, selected.

## Sizes

Fluid; controls follow Button.

## States

Demonstrated: open, selected, empty. Not applicable: loading beyond one level: not shown.

## Tokens and themes

--line, --canvas, --muted, result colours with glyph and text. Light and dark specimens are in the preview.

## Accessibility

Nested lists with native disclosure (not a full ARIA tree).

## Keyboard and touch

Tab and Enter; Up/Down move among visible entries, Home/End reach the ends, Right expands a folder or enters it, Left collapses or returns to its parent. Native disclosures are retained.

## Responsive

Single column; metadata wraps.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Hierarchical file navigation; fixture only. Illustrative fixture: no AI capability is implemented or implied.

## Acceptance criteria

Selected file marked by text and aria-current.

Preview: `components/FileTree/preview.html`.
