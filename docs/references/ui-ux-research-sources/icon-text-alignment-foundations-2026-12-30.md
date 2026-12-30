# Icon and text alignment: geometry, perception and verification

Research slice for [#130](https://github.com/ianmaciel7/exams-app-archive/issues/130), complementing [#104](https://github.com/ianmaciel7/exams-app-archive/issues/104). Source review: 2026-12-30. This note identifies design decisions and observables; it is not an empirical study, a validation of a specific product or a change to existing tokens.

Search aliases: optical alignment / alinhamento optico; visual weight / peso visual; geometric alignment / alinhamento geometrico; baseline / linha de base; cap height / altura de capitais; x-height / altura-x; line box / caixa de linha; keyline alignment / linhas-guia; icon-to-text ratio / proporcao icone-texto; icon label spacing / espacamento icone-rotulo; multilinha / multiline; bidirectional / RTL.

## Primary evidence and limits

| ID | Source and edition | Evidence class and scope |
|---|---|---|
| AL-S1 | [W3C CSS Box Alignment 3](https://www.w3.org/TR/2026/WD-css-align-3-20261008/), 2026-10-08 Working Draft, sections 4.1, 4.2 and 9 | Technical specification draft; positional and baseline alignment of boxes. First/last baseline features are marked at risk; verify implementation in the target browser. |
| AL-S2 | [W3C CSS Inline Layout 3](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/), 2024-12-18 Working Draft, sections 2 and 3 | Technical specification draft; line boxes and glyph alignment metrics. Not a recommendation to vertically center every icon. |
| AL-S3 | [Microsoft OpenType OS/2 metrics](https://learn.microsoft.com/en-us/typography/opentype/spec/os2), OpenType 1.9.1 as displayed, fields sxHeight/sCapHeight/sTypoAscender/sTypoDescender/sTypoLineGap | Technical font specification; font metrics describe type, not the perceived balance of a specific composition. Inspect the actual loaded face and fallback. |
| AL-S4 | [W3C SVG 2 coordinate systems](https://www.w3.org/TR/SVG2/coords.html), sections 8.6 and 8.10, consulted 2026-12-30 | Technical specification; distinguish viewport/viewBox from drawing bounds. Not proof of human-perceived centroid. |
| AL-S5 | [Unicode UAX #9](https://www.unicode.org/reports/tr9/tr9-52.html), revision 52 / Unicode 18.0.0, 2026-09-01 | Stable normative annex for bidirectional text, not an icon-mirroring convention. |
| AL-S6 | [W3C WCAG 2.2](https://www.w3.org/TR/2024/REC-WCAG22-20241212/), Recommendation 2024-12-12, SC 1.4.4, 1.4.10, 1.4.11, 2.4.7, 2.5.8, 4.1.2 | Normative accessibility criteria; [target-size explanation](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) and [reflow explanation](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html) are informative. |

All references are public links; no third-party screenshots, assets or text reproduced. The optical recommendations below are hypotheses/heuristics with explicit local tests, not findings from a perception experiment. ISO editions and empirical HCI literature remain for another slice.

## Decision rules

| ID | Classification | Choose the reference; avoid the failure | Observable verification |
|---|---|---|---|
| AL-01 | Technical geometry + optical heuristic (S1, S4) | Align layout rectangles first; separately compare drawn bounds, internal padding, stroke, asymmetric silhouettes and negative space. A triangle and circle with equal boxes may not look equally centered. Adjust the particular glyph only if a comparison supports it; do not shift every SVG by the same amount. | Record box center and painted bounds in the same coordinate space, including stroke; overlay both on a capture; compare two candidate offsets at normal viewing size. Record preference and reason, not a universal pixel rule. |
| AL-02 | Contextual heuristic (S1, S2) | Single-line button/menu/tab: start with a centered row of icon and label line box. Keep label independently readable. | Compare icon and line-box centers, then visually compare glyph ink against label; verify neither clips at different line heights and weights. No unintended movement on selection/loading/focus. |
| AL-03 | Contextual heuristic (S1, S2) | For a two-line descriptive list or message, use a leading icon associated with the primary line as the first candidate. For an indicator describing the entire block, consider block centering instead. | Wrap at least one label and compare the intended anchor before/after; the action's target remains stable. Check that icon/label associations still make sense in a long row. |
| AL-04 | Technical metrics + contextual heuristic (S2, S3) | Inline icon in prose: align intentionally relative to the run's baseline or capital/body height rather than treating the paragraph as a flex row. Font size is not cap height or ink height. Ascenders and descenders may extend beyond the core letters; use the actual font in the current language. | Use short and wrapping samples (e.g. A, x, g, Acao, Joao, and accented equivalents) plus fallback font; inspect baseline, visible ink, line height and neighboring lines. Test the inline layout's actual vertical-align, not a hard-coded global translation. |
| AL-05 | Layout heuristic (S1, S5) | For sibling list rows keep leading icon slots, label starts and trailing actions on stable keylines. Use logical start/end and document direction; preserve nesting and semantic source order. Mirror directional arrows only where meaning requires; keep nondirectional marks unchanged. | Compare icon-slot edges, label-start edges and trailing control ends across rows and nested levels in LTR/RTL, including mixed-script labels and numbers. Verify visual and keyboard order, not just a screenshot. |
| AL-06 | Normative criteria when applicable (S6) | Separate visible glyph dimensions from the interactive target. WCAG 2.2 SC 2.5.8 AA normally requires a 24 by 24 CSS-pixel pointer target; exceptions concern spacing, equivalent control, inline, user agent or essential presentation. Larger targets may be appropriate; this does not mandate a 24px icon. Use names for icon-only controls, decorative semantics for redundant icons, focus visibility and relevant non-text contrast. | Measure actual pointer hit region and neighboring target spacing; record applicable exception if any. Inspect accessible name/role, keyboard focus and contrast on rendered states. |
| AL-07 | Normative criteria + layout heuristic (S6) | Preserve relationships under increased text size and reflow. SC 1.4.4 concerns 200% text enlargement (with its exceptions); SC 1.4.10 requires reflow without two-dimensional scrolling or loss at the equivalent of 320 CSS px width for vertical scrolling content, subject to essential two-dimensional layout exceptions. | Check 100%, 200% text and 400% browser zoom from 1280 CSS px (or equivalent 320 CSS px viewport); include long labels, density variations, focus and loading. Independently document any legitimate exception. |

## Original schematic comparisons (not rendered UI)

```text
Same slot, different ink:          First-line anchor vs whole-block anchor:
 +--------+  +--------+            [i] Title line       Title line
 |   /|   |  |  (  )  |                Description  [i] Description
 |  /_|   |  |  (  )  |                continued        continued
 +--------+  +--------+            leading/primary      whole item
 geometric center != optical preference (compare, do not assume)

Shared logical keylines (schematic):
 LTR  | [i] | label begins    | action |
      | [j] | longer label    | action |
 RTL  | action |    label ends | [i] |
      | action |  longer label | [j] |
```

This is a planning sketch; line markers are relationships, not measured distances. A wireframe establishes slots and anchors; high fidelity adds the chosen font, stroke, spacing and evidence. Implementation validates actual rendered geometry, interaction and accessibility.

## Reproducible verification plan (not executed)

1. Make a deterministic synthetic fixture: icon-only button, single-line toolbar control, two-line list row, inline sentence, nested sidebar item. Use original simple shapes and neutral text; no brand assets.
2. Set LTR/RTL, narrow and wide widths, light/dark, default and fallback loaded font; use both asymmetric and symmetric glyphs. Keep one variable per comparison wherever possible. Record environment, CSS, font family/version, viewport, zoom and fixture hash.
3. Capture default, hover, keyboard focus, selected, disabled and loading where applicable. Measure target rect, glyph box, own line box, baseline marker and logical keylines; do not treat a DOM bounding box alone as a painted silhouette. Overlay measured guides; assess alignment at normal viewing size. For any optical offset specify glyph, context, alternatives, observation and review decision.
4. Assert no overlapping or missing text/targets, no unintended keyline displacement, no unexpected label/control detachment, preserved semantic names and order. WCAG checks above are independently scored; keep context-specific tolerances documented instead of invented universal spacing.
5. Publish a compact evidence row: rule ID, fixture hash, device/browser, source ID, measured/documented/inferred, expected and observed, image or limitation, result, reviewer. Mark failed or not executed honestly. For repeated user-facing tests add a keyboard interaction and actual pointer hit test; measuring the position alone does not prove usability.

Existing [UI token specification](../../UI-DESIGN-TOKENS.md) remains the product-specific source of dimensions/gap. Do not overwrite them based on these heuristics. This slice has source inspection only: no render, empirical optical preference, JSON index, full atlas, integration smoke, plugin sync or runtime measurement was performed.
