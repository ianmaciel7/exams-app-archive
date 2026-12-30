# Carousel

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Navigate a sequence of content items.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/carousel (2026-12-07). Acceptance criteria are targets, not test results.

Official comparison snapshot: https://github.com/shadcn-ui/ui/blob/eb67e232108e581650e3e6c37df42ee346018cb8/apps/v4/registry/bases/base/ui/carousel.tsx ; examples: https://github.com/shadcn-ui/ui/blob/eb67e232108e581650e3e6c37df42ee346018cb8/apps/v4/registry/bases/base/examples/carousel-example.tsx . Reference only; not pixel or API parity.

## Responsibility

`ui.carousel`: Navigate a sequence of content items.

## Anatomy

Viewport, slides, previous/next, position text.

## Variants

Single slide plus horizontally scrollable multi-card viewport with snap, gap and previous/next.

## Sizes

Fluid.

## States

Demonstrated: default, disabled, multiple. Not applicable: loading/invalid: none.

## Tokens and themes

--line, --control-border. Light and dark specimens are in the preview.

## Accessibility

Named region; position announced; no autoplay.

## Keyboard and touch

Buttons and Left/Right navigation; horizontal touch swipe changes slides without intercepting vertical scrolling.

## Responsive

One slide per view.

## Motion and reduced motion

No slide animation.

## Usage

Ordered items viewed one at a time; never for exam questions.

## Acceptance criteria

Ends disable the matching button.

Preview: `components/Carousel/preview.html`.
