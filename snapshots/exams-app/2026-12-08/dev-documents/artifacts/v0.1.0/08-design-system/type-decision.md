# Type decision: IBM Plex Sans + JetBrains Mono

Status: **decided by Claude, pending Ian's review.** Not an owner approval.

## Why

The owner disliked the previous type (Inter). The app is for long reading of exam questions in Portuguese, with IDs, years, question numbers and answer letters that must not be misread. Candidates (all Google Fonts, SIL OFL) were rendered with real text from the PPSA 2025 question paper (stems, options, keycaps, numbers, accents).

Evidence: [`evidence/type/type-comparison.png`](evidence/type/type-comparison.png), [`evidence/type/glyph-ambiguity.png`](evidence/type/glyph-ambiguity.png).

| Family | Reading result |
| --- | --- |
| Inter, Geist, Onest, Figtree, Hanken Grotesk | Capital I and lowercase l look the same, so `Il1` and ids such as `Q1l` are ambiguous. Rejected for this product. |
| Atkinson Hyperlegible Next | Most distinct glyphs, but the slashed zero looks odd in "Questão 01" and years. |
| Source Sans 3 | Clear and compact, but small x-height and narrow numerals feel dense at 14-16 px. |
| Noto Sans, Public Sans | Safe but generic; I and l still close. |
| Literata (serif) | Pleasant for stems but clashes with the Grok-inspired interface. |
| **IBM Plex Sans** | Serifed I, tailed l, distinct 1/0/O, open apertures, tabular figures, full Portuguese accents, 400-700 weights. Chosen. |

Mono stays **JetBrains Mono** for IDs, code and keys: the clearest 0/O and 1/l/I, and Ian asked for it on 2026-12-08. Geist Mono (the Grok Bot mono) was compared and is a valid fallback.

Grok Bot's own sans is proprietary and not on Google Fonts, so the aesthetic match is by character (neutral, technical), not by identity.

## Applied

- Tokens (`project/tokens.json`), shadcn theme, catalog previews and bundles: `'IBM Plex Sans'` replaces `'Inter'`.
- Interactive prototype: self-hosted WOFF2 in `11-interactive-prototype/fonts/` (Plex Sans 400/500/600/700, JetBrains Mono 400/500, latin subset, OFL licenses included) via `css/fonts.css`. This follows the prototype rule of no runtime network; before this change the prototype loaded no font at all and fell back to the system font.
- Weights 550 and 650 in prototype CSS resolve to the nearest static weight (600).

## Checked

Prototype at 1280 and 390 px, light and dark, `?data=synthetic`: font files load with network to Google Fonts blocked, no horizontal overflow, no page errors. Screenshots in `evidence/type/`.

## Not changed

Icons stay as they are (stroke icon set). Replacing the icon library was not part of this change.
