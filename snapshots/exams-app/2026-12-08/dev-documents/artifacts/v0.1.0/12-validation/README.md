# 12 Validation — v0.1.0 Interactive Prototype (#164)

> **Current revision: v0.1.0-workspace-2026-12-08 — reconciled for #360/#361/#362 (owner final approval pending).** Historical approval ledger below is preserved verbatim. Current revision verification ledger is tracked in [release-sync.json](release-sync.json) with SHA-256 hashes for all rendered native stage captures (`stages/`) and integrated prototype captures (`prototype/`): `31/31` native Open Artifact conformance checks (`0` errors), `116/116` contrast pairs, `color-parity.py` passed, `28/28` state tests, `92/92` browser checks, and `leak-scan.mjs` clean.

Stage status: **approved for v0.1.0 with documented limitations**, as recorded in the [approval ledger](#stage-approval-ledger--v010-309). The independent validation below was a draft at the time it was written; later approval does not retroactively change its test results or approve every subsequent report.

- **Subject:** [`11-interactive-prototype/`](../11-interactive-prototype/) and its notes ([11-interactive-prototype/README.md](../11-interactive-prototype/README.md)) on branch `ai/dix61phhg-interactive-prototype`, base commit `5d5e4f3f`, plus the uncommitted fixes listed below.
- **Criteria:** [Define 0.3 spec](../02-define/spec.md), AC-01 to AC-17, and the [fixture contract](../02-define/data-fixtures/README.md). The #164 issue body was read for its additional gates. They are summarised at the end.
- **Date and environment:** 2026-12-07, Windows 11, Node 22.19.0, Microsoft Edge in headless mode over CDP. A local static server was used. The native Open Artifact page host was not started; see Limitations.
- **Method:**
  - The builder's harness was re-run after reading what its assertions actually check.
  - A separate, independent CDP probe was written. It was kept outside the repository and does not reuse the builder's assertions. It recorded 18 checks.
  - Real data was inspected only as DOM counts and line-length statistics.
  - No real exam text, answer keys, images or screenshots of real data appear in this file or in any trackable file.

## Results by acceptance criterion

`pass` means it passed automated or DOM checks in headless Edge. It is not owner acceptance.

| AC | Result | Evidence |
| --- | --- | --- |
| AC-01 Open workspace: sidebar visible, entries with identity/count, header then list | pass | **Probe:** sidebar visible at 1280×800, 4 synthetic entries with actual counts (including "0 de 10 … disponíveis"), header before the list, 2 complete items. **Harness:** FR-01/FR-02/FR-11. **Real data (counts only):** DATAPREV selected first; 70 and 60 items; entries show the short role. |
| AC-02 Switch exam: breadcrumb/metadata/list/count update together; return restores | pass | **Probe:** switching to the second synthetic exam updates the h1, breadcrumb and count together, with no route change. Returning restores page 3, scroll 150 px and the submitted annulled response. **Harness:** FR-02 and FR-10. |
| AC-03 Source-to-render fidelity of each item | **partial / owner** | **Structural (harness, real data, counts only):** all 130 items render in source order across 65 pages; 28 images load; 0 key or matrix marks before Answer. **Paragraphs:** fixed (see Defects fixed). **Not done:** a visual comparison of all 130 items against the PDFs (typography, emphasis, code indentation, formulas, tables) was not performed. It remains an owner check. |
| AC-04 Select A then B; no correctness before Answer; Answer without choice cannot submit | pass | **Probe:** only B is checked; there are 0 key classes, marks or status text. Answer with no selection leaves `submitted = null` and shows guidance in the live status slot. **Harness:** FR-04, FR-06 and BR-04. |
| AC-05 Eliminate selected B, restore; other questions unaffected | pass | **Probe:** after eliminating B, the selection is cleared, the radio is disabled, `aria-pressed=true` and the name is "Restaurar alternativa B". After restoring, B is enabled and not selected. The other question on the page is unchanged. |
| AC-06 Correct and incorrect synthetic cases; distinct text+icon; lock; no duplicate | pass | **Probe:** "Resposta correta." and "Resposta incorreta." each have an icon and distinct classes. Radios and scissors are locked. Forcing two extra Answer clicks leaves the submission identical. |
| AC-07 Missing/annulled key or unsupported format: no false result | pass | **Probe:** the annulled item shows `status annulled`, the missing-key item shows `status ungraded`, and no option is marked correct or incorrect. The unsupported item has no radios and no Answer button, and shows an explicit notice. **Real data:** 69 final-key items, 1 annulled and 60 public-matrix items, labelled by provenance; 0 ungraded. |
| AC-08 Retry clears only its question; focus to a useful control | pass | **Probe:** after Retry, the question has no submission, selection or eliminations; the other question's state is byte-identical; focus is on an option of the same question. |
| AC-09 First/last/empty/single-page and long list; bounded, correct counts | pass | **Probe:** "Página 3 de 4 · questões 5 a 6 de 7"; on the last page Next is disabled and the page shows 1 item. **Harness:** the single-question exam and the empty exam pass. **Real data:** 65 pages with no lost or duplicated items. |
| AC-10 Switch exam/page/theme/resize/toggle keep state | pass | **Probe:** after an exam switch, resizes to 800 and back to 1280, the theme toggle and close/reopen, the page and responses are kept and the sidebar is open. **Harness:** BR-07 and BR-08. |
| AC-11 390×844, 960×432, 1280×800 and narrow cases: default open, dock/drawer, zero track, one toggle, Escape/backdrop, focus return | pass | **Harness:** 320×640, 390×844, 768×1024, 960×432, 1280×800 and 1920×1080 all start open; there is one toggle per state, zero track when closed, and no overflow. The 1023/1024 boundary passes. **Probe:** with the sidebar closed, 25 Tab presses never land in the sidebar; Escape closes the drawer and focus returns to the reopen toggle. **Fixed:** focus containment in the drawer. |
| AC-12 Keyboard, touch and screen-reader paths; visible focus; no hover-only or color-only | **partial / owner** | **Keyboard (harness):** arrows, Enter, Space on scissors, toggle name and tooltip. **Probe:** drawer focus cycling. **Touch:** emulation only; scissors are always visible with a 44 px target. **Color:** results use text and icon, not colour alone. **Untested:** real screen readers, real touch hardware and WCAG contrast measurement. |
| AC-13 Long labels, code, images, shared stimuli, absent media, malformed items | pass (synthetic) | **Harness:** long role wraps, code is preformatted, images have alt text, a shared stimulus repeats on each page, missing media is flagged and the item stays answerable, and long unbroken text does not overflow. **Real data:** no overflow on any page. |
| AC-14 Invalid fixtures rejected without mutation | pass | `node --test tests/state.test.mjs` covers version, duplicate IDs, dangling references, invalid key option and exam reference, all without mutation. **Browser:** `?data=reject-demo` shows the explicit rejection and keeps the previous data. **Fixture tooling:** `python -m unittest test_generate.py test_fixture_upgrade.py` in `02-define/data-fixtures/` gives 32 OK. |
| AC-15 Deterministic conversion between supported revisions | pass (owned by #245 tooling) | The prototype itself reads schema v1 only and rejects others. The v0→v1 conversion lives in `02-define/data-fixtures/fixture_upgrade.py`; its 32 unit tests pass (read-only run). No database. |
| AC-16 No excluded module, no production infrastructure, no redistribution | pass | **Probe:** 27 network requests, all same-origin or `data:`, 0 foreign. **Feature list:** no excluded modules found. **Privacy:** `node scripts/leak-scan.mjs` finds 35 trackable files, 2,271 needles, 0 text hits and 0 key-ID hits. `data/pilot.local.js` is still ignored by Git. |
| AC-17 Rapid interaction/resize, long content, reduced motion, light/dark; actual observations | **partial** | **Harness:** dark mode follows the system and the theme toggle keeps state; reduced motion removes scissors animation and transitions; 0 console errors across runs. **Probe:** reduced motion leaves the drawer with no animation. **Latency:** 60 rapid selections took p50 16.7 ms and p95 16.8 ms from click to next frame in headless Edge; this is bounded by frame wait. It is **not** the NFR-07 representative-device measurement. **Untested:** frame pacing and long tasks on real hardware. |

## Defects fixed in this validation (uncommitted)

1. **No focus containment in the open drawer.** Tab could leave the modal drawer for the document body or browser chrome.
   - **Fix** (`js/app.js`): while the drawer is open at ≤1023 px, Tab and Shift+Tab wrap over the visible, enabled controls in `#sidebar`. When a resize switches dock to drawer while focus is inside the now-inert workspace, focus moves to the close toggle.
   - **Regression check** (`tests/browser-verify.mjs`, NFR-03): fails against the original `app.js` (focus reached `BODY` twice) and passes after the fix.
2. **Real-data long passages lost their source paragraph breaks.** Before the fix, the 10-question PPSA stimulus rendered as one paragraph.
   - **Fix** (`js/state.js` `joinLines`): a paragraph now also ends after a line that ends a sentence (`.?!…`, optionally followed by a closing quote or bracket) and is shorter than 90 % of the block's median line length. Line lengths are measured with whitespace collapsed, because justified PDF lines carry extra spaces. The rule applies only to blocks with at least 4 non-blank lines and only when the next line starts like a sentence.
   - **Justification:** justified or wrapped source columns leave a short line only at a paragraph end. On the two reviewed source pages (viewed locally, not reproduced here), the line-length statistics matched most paragraph ends; the misses are listed under residuals.
   - **Effect, counts only:**
     - 5 stimulus blocks gained breaks (the PPSA 1–10 stimulus went from 1 to 18 paragraphs).
     - 76 stems gained breaks. About 7 of them were spot-checked by their rendered output, and one (PPSA 2) was checked against its source page. The rest were not compared with the PDFs; that is an owner check.
     - 0 options changed.
     - 0 synthetic blocks changed.
   - **Safety invariant:** in all 739 real text blocks, removing whitespace from the new output gives exactly the same characters as the old output and the source lines. No characters were added, removed or reordered.
3. **Spaces inserted at wrapped punctuation.** A wrapped line that starts with closing punctuation (`, . ; : ! ? ) ]`), or follows `(` or `[`, is now joined without an inserted space.
   - In the real data this affects 2 blocks, both code fragments in DATAPREV items 51 and 59.
4. **A four-digit year at a line start was treated as an enumeration and split a citation.** Numeric enumeration markers are now limited to 1–3 digits.
   - Unit test added: `joinLines` synthetic case in `tests/state.test.mjs`.

**Notes updated:** [11-interactive-prototype/README.md](../11-interactive-prototype/README.md) now shows the new test counts and marks these defects fixed.

**Evidence files:** the harness re-run rewrote synthetic screenshots under `evidence/` and `browser-results.json`. Synthetic rendering is unchanged by the text fix (0 of 67 synthetic blocks differ), so the PNG differences are not content changes. Some may show the new focus behaviour, such as the drawer close toggle shown focused; the rest are run-to-run rendering differences. The images are synthetic only.

## Defects and gaps still open

- **Space before punctuation inside source lines.**
  - Where: DATAPREV p. 3–4, one stem and one stimulus line, 2 occurrences.
  - Cause: it is in the extracted line text itself, not created by a join. It was left unchanged, because changing it would alter source text.
  - The `(   )` true/false blanks are genuine source content.
  - Owner or #245 to confirm against the PDF.
- **Residual paragraph merges.** These are left as they are, with no wider heuristic added:
  - headings and titles without terminal punctuation still merge with the next paragraph;
  - a paragraph whose last line is full width still merges with the next;
  - a photo caption ending on a near-full line also merges with the next paragraph;
  - `I.`-style markers with no following space are not recognised as enumerations;
  - two-column matching layouts (numbered list beside `(   )` items) stay interleaved as text.
- **No explicit table/code blocks in the real fixture.** Source tables and code render as text or image; code indentation is not preserved (#245 / owner).
- **Leak-scan blind spot.** `leak-scan.mjs` skips slices under 32 characters and scans only `11-interactive-prototype/`. This file was scanned separately; see Privacy check.
- **Native Open Artifact view untested.** Port 58890 is in a Windows-reserved range, as reported by the builder. This was not re-checked or changed here.
- **`node --test tests/` (directory form)** fails to resolve on this setup, so the file form was used.

## What only the owner can check

- Visual fidelity of all 130 items against the source PDFs: typography, emphasis, code, formulas, tables, media crops and the accuracy of the agent-authored image descriptions.
- A real touch device (phone or tablet) and real orientation changes.
- A screen reader (NVDA, Narrator or VoiceOver) for selection, elimination, Answer, Retry, live feedback, pagination and the drawer dialog.
- WCAG 2.2 AA contrast in both themes, 200 % browser zoom, Firefox and Safari.
- NFR-07 p95 ≤ 100 ms and frame pacing on a recorded representative device.
- The #164 issue-body gates beyond AC-01–AC-17: DS01–DS04, QA01–QA03, MD01–MD03, MI01–MI21, EV01–EV03, scissors motion contract #175, SB items and tooltip clipping. These were **not evaluated** here except where they overlap the ACs above. They need owner and design review.
- Paragraph breaks of the 76 changed stems and 5 changed stimulus blocks against the PDFs.
- Whether the residual paragraph merges and the inline source spacing are acceptable.

## Privacy check

- No real question text, answer letters, option content, images or real-data screenshots are in this file or in any changed trackable file.
- Real data was examined only through counts and line-length numbers.
- After writing this file, it was scanned with every real text slice of 12 characters or more and every answer-key option ID. The only hit is the public role name quoted in the next sentence, and there are no key-ID hits. The same scan of the updated notes, `app.js` and both test files also gave 0 hits. In `state.js` and `browser-results.json`, the only matches are the public role name "Analista de Tecnologia da Informação", which was already present at the base commit. Neither file had any key-ID hits.
- `git status` shows `data/pilot.local.js` as ignored.

## Commands run (2026-12-07)

| Command (from `11-interactive-prototype/` unless noted) | Result |
| --- | --- |
| `node --test tests/state.test.mjs` | 18/18 pass |
| `node tests/browser-verify.mjs` | 64/64 pass, 24 synthetic screenshots |
| `node tests/browser-verify.mjs` with the original `app.js` (negative control) | 63/64; only the new NFR-03 drawer focus check fails |
| `node scripts/leak-scan.mjs` | 35 trackable files, 0 text hits, 0 key-ID hits |
| Independent CDP probe (scratch script, deliberately not kept in the repository; its checks are listed per AC above) | 18/18 checks pass |
| `python -m unittest test_generate.py test_fixture_upgrade.py` (in `02-define/data-fixtures/`) | 32 tests OK |

## Follow-up fixes verified (2026-12-07)

- **Design System (`08-design-system/project/components/bundle.css`) and Prototype (`11-interactive-prototype/css/app.css`, `js/app.js`):**
  - **Stable reading layout on Answer (MI02/MI18):** `.opt-tag` moved inline into `.mark-slot` (`grid-template-columns: var(--letter) minmax(0, 1fr) auto`) so answering no longer inserts a new line below option text or shifts action buttons down; `.result` in the Design System updated to inline-flex.
  - **Reduced-motion tooltip wait (#175 feedback):** `@media (prefers-reduced-motion: reduce)` now preserves the 400 ms tooltip delay with `0s` fade (`transition: opacity 0s var(--motion-tooltip-delay), visibility 0s var(--motion-tooltip-delay) !important`).
  - **Missing hover/pressed transitions (#175 feedback):** added `--motion-hover` / `--motion-pressed` transitions and pressed fills to toggle, scissors, pagination, and option rows in both the Design System and Prototype.
  - **Tooltip dismissal (Escape / scroll):** `app.js` now dismisses active tooltips immediately on `Escape` and container scroll, restoring on `pointerout` / `blur`.
- **Verification commands re-run (2026-12-07):**
  - `python artifacts/v0.1.0/08-design-system/tools/contrast.py`: **88/88 pairs pass** (light lowest: 5.47 at 4.5, 3.47 at 3.0; dark lowest: 6.23 at 4.5, 3.16 at 3.0).
  - `node --test tests/state.test.mjs`: **18/18 pass**.
  - `node tests/browser-verify.mjs`: **60/60 pass**, 24 synthetic screenshots, 0 console errors.
  - `node scripts/leak-scan.mjs`: **35 trackable files, 2,271 needles, 0 text hits, 0 key-ID hits**.

- **Native Open Artifact `page` verification (2026-12-07):** reserved port `58890` cleared (`page.reserved-port.backup`) and artifact root updated to `artifacts/v0.1.0/11-interactive-prototype`; owner restarted the Open Artifact daemon and confirmed `http://127.0.0.1:4800/a/art_0mxdioq62298507210649cce4` running live.
- **Owner approval (2026-12-07):** Owner explicitly approved resolving and closing Milestone #1 (`v0.1.0 - Learning Workspace`) on `dev` with the documented prototype limitations (physical touch device, screen reader, Firefox/Safari, and item-by-item PDF visual diff deferred as accepted `v0.1.0` prototype limitations).

## Follow-up P0 remediation — #276 (2026-12-07)

Historical Milestone #1 approval above is preserved verbatim. This section records verification of the separate P0 follow-up issue [#276](https://github.com/ianmaciel7/exams-app/issues/276) (`ai/r4p7k2m9v-real-pdf-questions`), which removes the silent fallback to synthetic questions and makes verified real PDF data the default for local use.

- **Runtime and startup changes:**
  - `11-interactive-prototype/js/app.js` and `js/state.js`: default startup (`index.html`) now requires verified real local data (`data/pilot.local.js`) and never silently initializes or falls back to `EXAMS_SYNTHETIC_FIXTURE`. Missing, malformed, empty-global, synthetic-disguised, or incomplete/invalid local bundles produce an explicit `role="alert"` error state with regeneration/startup commands, a **Tentar novamente** (Retry) action, and an explicit opt-in link to `?data=synthetic`. Reload failures after a verified real bundle is already active preserve the last-known-good real state while surfacing an explicit error alert. Runtime media rendering enforces an inline raster `data:image/` URL allowlist (`svg+xml` allowed only in explicit synthetic mode).
  - `11-interactive-prototype/scripts/build-local-data.mjs` and `scripts/start-local.mjs`: support configurable input (`--input`, `EXAMS_PRIVATE_FIXTURE`, or default `%LOCALAPPDATA%\ExamsApp\private-fixtures\pilot-v1-final-ordered.json`, with no machine-specific absolute paths committed); validate canonical PDF SHA-256 hashes, page counts, `visual_status`, item/option/stimulus/media counts (130 / 590 / 8 / 21), and answer provenance counts (69 final-key, 1 annulled, 60 matrix) against `02-define/data-fixtures/generation-summary.json`; reject path traversal, non-raster MIME types, and missing/mismatched media SHA-256; enforce Git ignore; write atomically via temp file + rename to protect last-known-good output; and serve locally on `127.0.0.1` using an ephemeral free port (`--port` optional) without modifying OS port settings.
  - `11-interactive-prototype/scripts/leak-scan.mjs`: strengthened beyond the 32-char prototype-only scan to check all Git-trackable files under `artifacts/v0.1.0/` and active `git diff` for 24-char overlapping slices, 16–23 char short strings, answer-key option IDs, private item/option/stimulus/media UUIDs, embedded media base64 payload signatures, forbidden tracked local files, and machine-specific user paths, printing counts and paths only.
- **Verification commands run (2026-12-07, branch `ai/r4p7k2m9v-real-pdf-questions`):**
  - `node scripts/build-local-data.mjs`: rebuilt `data/pilot.local.js` atomically — 130 questions (70 DATAPREV + 60 PPSA), 8 stimuli, 21 embedded media, 0 media problems, 0 warnings. Negative check with missing input exited code `2` and preserved existing `data/pilot.local.js`.
  - `node scripts/start-local.mjs --check-only` and live localhost HTTP check: reused fresh verified build (`reusedFresh: true`, 130 questions, 21 media), served `/index.html` and `/data/pilot.local.js` with HTTP `200` on `127.0.0.1`.
  - `node --test tests/state.test.mjs`: **20/20 pass** (including `requireReal` rejection of synthetic/empty/incomplete bundles and `isSafeMediaUrl` checks).
  - `node tests/browser-verify.mjs`: **71/71 pass**, 24 synthetic screenshots, 0 unexpected console errors — including missing-file, empty-global, and malformed-script error states (0 synthetic fallback), Retry recovery into verified real data, Sidebar Logo Hover Toggle, drawer focus containment, and full 130-item / 65-page real-data pass (69 final-key, 1 annulled, 60 matrix, 0 ungraded, 0 key/matrix leak before Answer, 0 overflow).
  - `node scripts/leak-scan.mjs`: **942 trackable files + git diff**, 6,571 24-char needles, 64 short needles, 129 key option IDs, 749 private UUIDs, 21 media payload signatures — **0 hits** across all categories; `pilotLocalIgnored: true`.
  - Native Open Artifact Page host (`http://127.0.0.1:4800/a/art_0mxdioq62298507210649cce4`): confirmed live (HTTP 200) on the main checkout; isolated worktree changes were verified via the local HTTP harness without modifying the main checkout.
- **Remaining limitations (require owner review/acceptance on #276):**
  - Manual item-by-item visual comparison of all 130 rendered items against the original PDFs (typography, emphasis, code indentation, formulas, tables, and agent-authored image descriptions) was not performed in this automated pass.
  - Physical touch devices, real screen readers (NVDA/Narrator/VoiceOver), Firefox/Safari, 200 % native browser zoom, and NFR-07 p95 ≤ 100 ms measurement on documented representative hardware remain untested in this environment.
  - After merging #276 into `dev`, run `node scripts/build-local-data.mjs` (or `node scripts/start-local.mjs`) in the main checkout so the live Open Artifact host serves the verified local `data/pilot.local.js`.

## Stage Approval Ledger — v0.1.0 (#309)

Recorded on 2026-12-08 for [#309](https://github.com/ianmaciel7/exams-app/issues/309) and updated with explicit owner confirmation on **2026-12-08**. Prior to 2026-12-08, stages `04–12` were in draft despite Milestone #1 closure; on 2026-12-08 the owner (Ian) explicitly approved stages `04–12` for `v0.1.0` with the documented limitations preserved below, approved Round 5 Answer Sheet + active Grok Bot palette ([#308](https://github.com/ianmaciel7/exams-app/issues/308)), and confirmed keeping `09-motion-film/` as a documented sibling exception in [STAGES.md](../../STAGES.md).

- **Context:** Earlier stages already had recorded owner sign-off (`01 Foundation` #246 via PR #251; `02 Define` #158 in [02-define/spec.md](../02-define/spec.md) and #332 via PR #346; `03 Ideation` #167 Concept A in [03-ideation/README.md](../03-ideation/README.md)), and `13 Release` ([13-release/README.md](../13-release/README.md), #310 via PR #326) records the `v0.1.0` prerelease authorized in [PR #274](https://github.com/ianmaciel7/exams-app/pull/274).

| Stage | Artifact | Status | Approved By / Date | Issue |
| --- | --- | --- | --- | --- |
| 04 Information Architecture | [04-information-architecture/README.md](../04-information-architecture/README.md) · [board/](../04-information-architecture/board/) | `approved (v0.1.0)` | Ian (owner), 2026-12-08 | [#170](https://github.com/ianmaciel7/exams-app/issues/170), [#309](https://github.com/ianmaciel7/exams-app/issues/309) |
| 05 User Flows | [05-user-flows/README.md](../05-user-flows/README.md) · [board/](../05-user-flows/board/) | `approved (v0.1.0)` | Ian (owner), 2026-12-08 | [#171](https://github.com/ianmaciel7/exams-app/issues/171), [#309](https://github.com/ianmaciel7/exams-app/issues/309) |
| 06 Wireframes | [06-wireframes/README.md](../06-wireframes/README.md) · [06-wireframes/](../06-wireframes/) | `approved (v0.1.0)` | Ian (owner), 2026-12-08 (after #275 audit & PR #340 mobile metadata fix) | [#172](https://github.com/ianmaciel7/exams-app/issues/172), [#275](https://github.com/ianmaciel7/exams-app/issues/275), [#309](https://github.com/ianmaciel7/exams-app/issues/309) |
| 07 Brand Exploration | [07-brand-exploration/README.md](../07-brand-exploration/README.md) · [07-brand-exploration/](../07-brand-exploration/) | `approved (v0.1.0)` | Ian (owner), 2026-12-08 — Round 5 Answer Sheet + active Grok Bot palette (#300) | [#173](https://github.com/ianmaciel7/exams-app/issues/173), [#308](https://github.com/ianmaciel7/exams-app/issues/308), [#309](https://github.com/ianmaciel7/exams-app/issues/309) |
| 08 Design System | [08-design-system/README.md](../08-design-system/README.md) · [08-design-system/](../08-design-system/) | `approved (v0.1.0, documented limits)` | Ian (owner), 2026-12-08 (PRs #301, #302, #337, #338, #341, #342, #343, #345, #347) | [#174](https://github.com/ianmaciel7/exams-app/issues/174), [#279](https://github.com/ianmaciel7/exams-app/issues/279), [#300](https://github.com/ianmaciel7/exams-app/issues/300), [#317](https://github.com/ianmaciel7/exams-app/issues/317), [#323](https://github.com/ianmaciel7/exams-app/issues/323), [#328](https://github.com/ianmaciel7/exams-app/issues/328), [#333](https://github.com/ianmaciel7/exams-app/issues/333), [#309](https://github.com/ianmaciel7/exams-app/issues/309) |
| 09 Motion Design | [09-motion-design/README.md](../09-motion-design/README.md) · [state-contracts.md](../09-motion-design/state-contracts.md) | `approved (v0.1.0)` | Ian (owner), 2026-12-08 (PR #344 state contracts) | [#175](https://github.com/ianmaciel7/exams-app/issues/175), [#329](https://github.com/ianmaciel7/exams-app/issues/329), [#309](https://github.com/ianmaciel7/exams-app/issues/309) |
| 09 Motion Film (documented exception) | [09-motion-film/](../09-motion-film/) (tracked in [STAGES.md](../../STAGES.md)) | `approved exception (v0.1.0)` | Ian (owner), 2026-12-08 — kept as documented sibling exception in `STAGES.md`; runtime stills 0–27 s verified under `#300` | [#175](https://github.com/ianmaciel7/exams-app/issues/175), [#300](https://github.com/ianmaciel7/exams-app/issues/300), [#309](https://github.com/ianmaciel7/exams-app/issues/309) |
| 10 High-Fidelity | [10-high-fidelity/README.md](../10-high-fidelity/README.md) · [10-high-fidelity/](../10-high-fidelity/) | `approved (v0.1.0, historical snapshot)` | Ian (owner), 2026-12-08 | [#176](https://github.com/ianmaciel7/exams-app/issues/176), [#309](https://github.com/ianmaciel7/exams-app/issues/309) |
| 11 Interactive Prototype | [11-interactive-prototype/README.md](../11-interactive-prototype/README.md) · [11-interactive-prototype/](../11-interactive-prototype/) | `approved (v0.1.0, documented limits)` | Ian (owner), 2026-12-07 ([PR #274](https://github.com/ianmaciel7/exams-app/pull/274)) and 2026-12-08 (PRs #303, #338, #349, #350; 28/28 state tests, 85/85 browser checks, 0 token-parity errors, 0 leaks) | [#168](https://github.com/ianmaciel7/exams-app/issues/168), [#276](https://github.com/ianmaciel7/exams-app/issues/276), [#317](https://github.com/ianmaciel7/exams-app/issues/317), [#324](https://github.com/ianmaciel7/exams-app/issues/324), [#334](https://github.com/ianmaciel7/exams-app/issues/334), [#309](https://github.com/ianmaciel7/exams-app/issues/309) |
| 12 Validation | [12-validation/README.md](./README.md) · [visual-quality-gates.md](./visual-quality-gates.md) | `approved (v0.1.0, documented limits)` | Ian (owner), 2026-12-07 ([PR #274](https://github.com/ianmaciel7/exams-app/pull/274)) and 2026-12-08 (PRs #335, #339, #348) | [#164](https://github.com/ianmaciel7/exams-app/issues/164), [#311](https://github.com/ianmaciel7/exams-app/issues/311), [#331](https://github.com/ianmaciel7/exams-app/issues/331), [#309](https://github.com/ianmaciel7/exams-app/issues/309) |

### Accepted limitations preserved on record

Explicit owner approval on 2026-12-08 accepts Milestone #1 closure while preserving these documented non-blocking limitations for future passes: Firefox/Safari testing (not installed on host), physical mobile/tablet touch hardware, real screen readers (NVDA/Narrator/VoiceOver), 200 % native browser zoom, item-by-item PDF visual comparison of all 130 rendered items, and external Claude Gateway artifact mirroring ([#312](https://github.com/ianmaciel7/exams-app/issues/312)).

## Post-fix Re-validation — 2026-12-08 (#311)

Status: **independent re-validation record, draft. No owner approval recorded.** This section records the post-fix re-validation for [#311](https://github.com/ianmaciel7/exams-app/issues/311) after the palette (`#295`), typography (`#303`), and prototype/component fixes (`#282`).

- **Subject and base:** branch `ai/v8m3p6q2r-v010-revalidation`, base commit `93691f8f`, covering [`08-design-system/`](../08-design-system/) and [`11-interactive-prototype/`](../11-interactive-prototype/).
- **Date and environment:** 2026-12-08, Windows 11, Node `v22.19.0`, Microsoft Edge `158.0.4370.61` (headless CDP) and Google Chrome `158.0.8127.108` (headless CDP).
- **Privacy gate update (`11-interactive-prototype/scripts/leak-scan.mjs`):** extended the active `git diff` scan to also check `shortNeedles` (16–23 chars) and `privateIds`, bringing `git diff` checks to full parity with the repository-wide `artifacts/v0.1.0/` file scan.

### Verification commands and results (2026-12-08)

| Command | Result |
| --- | --- |
| `node artifacts/v0.1.0/11-interactive-prototype/scripts/build-local-data.mjs` + `git check-ignore` | Rebuilt ignored `data/pilot.local.js` atomically: 130 questions (70 DATAPREV + 60 PPSA), 8 stimuli, 21 embedded media, 0 media problems, 0 warnings; `git check-ignore` confirmed ignored by `data/*.local.*`. |
| `node --test artifacts/v0.1.0/11-interactive-prototype/tests/state.test.mjs` | **22/22 pass** (0 fail). |
| `node artifacts/v0.1.0/11-interactive-prototype/tests/browser-verify.mjs --no-local` (Edge `158.0.4370.61`) | **74/74 pass**, 25 synthetic screenshots, 0 console errors (synthetic mode, missing/empty-global/malformed local-data error states with 0 synthetic fallback, keyboard, dark/light, forced-colors, `ScrollToTop`; local pass skipped as expected). |
| `node artifacts/v0.1.0/11-interactive-prototype/tests/browser-verify.mjs` (Edge `158.0.4370.61`, with local data) | **79/79 pass**, 25 synthetic screenshots refreshed in `evidence/` + `evidence/browser-results.json`, 0 console errors — includes Retry recovery and full 130-item / 65-page real-data pass (69 final-key, 1 annulled, 60 matrix, 0 ungraded, 28/28 images loaded, 0 key/matrix leak before Answer, 0 overflow). |
| `node artifacts/v0.1.0/11-interactive-prototype/tests/browser-verify.mjs --browser <chrome> --evidence-dir <tmp>` (Chrome `158.0.8127.108`, with local data) | **79/79 pass**, 25 synthetic screenshots (discarded temp dir), 0 console errors — full parity with Edge across synthetic, error-state, keyboard, theme, `ScrollToTop`, and 130-item real-data checks. |
| `python artifacts/v0.1.0/08-design-system/tools/contrast.py` | **116/116 pairs pass** (light lowest at 4.5: `4.72` `accent` on `selected`; light lowest at 3.0: `3.05` `control-border` on `selected`; dark lowest at 4.5: `4.87` `tile-ink` on `tile-purple`; dark lowest at 3.0: `3.12` `control-border` on `selected`). |
| `python artifacts/v0.1.0/08-design-system/tools/color-parity.py` | **Pass** — canonical tokens, CSS mirrors, prototype, shadcn source, brand specimens, and Motion Film source match. |
| `node artifacts/v0.1.0/11-interactive-prototype/scripts/leak-scan.mjs` | **0 hits** across **1,680 trackable files + active git diff** (6,571 24-char needles, 64 short needles 16–23 chars, 129 key option IDs, 749 private UUIDs, 21 media signatures; `diffTextHits: 0`, `diffShortTextHits: 0`, `diffKeyIdHits: 0`, `diffPrivateUuidHits: 0`, `diffMediaHits: 0`, `pilotLocalIgnored: true`, `forbiddenTrackedFiles: []`, `machinePathHits: []`). |

### Residual PDF extraction notes (status unchanged, documented without content leakage)

No visual PDF-by-PDF comparison of rendered items against the original PDFs was performed in this automated re-validation pass. Based on the existing non-content-bearing audit metadata recorded above, the following extraction items remain open for owner / `#245` review:

- **2 DATAPREV space-before-punctuation occurrences (p. 3–4, one stem line and one stimulus line):** left unchanged in `js/state.js` because the spacing exists in the extracted source line text rather than being introduced by line joining; altering it at render time would mutate source text.
- **Residual paragraph merges:** left unchanged (headings/titles without terminal punctuation, paragraphs ending on a full-width line, photo captions on near-full lines, `I.`-style markers without a following space, and two-column matching layouts interleaved as text). No broader heuristic was added without PDF visual verification.
- **Missing explicit table/code blocks in the real fixture:** left unchanged; source tables and code fragments continue to render as plain text or embedded raster images without preserved code indentation, pending `#245` / owner confirmation.

### Browser coverage and remaining untested limits

- **Tested browsers:** Microsoft Edge `158.0.4370.61` and Google Chrome `158.0.8127.108` (both Chromium-based, headless CDP on Windows 11).
- **Untested in this environment:** Mozilla Firefox and Apple Safari (not installed on this host), physical mobile/tablet touch hardware, real screen readers (NVDA, Narrator, VoiceOver), 200 % native browser zoom, NFR-07 representative-device latency/frame-pacing measurement, and item-by-item visual comparison of the 130 rendered questions against the source PDFs. These remain owner verification / acceptance gates.

---

## Reconciliation & Cross-Stage Synchronization Evidence — `v0.1.0-workspace-2026-12-08` (#360, #361, #362)

> **Status:** Implementation and automated/visual verification complete on PR #363 (`ai/wey3u4qhv-artifact-synchronization`); **owner approval required** before merge or milestone closure. Historical approvals above remain preserved as historical records.

### Requirement-to-stage-to-evidence matrix

| Stage | Artifact / Record | Status | Evidence (synthetic-only, SHA-256 tracked in `release-sync.json`) |
| --- | --- | --- | --- |
| `02-define` | `spec.md` + native `doc/` (`10/10` tables matched) | `verified` | `evidence/v0.1.0-workspace-2026-12-08/stages/02-define-native.png` |
| `03-ideation` | `README.md` + native whiteboard (`0` findings) | `verified` | `evidence/v0.1.0-workspace-2026-12-08/stages/03-ideation-native.png` |
| `04-information-architecture` | `README.md` + native board (`0` findings) | `verified` | `evidence/v0.1.0-workspace-2026-12-08/stages/04-ia-native.png` |
| `05-user-flows` | `README.md` + native board (`0` findings) | `verified` | `evidence/v0.1.0-workspace-2026-12-08/stages/05-flows-native.png` |
| `06-wireframes` | `README.md` + native design (`0` findings) | `verified` | `evidence/v0.1.0-workspace-2026-12-08/stages/06-wireframes-native.png` |
| `07-brand-exploration` | `README.md` + native design (`0` findings; palette/type unchanged) | `verified` | `evidence/v0.1.0-workspace-2026-12-08/stages/07-brand-native.png` |
| `08-design-system` | Sidebar `1.2.0` (`sidebar.css`, `sidebar.js`, `preview.html`, `README.md`, `api/components/Sidebar*.md`, `sidebar-annotated-spec.html`) | `verified` | `stages/08-design-system-native.png`, `stages/08-sidebar-gallery-active-light.png`, `stages/08-sidebar-gallery-active-dark.png`, `stages/08-sidebar-gallery-future-fixture.png`, `stages/08-sidebar-gallery-states.png` |
| `09-motion-design` | `README.md` + native design (`0` findings) | `verified` | `evidence/v0.1.0-workspace-2026-12-08/stages/09-motion-design-native.png` |
| `09-motion-film` | Native motion film (`scenes.json`, `scene-sidebar.js` updated via native `write-db`, `0` findings) | `verified` | `evidence/v0.1.0-workspace-2026-12-08/stages/09-motion-film-native.png` |
| `10-high-fidelity` | `README.md` + native design (`0` findings) | `verified` | `evidence/v0.1.0-workspace-2026-12-08/stages/10-high-fidelity-native.png` |
| `11-interactive-prototype` | Integrated Page (`index.html`, `css/app.css`, `js/app.js`, byte-identical `sidebar.css`/`sidebar.js`, `tests/browser-verify.mjs`) | `verified` | `evidence/v0.1.0-workspace-2026-12-08/prototype/01..20*.png` (`31` synthetic screenshots) + `browser-results.json` (`92/92` checks pass) |
| `12-validation` | `README.md` + `release-sync.json` | `verified` | `check-release-sync.mjs v0.1.0 --acceptance` + `open-artifact-conformance.py` (`31/31`, `0` errors) |
| `13-release` | `README.md` | `historical` | Preserved verbatim as historical release record |

### Verified checks & known limitations (Linux cloud environment)

- **Passed:** `open-artifact-conformance.py` (`31/31` native artifacts, `0` errors, `10/10` Define tables), `contrast.py` (`116/116`), `color-parity.py`, `state.test.mjs` (`28/28`), `browser-verify.mjs` (`92/92`, `31` synthetic screenshots, `0` console errors), `leak-scan.mjs` (`0` forbidden files, `0` machine path hits), `check-release-sync.mjs v0.1.0 --acceptance`, `git diff --check`.
- **Visual review findings fixed during capture:** (1) `.topbar` Back/Forward history controls moved inline next to `<nav class="breadcrumb">` so they never wrap onto two rows; (2) `.sb-head-acts` / `.sb-row-act` changed from `@media (hover: none)` to `@media (pointer: coarse)` so desktop rows remain clean at rest with zero permanent ellipsis while touch devices retain direct visibility.
- **Untested / owner gates remaining:** Private real-exam fixture pass (`data/pilot.local.js` intentionally absent from cloud VM), Firefox/Safari, physical touch devices, real screen readers (NVDA/Narrator/VoiceOver), and owner sign-off before merging PR #363 or closing #360/#361/#362.
