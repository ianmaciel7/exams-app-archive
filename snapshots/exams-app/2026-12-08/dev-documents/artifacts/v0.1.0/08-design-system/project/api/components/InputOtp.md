# InputOtp

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Accept segmented verification codes.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/input-otp (2026-12-07). Acceptance criteria are targets, not test results.

Official comparison snapshot: https://github.com/shadcn-ui/ui/blob/eb67e232108e581650e3e6c37df42ee346018cb8/apps/v4/registry/bases/base/ui/input-otp.tsx ; examples: https://github.com/shadcn-ui/ui/blob/eb67e232108e581650e3e6c37df42ee346018cb8/apps/v4/registry/bases/base/examples/input-otp-example.tsx . Reference only; not pixel or API parity.

## Responsibility

`ui.input-otp`: Accept segmented verification codes.

## Anatomy

Named input group, adjacent slots, optional separator, numeric or alphanumeric pattern.

## Variants

Six or four characters, separated groups, numeric and alphanumeric.

## Sizes

Cells 40px; 44px touch.

## States

Demonstrated: default, invalid, disabled, separated, alphanumeric, compact. Not applicable: hover: no meaning beyond the caret.

## Tokens and themes

--control-border, --incorrect. Light and dark specimens are in the preview.

## Accessibility

Group label plus per-cell position names; paste fills all cells.

## Keyboard and touch

Typing advances; Backspace goes back; numeric keypad.

## Responsive

Cells shrink to fit 360px.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Illustrative only: v0.1.0 has no authentication.

## Acceptance criteria

Whole code can be pasted; no auto-submit.

Preview: `components/InputOtp/preview.html`.
