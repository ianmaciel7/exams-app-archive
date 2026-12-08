# 06 Wireframes — Learning Workspace v0.1.0

> **Current revision: v0.1.0-workspace-2026-12-08 — reconciled for #360/#361/#362 (owner review pending).** Historical wireframe approval below is preserved. Current shell layout reconciles the 264/56px rail default with the historical zero-track variant (both demonstrated in Design System Sidebar 1.2.0), adding Home, Fixados, custom sections, and Profile + Settings + Focus + Appearance footer. Native design checked (`0` findings) and captured in `12-validation/evidence/v0.1.0-workspace-2026-12-08/stages/06-wireframes-native.png`.

Status: **approved for v0.1.0** on 2026-12-08 after the #275 audit and mobile fix; see the [approval ledger](../12-validation/README.md#stage-approval-ledger--v010-309) and its limitations.

Artifact: [06-wireframes/](./) (native Open Artifact `design`; local view `http://127.0.0.1:4800/a/art_0mxdhslglf727adec9b8b39be`). Inputs: [Define 0.3](../02-define/spec.md), [ideation](../03-ideation/README.md), milestone 1 layout reference, and [design lifecycle audit](../12-validation/design-lifecycle-audit-20261207.md).

Low-fidelity structural wireframe: monochrome linework, system font + monospace structural zone captions, crossed-box wireframe placeholders, zero brand palette, zero motion, and zero integrated prototype code. UI copy is realistic synthetic Portuguese; no real exam text, answer keys, or private media are included.

## 2026-12-07 Audit Revision (#275)

The initial 2026-12-07 draft was audited under [#275](https://github.com/ianmaciel7/exams-app/issues/275) after the owner reported that the wireframes did not look right. Direct inspection of rendered artboards identified six defects, all corrected in [`06-wireframes/project/Main.dc.html`](project/Main.dc.html) and [`06-wireframes/project/canvas.json`](project/canvas.json) while preserving all 21 board IDs and wrapper files:

1. **True low-fidelity structural wireframe aesthetic:** Replaced grayscale hi-fi styling (floating rounded cards, solid `#222` filled dark buttons/pills) with crisp monochrome wireframe linework (`1px`–`2px` solid/dashed borders, flat `#fff`/`#f7f7f7` structural zones, monospace region labels such as `SIDEBAR · 280PX (DOCKED)`, `DRAWER · <=1023PX (OVERLAY)`, `TOPBAR · BREADCRUMB`, `CABEÇALHO DA PROVA`, `PAGINAÇÃO`), crossed-box logo placeholder, and diagonal-cross missing-figure placeholder.
2. **Eliminated desktop Answer layout shift & preserved mobile option readability (MI02/MI18 alignment):** On desktop/tablet, moved option status tags (`Eliminada`, `Sua resposta`, `Gabarito`) inline into the right-hand mark slot so submitting an answer does not add an extra line or shift action buttons downward. On 390px mobile artboards, stacked the wrapping metadata row below the option text inside the body column so result tags never squeeze answer copy and option text keeps consistent width and wrapping across unselected, selected, eliminated, and submitted states.
3. **Removed inline meta-clutter and out-of-scope controls:** Removed the fake `Conteúdo ilustrativo` pill from the topbar, removed the out-of-scope `Tema (se houver)` box from the sidebar footer, removed `hover/foco: tesoura visível` injected into Option A text, and replaced bracketed `[Enunciado ilustrativo]` prefixes with clean synthetic Portuguese domain copy.
4. **Fixed closed-sidebar balance (`D02`):** Centered the reading container (`margin: 0 auto`, `max-width: 920px`) when the sidebar is closed (`0px` zero track, single topbar reopen toggle), eliminating the unbalanced right-side void.
5. **Fixed scrolled-state clipping (`D10`, `M10`):** Replaced the overlapping gradient banner that sliced Option D in half with a clean, non-overlapping `··· conteúdo anterior acima (rolagem da lista) ···` continuation strip above Question 2.
6. **Clarified mutually exclusive system states (`D09`, `M09`):** Added an explicit banner (`Estados de sistema mutuamente exclusivos (apenas um ativo por vez)`) and a matching sidebar note for `Estado C · Vazio` so the sidebar no longer contradicts the empty-state description.

## Artboards & Requirement Coverage

All 21 artboards are preserved (`Main.dc.html` is D01 and the shared component imported by the other 20 `.dc.html` boards). Desktop is 1280×800 and mobile is 390×844, except D03 (960×432) and T01 (768×1024).

| State | Desktop | Mobile / Tablet | Requirements Covered |
| --- | --- | --- | --- |
| Default, shared stimulus, disabled Answer | D01 (`Main.dc.html`) | M01 (drawer open), T01 (768×1024 drawer open) | FR-01–04, 06, 11; BR-08 |
| Sidebar closed (zero track), long role wrap | D02 | M02 | FR-10, 11; AC-11 |
| Overlay drawer (`<=1023px`), entry states | D03 (960×432) | M03 | FR-11, 12; BR-08 |
| Draft selected, hover scissors, eliminated | D04 | M04 (touch scissors always visible) | FR-04–06 |
| Submitted correct, collapsed commentary | D05 | M05 | FR-06–08 |
| Submitted incorrect, inline tags, expanded commentary | D06 | M06 | FR-07, 08 |
| Annulled (Q1) and ungraded/no-key (Q2) | D07 | M07 | FR-07, 08; AC-07 |
| Unsupported format (Q1), wide table + missing figure (Q2) | D08 | M08 | FR-03, 13, 14; AC-13 |
| Mutually exclusive system states (loading / error / empty) | D09 | M09 | FR-12, 13, 15 |
| Page end and bounded pagination | D10 | M10 | FR-09, 10; AC-09 |

FR-01 to FR-15 are represented structurally. Runtime behaviors (FR-10 state restoration, FR-15 schema rejection logic, keyboard/focus traps, `Esc`/backdrop dismissal, reduced motion) belong to Interaction Design / Interactive Prototype (#168) and Validation (#164), not static wireframes.

## Verification (2026-12-07 Audit Revision)

- **Manifest & hygiene check:** 21 `.dc.html` files match 21 `canvas.json` boards 1-to-1; removed out-of-scope Theme box, inline hover meta text, and `[Enunciado ilustrativo]` bracket clutter.
- **Headless Chrome rendered inspection:** Rendered and visually inspected before/after PNGs at exact artboard dimensions for `D01` (1280×800), `D02` (1280×800), `D04` (1280×800), `D06` (1280×800), `D09` (1280×800), `D10` (1280×800), `M01` (390×844), `M04` (390×844), and `T01` (768×1024). Confirmed zero Answer layout shift, clean wireframe hierarchy, zero sliced controls, and balanced closed-sidebar layout.
- **Limitation:** This is a static rendered visual review of synthetic wireframes, not responsive runtime testing, accessibility auditing, or usability testing with users. Owner visual approval is still required under [#275](https://github.com/ianmaciel7/exams-app/issues/275).

## Historical Notes (Superseded 2026-12-07 Initial Draft)

> Preserved for audit traceability. The original 2026-12-07 draft included a dashed `Tema (se houver)` sidebar placeholder, a topbar `Conteúdo ilustrativo` badge, stacked option result tags below option text, and dark `#222` filled primary controls. Those choices were superseded by the `#275` audit revision above. Earlier open questions on the 56 px rail (superseded by the 2026-12-04 zero-track decision), drawer preservation on exam selection (governed by 2026-12-03 / Define BR-08), and folder naming (`06-wireframes/` vs legacy `5-wireframes/` and `#172` body `07-wireframes/`) are formally reconciled in [design-lifecycle-audit-20261207.md](../12-validation/design-lifecycle-audit-20261207.md).
