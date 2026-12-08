# ScrollToTop

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes

Return an active reading region to its beginning while keeping the current collection, page and answer state.

## Anatomy and states

A native circular 44 × 44 CSS px button with an upward arrow, an accessible name of **Back to top** and a visual tooltip. At or below the threshold, or when the content cannot scroll, the control fades out and is removed from pointer and keyboard interaction. Hover and pressed states use surface tokens and keyboard focus uses the accent outline. Escape dismisses the visible tooltip.

## Placement and behavior

Mount one control in the positioned reading region, over the bottom-right of that region's viewport. The default threshold is strictly greater than one viewport height. Set the region's `data-threshold` to another non-negative number of viewport heights. The control respects bottom and right safe-area insets. Mark action or pagination groups with `data-scroll-to-top-avoid` so that the control moves upward to clear them or disappears if the viewport has insufficient room.

Activation scrolls only the associated pane to zero. With reduced motion, scrolling is instant and the fade is disabled. If the button owns focus, activation first hands it to the pane heading marked `data-scroll-to-top-focus` (or the focusable pane itself) with preventScroll. The native button supports Enter and Space.

## Tokens and integration

Inherits the current light or dark theme. Uses `--surface`, `--ink`, `--control-border`, `--hover`, `--selected`, `--accent`, existing control and pill radii, and the hover-motion token. Style and controller are local files shared with the prototype by an offline copy. This navigation behavior uses the existing scroll container and native Button semantics.

The specimen provides independent reading panes in both themes and a short-content control case. Scope is one scroll pane per component. Track prototype and native runtime evidence in [validation](../../../12-validation/README.md) and catalog remediation under #279.

Preview: `components/ScrollToTop/preview.html`.
