# SidebarToggle

> **Superseded for the sidebar by [Sidebar 1.1.0](../Sidebar/README.md)** (owner specification 2026-12-08, #354): the single toggle now uses `PanelLeftClose` / `PanelLeftOpen`; when collapsed it lives in the brand area of the 56px icon rail (logo at rest, icon on hover or focus), and the drawer opener appears in the topbar below 1024px. The text below documents the previous zero-track design.

Expanded: static Exams logo and wordmark, with a dedicated visible close button at the right end of the header. Collapsed: the logo at the start of the TopBar becomes the open control on hover or keyboard focus.

## Mandatory states

| State | Visual | Tooltip |
| --- | --- | --- |
| Expanded | Original Exams logo + `Exams` wordmark + visible `PanelLeft` close button | None |
| Expanded + Hover | Original logo + wordmark + highlighted right close button | `Close sidebar` |
| Collapsed | Original Exams logo only | None |
| Collapsed + Hover | `PanelLeft` icon only | `Open sidebar` |

## Visual identity & geometry

- Uses `PanelLeft` (`assets/Icons/panel-left.svg`, 22px, stroke 1.6, no internal arrows) in both expanded and collapsed states.
- Preserves the original 28px Exams logo (`assets/Logos/corte-symbol.svg`).
- `PanelLeft` uses the neutral interface icon colour (`var(--ink)`) in both light and dark themes, with a subtle semantic hover background on the expanded close button; no blue fill, heavy grey box, border, or shadow.
- Only the collapsed logo and `PanelLeft` are layered inside the same 28px `.logo-swap` box within the 36px target (`--rail`; 44px on coarse pointers), guaranteeing zero layout shift.

## Motion, tooltip & accessibility

- Smooth opacity cross-fade using `--motion-hover` (120ms) and `--ease-standard` (`cubic-bezier(0.2, 0, 0, 1)`), interruptible on rapid hover or click.
- Subtle pressed feedback (`--hover` fill and 0.75 swap opacity) over `--motion-pressed` (80ms). Respects `prefers-reduced-motion: reduce`.
- Reuses the Design System Tooltip: end-aligned below the expanded close button and to the right of the collapsed logo control. Labels: `Close sidebar` / `Open sidebar`.
- Supports keyboard (`Tab`, `focus-visible`, `Enter`, `Space`) with `aria-label`, `aria-expanded`, and `aria-controls`.
- Touch devices (`pointer: coarse`) toggle directly on tap with a 44px target and do not rely on hover.
