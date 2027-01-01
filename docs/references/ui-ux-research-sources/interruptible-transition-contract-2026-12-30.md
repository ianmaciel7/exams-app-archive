# Interruptible interaction contract — disclosure, requests and motion

**Scope:** original synthetic evidence slice for [#105](https://github.com/ianmaciel7/exams-app-archive/issues/105). Consulted 2026-12-30. This is a reference model, not a modification of Exams App or a browser/assistive-technology result.

## Distinction and decision

The earlier [interaction lab](interaction-evidence-lab-2026-11-26.md) already models search cancellation, stale results, focus restoration and reduced-motion styling. The assessment smoke also tests reduced motion at page creation. This slice instead models **two concurrent lifecycles**: a disclosure reverses while an asynchronous data request is still pending and the motion preference can change during the presentation. Previous request and animation callbacks may arrive after the reversal; neither may overwrite the newer state.

The synthetic disclosure is nonmodal. Opening changes semantic expanded state immediately and leaves focus on its trigger. A user may move focus into the disclosure. Closing restores focus to the trigger only when the currently focused element belongs to the disclosure; otherwise preserve focus. The model represents this as identifiers, not physical focus. A separate status value describes pending, loaded, or failed work; it is never inferred from the animation finishing.

## Review of primary sources

| Source and version | Type | Evidence and design inference |
|---|---|---|
| [CSS Transitions Level 1, 8 Jan 2026, §3.1](https://www.w3.org/TR/2026/WD-css-transitions-1-20260108/#reversing) | W3C Working Draft; not a Recommendation | The specification models a shorter reversed transition starting at the current rendered value when an incomplete transition reverses. Inference: preserve visual continuity; do not interpret the resulting completion event as the user's intention. The fixture does not implement or measure that CSS algorithm. |
| [Web Animations, 5 Jun 2023, §4.4.14](https://www.w3.org/TR/2023/WD-web-animations-1-20230605/#canceling-an-animation-section) | W3C Working Draft | Canceling an animation can reject a pending completion promise. Inference: handle cancellation and identify the presentation generation before accepting settlement; never make semantic state depend on a visual callback. |
| [DOM Living Standard, last updated 21 Dec 2026, §3.3](https://dom.spec.whatwg.org/#using-abortcontroller-and-abortsignal) | WHATWG Living Standard | AbortSignal is a cooperative cancellation mechanism used by APIs. Inference: request cancellation by itself is not a guarantee that all previously scheduled callbacks disappear; retain generation checks in the consumer. The fixture simulates delayed completion, not real network abort. |
| [Media Queries Level 5, 19 Feb 2026, §12.1](https://www.w3.org/TR/2026/WD-mediaqueries-5-20260219/#prefers-reduced-motion) | W3C Working Draft | The media feature reports user preference for minimizing nonessential movement. Inference: if preference changes while a transition is running, settle presentation to the current semantic target and do not replay the old motion when preference changes back. |
| [WCAG 2.2 SC 2.3.3](https://www.w3.org/TR/WCAG22/#animation-from-interactions) and [Understanding](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions) | W3C Recommendation criterion, Level AAA; Understanding is explanatory | Nonessential interaction-initiated motion should be disableable. This differs from automatically initiated content covered by 2.2.2; the model does not claim either formal conformance or vestibular testing. |
| [WCAG 2.2 SC 4.1.3](https://www.w3.org/TR/WCAG22/#status-messages) | W3C Recommendation criterion, Level AA | Status changes should be available programmatically when focus does not move. Inference: asynchronous success/error belongs to a status channel rather than forced focus or animation. Actual accessibility-tree and screen-reader verification are still required. |

The W3C draft pages carry their permissive document license notices; links and original paraphrases only, no copied media or vendor code. The WHATWG document is a live source, not a pinned browser support matrix. This note does not infer cross-browser behavior from draft text.

## Transition matrix

Stable ID prefix: `transition.interruptible-disclosure`. Keywords PT/EN: interrupção, reversão, resposta obsoleta, movimento reduzido, disclosure, interrupt, reverse, stale response, reduced motion.

| ID suffix | From / event / guard | Logical result and effect | Focus and status | Presentation / fallback |
|---|---|---|---|---|
| open | closed / open | expanded=true; start request with a new request ID | trigger unchanged; pending | start opening with new motion ID, or immediate settled if reduced |
| close | open / close | expanded=false; invalidate request, clear pending data | if panel-focused, return to trigger; otherwise preserve focus; idle | reverse toward closed from current visual state; immediate if reduced |
| reopen | closing / open | new request; old request and closing animation IDs obsolete | trigger unchanged; pending | new opening ID; no older callback may settle it |
| stale-response | pending / response / ID != current | no-op; preserve data and status | unchanged | unchanged |
| current-response | pending / response / ID current and expanded | loaded; store payload once | no focus movement; loaded status | independent of animation |
| stale-motion | running / finish / ID != current | no semantic change | unchanged | ignore stale completion |
| reduce-midflight | running / preference becomes reduce | semantic target and request unchanged | unchanged | invalidate motion ID; settle immediately to current target |
| resume-preference | settled / preference becomes no-preference | no new request, no replay | unchanged | future transitions may animate |
| failure-retry | pending / current failure then retry while open | failed; new request ID on retry | preserve focus; error then pending | no presentation change |

## Verification and contraindications

- Correct: semantic state, request ID and motion ID are separate. An outdated callback is a no-op. Reduced motion does not postpone state or data delivery.
- Incorrect: set expanded or move focus only on animation end; let a stale completion replace newer state; use a single shared counter so movement cancellation inadvertently discards the active data request.
- The two files [reference model](../../../tests/fixtures/interruptible_transition_model.py) and [unittest scenarios](../../../tests/test_interruptible_transition_fixture.py) use synthetic strings only. From repository root run `python -m unittest discover -s tests -p test_interruptible_transition_fixture.py`. They check contract behavior, not rendering.
- Browser acceptance remains pending: use a detached nonmodal disclosure with actual CSS or WAAPI; record open, interrupt-close, reopen, old completion, change emulated reduced-motion during motion, and late responses. Verify DOM/ARIA expanded, actual keyboard focus and status semantics independently of frame timing; compare rendered continuity only in a real browser. Add a no-motion fallback and check desktop/mobile widths. Actual screen-reader exposure, touch, performance, browser compatibility, persistence, production and all other #105 components remain unverified.
- This separate note is not integrated into the canonical retrieval index or published plugin. Linkage to its searchable catalog is a future independent change, coordinated with the existing interaction-lab update. Do not close #105 based on this slice.
