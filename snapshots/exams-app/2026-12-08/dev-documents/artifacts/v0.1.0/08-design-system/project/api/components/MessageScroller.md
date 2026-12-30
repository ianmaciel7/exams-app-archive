# MessageScroller

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Manage conversational scrolling and access to recent content.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/message-scroller (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ui.message-scroller`: Manage conversational scrolling and access to recent content.

## Anatomy

Scrolling log and jump-to-latest button.

## Variants

at end, scrolled back.

## Sizes

Set by container.

## States

Demonstrated: default, empty. Not applicable: checked/invalid: none.

## Tokens and themes

--line, --surface. Light and dark specimens are in the preview.

## Accessibility

role="log" named and focusable; button announces new content.

## Keyboard and touch

Arrows scroll; button jumps.

## Responsive

Fills height.

## Motion and reduced motion

Jump is instant.

## Usage

Keep position while reading older content.

## Acceptance criteria

Never yanks the reader to the end; button appears only when away from end.

Preview: `components/MessageScroller/preview.html`.
