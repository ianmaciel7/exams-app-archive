# Accordion

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Expand and collapse grouped sections.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/accordion (2026-12-07). Acceptance criteria are targets, not test results.

Official comparison snapshot: https://github.com/shadcn-ui/ui/blob/eb67e232108e581650e3e6c37df42ee346018cb8/apps/v4/registry/bases/base/ui/accordion.tsx ; examples: https://github.com/shadcn-ui/ui/blob/eb67e232108e581650e3e6c37df42ee346018cb8/apps/v4/registry/bases/base/examples/accordion-example.tsx . Reference only; not pixel or API parity.

## Responsibility

`ui.accordion`: Expand and collapse grouped sections.

## Anatomy

Items, each a summary header and panel.

## Variants

Single, multiple expanded items, divided and bordered groups.

## Sizes

Header min --row-min.

## States

Demonstrated: collapsed, open, disabled, multiple, bordered. Not applicable: loading/error: not part of disclosure.

## Tokens and themes

--line, --hover. Light and dark specimens are in the preview.

## Accessibility

Native details/summary.

## Keyboard and touch

Tab to headers; Enter/Space toggle. Up/Down and Home/End navigate the available headers.

## Responsive

Full width.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Grouped optional sections.

## Acceptance criteria

Opening one in single mode closes the other.

Preview: `components/Accordion/preview.html`.
