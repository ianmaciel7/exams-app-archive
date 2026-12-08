# Command

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Search, navigate and execute commands.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/command (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ui.command`: Search, navigate and execute commands.

## Anatomy

Search input, grouped command list, empty message.

## Variants

inline, inside a Dialog.

## Sizes

max 480px.

## States

Demonstrated: open, empty. Not applicable: checked/invalid: none.

## Tokens and themes

--surface, --selected, --control-border. Light and dark specimens are in the preview.

## Accessibility

Labelled search; results are buttons; emptiness announced.

## Keyboard and touch

Type; ArrowDown into results; Enter runs.

## Responsive

Full width.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Search and run commands; not a v0.1.0 feature.

## Acceptance criteria

Filter hides non-matching items and shows empty text.

Preview: `components/Command/preview.html`.
