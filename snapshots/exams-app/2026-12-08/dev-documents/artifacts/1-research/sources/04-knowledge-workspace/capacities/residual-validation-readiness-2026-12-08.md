# Residual validation readiness — actual regression and generated fixtures

2026-12-08. Tested immutable dev snapshot d43014df87157b86ed145b49303240ee0481864f on Windows, Node 22.19.0, headless Chromium-based browser. Used git archive of the v0.1.0 prototype and canonical design system in a temporary directory; no local branch changes, no private exam fixtures used. Local checkout was ai/sbv110m01-sidebar-borderless-compact with unrelated modifications. Preserved all work.

## Executed evidence
- v0.1.0 state: 28/28, exit 0.
- v0.1.0 browser: 81/81 reported checks, exit 0, including one explicitly skipped optional real-data pass. 26 synthetic screenshots reported by suite; temporary directory contained 27 files and was removed. No private data/screenshots published.
- This snapshot's suite checks 264px expanded sidebar and 56px compact icon rail, drawer focus trap/return, focus mode, study timer continuity, responsive layouts, reduced-motion scissors, forced colors, question selection, pagination and independent ordering. Earlier historical no-rail observation is not the current predecessor behavior. Do not propagate either policy to v3 without reconciling the owner-approved contracts.
- Reader cache 0.1.3 present.
- New [validation-fixtures.mjs](tools/validation-fixtures.mjs) generated seven graph inputs (30/300/1000, each connected/disconnected, plus invalid relation cases) and nine scenario records spanning all five remaining gates; execution and structural assertions passed on Windows. Graph data is synthetic and does not exercise a graph renderer.
- New [generate-pdf-fixtures.py](tools/generate-pdf-fixtures.py) generated five synthetic PDFs in isolated Linux environment with ReportLab, Pillow, pypdf. Verified two revision anchors, rotated page, image-only absence of text, and encryption with extraction disabled. Rendered all nine pages with Poppler and visually inspected overview. This validates fixture structure and reference rendering, not Exams App reader fidelity. No real document copied to fixtures, no permission bypass.
- To reproduce, run `node tools/validation-fixtures.mjs <new-output-directory>` and `python tools/generate-pdf-fixtures.py <new-output-directory>` from this research folder. PDF generator needs reportlab, pillow and pypdf; no runtime product dependencies changed.

## Gate disposition

| Gate | Evidence actually obtained | Still required |
|---|---|---|
| #184 integrated shell | Predecessor regression and explicit interaction scenarios | Target v3.0.0 artifact, full three-region layout, physical touch/AT, motion, owner approval |
| #188 graph | Seven generated datasets with structural assertions | Target v3.1.0 graph rendering, accessibility, performance measurements |
| #189 reader | Five source fixtures, nine reference-rendered pages | Target v3.2.0 PDF renderer, annotation alignment, real exam documents with permission, keyboard/touch |
| #190 knowledge | Template/reference/placement scenario records | Approved template/board scope, target v3.3.0 runtime and editor validation |
| #192 AI | Simulated event-sequence scenarios | Approved v5.0.0 simulated turn contract and target runtime, no real provider actions |

Target availability: remote dev tree contains v0.1.0–v0.6.0 and v1.0.0, no v3.x/v5.x folders. Claude native artifact search returned no matching titles for v3.0.0, v3.1.0, v3.3.0 or v5.0.0; v3.2.0 search returned temporary 503, not evidence of absence. Artifact map also lacks these target release entries. Do not treat this as proof that no external artifact exists anywhere. All five validation issues remain open; no implementation or owner approval claimed. Preserve cumulative release order; do not create disconnected replacement prototypes simply to pass acceptance.

Original benchmark still 55/60 (91.7%), zero original static candidates left, five composite gates not passed. Fixture readiness is not product acceptance. Next executor should use actual integrated artifact when available, log commit and environment, attach evidence and mark each test independently. No changes to current release scope or other agent's branch.
