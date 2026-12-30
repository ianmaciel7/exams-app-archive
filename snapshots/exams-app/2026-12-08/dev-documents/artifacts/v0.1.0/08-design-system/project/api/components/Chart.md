# Chart

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Visualize quantitative data and relationships.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/chart , https://ui.shadcn.com/charts , https://ui.shadcn.com/charts , https://ui.shadcn.com/charts , https://ui.shadcn.com/charts , https://ui.shadcn.com/charts , https://ui.shadcn.com/charts , https://ui.shadcn.com/charts (2026-12-07). Acceptance criteria are targets, not test results.

Official comparison snapshot: https://github.com/shadcn-ui/ui/blob/eb67e232108e581650e3e6c37df42ee346018cb8/apps/v4/registry/bases/base/ui/chart.tsx ; examples: https://github.com/shadcn-ui/ui/blob/eb67e232108e581650e3e6c37df42ee346018cb8/apps/v4/registry/bases/base/examples/chart-example.tsx . Reference only; not pixel or API parity.

## Responsibility

`ui.chart`: Visualize quantitative data and relationships. `chart.area`: Area chart type. `chart.bar`: Bar chart type. `chart.line`: Line chart type. `chart.pie`: Pie chart type. `chart.radar`: Radar chart type. `chart.radial`: Radial chart type. `chart.tooltip`: Chart tooltip category.

## Anatomy

Chart container, data-driven SVG, legends/labels, accessible values, and data table; original static specimens remain as anatomy references.

## Variants

Area, bar, line, pie, radar, radial and data-driven switching between each kind; synthetic data only.

## Sizes

Fluid width, fixed ratio.

## States

Demonstrated: default, hover, empty, loading, controlled. Not applicable: checked/invalid/pressed: charts are read-only.

## Tokens and themes

--accent, --ink, --muted, --line. Result colours are not used for series. Light and dark specimens are in the preview.

## Accessibility

Each plot has a text summary; a data table carries the values; series differ by pattern or label, not colour only.

## Keyboard and touch

Tooltip points are focusable.

## Responsive

SVG scales; labels shrink at 360px (legibility not verified).

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Reference only; v0.1.0 has no analytics.

## Acceptance criteria

Values readable without the graphic.

Preview: `components/Chart/preview.html`.
