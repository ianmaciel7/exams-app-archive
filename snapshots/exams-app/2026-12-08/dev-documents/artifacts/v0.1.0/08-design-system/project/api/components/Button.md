# Button

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Trigger an action or submit a command.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/button (2026-12-07). Acceptance criteria are targets, not test results.

Official comparison snapshot: https://github.com/shadcn-ui/ui/blob/eb67e232108e581650e3e6c37df42ee346018cb8/apps/v4/registry/bases/base/ui/button.tsx ; examples: https://github.com/shadcn-ui/ui/blob/eb67e232108e581650e3e6c37df42ee346018cb8/apps/v4/registry/bases/base/examples/button-example.tsx . Reference only; not pixel or API parity.

## Responsibility

`ui.button`: Trigger an action or submit a command.

## Anatomy

Container, optional leading icon, label.

## Variants

Default (primary), secondary, outline, ghost, destructive, link; leading/trailing icon and icon-only.

## Sizes

xs, sm, default, lg; icon-xs, icon-sm, icon, icon-lg; touch target at least 44px.

## States

Demonstrated: default, hover, pressed, focus, disabled, loading, variants, sizes, icons. Not applicable: selected/checked: use Toggle. error: shown by the surrounding flow.

## Tokens and themes

--accent, --accent-hover, --on-accent, --control-border, --hover, --selected; reuses .btn classes unchanged. Light and dark specimens are in the preview.

## Accessibility

Native button; the label names the action; loading keeps the label and sets aria-busy.

## Keyboard and touch

Enter and Space activate; touch target 44px.

## Responsive

Wraps with its neighbours; label may wrap to two lines.

## Motion and reduced motion

--motion-hover background fade; spinner stops under reduced motion.

## Usage

Commands and submission. Navigation uses a link.

## Acceptance criteria

Every variant has a visible focus ring; disabled is not focusable; loading blocks repeat activation.

Preview: `components/Button/preview.html`.
