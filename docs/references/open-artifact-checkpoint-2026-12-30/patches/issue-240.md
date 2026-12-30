# issue-240

Written by Antigravity (Gemini). Patch: fila-codex/issue-240.patch (git apply on main). Not re-run by Claude unless said elsewhere.

REPORT

### 1. Issue #240 audit against `main`

| Surface / requirement | Status on `main` before this change | File & line | Resolution in this change |
| --- | --- | --- | --- |
| Library cards & rows (grid, list, search, recents, pinned) | **Mostly done** (`ItemLink` with canonical `href`, middle-click native, selection/pin/more as siblings, Space repeat guard); **missing** native link context menu escape hatch (parent `<li>` always called `preventDefault`) | [item-link.ts](packages/library-page/src/item-link.ts#L52-L99), [ArtifactsPage.tsx](packages/library-page/src/components/ArtifactsPage.tsx#L844-L945), [Folders.tsx](packages/library-page/src/components/Folders.tsx#L312-L390) | Added `onContextMenu` on `ItemLink`'s `<a>` branch so `Shift+right-click` (`shiftKey && button === 2`) stops propagation without `preventDefault()`, exposing the native browser link menu while preserving ordinary right-click and `Shift+F10` custom More menus. |
| Library breadcrumbs (`FolderPath`) | **Done** on `main` (visible ancestors via `FolderCrumb` -> `ItemLink`, folded `…` menu via `ItemLink`; root kept as `<button>` per existing test) | [folder-crumb.ts](packages/library-page/src/folder-crumb.ts#L17-L36), [Folders.tsx](packages/library-page/src/components/Folders.tsx#L534-L632) | Preserved as-is. |
| Library **Settings → Usage** artifact table | **Missing** — rendered `<button className="oa-set-link" onClick={() => void open(artifact)}>` | [UsageSection.tsx](packages/library-page/src/settings/UsageSection.tsx#L113-L125) | Switched to `ItemLink` with canonical `newTabLink` `href` (no `onSelect`, so Ctrl/Cmd/Shift/middle/right-click are all native; button fallback when framed). |
| Library **Artifacts / Settings** tabs, **Settings** sidebar, and folder-sharing Settings link | **Missing** — rendered `<button>` without `href` even on web hosts with canonical `#settings/<section>` routes | [ArtifactsPage.tsx](packages/library-page/src/components/ArtifactsPage.tsx#L2134-L2142), [SettingsView.tsx](packages/library-page/src/settings/SettingsView.tsx#L144-L162), [FolderSharing.tsx](packages/library-page/src/components/FolderSharing.tsx#L791-L804), [store.ts](packages/library-page/src/store.ts#L180-L183), [page.ts](packages/shell/src/home/library/page.ts#L313), [site-library.ts](packages/shell/src/home/site-library.ts#L167) | Added optional `PageHost.settingsLink` (wired on unframed `libraryHost` and `siteHost`; `null` when framed) and rendered tabs, sidebar nav items, and the folder-sharing Settings link through `ItemLink`. |
| Shell **TitleMenu** (`Switch artifact`, `All artifacts`, `Open in new tab`) | **Missing** — all rendered as `<MenuItem onSelect={() => location.href = ... / openExternal(...)}>` (`<div>` without `href`) | [TitleMenu.tsx](packages/shell/src/shell/components/TitleMenu.tsx#L133-L169), [TitleMenu.tsx](packages/shell/src/shell/components/TitleMenu.tsx#L361-L375), [menu.tsx](packages/ui/src/menu.tsx#L153-L176) | Extended `MenuLinkItem` (`shortcut`, `title`, `aria-current`, `onClick`) and converted `SwitchItems` artifacts, `All artifacts` (`/`), and `Open in new tab` to semantic `MenuLinkItem` links. |
| Shell **Share panel** folder link (`[data-share-folder]`), `Manage sites` (`[data-share-manage-sites]`), and `OutLink` / legacy terms & privacy links | **Bug on `main`** — `<a href>` had unconditional `event.preventDefault(); location.href = ...` / `openTab(...)` hijacking Ctrl/Cmd/Shift-click | [Content.tsx](packages/shell/src/shell/components/share/blocks/Content.tsx#L81-L86), [ShareTargets.tsx](packages/shell/src/shell/components/share/ShareTargets.tsx#L215-L220), [parts.tsx](packages/shell/src/shell/components/share/parts.tsx#L76-L95), [legacy.tsx](packages/shell/src/shell/components/share/legacy.tsx#L568-L570) | Removed unconditional `onClick` hijacks on `[data-share-folder]` and `[data-share-manage-sites]`. Updated `OutLink` (and reused it in `legacy.tsx`) to prevent default only on unmodified primary clicks handled by a framing host (`isPlainPrimaryClick(event) && openExternalInHost(href)`). |
| Shell **Account** (`Sign in`, account-menu site links) and **UsagePanel** (`Model settings`) | **Missing** — rendered `<Button onClick={() => location.href = ...}>` and `<MenuItem onSelect={() => openSiteLink(...)}>` | [Account.tsx](packages/shell/src/components/Account.tsx#L76-L120), [UsagePanel.tsx](packages/shell/src/shell/components/UsagePanel.tsx#L152-L155), [button-style.ts](packages/ui/src/button-style.ts#L1-L49) | Exported `buttonClassName` from `@openartifactsai/ui`, rendered `Sign in` and `Model settings` as semantic `<a>` elements with identical button styling, and rendered Account site links via `MenuLinkItem`. |
| Hosted folder reading rail & sidebar (`/f/<id>`) | **Done** on `main` (plain semantic `<a href>` links with `:focus-visible`, no JS click hijacking) | [folder-page.ts](packages/host/src/core/app/folder-page.ts#L221-L320) | Preserved as-is. |
| Inter-artifact links (Whiteboard / Docs) | **Done** on `main` (`PassiveLink` with canonical `/a/<id>` in Whiteboard; ProseMirror link card + Mod+click in Docs) | [links.ts](packages/whiteboard-editor/src/elements/links.ts#L75-L86), [links.ts](packages/docs-editor/src/selbar/links.ts#L102-L162) | Preserved as-is. |

### 2. Changed files
- [packages/library-page/src/item-link.ts](packages/library-page/src/item-link.ts)
- [packages/library-page/src/store.ts](packages/library-page/src/store.ts)
- [packages/library-page/src/components/ArtifactsPage.tsx](packages/library-page/src/components/ArtifactsPage.tsx)
- [packages/library-page/src/components/FolderSharing.tsx](packages/library-page/src/components/FolderSharing.tsx)
- [packages/library-page/src/settings/SettingsView.tsx](packages/library-page/src/settings/SettingsView.tsx)
- [packages/library-page/src/settings/UsageSection.tsx](packages/library-page/src/settings/UsageSection.tsx)
- [packages/library-page/src/styles.ts](packages/library-page/src/styles.ts)
- [packages/library-page/test/item-link.test.ts](packages/library-page/test/item-link.test.ts)
- [packages/ui/src/button-style.ts](packages/ui/src/button-style.ts) (new)
- [packages/ui/src/button.tsx](packages/ui/src/button.tsx)
- [packages/ui/src/menu.tsx](packages/ui/src/menu.tsx)
- [packages/ui/test/menu-link.test.ts](packages/ui/test/menu-link.test.ts) (new)
- [packages/shell/src/shell/model.ts](packages/shell/src/shell/model.ts)
- [packages/shell/src/shell/bridge.ts](packages/shell/src/shell/bridge.ts)
- [packages/shell/src/shell/components/TitleMenu.tsx](packages/shell/src/shell/components/TitleMenu.tsx)
- [packages/shell/src/shell/components/UsagePanel.tsx](packages/shell/src/shell/components/UsagePanel.tsx)
- [packages/shell/src/shell/components/share/blocks/Content.tsx](packages/shell/src/shell/components/share/blocks/Content.tsx)
- [packages/shell/src/shell/components/share/ShareTargets.tsx](packages/shell/src/shell/components/share/ShareTargets.tsx)
- [packages/shell/src/shell/components/share/parts.tsx](packages/shell/src/shell/components/share/parts.tsx)
- [packages/shell/src/shell/components/share/legacy.tsx](packages/shell/src/shell/components/share/legacy.tsx)
- [packages/shell/src/components/Account.tsx](packages/shell/src/components/Account.tsx)
- [packages/shell/src/home/library/page.ts](packages/shell/src/home/library/page.ts)
- [packages/shell/src/home/site-library.ts](packages/shell/src/home/site-library.ts)
- [packages/shell/test/library-page.test.ts](packages/shell/test/library-page.test.ts)
- [packages/shell/test/site-library.test.ts](packages/shell/test/site-library.test.ts)
- [packages/shell/test/navigation-links.test.ts](packages/shell/test/navigation-links.test.ts) (new)
- [docs/library.md](docs/library.md)
- [docs/library.zh-CN.md](docs/library.zh-CN.md)

### 3. Tests run & results (including red-before-fix)
1. **Red before fix**:
   - `node --test packages/library-page/test/item-link.test.ts packages/shell/test/library-page.test.ts packages/shell/test/site-library.test.ts packages/shell/test/navigation-links.test.ts packages/ui/test/menu-link.test.ts`
   - Failed as expected before implementing fixes:
     - `packages/library-page/test/item-link.test.ts`: 3 new tests failed (`Shift+right-click` context menu bypass, attribute forwarding, anchor CSS).
     - `packages/shell/test/library-page.test.ts`: 1 test failed (`host.settingsLink is not a function`).
     - `packages/shell/test/site-library.test.ts`: 1 test failed (`host.settingsLink is not a function`).
     - `packages/shell/test/navigation-links.test.ts`: failed (missing `isPlainPrimaryClick` & Shell semantic links).
     - `packages/ui/test/menu-link.test.ts`: failed (missing `buttonClassName` & `MenuLinkItem` props).
2. **Targeted unit tests after fix**:
   - `node --test packages/library-page/test/item-link.test.ts packages/library-page/test/folder-path-links.test.ts packages/library-page/test/menu-new-tab.test.ts packages/shell/test/library-page.test.ts packages/shell/test/site-library.test.ts packages/shell/test/navigation-links.test.ts packages/ui/test/menu-link.test.ts` → **105/105 passed** (22 suites, 0 failed, 0 skipped).
3. **Full affected package unit suites**:
   - `node --test packages/library-page/test/*.test.ts packages/shell/test/*.test.ts packages/ui/test/*.test.ts` → **1134/1134 passed** (280 suites, 0 failed, 0 skipped).
4. **Typecheck & partial builds**:
   - `npm run typecheck` (`tsc -p tsconfig.json`) → **exit 0**.
   - `npm run build -- --only shell` → **exit 0** (`built shell in 32.9s`).
   - `npm run build -- --only frame` → **exit 0** (`built frame in 7.2s`).
5. **E2E tests (Chromium CDP)**:
   - `node --test e2e/home-settings.test.mjs` → **10/10 passed**.
   - `node --test e2e/shell-share-folders.test.mjs` → **4/4 passed** (after building `--only frame`).
   - `node --test e2e/library-folders.test.mjs` → **32/34 passed**; 1 pre-existing timing race on `e2e/library-folders.test.mjs:1056` (`(#240) middle-click opens a search result link without changing its source` asserts `opened.evaluate('location.href') === address` immediately after `ctx.browser.popup()` before the new `/a/<id>` document commits, yielding `'about:blank'`, which left the browser in List view and cascaded into `(#239)` looking for `.oa-actions`). Left untouched to avoid modifying `#740`'s test.
6. **Playwright browser verification & before/after screenshots**:
   - Executed Playwright Chromium (`chromium.launch()` with no options, localhost disposable daemon with 2 artifacts & 2 folders): **10/10 behavioral checks passed** (library tabs `<a>`, Ctrl/middle-click on Settings tab & sidebar, F5 reload + Back/Forward, `Shift+right-click` native context menu vs ordinary right-click / `Shift+F10` custom menu, Ctrl+click multi-selection, card middle-click, Shell `TitleMenu` `Switch artifact` / `All artifacts` / `Open in new tab` links, Share `Manage sites` Ctrl+click, UsagePanel `Model settings` Ctrl+click, and 390px dark mobile viewport).
   - Before/after screenshots saved to [/mnt/project-files/telas/issue-240/](file:///mnt/project-files/telas/issue-240/LEIAME.md) (`light` & `dark`, `1440` & `390`, baseline `/home/user/wt-775-before` at `f2edf6bc` — 4 commits behind `main` `b3934a99`, faithful baseline for library & Shell menu views). Visually verified pixel-for-pixel appearance preservation.

### 4. What is left undone
- **Firefox and WebKit E2E**: Playwright's Firefox (`/opt/pw-browsers/firefox-1543`) and WebKit (`/opt/pw-browsers/webkit-2359`) binaries are not installed in this environment, so only Chromium was executed.
- **Ctrl/Cmd/Shift-click on library cards & rows**: By explicit existing contract (`packages/library-page/test/item-link.test.ts` and `e2e/library-folders.test.mjs`), Ctrl/Cmd/Shift-click on cards/rows continues to perform multi-selection while middle-click and the `Open in new tab` menu item open new tabs, and `Shift+right-click` exposes the browser's native link context menu. Separating a smaller clickable title-only link surface inside cards/rows would require changing the existing card selection contract and E2E tests.
- **`FolderPath` root crumb (`Artifacts`)**: Remains a `<button>` as required by `packages/library-page/test/folder-path-links.test.ts`.
- **Pre-existing CDP race in `e2e/library-folders.test.mjs:1056`**: Left untouched; waiting for the target document commit (`until(...)`) before reading `location.href` (as line 1195 in the same file already does) would eliminate the `'about:blank'` race.
