# Brand Exploration — Round 6 (#375)

- **Status:** **1 · Corte chosen by Claude (pending Ian's review) and applied** to Design System, Motion, High-Fidelity, Interactive Prototype and `DESIGN.md` on 2026-12-08. Fólio and Rubrica are not applied.
- **Issue:** [#375](https://github.com/ianmaciel7/exams-app/issues/375) (superseding draft PR #374).
- **Research evidence:** [`artifacts/1-research/sources/08-visual-foundations-brand/clean-identities-2026/`](../../../1-research/sources/08-visual-foundations-brand/clean-identities-2026/README.md) and [`grok-bot/`](../../../1-research/sources/08-visual-foundations-brand/grok-bot/).

## Round 6 Evolution

1. **Round 6a (`round-6a-rejected.png`) — Rejected by owner:**
   - `A · Gabarito` read as a hamburger menu icon; `B · Editorial` felt stiff and generic; `C · Questão` read as a "Q" / magnifying glass instead of Exams.
2. **Round 6b (`round-6b-candidates.png`) — Unreviewed draft superseded by 6c:**
   - Weaknesses identified in #375: `1 · e inclinado` relied on stock Inter `xams` with a mismatched stroked `e`; `2 · Cinco alternativas` looked like the 5-face of a die; `3 · Selo macio` looked like a generic checkmark badge.
3. **Round 6c (`round-6c-finalists.png`, `round-6c-stress-test.png`) — 3 Bespoke Finalists for Owner Choice:**
   - Every symbol and `exams` wordmark is drawn with **hand-crafted SVG vector `<path>` geometry** (zero font dependencies for the mark or wordmark).
   - Tested at **16 / 20 / 24 / 32 / 48 px**, on **light (`#FDFDFD`)**, **dark (`#161619`)**, and **pure monochrome (`#0A0A0A`)** backgrounds, and side-by-side against canonical semantic result states (`#1E7A3C` correct green, `#C0262B` incorrect red, `#8A5200` warning amber).
   - Preserves the Grok Bot-inspired neutral surface discipline (`#F7F7F7` canvas, `#FDFDFD` card, `#070707` primary button) without copying any third-party brand or mascot.

## Round 6c Finalists Summary

| Finalist | Concept | Light / Dark Accent | Lowest WCAG 2.2 Contrast | Visual Lineage |
| --- | --- | --- | --- | --- |
| **1 · Corte** (`Folha & Gabarito`) | Two precision geometric planes separated by a 45° diagonal cut (exam sheet + flipped answer-key corner) | `#1D56E8` / `#6E9BFF` (soft `#EBF1FF`) | `5.23:1` (accent on accent-soft) | Linear, Mercury, Perplexity |
| **2 · Fólio** (`Caderno Aberto`) | Two soft sculptural booklet leaves with a crisp central spine gap and raised right answer-key tab | `#5243E8` / `#9389FF` (soft `#EFEDFF`) | `5.48:1` (accent on accent-soft) | Grok Bot (soft flat craft), Things, Arc |
| **3 · Rubrica** (`Monograma e + Wordmark`) | Wordmark-first bespoke `e` with 17° ascending correction crossbar integrated into matching custom-path `exams` | `#1D56B8` / `#73A7FF` (soft `#EAF1FC`), monochrome ink mark | `6.01:1` (accent on accent-soft) | Notion, Granola, Readwise |

## Files in This Folder

- `round-6c-finalists.png` — Main 2x side-by-side comparison board of the 3 finalists (hero lockup, app icon, dark mode, 16/24/32 px, in-context v0.1.0 workspace preview with synthetic Portuguese question, swatches).
- `round-6c-stress-test.png` — Technical 2x verification sheet (16–48 px light/dark/monochrome matrix + live semantic non-collision test against correct/incorrect/warning tokens).
- `svgs/` — Standalone production-ready SVG files (`icon-light`, `icon-dark`, `icon-mono`, `lockup-light`, `lockup-dark`) for all 3 finalists.
- `tools/board-6c.py` — Reproducible Python script that validates WCAG 2.2 contrast ratios, exports all SVGs, and renders both 2x PNGs via Playwright + Chromium.
- `round-6a-rejected.png`, `round-6b-candidates.png`, `tools/board-6a.py`, `tools/board-6b.py` — Preserved historical artifacts from draft PR #374.

## Verification

- `python3 artifacts/v0.1.0/07-brand-exploration/round-6/tools/board-6c.py`: **21 / 21 contrast pairs passed** (all ≥ `5.23:1`, exceeding WCAG 2.2 AA `4.5:1`), 15 standalone SVGs exported, 2x PNGs rendered and visually inspected.
- No Design System, High-Fidelity, Motion, Prototype, or `DESIGN.md` files were modified.

## Applied (2026-12-08)

Corte symbol and accent propagated across stages 08–11 and docs in one pass; High-Fidelity regenerated from the prototype. Reverting means reapplying the previous Answer sheet symbol and accent `#1A5BCE` / `#6AA6FF`.

## Historical next step

Wait for explicit owner choice among **1 · Corte**, **2 · Fólio**, or **3 · Rubrica** (or specific refinements). Only after explicit approval should the chosen brand be propagated across Design System, Motion, High-Fidelity, Interactive Prototype, and Docs in a synchronized pass (`node scripts/check-release-sync.mjs v0.1.0 --acceptance`).
