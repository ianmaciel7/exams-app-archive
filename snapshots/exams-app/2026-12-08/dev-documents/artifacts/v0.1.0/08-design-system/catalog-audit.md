# 08 Design System - DS01-DS06 catalog audit

Status: **draft, not approved**. Issue [#174](https://github.com/ianmaciel7/exams-app/issues/174), 2026-12-07. Nothing here approves the brand direction, closes the issue or chooses a technology. **Full accessibility conformance is not established.** Token contrast and bounded keyboard/interaction checks are documented; manual and assistive-technology testing remain open.

Native artifact: [`08-design-system/`](./) (`open-artifact://artifact/art_0mxdi1xxc5b13eddbb4e3fcb0`). Manifest: [`catalog-manifest.json`](project/catalog/catalog-manifest.json). Gallery index: [`catalog.md`](project/catalog.md).

## Counts

| Set | Expected | Demonstrated | Missing |
| --- | --- | --- | --- |
| UI components (issue baseline) | 64 | 64 | 0 |
| AI patterns (issue baseline) | 21 | 21 | 0 |
| Compositions (issue baseline) | 3 | 3 | 0 |
| Registry addition (`form`) | 1 | 1 | 0 |
| Chart types and chart tooltip | 7 | 7 | 0 |
| Conceptual patterns (typeset, scroll-fade, shimmer) | 3 | 3 | 0 |
| **Total** | **99** | **99** | **0** |

"Demonstrated" has a narrow meaning: a specimen exists, its listed states are visible in light and dark, its note has the twelve DS03 headings and no automated check failed. It is not design, behaviour or accessibility validation. The 100% figure applies to that definition only.

Depth of evidence for the 99 entries:

- 60 sit in a specimen with a passing scripted interaction probe. There are 49 probes, one behaviour each; entries sharing a specimen share its probe (the eight chart entries share one tooltip probe).
- 38 are static specimens with no interaction probe.
- 1 (`ui.sidebar`) is a file-content check of the existing, unchanged preview.

## How it was built and checked

- Generator, render harness and audit: [`08-design-system/tools/catalog-build.mjs`](tools/catalog-build.mjs) (`build`, `render`, `audit`). It is a data-heavy script, about 128 KB.
- `audit` reads the expected baseline from the tables in the live issue body (via `gh`, read only) and compares it with files on disk and [`08-design-system/evidence/catalog-render.json`](evidence/catalog-render.json). The 11 additions are listed in the script.
- Render harness: headless Chrome, `tokens.css`, `bundle.css` and `catalog.css` inlined. 85 catalog specimens, no script errors, no horizontal overflow with the theme section forced to 360 px.
- Source names are kept in [`08-design-system/tools/catalog-sources.json`](tools/catalog-sources.json) (raw pages were not retained). `audit` also checks the official names (components index, registry `registry:ui`, AI Elements index; 152 entries with overlaps) against the expected set: 0 not covered.
- A stricter visibility check failed 8 chart entries (zero-width loading placeholder); the defect was fixed and the run repeated.
- Visual inspection: the 85 specimens viewed as headless contact sheets in both light and dark. This found the zero-width chart placeholder, a clipped chart label and an unreadable card link in dark, all fixed. The sheets were not viewed again after the last card link fix. This was a visual pass, not a contrast measurement.
- Real artifact page: Components section reports 100 components. Only a few cards were sampled (including Accordion, Button, Chart, Checkbox); no error card was seen in those. The other cards were not inspected there.
- Native `check`: 0 errors, 0 findings (331 files).

## No-regression evidence

`git status` shows four modified tracked files: `project/README.md` (one added section plus generated index), `project/api/README.md` (generated), `project/design-system.json` (`lastChange`) and `project/manifest.json` (generated). `tokens.json`, `tokens.css`, `bundle.css` and every existing component file are unchanged. New styles and scripts are in `project/components/shared/`, linked only by new previews. No token or semantic token alias was added.

## DS requirement status

| ID | Status | Gap |
| --- | --- | --- |
| DS01 | Partial | Names reconciled against the components index, `base-nova` registry, AI Elements index, changelog (latest: October 2026), charts and typeset pages. Individual component pages were not read, so responsibilities are the issue's wording, not re-verified. The scroll-fade and shimmer pages were only confirmed to exist. No version identifier is published. Non-UI registry items and blocks were not inventoried. |
| DS02 | Drafted | Groups "Catalog · UI / Compositions / AI patterns / Charts" are separate from the domain groups. Many demos are shallow (below). |
| DS03 | Drafted, shallow | Every entry has all headings, mostly one line each. Acceptance criteria are targets, not test results. |
| DS04 | Drafted | AI patterns, data table, date picker, typography, six chart types, three conceptual patterns. All fixtures are synthetic; no AI exists. |
| DS05 | Drafted | Manifest and comparison script exist; see the narrow definition above. |
| DS06 | Not met | No approved snapshot, no cumulative-release or regression process beyond these scripts, and the artifact and audit are not linked on the issue. |

## Shallow or not implemented

- State coverage follows the author's judgement of what applies. Only 4 entries have a forced focus specimen, 1 a pressed specimen and few a hover specimen; others rely on the shared `:focus-visible` ring and native behaviour, not shown.
- Several "open" specimens of overlays are static boxes next to a working trigger.
- Not implemented: submenus, popover anchoring and collision handling, swipe and long press, tree arrow keys, accordion arrow keys, two-thumb slider, vertical resizing, narrow menubar collapse, resizable stacking, tooltip Escape dismissal, sheet entry transition, syntax highlighting, right-to-left arrow mirroring.
- `ui.breadcrumb`, `ui.drawer` and `ui.pagination` map to the existing domain component plus a small variant specimen (`BreadcrumbLinks`, `DrawerPanel`, `PaginationRange`).
- Chart specimens are hand-drawn SVG with fixed data; legibility at narrow widths was not checked.
- The shimmer and pulse durations (1600 ms) are proposed, untokenised values.

## Not tested

- Screen readers, manual keyboard walkthrough, touch devices, 200% zoom, reduced-motion rendering, contrast of catalog specimens (the earlier contrast script covers token pairs only).
- Probes use synthetic events in headless Chrome, not real user input.
- The 360 px check narrows the container only; viewport media queries were not triggered.
- Fonts depend on Google Fonts.

## Follow-up

[`08-design-system/README.md`](README.md) still states that DS01-DS06 are not met and was not edited. Update it when this catalog is reviewed. Issue #174 is a historical closed issue; it does not constitute design approval. Remaining work is tracked by #279, while #275 addresses stage lifecycle reconciliation.

## Interaction remediation — 2026-12-07

A bounded follow-up compares the preview behavior against the official [shadcn/ui Base registry source](https://github.com/shadcn-ui/ui/tree/main/apps/v4/registry/bases/base/ui). No dependency or visual identity was chosen.

- Shared popup positioning clamps to the viewport; outside pointer interaction, Escape, and menu switching update expanded state. Context menus use pointer coordinates and offer keyboard access.
- Combobox closes on selection and restores input focus; Select supports arrow-key opening; Hover Card responds to hover/focus; live Tooltip can be dismissed with Escape.
- Menu checkbox state changes; tabs have panel labels and Home/End navigation; OTP input rejects non-digits; Toast actions work in the sample and neutral notifications expire unless paused by interaction; resizing cleans up pointer cancellation.
- Validation: existing Chrome harness rendered 85 specimens (49 scripted probes, zero failures and no overflow at the constrained 360px container). Additional \`08-design-system/tools/interaction-check.py\` passed 24 scripted checks across light and dark. These tests use synthetic events, not physical input or screen readers.

Remaining: comprehensive manual/visual testing, full overlay positioning and scroll behavior (including tooltip collision), submenus, complete calendar date/range persistence, vertical resize, swipe, range slider, dynamic charts, and all remaining catalog acceptance criteria. The draft is not approved. Historical audit results above describe the earlier snapshot; this follow-up does not certify the entire design system.

## Technical remediation — follow-up #279

The remediation starts from dev commit `7e09abfa723209a2521426fd8dd7ae862a3850f0` and preserves the previous audit as historical evidence.

| Area | New behavior | Evidence |
| --- | --- | --- |
| Calendar | ISO date identity, persistent single/range selection and disabled bounds, month-crossing keyboard navigation | Selection, cross-month range and disabled-bound checks in both themes |
| Date Picker | Independent single and range popups; value updates; close and restore focus when complete | Single and cross-month range checks in both themes |
| Tooltip | Viewport-clamped floating geometry, Escape dismissal | Geometry and dismissal checks in both themes |
| Select | Clear popup registry on selection | Existing Select checks in both themes |
| Toast | Pause and resume expiry | Existing simulated undo checks; timer lifecycle still requires a dedicated timing probe |
| Accordion and File Tree | Directional disclosure navigation | Keyboard focus and collapse checks in both themes |
| Carousel | Horizontal swipe with vertical scroll preserved; arrow navigation | Synthetic pointer and arrow checks in both themes |
| Resizable | Two orientations, bounded keyboard interaction, narrow viewport stacking | Horizontal and vertical keyboard checks in both themes; physical pointer/touch remains unverified |

Results: **44/44 additional scripted interaction checks passed**, **88/88 token-contrast pairs**, and the existing render harness completed **85 specimens, 49 defined probes, zero failures and no overflow at the constrained 360px container**. The regenerated catalog audit reports **99/99 reference responsibilities, zero missing**, covering 152 source names with overlaps. The CSS and behavior in the generator and live previews were edited together. These tests are limited to synthetic events in headless Chrome.

Remaining acceptance gaps: owner approval of visual identity and final design; full manual gallery/visual checks, real keyboard and touch walkthrough, assistive technology, actual 200% zoom and computed specimen contrast; full submenu, dual-thumb range slider, chart interactivity, overlay and animation acceptance coverage. Source responsibilities and DS03 applicability require per-entry review. DS06 requires a verified approved snapshot and cumulative reuse, not just a catalog count. Keep the follow-up open until the applicable evidence and owner approval exist.

## Official example comparison — expanded reference specimens

Pinned upstream: [shadcn/ui Base examples](https://github.com/shadcn-ui/ui/tree/eb67e232108e581650e3e6c37df42ee346018cb8/apps/v4/registry/bases/base/examples). A comparison index for all 99 entries is in [reference-comparison.json](project/catalog/reference-comparison.json); unreviewed entries are explicitly marked. This revision extends 18 preview folders (Button, Badge, Avatar, Card, Checkbox, RadioGroup, Switch, Slider, InputOtp, InputGroup, Item, Progress, Accordion, Select, PaginationRange, Calendar, Carousel, Chart), including data-backed chart switching, grouped selection, connected OTP slots, multiple calendar dates, range sliders, card anatomy, and size/variant matrices. No library or production API is selected; design tokens are preserved.

Reproducible generation: run **node 08-design-system/tools/catalog-build.mjs build-parity** from this directory. New fixtures are generated from the reference-parity module; CSS and JS are appended to the existing catalog-only shared files. API guidance mirrors the component notes.

Validation: 85 catalog previews rendered, 49 existing probe definitions, no render failures or overflow in the 360px constrained container; 44 previous interaction assertions and 40 new reference-specimen assertions passed across light/dark. These checks do not establish exhaustive shadcn variants, visual pixel parity, real touch, screen reader, or manual accessibility validation. Calendar multi-month display and all upstream component example variants remain incomplete; further work is required before declaring full parity or owner approval.


## Official reference gallery — source import and render verification

The isolated preview project now includes the 531 unique official Base documentation example sources and the Sonner registry example. The native gallery has independent UISidebar, AIMessage and Sonner cards, retaining the existing app-specific sidebar. All cards with official examples expose an example selector. Base Nova and existing Exams tokens remain the preview configuration; source examples are adapted for Vite and the configured style. No production dependencies or brand approval are introduced.

Evidence: [source manifest](shadcn/src/official/manifest.json), [initial render report](shadcn/official-smoke-results.json). TypeScript application-project verification and the preview build passed. 535/535 distinct card/example render cases passed in both themes at a 900px viewport without horizontal document overflow. The new result replaces the earlier gallery coverage claims, not the remaining interaction/accessibility acceptance criteria. The exact behavior and appearance of every interaction, viewport, RTL configuration, and assistive technology still require explicit testing. Do not mark #279 approved based on this evidence alone.


## Current regression suite

The earlier counts above are historical. See the [current remediation](README.md#gallery-accessibility-and-reflow-remediation-2026-12-08), [UX review](ux-review.md), and the [browser verifier](shadcn/verify-gallery-accessibility.cjs). Report coverage in separate units: gallery component cards, official example renders, manual interactions, and reference responsibilities.
