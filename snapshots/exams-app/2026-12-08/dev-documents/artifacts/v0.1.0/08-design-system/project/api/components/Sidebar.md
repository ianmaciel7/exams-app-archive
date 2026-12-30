# Sidebar

Canonical runtime component: `components/Sidebar/sidebar.js` (`window.ExamsSidebar.create(root, opts)`) and `components/Sidebar/sidebar.css`, synchronized byte-for-byte with `artifacts/v0.1.0/11-interactive-prototype/`.

## Contract (Sidebar 1.2.0 — #360 / #361)

- **Default desktop mode (>= 1024px):** Docked at `264px`, resizable `200px–360px` via accessible `.sb-resize` separator (pointer drag, keyboard `ArrowLeft`/`ArrowRight`/`Home`/`End`/`0`, double-click reset, `Escape` cancel).
- **Collapsed desktop mode:** Defaults to `56px` icon rail (`variant: 'rail'`) with logo-hover-to-panel-open toggle and temporary hover/focus peek overlay. Historical `variant: 'zero-track'` (`0px` closed with topbar `.sb-opener`) is supported as an explicit variant in the Design System gallery.
- **Mobile mode (< 1024px):** Modal drawer (`min(width, 85vw)`), closed by default, opened via topbar `.sb-opener`, focus-trapped, dismissible via `Escape`/backdrop/navigation, restores focus to opener, 44px touch targets.
- **Navigation regions:** Brand header + single toggle; primary nav (`Início` in v0.1.0; future destinations fixture-only in gallery); collapsible `Fixados` shortcut group; collapsible `Provas` exam group with hover/focus-revealed `...` contextual menu; custom shortcut sections (`Adicionar seção`) with manual/alphabetical sort, drag-and-drop and keyboard reorder, and Undo toast; sticky footer with Profile menu (left) and dedicated Settings gear, Focus Mode, and Appearance (right) with adaptive `...` overflow.
- **Exclusions:** No `All Contests` or redundant `Questions` entry; no sidebar study timer; no decorative active rail; no new palette colors.
- **Persistence boundary:** Local UI preferences (`exams.ui.*` in `localStorage`) are strictly separate from domain exam data and responses.

Preview: `components/Sidebar/preview.html`.
Annotated spec: `../../sidebar-annotated-spec.html`.
