# Interaction evidence lab

Original demo using fictional data. [Open HTML](interaction-evidence-lab-2026-11-26.html). [Transition matrix JSON](interaction-evidence-lab-2026-11-26.json).

## Contracts and limits

- Search: request identity plus AbortController, retain results during refresh, separate cancelled/error/empty, retry without stale overwrite. [MDN AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController). The fake local transport uses timers; no real network/offline or API behavior is claimed.
- Tabs: focus can differ from selected panel until manual activation. Modal: native dialog and focus restoration. [APG Tabs](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/) and [APG Modal Dialog](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/). Real assistive technology not tested.
- Reader: original ASCII quote and prefix/suffix; ambiguity, missing quote or changed context remain unresolved. [W3C Web Annotation Data Model](https://www.w3.org/TR/annotation-model/). Not full JSON-LD conformance, PDF coordinates, Unicode offset normalization, OCR or persistence.
- Dashboard: native filter and semantically headed tabular alternative, explicit denominator, true zero accuracy distinct from zero attempts, incomplete count pairs and no matching rows. [Vega-Lite selection guidance](https://vega.github.io/vega-lite/docs/selection.html). Demo uses no external chart library and models discrete filters, not interval brushing. No learning efficacy claim.
- Motion: state and focus updates independent of visual effects; instant fallback and reduced-motion stylesheet. No claim of measured animation performance.

Browser reproduction: `python tests/smoke_interaction_evidence_lab.py /tmp/interaction-evidence`. Desktop and mobile Chromium, captured states with fictional content. CI status is authoritative; no test passed until actual run completed.

## Dashboard denominator evidence extension — 2026-12-30 (#101, partial)

The original fictional dashboard distinguished an empty result and zero attempts. This extension adds two independently incomplete count pairs and a true zero accuracy.

| Subject | Correct | Attempted | Accuracy |
|---|---:|---:|---|
| Math | 8 | 10 | 80% |
| History | 3 | 5 | 60% |
| Science | 0 | 0 | N/A (No attempts) |
| Arts | 0 | 5 | 0% |
| Geography | 2 | Not recorded | N/A (Incomplete counts) |
| Music | Not recorded | 4 | N/A (Incomplete counts) |

Compute aggregate accuracy as the sum of correct counts divided by the sum of attempted counts over complete valid pairs, not a mean of percentages. In this fixture the observed complete-pair aggregate is 11/20 = 55%, with 2 incomplete subjects excluded. The known half of an incomplete pair stays visible in the table but is not silently counted in the aggregate. Zero attempts is not a failure, and unknown counts are not zeros. Show a meter only for measured accuracy, including a zero-valued meter for genuine 0%. Filtering updates table, meter and status from the same set; clearing restores the aggregate and focus. Preserve native table caption and row/column headers. The summary is a status region; text does not rely on hue or meter length alone.

The expanded smoke exercises these cases at both prior viewports. Its intended checks are not measured usability, screen-reader compatibility, live app behavior, or learning efficacy. Interacting with actual assistive technology, interval brushing, richer visualizations, and real product data remain outside this recorte.
