# Clean 2026 Brand Identities — Reference Study (#375)

- **Date:** 2026-12-08
- **Purpose:** Evidence-only comparative study of clean, modern software identities requested in issue #375 to inform Round 6c brand finalists for Exams App (`artifacts/v0.1.0/07-brand-exploration/round-6/`).
- **Status:** Research evidence only — not product requirements, not approved brand tokens, and no third-party marks, characters, or proprietary assets are copied.

## Scope & Provenance Note

Eleven real-world clean software identities were reviewed alongside the existing Grok Bot visual reference (`../grok-bot/`):

1. **Linear** (`https://linear.app/brand`) — local UI/brand screenshots already archived under `../../04-knowledge-workspace/linear/`
2. **Raycast** (`https://www.raycast.com/press`) — official press & media kit inspected via web browse
3. **Arc** (`https://arc.net/`) — reference identity reviewed via public design documentation
4. **Granola** (`https://www.granola.ai/blog/a-new-look-for-granola`, `https://bpando.org/2026/09/25/ragged-edge-branding-identity-design-granola/`) — 2026 Ragged Edge rebrand reviewed via official blog and BP&O critique
5. **Notion** (`https://www.notion.com/`) — local UI/brand screenshots already archived under `../../04-knowledge-workspace/notion/`
6. **Mercury** (`https://mercury.com/blog/designing-in-the-open`, `https://www.instrument.com/work/mercury`) — brand and typography direction reviewed via public documentation
7. **Things (Cultured Code)** (`https://culturedcode.com/things/`) — product identity and quiet UI discipline reviewed
8. **Readwise / Reader** (`https://readwise.io/`) — local UI screenshot already archived under `../../04-knowledge-workspace/readwise-reader/`
9. **Claude (Anthropic)** (`https://www.anthropic.com/`, `https://claude.ai/`) — local reference folder under `../../05-ai-native-products/claude/`
10. **Mistral** (`https://mistral.ai/`) — geometric pixel/block mark discipline reviewed
11. **Perplexity** (`https://www.perplexity.ai/`) — geometric prism/page mark and quiet search canvas reviewed

**Network capture limitation:** Outbound direct HTTP/browser screenshot capture from the sandboxed VM was blocked (`CURL_BLOCKED`), so no new third-party website screenshots were scraped into this folder. Existing verified local screenshots in `artifacts/1-research/sources/` are cross-referenced in `provenance.json`, and official guideline pages were audited through search/browse on 2026-12-08.

## Synthesized Visual Principles (Transferable to Exams App)

| Brand | Mark Geometry | Wordmark & Type | Color Discipline | Key Transferable Lesson |
| --- | --- | --- | --- | --- |
| **Grok Bot** (aesthetic anchor) | Soft organic-geometric flat silhouettes, generous radii, zero thin outlines | Clean neutral sans, high legibility | Off-white `#F7F7F7`, pure white `#FDFDFD`, near-black `#070707` primary button, vivid flat accents | Keep chrome ultra-quiet and neutral; let one sculptural flat shape carry warmth and craft. |
| **Linear** | Single mathematical circle with 3 diagonal negative-space cuts; scales cleanly to 16 px | Clean geometric sans, tight tracking; monochrome preferred (`#F7F8F8` / `#232326`) | Monochrome-first with restrained indigo/blue accent (`#5E6AD2`) | One precise geometric cut beats complex illustration; monochrome readability is non-negotiable. |
| **Raycast** | Crisp geometric radiating prism/cutout | Tight modern sans; strict dark/light contrast pairs | Neutral surfaces + one decisive brand accent (`#FF6363`) | Reserve vivid brand color strictly for the mark and active focus, never noisy chrome. |
| **Granola (2026)** | Hand-crafted expressive mark; calm product UI despite energetic brand | Distinct display + calm neutral UI sans | Warm natural palette; quiet workspace canvas | Avoid redundant letter-doubling (BP&O critique: a literal `G` icon next to `Granola` reads as "G-Granola"). |
| **Notion** | High-contrast monochrome sculptural cube + monogram | Clean neutral UI sans + editorial serif accents | Pure monochrome ink on warm/clean paper | Achromatic brand marks age effortlessly in reading-heavy personal workspaces. |
| **Mercury** | Minimal geometric orbital/arc mark | Precision custom grotesque (Arcadia) | Quiet neutral surfaces + restrained cool blue/indigo | Typographic precision and optical kerning communicate seriousness and trust immediately. |
| **Things** | Soft rounded blue checkbox tile — calm, tactile, unmistakable at 16 px | Clean humanist sans | Crisp white canvas, muted grays, single blue accent | A single recognizable domain metaphor (without clutter) stays fresh across years of daily use. |
| **Readwise / Reader** | Minimal reading/highlight geometry | Reading-first typography | Warm neutral paper, high-contrast ink | Reading ergonomics and long-form comprehension come before brand ornament. |
| **Claude / Anthropic** | Warm geometric starburst; zero harsh tech clichés | Refined serif/sans pairing | Warm neutral canvas + restrained signature accent | Warmth and intellectual calm fit daily deep-study tools better than loud SaaS gradients. |
| **Mistral** | Bold modular geometric blocks — crisp silhouette at favicon scale | Clean geometric sans | High-contrast ink + structured accent | Thick, balanced primitives survive 16 px rendering without blurring or anti-aliasing mush. |
| **Perplexity** | Geometric overlapping page/prism lines | Clean modern grotesque | Quiet neutral workspace + teal/slate accent | Abstracting "pages / answers" into clean geometry avoids generic document or magnifying-glass clichés. |

## Direct Design Rules Applied to Round 6c Finalists

1. **No cliché literalism:** Avoid hamburger lines (6a-A), stiff serif box-E (6a-B), magnifying-glass Q (6a-C), dice-like 5 dots (6b-2), or generic checkmark badges (6b-3).
2. **True bespoke vector wordmark:** Draw `exams` with hand-tuned SVG paths (optical overshoot, balanced stroke weight, tight tracking) instead of stock `<text>` in Inter.
3. **16 px silhouette test:** Every mark uses 2–3 bold geometric primitives with generous negative-space channels so it stays crisp at 16 px, 24 px, 32 px, and 72 px.
4. **Zero collision with canonical semantic colors:** Canonical `DESIGN.md` tokens reserve `#1E7A3C` (correct green), `#C0262B` (incorrect red), and `#8A5200` (warning amber). Finalist accents must stay clearly separated from all three and meet WCAG 2.2 AA contrast (≥ 4.5:1 for text, ≥ 3:1 for UI graphics).
5. **Preserve Grok Bot surface discipline:** Light neutral canvas (`#F7F7F7`), clean reading card (`#FDFDFD`), deep near-black primary action (`#070707`), generous whitespace, and no mascot or copied proprietary assets.
