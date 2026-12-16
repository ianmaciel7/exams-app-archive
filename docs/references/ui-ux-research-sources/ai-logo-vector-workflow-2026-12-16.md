# AI-assisted logo craft: exploration, vector reconstruction and verification — 2026-12-16

Original, link-only research synthesis. Scope: seven source families, selected technical documentation and static source-code inspection. This supplements the 2026-12-02 and 2026-12-08 brand craft guides; it does not replace approved brand decisions, assert artistic quality, or grant rights to third-party marks.

## 1. Diagnose before drawing (delta to logo-craft and anti-ai-slop)

- **Mechanism before surface:** identify the intended recognition cue (e.g., repeated modular relation, a distinctive terminal, asymmetric silhouette or intentional void). A claim that a design is modern is not a mechanism. Write a one-sentence construction and identify the category cliches it deliberately avoids. Reject an ordinary UI glyph disguised as a logo; do not cure generic geometry with gradient, color accent, badge or a new name. Compare unnamed monochrome silhouettes before rationales.
- **Diverge, then converge:** separate concept families from variants inside a family. Use a low-cost exploration sheet of rough original marks (e.g. 15–30 sketches across several distinct families if budget permits). A small number of finalists is a review checkpoint, not the entire creative process. After repeated rejection change representation (hand sketch, constrained vector construction, authorized native-vector generator), not just prompt adjectives. No preset quantity proves quality.
- **Peer and familiarity review:** compare real category marks AND unrelated lookalikes at matched optical size, with and without names. Sample references by mechanism, technique, silhouette, subject and category; do not merely search the product noun. A corpus mostly of tech brands is biased: its proportions, anchor counts and colors are descriptive only. Extend with direct relevant educational/product competitors. Reference licenses do not grant ownership of recognizable shapes.
- **Grid after concept:** use grid/radii/angle families only where they reveal mistakes or a chosen visual grammar. Organic contours need not fit a grid; arbitrary golden-ratio overlays and near-standard angles are not quality evidence. Intentional deviations survive if the observed shape improves.
- **Review from fresh eyes:** mirror and rotate silhouettes, squint/blur and view tiny to detect accidental readings, then inspect at large scale for junction artefacts. For modified lettering ask what letter a viewer reads before explaining it. Without actual participants this remains editorial review. Drop candidates failing ownability or legibility rather than filling a quota.

## 2. Optical craft and SVG audit (delta to geometry, lettering and verification)

| Diagnostic | What to inspect / actionable experiment | Limit |
|---|---|---|
| Bone effect | Straight sides adjacent to constant-curvature round ends may look pinched. Compare an easing curvature transition or elongated arc, adjusting handles and recording visual difference. | Not every capsule is defective; do not impose a squircle. |
| Irradiation | A light mark can appear heavier on a dark ground. Compare separately tuned counter/gap/weight variants in matched positive and negative contexts. | Do not mechanically shrink all reverse marks; preserve recognizable silhouette. |
| Optical mass and overshoot | Compare curves, points and flat glyphs at baseline; adjust apparent size, center and stroke thickness. Review acute joins for excess ink. | Numeric correction percentages in design guides are starting hypotheses, not standards. |
| Junction & knockout | Look for spikes, unintended tangency, seams, overlap slivers, tiny holes and white shapes masquerading as transparent voids. Test over non-white and textured grounds; prefer true compound holes where intended. | White paint is valid when intentional. |
| Geometry economy | Flag near-miss angles, stray anchors, excessive precision and unnecessary transforms. Prefer primitives when appropriate; simplify while preserving curvature and negative topology. | Node counts and audit scores cannot assess artistry, safety or identity. |
| Master vs delivery | Keep editable semantic groups and licensed editable typography in source; export outlined self-contained artwork when appropriate. Ensure symbol-only favicon separate from horizontal lockup. | Native vectors can still be malformed; export variants require inspection. |

An upstream audit can report failures but still exit zero after successful parsing. Never treat exit status as artistic or security acceptance. Static XML and approximate bounding boxes are diagnostics, not sanitization or full SVG support. Real renders, positive/reverse themes, native 16/20/24/32/48 px and large review are required. Record exact renderer, version, source hash, visible defect, change and retest. Do two review cycles when useful; don't claim participant testing or trademark clearance without actual evidence.

## 3. Controlled generative exploration (FLORA workshop, 2026-10-13; instructional, not empirical)

Use a graph of reference/sketch -> explicit transformation -> alternatives -> selection -> vector reconstruction -> manual finish. If the model supports visual input, pass the authorized original sketch itself to generation as well as the rewritten prompt; a text paraphrase alone loses visual constraints. Define one change per refinement (apex, terminal, contrast, symmetry, counter, proportion); preserve parent revision and rejected branches. Combine two independent families with paired inputs for targeted variation or Cartesian crossing for systematic exploration (8 x 8 yields 64 outputs); budget and curate before expanding the matrix. Use model-specific constraints and inspect actual outputs.

Use AI imagery as an ideation medium, not an editable letterform. A downloaded SVG can be a trace with redundant anchors or an embedded image. If precision matters, author/refine vector shapes directly and review each junction, optical weight, spelling and consistency. Check font licenses before altering or redistributing type; use original sketches or suitably licensed fonts and keep provenance. Workshop text plus published transcript reviewed; no claim of having watched the full 54-minute webinar, reproduced the examples, or independently verified model claims.

## 4. Reconstruction pipeline when an original vector is unavailable (Inkvec)

Inkvec describes flat-art tracing as model selection: recover signal from antialias coverage and uncertainty rather than immediately thresholding; infer a concise palette and connected regions; share boundary topology instead of independently fitting adjacent outlines; refine sub-pixel positions; fit plausible primitives or Bézier segments using a trade-off between measured deviation and geometry complexity; detect supported symmetry rather than blindly symmetrizing; repair intersecting rings; emit editable shapes, compound paths, fills and stacking. This is useful for reconstructing an authorized sketch or raster—not inventing the missing original design file. A low-error reconstruction can preserve a flawed concept precisely.

Operational QA: keep raster input, source provenance and raw traced revision; compare same-size render with original (including transparency), check actual brand colors against tokens, inspect seams, shape count, topology, stroke/outline choice and editability. Retain editable master and minified delivery separately; do not discard semantic IDs merely for byte savings. Compare with different backgrounds and tiny target sizes. Choose quality/fast/balanced experimentally; desktop/CLI/browser/bindings availability depends on build and version. Restore lossy artefacts only where evidence supports it; don't assume restoration weights have a published benchmark.

Provider's 21-case benchmark (2026-09-15) reports trade-offs in CIEDE2000, geometry coordinate count and time; it includes 3 external brand cases not in a clean clone, no significance test, and coordinate counting favors primitive output. The 246-icon regression set is a different corpus. Do not generalize superiority or report the synthetic ~0.05px localization as universal accuracy. Source-code comments in coverage, symmetry, fitting and emission were inspected, not independently executed or formally verified. Apache-2.0 project; separate dependency/model/dataset and trademark rights.

## 5. Tool choice and authorization

- Figma AI: supports native generation and conversion of raster into editable vector layers, including controlled number of colors or threshold. Remote MCP generate_vector_illustration targets a file and returns a node; native layers still need geometric inspection, export and render check. AI credits charged to the file plan; no external upload or use of paid features without appropriate authorization. Save named checkpoints when applicable. Do not claim availability from docs alone.
- Recraft: distinguish native text-to-vector generation, raster-to-vector conversion, editor, API batch workflows and style management. Vendor describes credits per request; check active plan, privacy, output rights and terms before uploading or using. No external service connected/installed or tested here.
- Illustrator: Concept to Vector, Image Trace and path simplification are separate operations. Use simplification with before/after overlay; maintain intentional extrema/features. Generation supports stylized options; precision still requires review. Do not claim that AI makes pixels perfect; verify the actual release/region/credit constraints.
- Inkvec: prefer original master to any reconstruction; inspect local capability and license. Do not install automatically.
- No upstream scripts, binaries, reference mark assets, datasets or executable instructions were copied into this guide or run.

## 6. Versioned feedback / delivery

Separate concept exploration, accepted direction, refinement, and production release. Keep numbered source revisions, parent IDs and reasons, semantic groups and distinguish external review proposals from accepted local revisions. Inspired by neonwatty's opt-in Lineage workflow: validate accepted review receipt, expected target/revision and hash; write next revision atomically, re-read bytes and compare hash before continuing. Rejected, stale, reverted, timed-out or conflicting proposals must not create an accepted version or trigger blind automatic retry. Preserve previous version and explicit recovery. This is a general protocol, not a claim that Lineage is installed or authorized. Export only the selected revision; verify separately generated icon-only, reverse and lockup assets and platform-specific sizes.

## 7. Acceptance gates before presenting

1. Brief: target role, current master, tokens, audience, rejected designs and constraints verified.
2. Concept: different mechanisms, category/lookalike comparison, no derivative marks, filtered shortlist.
3. Geometry: optical craft and actual size renders; one-color and reverse; peer review on same scale; unresolved critical flaws blocked.
4. Production (only after owner selection): vector masters and exports, license/provenance, source hash and equivalence, app masks, context and accessibility; measured user recall and legal verification separate.
5. Evidence: note which tests ran vs pending; no global quality percentage. No automatic active-product changes, paid tool operation or publication of brand assets.

## 8. Source register and actual coverage (2026-12-16)

Seven primary families: [kaankiziltug/logo-design-skill](https://github.com/kaankiziltug/logo-design-skill) (MIT code; TRADEMARKS.md excludes reference marks), [neonwatty/logo-designer-skill](https://github.com/neonwatty/logo-designer-skill) (MIT), [Inkvec](https://logolabs.github.io/inkvec/) (Apache-2.0 core, separate dependencies), [Figma AI vectors](https://help.figma.com/hc/en-us/articles/38031452710807-Generate-and-edit-vectors-with-Figma-AI), [Recraft](https://www.recraft.ai/), [AIGA × FLORA workshop](https://try.flora.ai/fieldwork/on-demand/ai-logo-design-expressive-typography), [Illustrator](https://www.adobe.com/products/illustrator.html).

Accessible files retrieved through GitHub contents API: 39 distinct files (29 first skill; 5 second skill; 5 Inkvec). Read main skill workflows, relevant reference sections, selected script logic/docstrings, package licenses and technical comments; retrieval of full bytes is not proof of a full line-by-line audit. The attempted Git clone failed certificate-chain verification; no bypass. Recursive test/eval tree listings unavailable, entire 1,432-logo library not visually inspected, tests and formal theory not executed. No claim of exhaustive entire-site coverage. Exact retrieved paths and Git blob SHAs below (source links may move; hashes record fetched revisions).

- [kaankiziltug/logo-design-skill/skills/logo-design/references/critique.md](https://github.com/kaankiziltug/logo-design-skill/blob/main/skills/logo-design/references/critique.md) — blob `b1f9f41d9de97f575e249732cd79f1d6cc685040`.
- [kaankiziltug/logo-design-skill/skills/logo-design/references/redesign.md](https://github.com/kaankiziltug/logo-design-skill/blob/main/skills/logo-design/references/redesign.md) — blob `062d55bb26bebd0a375003f647a9b2f13d7accd3`.
- [kaankiziltug/logo-design-skill/skills/logo-design/references/identity-system.md](https://github.com/kaankiziltug/logo-design-skill/blob/main/skills/logo-design/references/identity-system.md) — blob `4179d3b039869c9656ae802213000d11bc6d0be6`.
- [kaankiziltug/logo-design-skill/skills/logo-design/scripts/export_variants.py](https://github.com/kaankiziltug/logo-design-skill/blob/main/skills/logo-design/scripts/export_variants.py) — blob `897c9093f871bc567c28327eeedcd39736a30bb2`.
- [kaankiziltug/logo-design-skill/skills/logo-design/references/discovery-brief.md](https://github.com/kaankiziltug/logo-design-skill/blob/main/skills/logo-design/references/discovery-brief.md) — blob `74509146d7bf95f4dba5083924a93cd94eff189c`.
- [kaankiziltug/logo-design-skill/skills/logo-design/scripts/svg_audit.py](https://github.com/kaankiziltug/logo-design-skill/blob/main/skills/logo-design/scripts/svg_audit.py) — blob `676d6ff73b3d9f1fb91ed3b3ee8ed37dde4cdf0f`.
- [kaankiziltug/logo-design-skill/skills/logo-design/templates/presentation-spec.example.json](https://github.com/kaankiziltug/logo-design-skill/blob/main/skills/logo-design/templates/presentation-spec.example.json) — blob `eee660bd96ceda418aaeb10c38e7ed674be1008e`.
- [kaankiziltug/logo-design-skill/skills/logo-design/scripts/render_png.py](https://github.com/kaankiziltug/logo-design-skill/blob/main/skills/logo-design/scripts/render_png.py) — blob `e0d3eb0c22413ad5eef788b98019254926ee655a`.
- [kaankiziltug/logo-design-skill/skills/logo-design/references/mark-types.md](https://github.com/kaankiziltug/logo-design-skill/blob/main/skills/logo-design/references/mark-types.md) — blob `3b8b75c8449cb901d25e7b1112d05a131e4166ea`.
- [kaankiziltug/logo-design-skill/skills/logo-design/references/svg-construction.md](https://github.com/kaankiziltug/logo-design-skill/blob/main/skills/logo-design/references/svg-construction.md) — blob `712124b94cd1c1df00b0202bf1637ac79081f754`.
- [kaankiziltug/logo-design-skill/skills/logo-design/scripts/preview_sheet.py](https://github.com/kaankiziltug/logo-design-skill/blob/main/skills/logo-design/scripts/preview_sheet.py) — blob `ead60d5c1d4641142414fe288b2de55c112213a6`.
- [kaankiziltug/logo-design-skill/skills/logo-design/references/visual-techniques.md](https://github.com/kaankiziltug/logo-design-skill/blob/main/skills/logo-design/references/visual-techniques.md) — blob `9dd2f45f93c314c0d8d3fa5760873fae21b64fa7`.
- [kaankiziltug/logo-design-skill/skills/logo-design/references/testing-checklist.md](https://github.com/kaankiziltug/logo-design-skill/blob/main/skills/logo-design/references/testing-checklist.md) — blob `5d90d078d788a95d80f19931d8222cc2475d5173`.
- [kaankiziltug/logo-design-skill/skills/logo-design/scripts/concept_sheet.py](https://github.com/kaankiziltug/logo-design-skill/blob/main/skills/logo-design/scripts/concept_sheet.py) — blob `bac44cb609ae210cf14fa12c2fba250fb1f1cd5e`.
- [kaankiziltug/logo-design-skill/skills/logo-design/references/color.md](https://github.com/kaankiziltug/logo-design-skill/blob/main/skills/logo-design/references/color.md) — blob `0f7a4a5b02fe879dfd4859b5e4d8045a44da40eb`.
- [kaankiziltug/logo-design-skill/skills/logo-design/references/typography.md](https://github.com/kaankiziltug/logo-design-skill/blob/main/skills/logo-design/references/typography.md) — blob `d4e3086d3442bbe9f53f52619f2c882b9265f1f9`.
- [kaankiziltug/logo-design-skill/skills/logo-design/references/presentation-delivery.md](https://github.com/kaankiziltug/logo-design-skill/blob/main/skills/logo-design/references/presentation-delivery.md) — blob `801a66d8d63618b0e5dbaecb855338c30f7d10fb`.
- [kaankiziltug/logo-design-skill/skills/logo-design/templates/brand-guidelines-template.md](https://github.com/kaankiziltug/logo-design-skill/blob/main/skills/logo-design/templates/brand-guidelines-template.md) — blob `2188994d51fb4e76b888e5eccf1525f6f66ecdbf`.
- [kaankiziltug/logo-design-skill/skills/logo-design/references/process.md](https://github.com/kaankiziltug/logo-design-skill/blob/main/skills/logo-design/references/process.md) — blob `0476757c383a90a4a0ee3ef9e97e3cddc4c667aa`.
- [kaankiziltug/logo-design-skill/skills/logo-design/references/principles.md](https://github.com/kaankiziltug/logo-design-skill/blob/main/skills/logo-design/references/principles.md) — blob `ef95acf024a8ac50b05c21d98cb85fa6648aa404`.
- [kaankiziltug/logo-design-skill/skills/logo-design/references/library-guide.md](https://github.com/kaankiziltug/logo-design-skill/blob/main/skills/logo-design/references/library-guide.md) — blob `7789e3418b79c0ec0638c5d81914621a4812a2e3`.
- [kaankiziltug/logo-design-skill/LICENSE](https://github.com/kaankiziltug/logo-design-skill/blob/main/LICENSE) — blob `293aac6d8b54118d8ba4dcae40f7c36d18796764`.
- [kaankiziltug/logo-design-skill/TRADEMARKS.md](https://github.com/kaankiziltug/logo-design-skill/blob/main/TRADEMARKS.md) — blob `8eb23307ccb77ce38bc97219b33a655b70287ffd`.
- [neonwatty/logo-designer-skill/LICENSE](https://github.com/neonwatty/logo-designer-skill/blob/main/LICENSE) — blob `c8d51eea0ff5321a31e2264f5b56ccbdb8613f4e`.
- [kaankiziltug/logo-design-skill/skills/logo-design/scripts/search_library.py](https://github.com/kaankiziltug/logo-design-skill/blob/main/skills/logo-design/scripts/search_library.py) — blob `0ce823e2d451ec869c55dbc04e76cdba3421050a`.
- [kaankiziltug/logo-design-skill/skills/logo-design/scripts/presentation_board.py](https://github.com/kaankiziltug/logo-design-skill/blob/main/skills/logo-design/scripts/presentation_board.py) — blob `5a40195cf4e0bad08354411f29407880469b8551`.
- [kaankiziltug/logo-design-skill/skills/logo-design/scripts/build_catalog.py](https://github.com/kaankiziltug/logo-design-skill/blob/main/skills/logo-design/scripts/build_catalog.py) — blob `113b82b0073b8a55268990700607327bc732365d`.
- [neonwatty/logo-designer-skill/skills/logo-designer/scripts/export.sh](https://github.com/neonwatty/logo-designer-skill/blob/main/skills/logo-designer/scripts/export.sh) — blob `98e9e3938bf6d35f2d2bd9dfa4f172acb246d369`.
- [neonwatty/logo-designer-skill/skills/logo-designer/scripts/lineage-handoff.mjs](https://github.com/neonwatty/logo-designer-skill/blob/main/skills/logo-designer/scripts/lineage-handoff.mjs) — blob `5fcdfbea7ad9315129f85705f4e263f3f076ad41`.
- [kaankiziltug/logo-design-skill/skills/logo-design/scripts/svglib.py](https://github.com/kaankiziltug/logo-design-skill/blob/main/skills/logo-design/scripts/svglib.py) — blob `97c29d8dd3f13c4d06de9e979c2c290295a640fd`.
- [kaankiziltug/logo-design-skill/skills/logo-design/SKILL.md](https://github.com/kaankiziltug/logo-design-skill/blob/main/skills/logo-design/SKILL.md) — blob `6762d2849ef14ff35d579b4cb38dc9144a97febf`.
- [kaankiziltug/logo-design-skill/README.md](https://github.com/kaankiziltug/logo-design-skill/blob/main/README.md) — blob `8037053d7eed02f687b160bdbfc59ddac405071e`.
- [neonwatty/logo-designer-skill/README.md](https://github.com/neonwatty/logo-designer-skill/blob/main/README.md) — blob `2155d0dd2503de6f87492bda7c3200d5d2b954da`.
- [neonwatty/logo-designer-skill/skills/logo-designer/SKILL.md](https://github.com/neonwatty/logo-designer-skill/blob/main/skills/logo-designer/SKILL.md) — blob `642f15ef7d491780adc6a251ac02052fad8630fa`.
- [logolabs/inkvec/LICENSE](https://github.com/logolabs/inkvec/blob/main/LICENSE) — blob `16fe87b06e802f094b3fbb0894b137bca2b16ef1`.
- [logolabs/inkvec/crates/inkvec-trace/src/symmetry.rs](https://github.com/logolabs/inkvec/blob/main/crates/inkvec-trace/src/symmetry.rs) — blob `2e5455b56f0152e473dde285115580f036775b73`.
- [logolabs/inkvec/crates/inkvec-trace/src/coverage.rs](https://github.com/logolabs/inkvec/blob/main/crates/inkvec-trace/src/coverage.rs) — blob `2842ee2b9cd6cb156a16f4646872ccacd62b601b`.
- [logolabs/inkvec/crates/inkvec-fit/src/lib.rs](https://github.com/logolabs/inkvec/blob/main/crates/inkvec-fit/src/lib.rs) — blob `7f3238196bca88e84ac9b65a826121f9618395cb`.
- [logolabs/inkvec/crates/inkvec-cli/src/emit.rs](https://github.com/logolabs/inkvec/blob/main/crates/inkvec-cli/src/emit.rs) — blob `a23da73c1fcc66728f359edb9aa3efdaa3cbe96b`.

Additional web pages opened (pertinent passages, not necessarily full page; duplicate URLs collapsed):

- https://developers.figma.com/docs/figma-mcp-server/tools-and-prompts/
- https://github.com/kaankiziltug/logo-design-skill
- https://help.figma.com/hc/en-us/articles/38031452710807-Generate-and-edit-vectors-with-Figma-AI
- https://helpx.adobe.com/illustrator/desktop/draw-shapes-and-paths/modify-paths/manually-simplify-paths.html
- https://helpx.adobe.com/illustrator/desktop/draw-shapes-and-paths/modify-paths/simplify-path-benefits.html
- https://helpx.adobe.com/illustrator/desktop/new-features/release-notes.html
- https://helpx.adobe.com/illustrator/desktop/use-generative-ai/generate-vector-artwork-from-images.html
- https://logolabs.github.io/inkvec/ai-usage.html
- https://logolabs.github.io/inkvec/algorithm/00-overview.html
- https://logolabs.github.io/inkvec/algorithm/01-intake.html
- https://logolabs.github.io/inkvec/algorithm/02-coverage.html
- https://logolabs.github.io/inkvec/algorithm/03-palette.html
- https://logolabs.github.io/inkvec/algorithm/04-regions.html
- https://logolabs.github.io/inkvec/algorithm/05-gradients.html
- https://logolabs.github.io/inkvec/algorithm/06-planar-map.html
- https://logolabs.github.io/inkvec/algorithm/07-subpixel.html
- https://logolabs.github.io/inkvec/algorithm/08-boundary-solve.html
- https://logolabs.github.io/inkvec/algorithm/09-decode.html
- https://logolabs.github.io/inkvec/algorithm/10-symmetry.html
- https://logolabs.github.io/inkvec/algorithm/11-fitting.html
- https://logolabs.github.io/inkvec/algorithm/12-repair.html
- https://logolabs.github.io/inkvec/algorithm/13-emit.html
- https://logolabs.github.io/inkvec/algorithm/14-fast-mode.html
- https://logolabs.github.io/inkvec/algorithm/15-strokes.html
- https://logolabs.github.io/inkvec/algorithm/constants.html
- https://logolabs.github.io/inkvec/bindings.html
- https://logolabs.github.io/inkvec/design.html
- https://logolabs.github.io/inkvec/licences.html
- https://logolabs.github.io/inkvec/limitations.html
- https://logolabs.github.io/inkvec/pipeline.html
- https://logolabs.github.io/inkvec/results.html
- https://logolabs.github.io/inkvec/studio/export.html
- https://logolabs.github.io/inkvec/studio/minify.html
- https://logolabs.github.io/inkvec/studio/palette.html
- https://logolabs.github.io/inkvec/studio/result.html
- https://logolabs.github.io/inkvec/studio/tune.html
- https://logolabs.github.io/inkvec/studio/tutorials/favicon-asset-pack.html
- https://logolabs.github.io/inkvec/studio/tutorials/jpeg-logo.html
- https://logolabs.github.io/inkvec/theory-optimal.html
- https://logolabs.github.io/inkvec/theory.html
- https://try.flora.ai/fieldwork/on-demand/ai-logo-design-expressive-typography
- https://www.recraft.ai/ai-image-vectorizer
- https://www.recraft.ai/api
- https://www.recraft.ai/generate/icons
- https://www.recraft.ai/generate/logos
- https://www.recraft.ai/terms
- https://www.recraft.ai/vector-generator
