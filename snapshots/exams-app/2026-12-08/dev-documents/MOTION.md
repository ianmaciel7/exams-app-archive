# Motion

## Purpose and scope

Motion supports the quiet, source-faithful learning workspace described in [PRODUCT.md](PRODUCT.md) and [DESIGN.md](DESIGN.md). Use movement to communicate state, spatial continuity and tactile feedback; never compete with reading or delay an action. Grok Bot-inspired expressive craft is a reference, not permission to copy assets or introduce a character.

Status: root context for the current v0.1.0 baseline and revised motion draft. This document does not approve new brand, motion or product decisions. See [#329](https://github.com/ianmaciel7/exams-app/issues/329) for contract remediation and [#309](https://github.com/ianmaciel7/exams-app/issues/309) for the approval ledger.

## Source of truth

- Approved functional behavior: [Define](artifacts/v0.1.0/02-define/spec.md); current owner decisions and accepted issue requirements take precedence.
- Canonical numeric tokens: [Design System tokens.json](artifacts/v0.1.0/08-design-system/project/tokens.json), section `motion`; generated CSS and artifact mirrors are derivatives.
- Detailed motion specification and executable studies: [09 Motion Design](artifacts/v0.1.0/09-motion-design/README.md), [state contracts](artifacts/v0.1.0/09-motion-design/state-contracts.md), [decision report](artifacts/v0.1.0/09-motion-design/decision-report.md), [iconography catalog](artifacts/v0.1.0/09-motion-design/animated-iconography-catalog.md), [reference register](artifacts/v0.1.0/09-motion-design/reference-register.md).
- The motion film is a companion showcase, not runtime acceptance evidence. Research and historical experiments are evidence only.

## Principles

- Commit functional state and accessible semantics immediately (0 ms); visual feedback follows state, never gates it.
- Keep focus, hit targets and reading position stable. No unexpected layout shift, hidden essential controls or duplicate triggers.
- For reversible interactions, reverse from the current visual position; latest valid input wins. Cancel stale effects on retry, navigation, pointer cancellation and disposal.
- Preserve keyboard, pointer and touch parity. Do not infer success, progress or correctness from an animation.
- Respect reduced motion and avoid decorative idle loops on reading screens.

## Motion language

| Tier | Scope | Guidance |
| --- | --- | --- |
| Restrained functional | Navigation, sidebar, drawer, answer selection, pagination, disclosure, tooltips | Subtle state transitions, stable geometry, monotonic layout motion; prefer simple CSS transitions. |
| Expressive brand and iconography (proposal) | Brandmark, exam tiles, scissors, graded feedback | Finite stroke/path drawing, local pivots, calibrated micro-scale or spring settle, only when meaningful. No continuous decoration. |

The two-tier policy, expanded spring presets and expressive techniques are a revised draft awaiting approval. Preserve the established baseline until a reviewed change supersedes it. No mascot, eyes, autonomous character, expanded gestures or new animation dependency in v0.1.0 without explicit approval.

## Timing and physics

Baseline token references (read values from canonical JSON; this table is a snapshot, not a second token source):

| Token | Current baseline | Role |
| --- | --- | --- |
| motion-delay-none | 0 ms | Functional state |
| motion-pressed | 80 ms | Press feedback |
| motion-hover | 120 ms | Hover and scissors reveal |
| motion-select | 150 ms | Draft selection |
| motion-collapse | 200 ms | Close |
| motion-expand | 220 ms | Open and scissors cut |
| motion-tooltip-delay | 400 ms | Dwell before showing tooltip, not movement |

Easing, distance, stagger, hold, scale, rotation, origin, velocity, morph, shake and spring tokens remain in the canonical JSON. Proposed `ease-standard` is `cubic-bezier(0.2, 0, 0, 1)`. Do not silently promote proposed values.

Physics terminology: damping ratio is c / (2 * sqrt(k * m)); critical damping is 1, not merely near 1. Existing proposed smooth (320/30/1) and snappy (480/30/1) presets are underdamped (approximately 0.84 and 0.68), not critically damped. The bouncy preset (420/22/1) is also underdamped (approximately 0.54). Verify actual overshoot and settling against the documented tier budget before approval; use the existing approved timing baseline when there is a conflict. Do not change numeric tokens or generated mirrors from this document. Reconcile inconsistent terminology and budgets in #329.

## Interaction contract index

| Interaction | Authoritative state and visual response | Interruption and accessibility |
| --- | --- | --- |
| Sidebar / drawer | Explicit toggle changes open state immediately; docked width 280 px to 0 px or overlay travel; 220/200 ms baseline. | Reverse from current position; Escape/backdrop dismiss the overlay, restore trigger focus as appropriate; no automatic close on exam switch. |
| Navigation | Exam selection and page changes commit immediately; restrained row fill. | Preserve per-exam page/scroll and per-question state; latest navigation wins. |
| Tooltip | Hover/focus dwell 400 ms, then 120 ms reveal. | Dismiss on Escape, leave or blur; accessible name independent of tooltip; no hover-only essential action. Preserve dwell with reduced motion. |
| Scissors | Reversible elimination/restoration; 120 ms reveal without layout shift; individual blade pivot in detailed spec. | Separate action from radio; clear selection when eliminated, do not reselect on restore; available on coarse touch and focus. |
| Answer option | Native radio draft state and 150 ms visual selection. | No grading on selection; rapid input updates immediately; focus and geometry remain stable. |
| Submit / retry | Explicit submission reveals verified result or honest ungraded status; retry clears result per Define. | No animation-gated grading; cancel stale feedback; use labels and icons as well as color. Expressive check/cross studies are proposed. |
| Disclosure | Open/close with existing 220/200 ms baseline. | Reverse/cancel without lost focus or clipping; no new behavior beyond approved scope. |
| Pagination | Page change immediate; restrained directional feedback only. | Stable list-level navigation, accessible current page and disabled boundaries. Configurable page size and shuffling remain subject to #332–#334. |
| Scroll to top / theme | Follow existing component and preference contracts; do not invent a new timing or gesture. | Define focus and scroll behavior in #317/#329; avoid forced scrolling or animated theme flash. |

This index is a discovery aid. Full event/state tables, interruption rules, focus ownership, touch/keyboard parity, and prototype drift reconciliation are specified in [artifacts/v0.1.0/09-motion-design/state-contracts.md](artifacts/v0.1.0/09-motion-design/state-contracts.md) ([#329](https://github.com/ianmaciel7/exams-app/issues/329), draft pending owner review).

## Implementation and accessibility

- Use existing native Open Artifact Pages, CSS/SVG and Web Animations API where needed; reuse current components and generated tokens. No new framework or motion library for v0.1.0.
- Prefer transform and opacity where appropriate; layout changes may be necessary for docked resize or disclosure, but must preserve continuity, readable content and input responsiveness. Measure rather than assume performance.
- For reduced motion, remove travel, rotation, scale, shake and nonessential loops; preserve meaningful state, contrast, focus, labels and tooltip dwell. Respect preference changes while running.
- Stop obsolete animations and release listeners/animation handles. Pause nonessential future looping work when hidden or offscreen. Essential content must remain usable without animation.
- Animated iconography uses stable viewBox, stroke, optical alignment and hit target. Keep navigation glyphs static when motion adds no meaning.

## Validation and agent execution

Read [AGENTS.md](AGENTS.md), [PRODUCT.md](PRODUCT.md), [DESIGN.md](DESIGN.md), this file, the assigned issue and only the relevant detailed contract/token/component. Capture the current baseline before a bounded change; do not scan the historical archive by default. Record the changed interaction, trigger, initial/final state, timing, interruption, focus, reduced-motion behavior and evidence.

Verify keyboard/touch, rapid toggles, pointer cancellation, resize, scroll preservation, light/dark and reduced motion as applicable. Inspect actual intermediate frames and input response; measure frame pacing on representative devices rather than claiming a target was achieved. Physical touch, assistive technology, zoom, p95 frame pacing and answer-feedback layout shift remain open validation concerns. Link integrated evidence to [#311](https://github.com/ianmaciel7/exams-app/issues/311). Verify dev at start/end; do not claim approval or tests not performed.

## References

- [Apple HIG: Motion](https://developer.apple.com/design/human-interface-guidelines/motion)
- [Apple: Designing Fluid Interfaces](https://developer.apple.com/videos/play/wwdc2018/803/)
- [Apple: Animate with springs](https://developer.apple.com/videos/play/wwdc2023/10158/)
- [Grok Bot design](https://grok.com/news/designing-grok-bot)
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/)
- [MDN: prefers-reduced-motion](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion)

See the detailed reference register for library studies and licensing boundaries. External guidance does not override the approved product contract.
