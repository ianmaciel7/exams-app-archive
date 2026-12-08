# Tooltip

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Provide brief contextual help on hover or focus.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/tooltip (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ui.tooltip`: Provide brief contextual help on hover or focus.

## Anatomy

Focusable trigger and short, non-interactive description.

## Variants

Bottom-aligned start, centre, end; right-aligned (.tip.right) for left-edge controls such as SidebarToggle.

## Sizes

Short text wraps within the viewport.

## States

Demonstrated: closed, open. Not applicable: disabled/selected: tooltip has no own state.

## Tokens and themes

--ink, --surface, --shadow-tooltip, --motion-tooltip-delay; reuses .tip. Light and dark specimens are in the preview.

## Accessibility

The trigger has its own accessible name. Additional context uses role=tooltip and aria-describedby. Matching labels are decorative to avoid duplicate announcements.

## Keyboard and touch

Shows on pointer hover or keyboard focus. Escape dismisses without moving focus; the bubble stays open while the pointer is over it.

## Responsive

Keep essential information visible on touch. The demo bubble clamps to the viewport and can flip above the trigger.

## Motion and reduced motion

Use the shared delay; omit the fade with reduced motion.

## Usage

Use for ambiguous icon controls and short contextual help. Keep required instructions and recovery information visible.

## Acceptance criteria

Hover the bubble, then press Escape. It stays dismissed until hover and focus both clear. Verify an independent accessible name, no viewport clipping and a usable touch fallback.

Preview: `components/Tooltip/preview.html`.
