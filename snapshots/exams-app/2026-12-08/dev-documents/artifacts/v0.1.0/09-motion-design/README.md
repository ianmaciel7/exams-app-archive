# 09 Motion Design — Exams App v0.1.0 Learning Workspace

> **Current revision: v0.1.0-workspace-2026-12-08 — reconciled for #360/#361/#362 (owner review pending).** Motion contracts and native `09-motion-film` (`scenes.json`, `scene-sidebar.js`) updated for Sidebar 1.2.0 (264/56px rail collapse 200ms / expand 220ms, hover/focus peek, group disclosure 180ms, contextual reveal 120ms, drag indicator, Focus Mode exit, and `prefers-reduced-motion` instant fallback). Native `09-motion-design` and `09-motion-film` checked (`0` findings) and captured in `12-validation/evidence/v0.1.0-workspace-2026-12-08/stages/09-*`.

Status: **approved for v0.1.0** on 2026-12-08; see the [approval ledger](../12-validation/README.md#stage-approval-ledger--v010-309) and its limitations. Reconciles [#175](https://github.com/ianmaciel7/exams-app/issues/175), [#174](https://github.com/ianmaciel7/exams-app/issues/174), and [#164](https://github.com/ianmaciel7/exams-app/issues/164).

- **Interactive Open Artifact `design` (10 artboards):** [`09-motion-design/`](./) ([local view](http://127.0.0.1:4800/a/art_0mxdimjeqf5f460818b35bdaf)) — Catalog (`Main`), 7 interaction demos (`Sidebar`, `Drawer`, `States`, `Scissors`, `Answer`, `Tooltip`, `Pagination`), the **Animated Iconography & Brand Motion Lab (`Icons`)**, and the **Interactive Motion Playground (`Compare`)**.
- **Companion Open Artifact `motion` (audiovisual reel):** [`09-motion-film/`](../09-motion-film/) ([local view](http://127.0.0.1:4800/a/art_0mxdnf3mx26afd0da1af93e8d)) — 6 scenes, 27.0s, 1920×1080 @ 60 fps (including Animated Iconography & Grok Bot palette). Retained as a companion showcase; executable artboards remain the authoritative interaction demos.
- **Companion specification documents:**
  - [Interaction & Motion State Contracts](state-contracts.md) — Event, `0ms` state-commit, token, interruption, focus-ownership, touch/keyboard-parity, and reduced-motion contracts ([#329](https://github.com/ianmaciel7/exams-app/issues/329), draft pending owner review).
  - [Animated Iconography Catalog](animated-iconography-catalog.md) — 14-item audit of every icon and interactive control.
  - [Reference Register](reference-register.md) — 14 external references + archived historical motion files with licensing boundaries.
  - [Decision Report & Gate Reconciliation](decision-report.md) — Approved, proposed, rejected, and unverified decisions mapped to #164, #173, #174, #175, #246.

---

## 1. Corrected Motion Policy (Two-Tier Model)

The earlier draft stated *"No springs, bounce, scale, loops or decorative effects."* That restriction was overly broad: it prevented physics-based interruptible motion and expressive craft for iconography and brand elements inspired by Grok Bot and Apple Fluid Interfaces.

We replace it with a **Two-Tier Motion Policy** that protects reading focus while enabling tactile, modern, physics-driven craft:

| Tier | Scope | Allowed Techniques | Prohibited |
|---|---|---|---|
| **Tier 1: Restrained Functional Motion** | Reading surfaces, exam navigation, sidebar/drawer, options, pagination, explanations, tooltips | Immediate `0 ms` state commits; critically damped springs (`spring-smooth`, `spring-snappy`, zero distracting bounce); `--ease-standard` CSS transitions; subtle press micro-scale (`0.975`); opacity reveals; interruptible mid-flight reversal | Bouncy overshoot on layout containers; idle loops; motion that delays input or shifts reading text |
| **Tier 2: Expressive Brand & Animated Iconography** | Brandmark, exam monogram tiles, two-blade scissors cut, check/cross graded feedback | Calibrated underdamped spring (`spring-bouncy`, controlled overshoot); part-level SVG rotation/pivot; stroke-draw (`stroke-dashoffset`); finite error shake (`±3 px`, `280 ms`); short list stagger (`25–35 ms`) | Continuous/infinite loops on reading screens; mascots, eyes, or faces in v0.1.0 without explicit approval; copied third-party assets |

**Non-negotiable invariants:**
1. Functional state commits in **frame 0 (`0 ms`)**—never gated on animation completion.
2. Every animation is **interruptible, reversible, and cancellable** (`pointercancel`, rapid re-click, key repeat ignored).
3. `prefers-reduced-motion: reduce` removes travel, scale, rotation, and shake immediately while preserving the `400 ms` tooltip dwell wait (dwell is delay, not movement).

---

## 2. Motion Specification Taxonomy

### 2.1 Motion Language
- **Restrained Motion** *(v0.1.0 Tier 1)*: Minimal, quiet spatial continuity for exam reading and navigation.
- **Physics-based Motion** *(v0.1.0 Tier 1 & 2)*: Velocity-preserving transitions driven by mass-spring-damper dynamics rather than rigid fixed curves.
- **Spring-based Animation** *(v0.1.0 Tier 1 & 2)*: Critically damped springs (`dampingRatio ≈ 1.0`, zero bounce) for layout/controls and calibrated underdamped springs for expressive feedback.
- **Fluid Motion** *(v0.1.0 Tier 1)*: Mid-flight interruptible and reversible movement (WWDC 2018/2023 principle).
- **Stateful Animation** *(v0.1.0 Tier 1 & 2)*: Transitions bound directly to authoritative UI states (`selected`, `eliminated`, `correct`, `incorrect`, `expanded`), never simulated timers.
- **Reactive Animation** *(v0.1.0 Tier 1 & 2)*: Direct response to pointer/keyboard/touch input (`hover`, `pressed`, `release`, `cancel`).
- **Expressive Motion** *(v0.1.0 Tier 2)*: Intentional focal craft on brandmark, scissors blades, and graded confirmation.
- **Organic Motion** *(v0.1.0 Tier 2 / exploration)*: Natural acceleration/deceleration and soft settling inspired by Grok Bot without copying its identity.
- **Playful Motion** *(exploration / future)*: Light celebratory accents reserved for opt-in milestones, never during exam reading.
- **Procedural Animation** *(playground / future)*: Real-time 120 Hz spring integration (`motion.js`) and deterministic seeded motion; no autonomous idle characters in v0.1.0.

### 2.2 Animation Primitives
- **Active in v0.1.0:** `Translation` (drawer/sidebar/chevron nudge), `Opacity` (reveals/backdrops/scissors fade), `Rotation` (scissors individual blades, disclosure chevron), `Scale` (tactile `0.975` press, `1.04` check settle), `Anticipation` (scissors blades open `+10°` before cutting `-34°`), `Follow-through` & `Overshoot` (calibrated `spring-bouncy` settle), `Pop` (check confirmation / badge tap), `Stagger` (`25–35 ms` in playground & list entrance studies), `Secondary Motion` (chevron nudge & brand rule draw).
- **Playground / Future Brand Primitives (documented, not used on v0.1.0 reading surfaces):** `Shape Morphing` & `Path Morphing` (4-segment shared-topology SVG interpolation from `ShapeMorph.md`), `Squash and Stretch` (volume-conserving `1+s, 1-s`), `Bounce`, `Wobble`, `Jiggle`, `Stretch`, `Pulse`, `Seamless Loop` (reserved strictly for future async loading indicators, never decorative).

### 2.3 Animated Iconography
Covers `Hover Animation`, `Press Animation`, `Release Animation`, `Toggle Animation`, `Selection Animation`, `Icon Morphing`, `Stateful Icons`, `Gesture Response`, `Drawing Animation`, `Stroke Animation`, and `Path Animation`. See the complete 14-item audit in [animated-iconography-catalog.md](animated-iconography-catalog.md) and live demos in `Icons.dc.html`.

### 2.4 Brand Motion
Covers `Animated Logo`, `Animated Brandmark`, `Animated App Icon`, `Animated Object Icons`, `Dynamic Visual Identity`, `Geometric Morphing`, and `Organic Shape Animation`. In v0.1.0, brand motion is demonstrated strictly as opt-in hover/tap craft on the provisional Margem symbol and exam monogram tiles—preserving Exams App's own identity with zero copied assets.

### 2.5 Interaction Motion
Covers `Microinteractions`, `Enter and Exit Transitions`, `Layout Animation`, `Shared Element Transitions`, `Expand and Collapse`, `Drag Interaction`, `Gesture-driven Animation`, `Interruptible Transitions`, `Reversible Animations`, and `Feedback Animation`.

### 2.6 Optional Character Motion Research (Research Only — Not in v0.1.0)
Preserved from `grok-bot/docs/motion.md` and `attempt-01/grok-bot-character/` (`motion-principles.md`, `character.js`, `AnimatedCharacter.md`) without introducing any mascot, eyes, or face into v0.1.0:
- `Blinking` (`260 ms`, closed at 45%), `Double Blink` (`14%` probability, `120 ms` gap), `Squint`, `Gaze Tracking` & `Cursor Following` (`tanh`-eased, `2.5 px` / `1.4 px` compact cap, `1.8 s` random-glance suppression), `Eye Morphing`, `Idle Animation` (seeded `mulberry32` weighted shuffle bag, `0.9–4.8 s` desynchronized wait), `Breathing`, `Expressive Gaze` (through-the-blink transitions), and `Avatar Motion System` (shared single `rAF` loop + `IntersectionObserver` + hidden-tab pause).

---

## 3. Reusable Motion Tokens (Integrated into Design System)

Canonical definitions live in [`08-design-system/project/tokens.json`](../08-design-system/project/tokens.json) and compile to `tokens.css` (mirrored to `09-motion-design/project/ds/examsds/` and `10-high-fidelity/project/ds/examsds/`).

| Category | Token | Value | Role / Status |
|---|---|---|---|
| **Duration** | `--motion-pressed` | `80ms` | Tactile press feedback (Milestone baseline) |
| **Duration** | `--motion-hover` | `120ms` | Hover fills, scissors reveal, status fade (Milestone baseline) |
| **Duration** | `--motion-select` | `150ms` | Option selection & retry fill (Milestone baseline) |
| **Duration** | `--motion-collapse` | `200ms` | Sidebar / drawer / explanation close (Milestone baseline) |
| **Duration** | `--motion-expand` | `220ms` | Sidebar / drawer / explanation open & scissors cut (Milestone baseline) |
| **Duration** | `--motion-shake` | `280ms` | Finite horizontal shake on incorrect feedback (Proposal) |
| **Duration** | `--motion-morph` | `360ms` | Brand / geometric path morphing studies (Proposal) |
| **Delay / Stagger** | `--motion-delay-none` | `0ms` | Immediate functional state commit |
| **Delay / Stagger** | `--motion-tooltip-delay` | `400ms` | Tooltip dwell wait; preserved under reduced motion (Milestone baseline) |
| **Delay / Stagger** | `--motion-stagger-fast` | `25ms` | Compact icon/group stagger (Proposal) |
| **Delay / Stagger** | `--motion-stagger-base` | `35ms` | List item stagger in playground/future async lists (Proposal) |
| **Delay / Stagger** | `--motion-hold-short` | `180ms` | Hold dwell before return in multi-phase gestures (Proposal) |
| **Easing** | `--ease-standard` | `cubic-bezier(0.2, 0, 0, 1)` | Primary CSS deceleration curve (Proposal) |
| **Easing** | `--ease-decelerate` | `cubic-bezier(0, 0, 0.2, 1)` | Enter / reveal curve (Proposal) |
| **Easing** | `--ease-accelerate` | `cubic-bezier(0.3, 0, 1, 1)` | Exit curve (Proposal) |
| **Spring (Smooth)** | `--spring-smooth-stiffness` / `damping` / `mass` | `320` / `30` / `1` | Spatial layout, sidebar/drawer, critically damped (ζ ≈ 0.84, ~0.8% overshoot) |
| **Spring (Snappy)** | `--spring-snappy-stiffness` / `damping` / `mass` | `480` / `30` / `1` | Controls, chevrons, scissors, tooltips (ζ ≈ 0.68, crisp settle) |
| **Spring (Bouncy)** | `--spring-bouncy-stiffness` / `damping` / `mass` | `420` / `22` / `1` | Expressive check confirmation & brandmark tap (ζ ≈ 0.54, ~13% overshoot) |
| **Spring (Gentle)** | `--spring-gentle-stiffness` / `damping` / `mass` | `220` / `26` / `1` | Soft hover / secondary motion (ζ ≈ 0.88, near-zero overshoot) |
| **Velocity** | `--motion-velocity-zero` | `0` | Default initial velocity (`px/s` or `units/s`) for non-gesture triggers |
| **Distance** | `--motion-distance-sm` / `md` | `6px` / `16px` | Tooltip lift, chevron nudge, and drawer/entrance offsets |
| **Scale** | `--motion-scale-press` / `pop` | `0.975` / `1.04` | Tactile button press and check/badge settle |
| **Rotation** | `--motion-rotate-chevron` | `180deg` | Disclosure chevron rotation |
| **Rotation** | `--motion-rotate-blade-open` / `cut` | `10deg` / `34deg` | Individual scissors blade anticipation & cut angles |
| **Overshoot** | `--motion-overshoot-functional` / `expressive` | `0%` / `12%` | Target overshoot budgets for Tier 1 vs. Tier 2 |
| **Origin** | `--motion-origin-center` / `pivot` | `50% 50%` / `12px 12px` | Standard center origin and scissors hinge pivot |

---

## 4. Interaction Motion Catalog

| Interaction (Artboard) | Trigger | Initial -> Final | Animated Properties | Timing / Physics | Interruption / Reversal / Cancel | Repetition | Reduced Motion |
|---|---|---|---|---|---|---|---|
| Docked sidebar (`Sidebar`) | Panel toggle | `280px` <-> `0px` | `width`, toggle fade | `220 / 200 ms` (`--ease-standard` / `spring-smooth`) | Reverses from current width | One-shot | Instant |
| Exam switch (`Sidebar`) | Click / Enter | Row rest -> selected | `background-color` | Content `0 ms`; fill `120 ms` | Last click wins | One-shot | Instant |
| Drawer & backdrop (`Drawer`) | Toggle, backdrop, Esc | Off-canvas <-> `0` | `transform: translateX`, `opacity` | `220 / 200 ms` (`spring-smooth`) | Reverses from current position | One-shot | Instant |
| Hover / Press / Select (`States`) | Pointer, keyboard, touch | Rest -> hover -> press -> selected | `background-color`, `transform: scale(0.975)` | `120 / 80 / 150 ms` | `pointercancel` / drag-out cancels | One-shot | Instant color swap; no scale |
| Scissors reveal & cut (`Scissors`, `Icons`) | Hover/focus; Click/Enter/Space/tap | Hidden -> visible; blades `0° -> ±10° -> ∓34° -> 0°` | `opacity`; individual `.blade-a`/`.blade-b` `rotate()` at `(12,12)` | Reveal `120 ms`; cut `220 ms` (`spring-snappy` / `--ease-standard`) | Second click reverses active gesture; `e.repeat` blocked | One-shot | Instant state; no blade travel |
| Answer & Retry (`Answer`, `Icons`) | "Responder" / "Refazer" | Draft -> graded / cleared | Row fill `150 ms`; status `opacity`; check stroke draw (`spring-bouncy`); cross shake (`280 ms`) | State `0 ms`; fill `150 ms`; check `260 ms`; cross `280 ms` | Retry cancels immediately | One-shot | Instant; no shake/draw |
| Explanation expand (`Answer`) | "Ver explicação" | Collapsed <-> expanded | `height`, chevron `rotate(180deg)` | `220 / 200 ms` | Reverses from current height | One-shot | Instant |
| Tooltip (`Tooltip`) | Hover (non-touch) / focus | Hidden <-> visible | `opacity`, `translateY(4px -> 0)` | Wait `400 ms`; fade `120 ms`; exit `0 ms` | Leave, blur, Esc, click, scroll cancel | One-shot | **400 ms wait kept**; instant show |
| Pagination (`Pagination`) | Prev / page / Next | Page N -> Page M | List `opacity 0.35 -> 1`; chevron hover `±2px` | Content/scroll/focus `0 ms`; fade `120 ms` | Previous fade cancelled; latest wins | One-shot | Instant |
| Motion Playground (`Compare`) | Play, Pause, Reverse, Reset | 4 lanes side-by-side (CSS + 3 springs + stagger) | `translateX`, `scale`, `rotate`, stagger `opacity/translateY` | Live controls for all 12 parameters + slow-mo (`1×–10×`) | Full mid-flight pause/reverse/reset | One-shot / replay | Instant jump to final state |

---

## 5. Design System Integration & Responsibility Matrix

| Layer | Owner Artifact | Responsibility |
|---|---|---|
| **Brand Identity** | `07-brand-exploration/` | Symbol, wordmark, color direction, brand personality |
| **Iconography** | `08-design-system/project/assets/Icons/` | Static SVG geometry, stroke weight (`1.6–2px`), viewBox, optical grid |
| **Animated Iconography** | `09-motion-design/project/Icons.dc.html` + `animated-iconography-catalog.md` | Part-level SVG motion contracts, pivot origins, animate-vs-static decisions |
| **Motion Foundations** | `09-motion-design/README.md` | Two-Tier Policy, taxonomy, accessibility & non-regression invariants |
| **Motion Tokens** | `08-design-system/project/tokens.json` & `tokens.css` | Single source of truth for durations, delays, curves, springs, scales, angles, origins |
| **Motion Primitives** | `09-motion-design/project/motion.js` & `motion.css` | 120 Hz fixed-step spring integrator, reduced-motion sync, WAAPI helpers |
| **Component Motion** | `08-design-system/project/components/bundle.css` + `09-motion-design/project/*.dc.html` | Component-level transitions fed back to DS (tooltip reduced-motion wait, button/option press) |
| **Interaction Patterns** | `10-high-fidelity/` & `11-interactive-prototype/` | Full-screen composition and end-to-end flow integration |
| **Motion Playground** | `09-motion-design/project/Compare.dc.html` | Interactive side-by-side parameter tuning (springs, easing, stagger, hold, slow-mo) |

---

## 6. Quality, Accessibility & Validation Summary

- **Design System WCAG Contrast (`08-design-system/tools/contrast.py`):** 112 of 112 pairs pass.
- **Native Open Artifact & Syntax Checks:** Verified in this review (see final report & [decision-report.md](decision-report.md)).
- **Remaining open obligations:** Physical touch device testing, screen-reader testing, p95 frame-pacing telemetry on real exam fixtures (MI06/MI17/MI18/MI21), Answer feedback inline label layout-shift decision (#174), and explicit owner approval.
