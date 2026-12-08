# Research collection

This is the shared research root for [Foundation #246](https://github.com/ianmaciel7/exams-app/issues/246). The original Open Artifact whiteboard `art_0mx7t708o0bf8ebfe2a515cbc` was retired on 2026-12-04 and archived under `sources/01-index/original-board/`. The implemented alternative is a master index with linked thematic whiteboards. Foundation #246 was accepted with documented limitations on 2026-12-07 and merged through PR #251. See the [acceptance and handoff record](foundation-acceptance-20261207.md) for verified delivery, outstanding runtime and evidence limitations, and source-rights restrictions. Historical migration records below are point-in-time evidence, not the current acceptance status.

## Navigation and structure

- **Start with [the boards](boards/README.md)** to browse the research by topic. The similarly numbered folders in `sources/` are supporting source material and historical records, not a second set of boards. They can be left collapsed during normal browsing; see [the source archive guide](sources/README.md).
- [Local master index](http://127.0.0.1:4800/a/art_0mx99a9y93f0426421bc3e593) and [board migration map](boards/README.md). Local links require the Open Artifact service and are not public links.
- [Additional reference catalog](research-reference-catalog.md): unverified research leads from the updated issue, not approved implementation scope.
- [Contest documents audit](contest-documents-audit.md): metadata-only audit of the initial 177 DATAPREV and PPSA PDFs plus the recovered opening notice, with gaps and privacy notes.
- [Foundation integrity report](foundation-integrity-report.md): before/after inventory, board dependencies, native checks, visual review and remaining gaps.
- `sources/`: source files, organized with the same two-digit numbering as the boards. Each folder groups material by product, then by collection (`visual-reference/`, `coverage-expansion/`, `historical-references/` and so on). Licenses remain under review.
  - `01-index/`: `historical-indexes/` (the former root indexes), `provenance/`, `collections/` (collection-level manifests) and [`move-map-20261204.csv`](sources/01-index/move-map-20261204.csv), which lists the old path, new path and SHA-256 of each of the 4,991 moved files.
  - `original-board/`: the retired original whiteboard, with its manifest, 1,082-element `db/`, 1,987 history objects and `_agent/` archived byte for byte, plus `element-coverage.csv` and `blob-coverage.csv` for tracing elements and images to thematic boards. Matching IDs do not by themselves prove content equivalence; see the [integrity report](foundation-integrity-report.md) for differences still under review. Its 302 root blobs were removed because identical bytes (same names) exist in the boards' `_blobs/`.
  - `03-learning-assessment/` to `12-history-previews/`: material for the board with the same number. Boards 11 and 13 have no source files. Board 02 holds the 177 contest PDFs (`sources/02-contests-documents/dataprev/2026/` and `ppsa/2025/`), added at the owner's request on 2026-12-07; the 5 Grok Bot screenshots from the project References folder are in `sources/08-visual-foundations-brand/grok-bot/project-references/`.
- `boards/`: the master index and thematic boards. Each board versions native content (`db/`, `_blobs/` and comments when present). Runtime-local metadata (`.artifact.json`, `_agent/`, `history/`) is ignored; use native operations for managed writes. Stable original IDs are recorded in `boards/board-ids.json`. The former root-level storage of the original board now lives in `sources/01-index/original-board/` (see below).
- `project/` was empty in the baseline inventory; its purpose has not been confirmed. Do not remove it by inference.

On 2026-12-04 the former `archive-recovered/` (4,958 files) and `grok-bot/` (33 files) were moved into `research/`. Every file kept its bytes (SHA-256 checked after the move), and the 14 board elements that cited the old paths were updated with native writes. Paths inside the moved historical files still use the old layout; resolve them with the move map.

The indexes in `sources/01-index/historical-indexes/` are historical starting points, not proof of completeness. On 2026-12-04, `research-final-index.json` listed 133 sections and 1,017 distinct stored IDs; 65 stored IDs did not appear in those fields, which did not establish they were orphaned. The thematic index listed 11 boards and 35 source records; the old relative paths were absent at this root, but a file with the recorded name and SHA-256 was located for each record.

## Baseline and backup

On 2026-12-04 the working branch was `246-foundation` at `8e0a53b7bd6c06c9cd41bc11440f6a61b81fee20`, and `dev` at the initial commit `a1f9650986a1dd7fa8f43ffcaae53594b11c4fe3`. The working commit and historical `36750fd665f427b73e2b30960baca606d8ffb536` have the same Git tree, but the latter is not an ancestor of the branch and no known local or remote branch contains it. Tree equality does not prove history is retained by a remote ref.

The original physical baseline was 8,379 tracked files: 4,958 in `archive-recovered/`, 1,084 in `db/`, 1,988 in `history/`, 302 in `_blobs/`, 33 in `grok-bot/`, 13 in `_agent/` and the manifest. No untracked or ignored files were found under this root at that moment. These are point-in-time counts.

The original board held 1,082 elements: 385 text, 303 images, 135 containers, 99 shapes, 93 HTML embeds, 36 arrows, 30 notes and one table. Its order contained 1,082 distinct IDs. The native checker reported no errors and warned that the board displays at most 800 elements; no comments were returned, including resolved threads. The difference is not proof of deletion.

The byte-verified local backup is `.foundation-backups/exams-foundation-246-files-20261204.zip` at the repository root, ignored by Git; SHA-256 `7095B704C2C471D307D6BC78445294970037DADF9F41FBAECFE028248DBC138F`. At creation its 8,380 files matched the local files by name and SHA-256. It predates later edits and is not an off-machine backup. A `git archive` ZIP did not match working-tree bytes because of line-ending conversion.

The ignored `.foundation-backups/` also holds `inventario-acervo-20261204.csv` (8,380 files, SHA-256 `ED2A358997921D2B475CB07BEE552BB3D27C3B64AC555B206D7E5C12AC37CADE`), `mapa-fontes-tematicas-20261204.csv`, and per-board migration reports. They do not establish source rights or all dependencies.

## Contest documents

No PDFs were found in the original research root during the baseline inspection. A separate local `references-exams` directory later supplied 177 PDFs: 74 under DATAPREV 2026 and 103 under PPSA 2025. Their hashes are distinct within that directory; 61 match files elsewhere in the local PPSA package. `pdfinfo` opened all 177 and counted 8,962 pages; the ignored `.foundation-backups/inventario-pdf-20261204.csv` records paths, sizes, hashes and page counts.

Opening a file does not verify its official origin, role, answer-key correspondence, legibility of every page, rights or privacy. On 2026-12-07 the owner asked for these 177 PDFs to be added to the repository under `sources/02-contests-documents/`; rights and privacy review is still pending. Inspect and classify them before publication or use; keep personal records in authorized private storage.

## Operating rules and remaining work

The installed Open Artifact 0.17.0 whiteboard did not expose independent tabs in the isolated test; a link card opened a second artifact. Full capacity, persistence and export tests remain pending. Use a provisional maximum of 600 elements per board until the actual limit is verified.

Complete provenance, license and dependency mapping before physical moves. Classify incoming evidence by source and topic, preserve originals and relevant variants, and update the index and status. Do not publish private documents, unnecessary personal data or unauthorized third-party material. The thematic boards still require compact layout, detail-level visual review, interactive navigation and export checks. Foundation does not approve product requirements or design.

## Latest Foundation verification (2026-12-07)

- [Machine-readable integrity audit](foundation-audit-20261207.json): 1,082 original IDs each present once; all 302 original blob hashes and 4,991 migrated source hashes verified; all 38 non-geometry element differences classified. The 13 native board checks passed.
- [Historical link reconciliation](historical-link-reconciliation.csv): 5 of the 163 previously missing relative links now resolve; 158 are missing or unverified. Historical source bytes were preserved.
- Earlier references to research/ in historical reports or migration maps describe the prior layout; active boards have no remaining research/ source references.
- The original 16-page DATAPREV opening notice is now verified and stored outside Git; the local package contains 178 PDFs (8,978 pages including this notice). See the [contest audit](contest-documents-audit.md).
- These checks do not replace owner approval, source-rights review, or interactive visual validation.

## Current follow-up evidence

See [Foundation follow-up validation](foundation-validation-20261207.md) for the compacted four-board layout, 13 native PNG exports, 93 embedded panels, navigation/reload tests, reconciled historical references, public contest metadata, provenance and remaining acceptance gates. It supersedes earlier point-in-time historical-link counts.

## Full-package follow-up

The [whole-package summary](contest-full-package-summary-20261207.json) expands the local document inventory to 249 PDF copies / 181 distinct PDFs, including the 178-PDF reference subtree. All files remain outside Git. The [validation follow-up](foundation-validation-20261207.md) records the successful real Claude Code instruction-loading test and the unresolved native mobile navigation limitation.

## Local accessible navigation

Open [the local board directory](boards/local-directory.html) on the machine running Open Artifact. It provides 13 large touch targets and a browser Back path. The localhost service must be running; this is not a public/mobile-network endpoint. See [validation](foundation-validation-20261207.md) and [source rights classification](source-rights-classification-20261207.json) for the verified scope and remaining gates.


## Installed-product research (2026-12-08)

- [Capacities Desktop 1.74.3 — installed-build study](sources/04-knowledge-workspace/capacities/installed-build-study-2026-12-08.md): read-only scan of 582 textual bundle entries; shell, panel chrome, component and motion indicators, declared stack and proposed validation gates. This is research evidence, not an approved design or runtime test. No proprietary files were imported. Related thematic boards: 04, 06, 07, 09 and 10.
