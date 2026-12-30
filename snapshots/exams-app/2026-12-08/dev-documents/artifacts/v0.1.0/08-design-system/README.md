# 08 Design System - v0.1.0 Learning Workspace

> **Current revision: v0.1.0-workspace-2026-12-08 — reconciled for #361/#362 (owner review pending).** Canonical Sidebar upgraded to `1.2.0` (`project/components/Sidebar/`, `project/api/components/Sidebar.md`, `SidebarToggle.md`, `sidebar-annotated-spec.html`) with resizable 200–360px dock, 56px rail + hover/focus peek, zero-track variant, Home, Fixados, custom sections, drag/keyboard reorder, Profile menu, dedicated Settings gear, Focus Mode, Appearance, and labelled `fixture-only` future patterns (no sidebar study timer). Native design-system checked (`0` findings), `contrast.py` (`116/116`), `color-parity.py` passed, and gallery evidence captured in `12-validation/evidence/v0.1.0-workspace-2026-12-08/stages/08-*`.

Status: **approved for v0.1.0 with documented limitations** on 2026-12-08; see the [approval ledger](../12-validation/README.md#stage-approval-ledger--v010-309). The approved brand is Round 5 Answer Sheet with the active Grok Bot palette.

Native Open Artifact `design-system`: [`08-design-system/`](./) ([local view](http://127.0.0.1:4800/a/art_0mxdi1xxc5b13eddbb4e3fcb0)).

## Contents

- Tokens: [`project/tokens.json`](project/tokens.json) (compiled to `project/tokens.css`).
- Component CSS: [`project/components/bundle.css`](project/components/bundle.css). Domain component CSS is independent of framework choice; the catalog has a small demo-only JavaScript file.
- Previews and notes, light and dark, in `project/components/<Name>/`: `Sidebar`, `ExamNavigationItem`, `SidebarToggle`, `Breadcrumb`, `ExamHeader`, `Question`, `AnswerOption`, `QuestionActions`, `FeedbackStatus`, `Solution`, `Pagination`, `Drawer`, `SystemState`, `Icons`, and `PageLayout` (composition).
- Assets: icon SVGs and the provisional symbol.
- All preview content is synthetic Portuguese; no real exam text or answer keys. Exam counts are illustrative.

## Token summary

| Family | Summary |
| --- | --- |
| Color | 32 tokens, light and dark; neutral surfaces, dark primary action, petrol accent, result colors and six decorative exam tiles |
| Type | IBM Plex Sans for interface, titles and reading; JetBrains Mono for IDs, code and keys; 12-26 px roles from the milestone page layout (see `type-decision.md`) |
| Spacing | 2, 4, 6, 8, 10, 12, 16, 20, 24, 28, 40 px |
| Radius | 10 control, 11 monogram, 14 narrow surface, 18 surface; pill buttons and pagination |
| Elevation | Flat; shadows only for drawer and tooltip |
| Size | Sidebar 280/0, page 1056, 74ch / 82ch, rows 44, rail 36 (44 touch), letters 30/28 |
| Motion | 80, 120, 150, 200, 220 ms; tooltip delay 400 ms |

## Decisions applied where sources differ

- Closed sidebar is a zero track with no rail (2026-12-04 decision), not the earlier 56 px.
- Choosing an exam does not close the drawer (2026-12-03 decision and Define BR-08), unlike one milestone line.
- Heading weight is 600 where the milestone asks 650 (discrete Plex weights).

## Checks performed

- Native `check`: 0 problems.
- [`08-design-system/tools/contrast.py`](tools/contrast.py): 88 of 88 token pairs pass (4.5:1 text, 3:1 non-text), both themes. Decorative `line`, `backdrop` and disabled borders are not tested. Correct and incorrect have nearly equal lightness (1.00 light, 1.13 dark), so icon and text are mandatory.
- Native `snapshot`: Overview and cover only.
- Real artifact page, Components section: all 15 cards render (Light preview selector; each card shows both themes), with no preview error card.
- Local headless Chrome harness (`tokens.css` and `bundle.css` inlined): images inspected at 960 px in light and dark; horizontal overflow on `.ds`, `.shell` and `.scroll` probed with 960 and 390 px window settings (headless Chrome may clamp the narrower one), none reported.
- Elimination demo: eliminating a selected option clears and disables it; restoring does not reselect.

## Limitations

- **DS01-DS06 are only partly met.** The historical issue #174 is closed, but closure is not approval. Ongoing technical remediation and acceptance are tracked in [#279](https://github.com/ianmaciel7/exams-app/issues/279); see the [catalog audit](catalog-audit.md) for evidence and limitations. The [catalog manifest](project/catalog/catalog-manifest.json) maps 99 reference responsibilities. The current gallery contains 102 component cards. The official examples account for 535 card/example render cases. No final accessibility or design approval is asserted.
- Brand, palette, type and symbol are provisional.
- Hover, focus and pressed specimens are forced with helper classes. Escape, focus trap, `inert` timing, drawer transitions, live-region announcements and tooltip collision handling are not implemented or tested.
- The scissors cut is a basic CSS demonstration; choreography, interruption and the MI criteria belong to #175 and #164.
- No keyboard, screen-reader, touch-device, 200% zoom or real 1023/1024 and 559/560 boundary testing. Narrow layouts are shown in constrained containers.
- Not designed: image/figure specimen, long pagination ranges, theme switcher control.
- Catalog previews load fonts from Google Fonts; offline falls back to system fonts. The interactive prototype vendors its own copies (`11-interactive-prototype/fonts/`).
- The canonical folder is `08-design-system/`, in accordance with the 2026-12-07 stage order. The outdated path in #174 has been corrected. Earlier stage review is tracked by #275; this remediation does not change their approval status.

## DS01–DS06 evidence and outstanding work

| ID | Current evidence | Outstanding work |
| --- | --- | --- |
| DS01 | The reference catalog maps 99 of 99 responsibilities and the official example inventory records its source revision. | Review source responsibilities and applicability per entry. |
| DS02 | The canonical native artifact and grouped gallery render 102 component cards. | Review component grouping and state coverage for final acceptance. |
| DS03 | Catalog notes and example selectors expose the available specimens. | Review applicable states, behavior and acceptance criteria per entry. |
| DS04 | The gallery includes the mapped AI, data, chart and composition specimens using synthetic content. | Validate remaining interactive states and applicable input methods. |
| DS05 | The native manifest, reference catalog manifest, and automated render, accessibility and token checks are available. | Run targeted checks for open and alternate states, and review assistive technology and physical touch. |
| DS06 | The shared artifact and its historical evidence remain available. | Record owner approval of a snapshot and verify cumulative reuse. |

## Technical remediation (follow-up #279)

- Calendar preserves single dates, cross-month ranges and disabled date boundaries; arrow navigation crosses month boundaries.
- Date Picker has functioning single and range popups, selected-value feedback, dismissal and focus restoration.
- Accordion and File Tree support directional navigation; Carousel supports horizontal swipe and arrow navigation; Resizable has both orientations, bounded keyboard interaction and a narrow viewport fallback.
- Select closes its registered popup state correctly. Tooltip geometry is viewport-clamped; Toast pauses and resumes expiry.
- `08-design-system/tools/interaction-check.py`: 44 scripted checks passed, 22 in each theme. `08-design-system/tools/contrast.py`: 88 token pairs passed. These results are not a WCAG conformance certification, physical touch test, screen-reader test or owner approval.
- Keep the same tokens, design-system namespace and native artifact; no production dependencies or new release features were added.

## Color update (2026-12-07)

Brand "Corte" (round 6, #375; decided by Claude, pending Ian's review) replaces the Answer sheet symbol and the earlier accent: accent `#1D56E8` / `#6E9BFF`, hover `#1747C2` / `#8AAEFF`, soft `#EBF1FF`. Neutrals, primary action, typography and result colors are unchanged.

- `tools/contrast.py`: 112 of 112 token pairs pass.


## Gallery accessibility and reflow remediation (2026-12-08)

- The Drawer card separates its static visual reference from a native dialog demonstration. The live demo supports opening by keyboard, Escape, dismissing via the close control, and restoring focus. The SidebarToggle live controls now identify real targets; forced visual states no longer reference nonexistent elements.
- Gave missing controls accessible names, removed decorative separators from the command listbox accessibility tree, and used genuine list items in the sidebar example. Disabled composer buttons no longer dim enabled controls. Text uses existing contrast-safe roles; code highlighting uses the high-contrast light theme. Design tokens are unchanged.
- Corrected width constraints at 320 CSS px without hiding controls and exposed genuinely scrollable regions to the keyboard; restored the default and RTL official pagination variants. The gallery preserves its original visual direction and uses native/Base UI primitives.
- [UX review](ux-review.md) maps the 30 Laws of UX concepts to decisions and checks. Unlike the design heuristics, WCAG 2.2 and the WAI-ARIA APG are used for measurable interface requirements.

### Verified scope

[Regression evidence](evidence/gallery-accessibility-2026-12-08.json): 102 gallery cards in their initial state in both themes; no targeted Axe violations at 320 and 1440 CSS px or horizontal document overflow at 320, 768 and 1440 CSS px. The 535 official example renders passed at 900 CSS px. Verified the modal and sidebar disclosure with actual Chromium key events in both themes. The 116 token contrast pairs still pass.

### Reproduce

Build with `npm ci && npm run build:previews` in `shadcn/`. With a local Chrome/Chromium executable, set `CHROME_PATH` and run `npm run verify:official`. For the targeted accessibility scan, install `playwright` and `axe-core` in an isolated tooling directory, set `NODE_PATH` to its `node_modules`, then run `node verify-gallery-accessibility.cjs` from `shadcn/`. The scanner mirrors the host's stylesheet injection for domain specimens; it doesn't run the native host. The legacy interaction-check script belongs to the historical snapshot (the old catalog scripts it references were replaced).

Limits: these regressions cover initial states and targeted keyboard flows only. Open overlay/alternate states, a screen reader, zoom, physical touch, the native Open Artifact host, and real exam fixtures are not certified by this pass. Brand and design approval remain separate under #279.

## Deterministic token-parity checks (#330)

Read-only verification of the single-source token pipeline (`project/tokens.json` -> `project/tokens.css` -> `../11-interactive-prototype/css/` -> `DESIGN.md` / `MOTION.md` / `.impeccable/design.json`):

- `node artifacts/v0.1.0/08-design-system/tools/token-parity.mjs`: checks light and dark semantic colors, shadows, typography, spacing, radius, size, and motion tokens; unresolved `var(...)` references in prototype CSS (excluding JS-set runtime variables such as `--scroll-to-top-lift`); `DESIGN.md` frontmatter, component token references, and git provenance commit; `MOTION.md` baseline timing values; and `.impeccable/design.json` schema version (`2`), component references, and content-based staleness. Pass `--json` for machine-readable diagnostics or `--no-git` to skip git provenance lookup. Never rewrites files.
- `node --test artifacts/v0.1.0/08-design-system/tools/token-parity.test.mjs`: runs unit tests covering an aligned passing fixture, the real repository baseline, failing-fixture diagnostics across all layers, and CLI exit codes.
- `python artifacts/v0.1.0/08-design-system/tools/color-parity.py` and `python artifacts/v0.1.0/08-design-system/tools/contrast.py`: complementary color-mirror and contrast checks.

### Documented snapshot and extension boundaries

- `DESIGN.md` YAML frontmatter and `.impeccable/design.json` (`extensions.colorMeta`, `extensions.shadows`) are intentional **light-mode snapshots**; dark values and additional token groups remain in canonical `project/tokens.json`.
- `.impeccable/design.json` `extensions.breakpoints` (`560px`, `1024px`) is an intentional extension boundary cross-checked against `DESIGN.md` layout guidance rather than a `tokens.json` group.

### Current baseline status

Canonical `tokens.css`, generated `11-interactive-prototype/css/component-tokens.css`, `DESIGN.md`, `MOTION.md`, and `.impeccable/design.json` pass with 0 errors. The checker currently reports 13 real drift items in `11-interactive-prototype/css/app.css` (`--page-max`, `--motion-*`, `--ease-standard`, and 4 non-canonical root tokens) and `11-interactive-prototype/css/native-components.css` (2 fallback-only references to canonical `--motion-scale-press` and `--motion-distance-sm` not defined in prototype CSS); these are reported without silently modifying prototype or token files.
