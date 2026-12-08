# Foundation integrity report

Integrity, dependency and visual checks for [Foundation #246](https://github.com/ianmaciel7/exams-app/issues/246), run on 2026-12-04 on branch `246-foundation` at `1b6553d1` (working tree clean before the checks). `dev`, `main` and `stag` were at `a1f9650986a1dd7fa8f43ffcaae53594b11c4fe3`, locally and on `origin`. This report records evidence. It does not approve design or close the issue.

## Summary

- No baseline file was removed or altered except the research `README.md`. All runtime-managed storage of the original board (`.artifact.json`, `_agent/`, `_blobs/`, `db/`, `history/`) matches the baseline byte for byte.
- All 14 boards pass the native checker with 0 problems. All image blob references and all link-card targets resolve.
- All 1,031 rows in the layout maps match the current element positions, so the recorded layouts can be reverted.
- Open findings: four boards are too tall to fit at minimum zoom; HTML embeds render blank at overview zoom; 163 relative links inside the recovered historical docs were already broken in the baseline.

## Physical inventory: before and after

Baseline: `.foundation-backups/inventario-acervo-20261204.csv` (8,380 files). Current: a fresh SHA-256 walk of `artifacts/1-research/`. The per-file comparison is in the ignored `.foundation-backups/inventory-compare-20261204.csv`.

| Top-level path | Baseline | Current | Change |
|---|---:|---:|---|
| root files | 2 | 4 | `contest-documents-audit.md` and `research-reference-catalog.md` added; `README.md` changed |
| `_agent/` | 13 | 13 | identical |
| `_blobs/` | 302 | 302 | identical |
| `archive-recovered/` | 4,958 | 4,958 | identical |
| `boards/` | 0 | 3,950 | new: master index, 12 thematic boards, layout maps |
| `db/` | 1,084 | 1,084 | identical |
| `grok-bot/` | 33 | 33 | identical |
| `history/` | 1,988 | 1,988 | identical |
| **Total** | **8,380** | **12,332** | 0 removed, 1 changed, 3,952 added |

`project/` remains an empty directory; Git does not track it.

### Physical reorganization (owner request, 2026-12-04)

After this inventory, the owner asked that only the new organization remain. The 4,958 files of `archive-recovered/` and the 33 of `grok-bot/` were moved into `research/NN-…/`, numbered like the boards. After the move every file had the same SHA-256 as before, and both old folders are gone. [`sources/01-index/move-map-20261204.csv`](sources/01-index/move-map-20261204.csv) lists every old path, new path and hash, so the move can be reversed.

| Destination | Files |
|---|---:|
| `01-index/` | 16 + move map |
| `03-learning-assessment/` | 189 |
| `04-knowledge-workspace/` | 426 |
| `05-ai-native-products/` | 31 |
| `06-app-shell-navigation/` | 93 |
| `07-components-interaction/` | 62 |
| `08-visual-foundations-brand/` | 68 |
| `09-motion-animation/` | 40 |
| `10-design-systems-source-kits/` | 3,869 |
| `12-history-previews/` | 197 |

The 14 thematic-board elements that cited `archive-recovered/` paths were rewritten through the native data API, which recorded the change in each board's `history/`. `scripts/foundation-migrate.mjs` now reads `sources/01-index/historical-indexes/research-final-index.json`. Paths written inside the moved historical files, and the original board's own text, still use the old layout.

## Board dependencies

Each board is an independent Open Artifact whiteboard under `boards/`, with its own `db/`, `history/`, `_agent/` and, where it holds images, `_blobs/`.

| Board | Artifact ID | Elements | Images (blobs) | HTML embeds | Inbound links |
|---|---|---:|---:|---:|---:|
| Original | `art_0mx7t708o0bf8ebfe2a515cbc` | 1,082 | 302 | 93 | 12 |
| 01 Index | `art_0mx99a9y93f0426421bc3e593` | 20 | 0 | 0 | 12 |
| 02 Contests & documents | `art_0mx9aj8kf294457020cfe9743` | 6 | 0 | 0 | 1 |
| 03 Learning & assessment | `art_0mx99c8jv2e8f91d885f09bb4` | 274 | 81 | 15 | 1 |
| 04 Knowledge & workspace | `art_0mx99wkuu88b60991bc68df6f` | 319 | 110 | 19 | 1 |
| 05 AI-native products | `art_0mx9a0ue404a10028952a6ec8` | 34 | 10 | 4 | 1 |
| 06 App shell & navigation | `art_0mx9a84a8f4c4b2e3e2ced1fb` | 10 | 0 | 3 | 1 |
| 07 Components & interaction | `art_0mx9a866nf96f1974001ce623` | 13 | 0 | 4 | 1 |
| 08 Visual foundations & brand | `art_0mx9ad3uvcf3ba4b6e39b4a1c` | 175 | 33 | 20 | 1 |
| 09 Motion & animation | `art_0mx9a88fl3191400d563ef146` | 39 | 12 | 3 | 1 |
| 10 Design systems & source kits | `art_0mx9ad5i7e26a7b045cc601c7` | 85 | 21 | 19 | 1 |
| 11 Dataviz & learning science | `art_0mx9a8aggfacb51d6b405d6f9` | 20 | 0 | 1 | 1 |
| 12 History & previews | `art_0mx9ad7a6ee477fa4ffe333ab` | 110 | 34 | 3 | 1 |
| 13 Synthesis & gaps | `art_0mx9a8wfkc023a8c9d7cd9d9b` | 47 | 1 | 2 | 1 |

- **Images.** Every `/_blob/<hash>` reference resolves to a file in the same board's `_blobs/`. No references are missing and no blobs are unreferenced. Board 08 has 34 image elements but 33 blobs, because two elements share one blob.
- **Link cards.** The boards hold 36 `open-artifact://artifact/…` links to 14 distinct targets. Every target is one of the 14 boards above, and each opened (HTTP 200) on the local service at `127.0.0.1:4800`. The index links to the original and to every thematic board. Boards 03–13 each link back to the index and the original; board 02 links only to the index.
- **Element limits.** The largest thematic board has 319 elements, within the provisional 600-element limit. The native checker still warns that the original board's 1,082 elements exceed the 800 a board displays. This is why the thematic boards exist; the original is preserved unchanged.
- **Layout reversibility.** All 1,031 rows in `boards/layout-maps/*.csv` match the current `x`/`y` of their elements. `scripts/foundation-relayout.mjs … revert` would therefore find every element at its expected position. The board 03 heading move (`e633`) was recorded only in the ignored backups; it is now tracked in `03-learning-assessment-heading.csv`.

## Native checks

`open-artifact … artifact {"action":"call","name":"check"}` (Open Artifact 0.17.0) on `open-artifact://artifact/<id>`:

- 13 thematic and index boards: 0 problems, 0 findings each.
- Original board: 0 problems, and the 800-element warning above.
- `node --test scripts/foundation-migrate.test.mjs`: 3 of 3 pass.

## Visual review

I opened every board in a 1600 × 1000 browser viewport on the local service and recorded the opening view. The screenshots are in the ignored `.foundation-backups/screenshots-20261204-overview/`, which holds 14 images. Each board reopened with its stored layout. Browsing writes viewer state to `_agent/view-context.json`; those writes were reverted so that this report changes no runtime files.

| Content extent | Boards | Observation |
|---|---|---|
| Readable on opening | 01, 02 | Opens at 50% and 100%. |
| Fits in one view | 05, 06, 07, 09, 11, 12, 13 | Opens at 5–12% zoom; headings and groups visible, body text unreadable at that zoom. |
| Taller than minimum zoom allows | 03 (21,360 × 44,537), 04 (21,880 × 59,076), 08 (21,660 × 26,754), 10 (21,740 × 30,340) | At the 5% minimum zoom the board cannot be seen whole. The view opens part-way down board 03 and board 10, with the heading off screen. |

- **HTML embeds.** At overview zoom, HTML embeds draw as blank white panels on boards 06, 07, 10 and 13. At 9% on board 06, two of three embeds rendered and `e832` stayed blank. On board 11 the embed rendered. Whether this is level-of-detail behavior or a content problem needs a detail-zoom check of each embed.
- **Layout hints.** The viewer reported "sticking out" hints (content extending past its section) on 10 boards (all except 01, 02 and 06), and one "words covered" hint on board 03 and one "cut off" hint on board 12. The hint list is capped per view, so these are samples, not totals.
- **Not verified in this review:** detail-level legibility of every section, export, and touch or keyboard navigation. See the later PNG export check below.

On 2026-12-07, the local Research Index (`art_0mx99a9y93f0426421bc3e593`) was exported as PNG through the in-app browser. The browser download event timed out, but `01 — Research Index.png` appeared in the user's Downloads folder (133,392 bytes) and was opened: the image shows the index title, status and all 12 link cards. This checks one static PNG only; it does not verify PDF export, other boards, interactive links in the image, or export fidelity for large boards. The downloaded file is local and is not an off-machine backup or tracked evidence.

On 2026-12-07, with owner authorization, board 06 (`art_0mx9a84a8f4c4b2e3e2ced1fb`) passed its native checker with zero problems and findings. Its six original elements (`e831`–`e834`, `e837`–`e838`) were compared against the archived original: only `x` and `y` differ. The board opened in the in-app browser at 5%; all three embeds appeared in the overview, including `e832`, and their text was present in the accessibility tree. The middle embed was also visible at 25%. This limited inspection does not establish detailed legibility of every panel, link behavior, keyboard or touch navigation, export, or persistence; the overview text remains too small to read comfortably.

Also on 2026-12-07, a filesystem comparison of matching element IDs in thematic boards 03–13 against the archived original, excluding geometry fields `x`, `y`, `w` and `h`, found 38 elements with other field differences: 24 in board 03, six in 04, one in 08, two in 09, three in 10, one in 12 and one in 13. These include arrow `head`/`dash`, text `wrap`, `text` and `html` fields. This is a working-tree snapshot, not proof of loss or equivalence; board 13 had concurrent edits. Review and classify each difference against provenance and intended changes before claiming full content equivalence. The index and contest board use independent IDs and were excluded from this comparison.

A delegated read-only audit on 2026-12-07 reported native whiteboard checker results of zero findings for all 13 active boards using temporary byte-verified copies, with no change to the source files. It also reported all 1,082 archived element IDs once across boards 03–13 and matches for all 302 archived blob hashes. This check does not verify navigation, rendering, export, or the substantive equivalence of the 38 elements noted above. The temporary checker outputs were not retained as separate artifacts; repeat the checks when durable per-board evidence is required.

## Documentation links and commands

- Project-authored Markdown (`README.md`, `CONTRIBUTING.md`, `SECURITY.md`, `artifacts/1-research/README.md`, `boards/README.md`, `research-reference-catalog.md`, `.serena/memories/MEMORY.md`): 17 relative links, none broken. The 34 external links were not fetched.
- Recovered historical docs (formerly under `archive-recovered/` and `grok-bot/`, now in `research/`): 163 of 321 relative links point to files that are absent, in 26 files (98 in `obsidian-deep`). These files are unchanged from the baseline, so the links were already broken; they reflect a partial recovery, not a regression. The list is in the ignored `.foundation-backups/archive-broken-relative-links-20261204.csv`.
- Fixed in this change: two commands in `scripts/README.md` had lost their leading `` `n`` (a PowerShell escape had turned it into a line break), and `boards/README.md` had two artifact IDs whose leading `a` had become a control character.
- `foundation-layout.mjs` and `foundation-relayout.mjs` crash with a Node path error when run without arguments, instead of printing usage. Both scripts, and the checker helper, hard-code the Open Artifact 0.17.0 CLI path inside the Codex plugin cache. The relayout script needs the `open-artifact://artifact/<id>` URL form; the `http://127.0.0.1:4800/a/<id>` form returns `not_found`.

## Remaining work

1. Owner visual review at detail zoom of each board, including the blank HTML embeds and the four oversized boards, which need a second layout pass or a split.
2. PNG export of the index was checked on 2026-12-07 as described above; export fidelity for other boards and formats remains unverified.
3. ~~Owner decision on the original board~~ Resolved 2026-12-04: the original board was retired and archived (see the section below); nothing was deleted without proof of coverage.
4. On 2026-12-07 the issue's native fields were verified as Priority `P0`, Stage `01 Foundation`, Size `XL` and Approval `Pending`. The Project has separately configured fields with similar names; their applicable use and options require review before any change. Owner approval remains pending.
5. Contest-document gaps listed in [contest-documents-audit.md](contest-documents-audit.md).

## Retirement of the original board (2026-12-04)

The owner asked that the repository hold only the new organization without losing any data. The original board `art_0mx7t708o0bf8ebfe2a515cbc` was checked against the thematic boards before anything was removed from the root:

| Item | Original | Result |
| --- | --- | --- |
| Elements (`db/elements`) | 1,082 | 1,082 of 1,082 present by ID in the thematic boards: 20 identical, 1,024 identical except position/size, 38 differing only in arrow defaults, text wrap or path strings rewritten for `research/`. 0 missing. |
| Images (`_blobs/`) | 302 | 302 of 302 present by SHA-256 and by file name in the boards' `_blobs/`. 0 missing. Root folder removed (still in Git history). |
| Board metadata, order, inks (`db/board`) | 2 files | Not copied to any board, so archived verbatim. |
| History (`history/`) | 1 index + 1,987 objects | Not copied to any board, so archived verbatim. |
| Agent state (`_agent/`) | 13 files | Not copied to any board, so archived verbatim. |
| Manifest | `.artifact.json` | Archived as `manifest.json`. |

Archived items were moved with `git mv` (3,086 renames, all 100% similar, so bytes are unchanged) into `sources/01-index/original-board/`, together with `element-coverage.csv` and `blob-coverage.csv`. The 12 link cards that opened the original board (11 `e1086` cards and `e4` in board 01) were removed from the live boards and from each board's element order; their earlier versions remain in each board's `history/`. The rule in `AGENTS.md` that required preserving the original board was replaced by a rule to keep the archive. `scripts/foundation-migrate.mjs` now reads the archived elements and finds images in the boards; its 3 tests pass. The checker was not run here because the Open Artifact runtime is not available in this environment, so the boards still need the native checker locally. Retired `.foundation-backups` ZIP and inventories (local, ignored by Git) still describe the pre-move layout.

## Source folder rename verification - 2026-12-07

- esearch/ was renamed to sources/ in commit cc129080: 8,082 paths, all detected by Git as 100% renames (byte-identical); no old folder remains.
- Documentation paths (AGENTS.md, research README, boards README, this report) now point to sources/; relative links in those documents resolve.
- Native Open Artifact checker rerun locally on all 13 boards: 0 problems, 0 findings; working tree unchanged afterwards.
- The nine board text elements that still mentioned the old `research/` path (boards 01, 04, 09, 13) were updated with native Open Artifact data operations; the checker was rerun afterwards with 0 problems on all 13 boards.

## Follow-up verification — 2026-12-07

The current reproducible read-only audit is [foundation-audit-20261207.json](foundation-audit-20261207.json), produced by python scripts/foundation-audit.py. It exited 0:

| Check | Result |
|---|---|
| Archived element IDs present exactly once in boards 03–13 | 1,082 / 1,082 |
| Archived image hashes | 302 / 302 |
| Source files in the migration map, matching SHA-256 | 4,991 / 4,991 |
| Master index thematic targets | 12 / 12 |
| Non-geometry element differences | 38 elements; all classified |
| Native board checker | 13 / 13; zero problems and findings |
| Local board HTTP routes | 13 / 13 return 200 |

The 38 elements have 55 changed non-geometry fields: 32 explicitly supplied arrow fields (16 arrows, head=end and dash=false), 9 text wrap changes, and 14 exact source-path replacements. One element has both a wrap change and a path replacement. The audit compares full text/HTML against explicit path substitution rules, not snippets; no unclassified differences remain. This is evidence of content preservation, not proof that arrow rendering, text wrapping or every embed is visually equivalent.

Six additional stale source references in boards 08, 09, 10 and 12 were repaired through native conditional writes, with local backups and native history, in commit 1d2be442. No unrelated element fields were modified; a fresh scan found no remaining old research/ paths in active text or HTML. The source path targets exist. These checks supersede earlier point-in-time counts; historical statements remain for traceability.

The [historical link reconciliation](historical-link-reconciliation.csv) rechecks the 163 recorded broken relative links: 5 now resolve at their current relative paths; 158 are still missing or unverified. Do not silently substitute similarly named documents or edit recovered evidence. The original map and source hashes are intact.

The installed Claude Code version is 2.1.336; CLAUDE.md contains the canonical import. GitHub private vulnerability reporting was verified enabled using the repository API. Actual Claude instruction loading remains unverified. The layout and relayout scripts now reject invalid arguments; relayout accepts OPEN_ARTIFACT_CLI and validates the map before any writes. No new application dependencies were introduced.

**Still open:** detailed visual review including the oversized boards, interactive navigation and persistence, other exports, source rights/provenance, remaining contest gaps, off-machine recovery evidence and owner reconciliation/approval. An HTTP 200 response and a native checker pass are not substitutes for those checks.

## Compact layout and interaction follow-up

See [Foundation follow-up validation](foundation-validation-20261207.md) for the 805 verified geometry changes, three repositioned return links, the reversible maps, full native PNG export checks, browser reload/navigation evidence and reconciliation of all 163 historical link records. Earlier historical-link counts and oversized-board observations describe the previous state.
