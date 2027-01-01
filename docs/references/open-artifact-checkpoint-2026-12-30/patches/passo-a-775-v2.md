# Step A (issue 775), second version, on main f3307d0e

Written by Antigravity (Gemini). Patch: fila-codex/passo-a-775-v2.patch (git apply on main). Pictures: telas/775/v2/. Claude did not re-run these checks; the text below is Antigravity's own report.

### Changed files

**New files**
- [page-bar-words.ts](packages/protocol/src/page-bar-words.ts) — shared English and Simplified Chinese labels (`PAGE_BAR_EN`, `PAGE_BAR_ZH`, `pageBarStrings`) matching the Shell's `localeOf` rule.
- [PageBar.tsx](packages/server-sdk/src/frame/client/comments-ui/PageBar.tsx) — shared `editor-kit` floating bottom bar with localized **Comment**, **Edit element**, and **Hide/Show page tools** collapse controls, keyboard toolbar navigation, and focus handoff on collapse/expand.
- [page-bottom-bar.test.mjs](e2e/page-bottom-bar.test.mjs) — restored the six named element-draft browser tests (now opening **Edit element** from `#pageBarEdit`, plus verifying real `comments.js` UI exclusion for `hosted`, `hosted-origin`, `snapshot`, `viewer`, `restricted`) and added a browser test for collapsing the bar over a centered fixed bottom button and persisting across reload.
- [draft-shell-e2e.test.ts](packages/server-sdk/test/draft-shell-e2e.test.ts) — restored the CI bridge pointing at `e2e/page-bottom-bar.test.mjs`.

**Modified files**
- [index.ts](packages/protocol/src/index.ts) — exported `page-bar-words.ts`.
- [i18n.ts](packages/shell/src/lib/i18n.ts) — spread `PAGE_BAR_EN` and `PAGE_BAR_ZH` into the Shell's string catalog (`EN` / `ZH`).
- [main.tsx](packages/server-sdk/src/frame/client/comments-ui/main.tsx) — exposed `mountBar` and `pageBarStrings` on `window.__openArtifactsFrameComments`.
- [styles.css](packages/server-sdk/src/frame/client/comments-ui/styles.css) — reduced-motion rule for `#page-bar` and mobile launcher offset.
- [shell.html](packages/server-sdk/src/frame/client/shell.html) — `<div id="page-bar" hidden></div>` mount point.
- [shell.css](packages/server-sdk/src/frame/client/shell.css) — `#page-bar`, `#page-bar[data-collapsed="true"]` (bottom-left tucked layout), `--foot-bar`, dark theme token hook, and print hiding without Dev panel references.
- [shell.ts](packages/server-sdk/src/frame/client/shell.ts) — removed `devDraft`, `dev.open`/`dev.win`, and `pick.source` gating from element draft selection; wired `#page-bar` with session-remembered collapse (`sessionStorage` key `open-artifacts:page-bar-collapsed:<id>`) and localized not-ready toast.
- [frame-draft-selection.test.ts](packages/server-sdk/test/frame-draft-selection.test.ts) — removed `dev` stub/gating cases and verified refocus to `#pageBarEdit`.
- [frame-inner-shell-dev.test.ts](packages/server-sdk/test/frame-inner-shell-dev.test.ts) — removed the obsolete Dev-panel coexistence test, added session-persisted collapse/expand and EN/ZH label assertions.
- [format.test.ts](packages/shell/test/format.test.ts) — added assertions for the Page bottom bar EN/ZH keys in the Shell's i18n catalog.
- [page.md](docs/types/page.md), [page.zh-CN.md](docs/types/page.zh-CN.md), [SKILL.md](artifact-types/page/SKILL.md) — updated bilingual docs and Page skill to remove Dev panel references and document the bottom bar and its collapse toggle.
- [README.md](e2e/README.md) — documented the `page-bottom-bar.test.mjs` suite (auto-discovered by `e2e/run.mjs`).

### Decision for point 4 (fixed bottom button / page footer)
Verified in Chromium with a page containing a centered fixed footer button (`Confirm order`): when expanded, `#page-bar` physically overlapped the fixed button and intercepted clicks (`overlapBefore=true`). Added a compact chevron collapse button (`#pageBarCollapse`, `Hide page tools` / `收起页面工具`) inside the toolbar that:
- Collapses the bar to a single 32×32 icon button (`#pageBarExpand`, `Show page tools` / `展开页面工具`, `aria-expanded="false"`) tucked into the **bottom-left corner** (`#page-bar[data-collapsed="true"] { justify-content: flex-start }`), leaving centered fixed buttons, right-aligned FABs, and the bottom-right standalone `.frame-comments-launcher` completely uncovered (`overlapAfter=false`, fixed button click succeeds at both 1440px and 390px).
- Releases `--foot-bar` back to `0px` while collapsed.
- Persists per artifact in `sessionStorage` (`open-artifacts:page-bar-collapsed:<id>`) across reloads in the same browser session.
- Preserves keyboard accessibility and focus order: Arrow/Home/End keys navigate all expanded toolbar buttons (`Comment`, `Edit element`, `Hide page tools`); activating collapse moves focus directly to `#pageBarExpand`, and activating expand returns focus to the first button in the toolbar (`#pageBarComment` / `#pageBarEdit`).

### Checks and test results
- `npm run build -- --only frame && npm run build -- --only shell && npm run typecheck` — passed (0 errors).
- `node --import ./scripts/test-env.mjs --test packages/server-sdk/test/frame-draft-selection.test.ts packages/server-sdk/test/frame-inner-shell-dev.test.ts packages/server-sdk/test/draft-element-preview.test.ts packages/shell/test/format.test.ts` — **200 passed, 0 failed, 0 skipped**.
- `node --import ./scripts/test-env.mjs --test packages/server-sdk/test/frame-dev.test.ts packages/server-sdk/test/frame-page.test.ts packages/server-sdk/test/frame-snapshot.test.ts packages/server-sdk/test/static-draft-preview.test.ts` — **115 passed, 0 failed, 0 skipped**.
- `OA_DRAFT_SHELL_E2E=1 node --import ./scripts/test-env.mjs --test packages/server-sdk/test/draft-shell-e2e.test.ts` — **3 passed, 0 failed, 0 skipped** (including all 6 named real-browser draft-preview E2E tests).
- `npm run e2e -- --only page-bottom-bar` — **7 passed, 0 failed, 0 skipped** (`e2e/run.mjs` uses `node:test` + CDP rather than Playwright and does not take a `--trace` flag, so it was run directly without `--trace off`).
- Playwright live checks (localhost only, `chromium.launch()` with no options, servers stopped after run): verified EN and `zh-CN` rendered labels, 390px layout with zero horizontal overflow (bar width 279px), keyboard focus transitions, `prefers-reduced-motion: reduce` (`1e-05s` transition duration), and fixed-footer button clickability after collapse.

### Screenshots
Saved to `/mnt/project-files/telas/775/v2/` with [LEIAME.md](file:///mnt/project-files/telas/775/v2/LEIAME.md):
- [depois-light-1440.png](file:///mnt/project-files/telas/775/v2/depois-light-1440.png), [depois-dark-1440.png](file:///mnt/project-files/telas/775/v2/depois-dark-1440.png), [depois-light-390.png](file:///mnt/project-files/telas/775/v2/depois-light-390.png), [depois-dark-390.png](file:///mnt/project-files/telas/775/v2/depois-dark-390.png)
- [rodape-light-1440.png](file:///mnt/project-files/telas/775/v2/rodape-light-1440.png), [rodape-dark-1440.png](file:///mnt/project-files/telas/775/v2/rodape-dark-1440.png), [rodape-light-390.png](file:///mnt/project-files/telas/775/v2/rodape-light-390.png), [rodape-dark-390.png](file:///mnt/project-files/telas/775/v2/rodape-dark-390.png)

### Anything left undone
- Nothing left undone for this step. Full workspace `npm test` / full `npm run e2e` were not run (only the targeted unit tests, typecheck, `draft-shell-e2e.test.ts` bridge, and `page-bottom-bar` E2E suite were run as requested). No commits, pushes, or GitHub actions were performed, and no servers remain running.
