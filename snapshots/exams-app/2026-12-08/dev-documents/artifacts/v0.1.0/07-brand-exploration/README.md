# 07 Brand Exploration - v0.1.0 Learning Workspace

> **Current revision: v0.1.0-workspace-2026-12-08 — reconciled for #360/#361/#362 (owner review pending).** Approved Round 5 Answer Sheet mark, Grok Bot neutral palette, IBM Plex Sans, and JetBrains Mono are preserved unchanged (`color-parity.py` passed; `116/116` contrast pairs passed). Native design checked (`0` findings) and captured in `12-validation/evidence/v0.1.0-workspace-2026-12-08/stages/07-brand-native.png`.

Status: **Round 5 Answer Sheet and the active Grok Bot palette approved for v0.1.0** on 2026-12-08; see the [approval ledger](../12-validation/README.md#stage-approval-ledger--v010-309). Earlier rounds below are historical proposals.

Native Open Artifact `design`: [`07-brand-exploration/`](./) ([local view](http://127.0.0.1:4800/a/art_0mxdhsnrb992a562fb7fee3df)). It holds a comparison board and, per direction, an identity board and a question-list application. All question content is synthetic Portuguese; no real exam text or answer keys.

## Historical directions — rejected for brand selection

| | A. Margem | B. Prumo | C. Clareira |
| --- | --- | --- | --- |
| Idea | Annotated page, editorial reading | Plumb line, precise neutral | Clearing, calm and legible |
| Symbol | Margin rule and three lines (E) | Plumb line in a solid tile | Open ring with a point |
| Wordmark | `exams`, Source Serif 4 | `exams`, IBM Plex Sans | `exams`, Atkinson Hyperlegible Next |
| Fonts (SIL OFL 1.1) | Source Serif 4, Source Sans 3 | IBM Plex Sans, IBM Plex Mono | Atkinson Hyperlegible Next, system mono |
| Accent (light / dark) | `#0F5C63` / `#6CC5CB` | `#2C4BC4` / `#93A9FF` | `#6B3FA0` / `#C3A1F0` |
| Main risk | Petrol is near the correct-state green | Symbol may read as a T, pin or download icon | Common ring-and-dot idea; wider text |

Comparison criteria on the board: long-statement reading, neutrality, dense content (lists, IDs, code, tables), accent versus result colors, measured contrast, small-size symbol and font families. Ratings are design judgment, not user testing.

Reuse: no approved earlier identity was found in the inputs reviewed, so these are new proposals. Earlier brand attempts are historical and were not reused. Research boards were consulted as evidence only; no third-party brand, color or character was copied intentionally.

## Historical technical baseline: B. Prumo (not a brand recommendation)

Preserved for the existing design-system draft ([#174](https://github.com/ianmaciel7/exams-app/issues/174)) only; not an owner decision. It keeps navigation quiet, keeps the accent distinct from result colors and handles dense exam content.

| Token | Light | Dark |
| --- | --- | --- |
| canvas (navigation) | `#F4F5F7` | `#101216` |
| surface (reading) | `#FFFFFF` | `#16191F` |
| selected (navigation row) | `#E6E8ED` | `#262B34` |
| ink | `#181B22` | `#E8EAF0` |
| muted | `#555C6B` | `#A5ACBA` |
| line (decorative only) | `#DADDE3` | `#2B3039` |
| control border | `#747B8A` | `#6F7789` |
| accent and focus ring | `#2C4BC4` | `#93A9FF` |
| on accent | `#FFFFFF` | `#0E1740` |
| accent soft (draft selection) | `#E9EDFB` | `#1C2547` |
| correct | `#176B45` | `#6FD3A2` |
| correct soft | `#E5F4EC` | `#11301F` |
| incorrect | `#B42338` | `#FF97A4` |
| incorrect soft | `#FCEAED` | `#3C1A20` |

- Fonts: `'IBM Plex Sans', system-ui, sans-serif`; `'IBM Plex Mono', ui-monospace, Consolas, monospace` for identifiers and code. Weights 400, 500, 600, 700.
- Radii: controls, rows and option letters 6 px; monograms and symbol tile 8 px (on its 32 px grid); reading surface 12 px (10 px narrow). These follow the milestone's page layout reference and are the same in all three directions.
- Symbol (`viewBox="0 0 32 32"`): tile `rect` 32 x 32, `rx="8"`; stroke `M9 7h14M16 7v11`, width 2.5, round caps; bob `M16 17l5 4.5-5 6-5-6z`.

## Contrast results

Computed with the WCAG 2.2 relative-luminance formula by [`07-brand-exploration/tools/contrast.py`](tools/contrast.py) (`python 07-brand-exploration/tools/contrast.py`). 20 token pairs in 6 palettes (3 directions, light and dark): **120 of 120 pass** their threshold (4.5:1 text, 3:1 control borders and focus).

| Direction | Lowest text pair, light / dark | Lowest non-text pair, light / dark |
| --- | --- | --- |
| Margem | 5.39 / 6.03 | 3.67 / 3.96 |
| Prumo | 5.47 / 6.23 | 3.89 / 3.92 |
| Clareira | 5.58 / 6.25 | 4.02 / 3.69 |

`line` is a decorative divider and is not tested. These are token-pair results, not a WCAG conformance audit of any screen.

## Checks performed

- Native design `check`: 0 problems, 0 findings.
- Each of the 7 artboards was inspected in a headless Chrome snapshot. Option rows were corrected to the 44 px minimum afterwards on all three screens (`box-sizing`); small width and height adjustments followed.

## Limitations

- Application screens are light theme only. Dark theme is shown as an answer-state specimen on each identity board.
- Desktop width only. Phone, tablet, drawer, zoom and reflow behavior were not designed or tested here.
- Static mockups: no interaction, keyboard, screen-reader, motion or user testing.
- Wordmarks are typeset in the named font, not custom lettering or outlined paths. No production logo files were exported.
- No trademark, logo-similarity or name-availability search. Direction names are internal labels.
- Fonts load from Google Fonts in the artifact; offline views fall back to system fonts. License presence was checked by `OFL.txt` in `google/fonts`; files are not vendored.
- Issue #173 names the folder `08-brand-exploration/`; this work uses `07-brand-exploration/`, matching the 2026-12-07 stage order and the task instruction. The issue text was not changed.
- Stage dependencies (#170-#172 information architecture, flows, wireframes) were not among the inputs; the application follows the milestone's page layout reference and Define.

## Historical round 2 — Expressive Identity (rejected concepts)

[New editable artboard](project/Round-2-Comparison.dc.html) · [Open Artifact local view](http://127.0.0.1:4800/a/art_0mxdhsnrb992a562fb7fee3df#page-exploration).

Owner feedback: use vivid colors inspired by Grok Bot; redo the logo and icons, not only the palette. Transfer flat color, organic/geometric forms and optical weight, not Grok Bot characters or proprietary assets. References: [xAI design case study](https://x.ai/news/designing-grok-bot), [Apple HIG app icons](https://developer.apple.com/design/human-interface-guidelines/app-icons). Linear and Capacities are secondary visual references, not templates.

Three distinct monochrome vector sketches: Fold (reading), Recall (retrieval), Progress (mastery). Each includes color, wordmark and 16/24/32/40 CSS-pixel specimens. These are preliminary sketches, not final marks or a production icon library. The wordmark is typeset in Inter; custom lettering and iconography require a further craft pass. Object glyphs and functional UI icons have separate roles; an animated character remains optional and independent.

| Candidate | Hex |
| --- | --- |
| Orange | `#FF6500` |
| Blue | `#0785FF` |
| Green | `#00CA76` |
| Pink | `#FF2998` |
| Purple | `#9254FF` |
| Yellow | `#FFBE0B` |
| Teal | `#00C5B8` |
| Red | `#FF414D` |
Neutral candidates: #101010, #242424, #F5F5F5, #FFFFFF. Vivid swatches are decorative/brand candidates only; no semantic color or contrast compliance is claimed for these new colors. Do not apply them directly to text or focus rings without contrast validation.

Approval gate: compare silhouettes at actual sizes, light/dark, monochrome and reversed versions; check differentiation from action icons; validate color contrast, reading experience and recognition before finalizing the mark, wordmark, app icon or semantic tokens. Preserve existing screens and design-system work; no migration until the owner approves a direction. Prior contrast results above apply only to historical palettes.

Round 2 previously opened on the Brand Exploration page. Independent identity, palette and iconography artboards are grouped there; prior directions are available on Historical Studies. No production identity has been approved.

## Round 3 — Shape of learning (draft, awaiting approval)

The owner requested a full revision after reviewing the rendered canvas and rejecting the generic logos and incoherent palette. The new native canvas opens its overview in focused mode, with one page per direction and historical studies preserved separately. 

- Arc: returning to a question; an open curved band.
- Imprint: knowledge leaving a durable mark; a compact cutout.
- Weave: connecting ideas; asymmetric rounded ribbons.

Each direction has flat signature, monochrome, reverse, app-icon and actual-size specimens. Palette: Vermilion #FF5C35, Electric Blue #315BFF, Acid Lime #C7F54B, Lilac #AC91FF, Punch Pink #FF77BD, Ink #171717, Paper #F6F4F0 and White #FFFFFF. Primary vermilion is a proposal, not a selected identity. Typography: Space Grotesk and Inter typeset specimens, not custom lettering. Five expressive object glyphs are differentiated from neutral functional controls. A contextual mockup uses synthetic content only. No mascot, gradient, copied reference assets or production token migration. No claims of trademark clearance, user testing, semantic contrast compliance, or logo approval.

## Round 4 — Margem moderna (proposal, awaiting approval)

Owner feedback relayed on 2026-12-07: Prumo rejected (including the "P" icon), Clareira generic, Margem partly liked; wants a more modern look in the Grok Bot aesthetic (light theme, dark button), with an identity of its own and no character. Artboard: [Margem-Moderna.dc.html](project/Margem-Moderna.dc.html), first page of the canvas.

- Symbol: Margem's margin rule and three lines, in a dark rounded tile.
- Dark `primary` action; the petrol `accent` is brighter and bluer, further from the correct-state green.
- Six flat tile colors identify exams. They are decorative, use dark letters and never encode a result.
- No third-party asset, character or mark was copied. The [Grok Bot references](../../1-research/sources/08-visual-foundations-brand/grok-bot/) were used for aesthetic direction only.
- Applied to the Design System, motion boards, motion reel, high fidelity and prototype drafts so it can be judged in context. This is not an approval.
- Contrast: 112 of 112 token pairs pass with [`08-design-system/tools/contrast.py`](../08-design-system/tools/contrast.py).

| Token | Light | Dark |
| --- | --- | --- |
| canvas | `#F5F6F6` | `#0C0E0E` |
| surface | `#FFFFFF` | `#141717` |
| selected | `#E3E6E6` | `#262B2B` |
| ink | `#111414` | `#ECF0EF` |
| muted | `#555D5D` | `#A2ACAB` |
| line | `#E2E5E5` | `#272D2D` |
| control-border | `#6F7979` | `#717B7A` |
| primary | `#111414` | `#F2F4F4` |
| on-primary | `#FFFFFF` | `#111414` |
| accent | `#00677D` | `#5CCFE8` |
| accent-soft | `#E0F4F8` | `#0E2E37` |
| correct | `#2A7314` | `#8FD36B` |
| correct-soft | `#E9F6E3` | `#172D0F` |
| incorrect | `#BC1F33` | `#FF9BA3` |
| incorrect-soft | `#FDEBED` | `#3B171C` |
| warning | `#855000` | `#F0BB5A` |
| warning-soft | `#FFF1D6` | `#33260B` |


## Active color-only direction (2026-12-07, #300)

The owner requested the color and professional finish of the two Grok Bot screenshots, not the agent interaction model. The canonical source is [Design System tokens](../08-design-system/project/tokens.json). Direct light-reference pixel samples: canvas #F7F7F7, surface #FDFDFD, selected #E2E2E2, primary near #070707; entity colors sampled from central pixels: red #FF3548, orange #FF7C17, green #13CA71, teal #0BAC9F, blue #2792FF, purple #905CFF, pink #FF52A5, brown #8F643A and gray #777777. Amber #F19D3B, dark surfaces and accessible semantic variants follow the existing reference-derived draft from PR #295. Screenshots are compressed; these are observed approximations, not official xAI design tokens. Brown and gray remain swatches rather than text-bearing tiles. No changes to layout, brandmark geometry, typography, question behavior, or release scope. Historical studies remain unchanged. Prior artboard/evidence captures represent the original revisions, not this palette. The registered motion film remains a separate native-artifact follow-up until its rendered palette can be verified.

## Owner approval — Round 5 Answer Sheet + Active Palette (#308, 2026-12-08)

- **Status:** **Approved by owner (Ian) on 2026-12-08** for `v0.1.0` ([#308](https://github.com/ianmaciel7/exams-app/issues/308)).
- **Approved direction:** **Round 5 — Answer sheet (folha de gabarito)** symbol/logo direction (see [PR #313](https://github.com/ianmaciel7/exams-app/pull/313) and [08-design-system/project/api/assets/Logos.md](../08-design-system/project/api/assets/Logos.md)) combined with the **active Grok Bot-inspired canonical color palette** ([#300](https://github.com/ianmaciel7/exams-app/issues/300), canonical source in [08-design-system/project/tokens.json](../08-design-system/project/tokens.json)).
- **Scope and preserved notes:** Historical rounds 1–4 remain preserved as design history. No trademark clearance or third-party asset copying is implied; this approval authorizes v0.1.0 Learning Workspace identity continuity across Design System, Motion, High-Fidelity, and Interactive Prototype artifacts.
