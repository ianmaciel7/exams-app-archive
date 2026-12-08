# Sidebar 1.2.0

Borderless adaptive navigation sidebar of the Exams Learning Workspace. Reconciles #354 (Sidebar 1.1.0), #360 (Learning Workspace foundation), #361 (complete Sidebar component family), and the 2026-12-08 owner refinements (Pinned/custom shortcut sections, dedicated Settings gear, Profile menu, Focus Mode, Appearance, no sidebar study timer). Annotated specification: [`../../../sidebar-annotated-spec.html`](../../../sidebar-annotated-spec.html).

Files: `sidebar.css` (styles and semantic token aliases), `sidebar.js` (`window.ExamsSidebar.create(root, options)`), `preview.html` (interactive gallery for active v0.1.0, zero-track variant, fixture-only future patterns, and static states). The interactive prototype copies `sidebar.css` and `sidebar.js` byte for byte; `tests/browser-verify.mjs` fails if they differ.

## Modes & Variant Reconciliation

| Mode | Width | Behavior |
| --- | --- | --- |
| Expanded (dock, >= 1024px) | 264px default (resizable 200–360px) | Brand left, single toggle right (`PanelLeftClose`), primary nav (`Início`), `Fixados`, `Provas`, custom shortcut sections + `Adicionar seção`, sticky footer (Profile left; Settings, Focus Mode, Appearance right). Accessible resize grip (pointer drag, keyboard `ArrowLeft`/`ArrowRight`, `Home`/`End`, `0`/double-click reset, `Escape` cancel). |
| Collapsed icon rail (dock, default variant) | 56px | Labels and shortcut sections hidden; primary icon + exam avatars centered on the shared axis; footer utilities stack vertically; logo-to-panel-open hover/focus toggle; hover/focus temporary peek overlay stays open while a menu/layer is open and dismisses cleanly on leave/`Escape`. |
| Zero-track closed (optional `variant: 'zero-track'`) | 0px | Historical Define 0.3 variant demonstrated in the Design System gallery; topbar `.sb-opener` restores the sidebar. The approved v0.1.0 default is the 56px `rail` variant. |
| Drawer (< 1024px) | min(width, 85vw) | Closed by default; topbar `.sb-opener` opens modal overlay (`role="dialog" aria-modal="true"`, inert workspace, focus trap, `Escape`/backdrop close, `closeOnNavigation`, focus restoration, 44px touch targets, safe-area insets). |
| Focus mode | hidden | Sidebar and topbar hidden, single visible `Sair do modo foco` control (`.sb-focus-exit`), `Escape` exits after dismissing overlays and restores previous sidebar state and focus. |

## Rendered Controls: Active v0.1.0 vs Fixture-Only

- **Active in v0.1.0 integrated Page:** Brand (personal workspace identity), single sidebar toggle, `Início` (Home), `Fixados` (collapsible pinned shortcuts with `+` picker, Manual/Alfabética sort, deduplication, unavailable target handling), `Provas` (collapsible read-only exam list with hover/focus-revealed `...` contextual menu and right-click menu), custom shortcut sections (`Adicionar seção`, rename, collapse, reorder, remove with Undo toast, drag-and-drop + keyboard move alternatives), Profile avatar/menu (`Perfil`, `Atalhos de teclado`, `Ajuda e sobre`, capability-gated `Tela cheia`), dedicated **Settings gear** (`Configurações`), **Focus Mode**, **Appearance** (`Claro`/`Escuro`/`Sistema`), and adaptive overflow menu (`Mais ações`).
- **Fixture-only in Design System gallery (absent as dead controls in v0.1.0):** Workspace switcher (v3.0.0), `Pesquisar` (v0.2.0), `Simulados` (v0.4.0), `Agendado` (v0.5.0), `Desempenho` (v0.6.0), Object Types / Object Studio / Library / Trash / Graph / AI adapters (v3.0.0+).
- **Explicitly excluded:** No `All Contests` or redundant `Questions` entry; no sidebar study timer (removed by owner direction; assessment timer belongs to v0.4.0).

## API

```js
const sb = ExamsSidebar.create(asideElement, {
  workspace,                     // element made inert while drawer is open
  variant: 'rail',               // 'rail' (56px default) | 'zero-track'
  resizable: true,               // 200-360px drag + keyboard resize grip
  peek: true,                    // hover/focus temporary peek when collapsed in rail mode
  enableShortcuts: true,         // Fixados + custom shortcut sections + row menus
  showProfile: true,             // footer profile avatar + menu
  showSettings: true,            // dedicated footer Settings gear
  primaryItems: [{ id: 'home', label: 'Início', icon: 'home', href: '#home' }],
  lowerItems: [],                // fixture-only in gallery
  workspaceSwitcher: null,       // fixture-only in gallery
  onSelectHome(), onSelectExam(id), onOpenInNewTab(refId), onCopyLink(href, label),
  onOpenSettings(), onOpenProfile(), onOpenShortcuts(), onOpenHelp(), onToggleFullscreen(),
  onRetry(), onAppearance(value), onFocusMode(active), onLayout({ mode, expanded, width }),
  persist: true,                 // localStorage keys exams.ui.sidebar|sidebarWidth|group|appearance|shortcuts|pinnedOpen|pinnedSort
  drawerQuery: '(max-width: 1023px)',
});
```

## Tokens & Accessibility

No new palette. Semantic aliases scoped to `.sb` derive exclusively from canonical Design System tokens (`--canvas`, `--surface`, `--ink`, `--muted`, `--hover`, `--selected`, `--accent`, `--primary`, `--on-primary`, `--line`, `--control-border`, `--backdrop`, `--incorrect`, `--tile-*`, `--brand-rule`). Selected items use the neutral selected background and weight 500 with `aria-current="page"` and forced-colors outline; no decorative active bar. Reduced motion (`prefers-reduced-motion: reduce`) disables all transitions and animations.
