# 12 Validation — Reproducible Visual Regression and Design Quality Gates (#331)

Status: **draft, awaiting owner review.** This document establishes reproducible, zero-dependency visual regression and design quality gates for the `v0.1.0` interactive prototype mirror ([11-interactive-prototype/](../11-interactive-prototype/)) and canonical design tokens ([08-design-system/](../08-design-system/)). Passing automated gates does **not** record owner approval of design, brand, typography, motion, or stage sign-off (`#300`, `#308`, `#309`, `#279`, `#329`, `#311`).

## Host Environment

Recorded on 2026-12-08 on Windows 11:

- **Runtime:** Node `v22.19.0` (built-in `WebSocket`, `node:crypto`, `node:child_process`, zero npm dependencies), Python `3.12.10`.
- **Default host browser:** Microsoft Edge `158.0.4370.61` (`msedge.exe`, headless Chromium over Chrome DevTools Protocol).
- **Secondary installed Chromium browser:** Google Chrome `158.0.8127.108` (`chrome.exe`, supported via `--browser <path>`).
- **Impeccable CLI detector:** **Not installed** in this host environment (`Get-Command impeccable` returns nothing). Reading [PRODUCT.md](../../../PRODUCT.md), [DESIGN.md](../../../DESIGN.md), [MOTION.md](../../../MOTION.md), and `.impeccable/design.json` provides **context load** only; it is **not** equivalent to running an automated Impeccable CLI anti-pattern/aesthetic detector.

## Reproducible Commands

Run from the repository root:

| Gate | Command | Purpose |
| --- | --- | --- |
| Visual regression check (default) | `node artifacts/v0.1.0/11-interactive-prototype/tests/visual-regression.mjs --check` | Runs `browser-verify.mjs --no-local` into an isolated temp dir, validates `0` failures and non-local check count, verifies all 25 synthetic PNGs exist with exact IHDR dimensions matching [baseline-manifest.json](../11-interactive-prototype/evidence/baseline-manifest.json), and checks SHA-256 / byte-size drift within tolerance. |
| Visual regression strict hash check | `node artifacts/v0.1.0/11-interactive-prototype/tests/visual-regression.mjs --check --strict-hash` | Same as above, but fails on any SHA-256 difference (useful for strict same-host determinism audits). |
| Visual regression + full quality gates | `node artifacts/v0.1.0/11-interactive-prototype/tests/visual-regression.mjs --check --full-gate` | Runs the visual regression check plus `contrast.py`, `color-parity.py`, `token-parity.mjs --summary`, and `leak-scan.mjs`, reporting each gate's actual exit status. |
| Inspect existing evidence dir | `node artifacts/v0.1.0/11-interactive-prototype/tests/visual-regression.mjs --check --evidence-dir artifacts/v0.1.0/11-interactive-prototype/evidence` | Verifies an existing evidence directory against `baseline-manifest.json` without launching a browser. |
| Update baseline manifest | `node artifacts/v0.1.0/11-interactive-prototype/tests/visual-regression.mjs --update-baseline` | Rebuilds `baseline-manifest.json` from the 25 synthetic PNGs and `browser-results.json` in `evidence/`. Refuses to run if `browser-results.json` has any failing check or non-synthetic PNGs. |
| Browser verification (synthetic only) | `node artifacts/v0.1.0/11-interactive-prototype/tests/browser-verify.mjs --no-local` | Runs all synthetic DOM, keyboard, responsive, theme, forced-colors, reduced-motion, `ScrollToTop`, and local-data error-state checks. |
| WCAG 2.2 contrast gate | `python artifacts/v0.1.0/08-design-system/tools/contrast.py` | Verifies all 116 light/dark token contrast pairs (`>= 4.5` text, `>= 3.0` non-text). |
| Color-role parity gate | `python artifacts/v0.1.0/08-design-system/tools/color-parity.py` | Verifies color-role parity across canonical `tokens.json`, `tokens.css`, mirrors, prototype `app.css`, shadcn source, brand specimens, and Motion Film source. |
| Full design-token parity gate | `node artifacts/v0.1.0/08-design-system/tools/token-parity.mjs --summary` | Traces canonical `tokens.json` -> `tokens.css` -> prototype CSS/var refs -> `DESIGN.md` -> `MOTION.md` -> `.impeccable/design.json`. |
| Privacy / leak scan gate | `node artifacts/v0.1.0/11-interactive-prototype/scripts/leak-scan.mjs` | Scans all Git-trackable files under `artifacts/v0.1.0/` and active `git diff` for private exam text slices, key option IDs, private UUIDs, media payload signatures, forbidden tracked local files, and machine-specific user paths. |
| Diff whitespace gate | `git diff --check` | Ensures no trailing whitespace or conflict markers. |

## Viewport, Theme, Breakpoint, and State Coverage Matrix

All 25 baseline screenshots in [baseline-manifest.json](../11-interactive-prototype/evidence/baseline-manifest.json) are captured **strictly in synthetic mode** (`?data=synthetic` or `?data=reject-demo`). No real exam text, answer keys, or real-data screenshots are ever captured or tracked.

| Dimension | Covered Values / Boundaries | Verification Source |
| --- | --- | --- |
| Responsive viewports | `320x640` (mobile narrow, touch), `390x844` (mobile portrait, touch), `768x1024` (tablet portrait, touch), `960x432` (landscape short), `1280x800` (desktop standard), `1920x1080` (desktop wide) | `09-<w>x<h>-default-open.png`, `09-<w>x<h>-closed.png`, `AC-11` overflow & zero-track checks |
| Sidebar dock / drawer boundary | `1024x768` (docked static) vs `1023x768` (fixed overlay drawer, backdrop, inert workspace, focus trap, Escape/backdrop dismissal) | `08-drawer-1023x768.png`, `NFR-02`, `NFR-03`, `FR-11`, `BR-08` |
| Reading container query boundary | `559px` vs `560px` reading inline width (probed at `547, 558, 559, 560, 561, 562, 587` px; verifies `16px` padding / `23px` h1 below `560px` and wider inset / `26px` h1 at `>= 560px`) | `browser-verify.mjs` `NFR-02` container-query probe |
| Themes | Light (`prefers-color-scheme: light`), Dark (`prefers-color-scheme: dark` on desktop `1280x800` and mobile drawer `390x844`), explicit theme toggle back to light preserving session state | `01-desktop-1280x800-initial.png`, `10-dark-1280x800-feedback.png`, `11-light-after-toggle.png`, `12-dark-390x844-drawer.png` |
| Sidebar states | Default open (all 6 viewports), closed with zero track and no icon rail (all 6 viewports + `07-desktop-sidebar-closed.png`), hover/keyboard toggle & tooltip states (`AC-12`) | `07-desktop-sidebar-closed.png`, `09-*-default-open.png`, `09-*-closed.png`, `FR-11`, `AC-12` |
| Pagination & page positions | First page (Prev disabled), middle pages (`Page 2` code/image + repeated shared stimulus, `Page 3` annulled/ungraded), last page (`Page 4`, Next disabled), single-question exam (both disabled), empty exam (no pagination) | `01-desktop-1280x800-initial.png`, `03-desktop-page2-code-image.png`, `04-desktop-annulled-ungraded.png`, `06-desktop-empty-exam.png`, `FR-09`, `AC-09` |
| Question & answer states | Unanswered / draft selection (no key leak), eliminated/restored scissors (`FR-05`), Answer without selection guidance (`FR-06`), correct & incorrect feedback + lock + Retry (`FR-07`, `FR-08`), annulled, missing-key ungraded, public-matrix provenance, unsupported interaction format (`FR-14`), missing required media (`FR-13`), schema rejection (`FR-15`) | `02-desktop-answered-correct.png`, `04-desktop-annulled-ungraded.png`, `05-desktop-beta-matrix-unsupported.png`, `13-reject-demo.png` |
| Accessibility media modes | `prefers-reduced-motion: reduce` (no scissors animation or transitions; `ScrollToTop` instant return), `forced-colors: active` (double border identifies selected option without relying on color) | `14-forced-colors-selected.png`, `AC-17`, `A11Y-forced-colors`, `SCROLL-TOP` |

## Recorded Gate Results (2026-12-08)

Executed on branch `ai/cuwruzgxe-visual-regression-gates` (isolated worktree):

| Gate | Command | Observed Result |
| --- | --- | --- |
| Baseline manifest generation | `node artifacts/v0.1.0/11-interactive-prototype/tests/visual-regression.mjs --update-baseline` | **PASS** — generated [baseline-manifest.json](../11-interactive-prototype/evidence/baseline-manifest.json) from 25 synthetic PNGs (`79/79` checks, `73` non-local, `0` fail, `msedge.exe`). |
| Live visual regression check | `node artifacts/v0.1.0/11-interactive-prototype/tests/visual-regression.mjs --check` | **PASS** — `74/74` browser checks pass (`0` fail, `73` non-local `>= 73` expected) on Edge `158.0.4370.61`; `25/25` PNGs present with `0` dimension mismatches and `0` byte-drift failures (`14` exact SHA-256 matches, `11` within the `5%` / `4096 B` headless Chromium tolerance, max observed drift `3.37%` / `1327 B`). |
| WCAG 2.2 contrast | `python artifacts/v0.1.0/08-design-system/tools/contrast.py` | **PASS** — `116 of 116 pairs pass` (light lowest `4.72` at `4.5`, `3.05` at `3.0`; dark lowest `4.87` at `4.5`, `3.12` at `3.0`). |
| Color-role parity | `python artifacts/v0.1.0/08-design-system/tools/color-parity.py` | **PASS** — canonical tokens, CSS mirrors, prototype, shadcn source, brand specimens, and Motion Film source match. |
| Design-token parity | `node artifacts/v0.1.0/08-design-system/tools/token-parity.mjs --summary` | **FAIL (13 errors)** — `tokens-css`, `component-tokens-css`, `design-md`, `motion-md`, and `impeccable-sidecar` pass; `prototype-css` has 11 drift issues in `11-interactive-prototype/css/app.css` (`--page-max`, motion durations/easings, and 3 non-canonical spring/stagger tokens) and `prototype-var-refs` has 2 unresolved canonical vars with fallback in `native-components.css` (`--motion-scale-press`, `--motion-distance-sm`). Tracked outside `#331` so `--full-gate` accurately surfaces this open drift rather than masking it. |
| Privacy / leak scan | `node artifacts/v0.1.0/11-interactive-prototype/scripts/leak-scan.mjs` | **PASS** — `0` hits across all trackable files under `artifacts/v0.1.0/` and active `git diff`; `pilotLocalIgnored: true`; `forbiddenTrackedFiles: []`; `machinePathHits: []`. |
| Diff whitespace check | `git diff --check` | **PASS** — exit code `0`, no whitespace errors. |

## Baseline Acceptance Policy

1. **Never blindly overwrite failures:** `--check` always writes to an isolated temporary directory (or inspects a specified `--evidence-dir`) and never modifies `evidence/` or `baseline-manifest.json`. `--update-baseline` refuses to run if `browser-results.json` contains any failing check (`fail > 0`) or any non-synthetic PNG filename.
2. **Dimensions are strict; byte-drift tolerance is bounded:** Every screenshot must match its baseline PNG IHDR `width x height` exactly. Because headless Chromium can produce small run-to-run PNG compression or anti-aliasing variance on identical renders (observed up to `3.37%` / `1327 B` on `msedge.exe`), `--check` reports exact SHA-256 matches separately from within-tolerance byte variance (`<= 5%` or `<= 4096 B`) and fails on any drift beyond tolerance (or on any hash change under `--strict-hash`).
3. **Investigate before updating:** When `--check` fails (missing/extra screenshot, dimension mismatch, byte-drift failure, or browser check failure), inspect the failing screenshot and DOM diff first. Only refresh `evidence/` via `browser-verify.mjs` and regenerate `baseline-manifest.json` via `--update-baseline` after confirming the visual change is intentional and approved for the target task.
4. **Synthetic-only visual baselines:** Real exam data (`data/pilot.local.js`) must never be screenshotted or referenced in `baseline-manifest.json`. Run `leak-scan.mjs` before any commit or PR.

## Remaining Owner Gates (Untested / Out of Automated Scope)

Automated Chromium gates reduce regression risk, but the following checks remain explicit owner verification gates:

- **Native Open Artifact rendering vs repository mirror:** `browser-verify.mjs` and `visual-regression.mjs` serve the repository mirror (`11-interactive-prototype/`) over local HTTP. Visual parity inside the live native Open Artifact host (`http://127.0.0.1:4800/...`) must be confirmed separately (`#312`).
- **Cross-engine browsers:** Mozilla Firefox and Apple Safari (WebKit) are not installed on this host; only Chromium-based engines (Edge `158.0.4370.61` and Chrome `158.0.8127.108`) are verified automatically.
- **Physical touch hardware and orientation changes:** Mobile and tablet checks use CDP device/touch emulation only, not real phone/tablet hardware.
- **Real assistive technology & native zoom:** Screen readers (NVDA, Narrator, VoiceOver) and `200%` native browser zoom are not covered by automated CDP checks.
- **Representative-device performance (NFR-07):** Frame pacing and p95 latency on documented target hardware remain untested.
- **PDF-by-PDF visual comparison:** Item-by-item visual comparison of all 130 real questions (DATAPREV 2026 + PPSA 2025) against source PDFs (typography, emphasis, code indentation, formulas, tables, media crops, and alt text) remains an owner gate.
- **Design-token parity remediation:** Resolving the 13 `token-parity.mjs` errors in `11-interactive-prototype/css/app.css` and `native-components.css` is required before `--full-gate` returns exit code `0`.
