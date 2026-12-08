# Motion Design Decision Report & Gate Reconciliation — Exams App v0.1.0

Date: 2026-12-07 · Branch: `ai/kfdn39jcv-motion-design-review` · Reconciles issues [#164](https://github.com/ianmaciel7/exams-app/issues/164), [#173](https://github.com/ianmaciel7/exams-app/issues/173), [#174](https://github.com/ianmaciel7/exams-app/issues/174), [#175](https://github.com/ianmaciel7/exams-app/issues/175), and [#246](https://github.com/ianmaciel7/exams-app/issues/246).

## 1. Decision Ledger

### Approved (from milestone #1 / owner decisions — preserved unchanged)
- **Zero-delay functional state:** Selecting an option, eliminating/restoring an option, submitting an answer, retrying, switching exams, and changing pages commit state in frame 0 (`0 ms`).
- **Sidebar default-open & zero-width collapsed track:** Sidebar starts expanded on desktop, tablet, and mobile; closes only on explicit user action; collapsed state keeps `0 px` width with no icon rail.
- **Drawer does not auto-close on exam switch** (2026-12-03 decision, Define BR-08).
- **Scissors functional & visual contract (#175):** `120 ms` reveal fade on hover/focus (always visible on coarse touch pointers) with zero layout shift; individual two-blade rotation around `(12, 12)` pivot; eliminating a selected option clears selection; restoring does not re-select; never triggers the radio control.
- **Initial milestone timing baseline:** Pressed `80 ms`, hover/scissors reveal `120 ms`, selection `150 ms`, collapse `200 ms`, expand `220 ms`, tooltip dwell wait `400 ms`.
- **No mascot/character in v0.1.0:** Eyes, faces, and autonomous idle characters remain out of scope without explicit owner approval.
- **Stage folder canon:** `artifacts/v0.1.0/09-motion-design/` (superseding the older `10-motion-design/` path written in issue #175).

### Proposed (new or refined in this review — awaiting owner approval)
- **Two-Tier Motion Policy:** Replaces the overly broad *"No springs, bounce, scale, loops or decorative effects"* restriction with:
  - **Tier 1 (Restrained Functional Motion):** Critically damped springs (`spring-smooth` k=320/c=30, `spring-snappy` k=480/c=30, damping ratio ≈ 0.84–1.0) and `--ease-standard` (`cubic-bezier(0.2, 0, 0, 1)`) for layout, navigation, reading, and answering—zero distracting overshoot.
  - **Tier 2 (Expressive Brand & Animated Iconography Motion):** Calibrated underdamped spring (`spring-bouncy` k=420/c=22), path/stroke draw, individual blade pivot, tactile micro-scale (`0.975` press / `1.04` pop), and finite error shake (`280 ms`, `±3 px`) reserved for brandmark, exam tiles, scissors cut, and graded check/cross feedback.
- **Expanded Motion Tokens in Design System (`08-design-system/project/tokens.json` & `tokens.css`):** Full token set for durations, delays, stagger, easing curves, spring parameters (`stiffness`, `damping`, `mass`), distances, scales, rotations, and transform origins.
- **Animated Iconography Catalog:** Explicit animate-vs-static decision for all 14 icon/component categories (`animated-iconography-catalog.md`) plus executable `Icons.dc.html` artboard.
- **Upgraded Interactive Motion Playground (`Compare.dc.html`):** Live 120 Hz physics spring solver + CSS easing comparator with Duration, Delay, Easing, Spring Stiffness/Damping/Mass/Velocity, Distance, Scale, Rotation, Overshoot readout, Hold, Stagger, Playback Speed (`1×`, `2×`, `4×`, `10×` slow-mo), Play/Pause/Reverse/Reset, Reduced Motion, and Light/Dark toggles.
- **Design System CSS fixes fed back to #174 (`bundle.css`):** Preserved `400 ms` tooltip dwell wait under `prefers-reduced-motion: reduce`; added hover/pressed transitions to `.toggle`, `.pg`, `.cut`, `.btn`, and `.choice:active`.

### Rejected
- **Blanket ban on springs, micro-scale, and expressive iconography:** Too restrictive for achieving a fluid, tactile, Grok Bot-inspired craft; replaced by the Two-Tier Motion Policy.
- **Shipping a mascot/character (`AnimatedCharacter` / eyes / autonomous idle loops) in v0.1.0:** Rejected for current release scope; preserved strictly as documented research.
- **Continuous/infinite decorative loops on reading screens:** Rejected to protect long-statement reading focus and accessibility.
- **Adding third-party animation dependencies (`motion`, `rive`, `react-useanimations`) to v0.1.0 artifacts:** Rejected; native Web Animations API + our 120 Hz zero-dependency spring solver keeps artifacts portable and aligned with Foundation/Design rules.

### Unverified / Remaining Limitations
- **Owner approval:** Neither this revised Motion Design specification nor the Design System (#174) or Brand (#173) proposals have owner sign-off yet.
- **Real device & performance telemetry (MI06 / MI17 / MI18 / MI21):** Automated headless/browser verification confirms intermediate frames, interruption/reversal, `pointercancel`, and `prefers-reduced-motion`, but does not replace physical touch-device testing, screen-reader testing, 200% zoom testing, or production p95 frame-pacing telemetry on real exam fixtures.
- **Answer feedback layout shift (MI02 / MI18):** Showing inline result labels below answered options in the current Design System markup still adds vertical height; resolving this requires an explicit layout decision in #174/#176.
- **Motion Film (`09-motion-film/`):** Retained intact as a companion audiovisual showcase; its 5 scenes were not re-rendered into MP4 here because static reels do not replace the executable Open Artifact interactive playground.

## 2. GitHub Issue & Gate Reconciliation

| Issue | GitHub State | Artifact Path | Acceptance & Outstanding Obligations |
|---|---|---|---|
| **#246** Foundation | `CLOSED` | `artifacts/1-research/` | Accepted & merged via PR #251. Research collection preserved untouched; `grok-bot/` and `09-motion-animation/` cited as evidence only. |
| **#173** Brand Exploration | `CLOSED` | `artifacts/v0.1.0/07-brand-exploration/` | **Closed ≠ approved.** Brand direction remains provisional; brand motion in `Icons.dc.html` stays strictly opt-in and non-mascot. |
| **#174** Design System | `CLOSED` | `artifacts/v0.1.0/08-design-system/` | **Closed ≠ approved** (remediation tracked in #279). Expanded motion tokens and `bundle.css` reduced-motion/pressed fixes integrated here and verified with `tools/contrast.py` (112/112 pass). |
| **#175** Motion Design | `CLOSED` | `artifacts/v0.1.0/09-motion-design/` (issue still cites older `10-motion-design/`) | **Closed ≠ approved.** Previously had unmet playground controls (springs, delay, stagger, distance, scale, rotation, overshoot, hold), missing external reference audit, and overly broad restriction. All addressed in this review; awaiting owner approval. |
| **#164** Validation (MI Gate) | `CLOSED` | `artifacts/v0.1.0/12-validation/` | **Closed ≠ full MI sign-off.** Interactive playground, interruption, reversal, `pointercancel`, and reduced-motion checks verified; physical touch, p95 frame pacing, and Answer layout-shift decision remain open obligations. |
