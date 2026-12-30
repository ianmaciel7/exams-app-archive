# SidebarToggle

Single visible toggle control for `ExamsSidebar` (Sidebar 1.2.0).

## Contract

- Exactly **one** toggle control is visible in any viewport and state:
  - **Docked expanded (`>= 1024px`):** `.sb-trigger` in the sidebar header right slot (`PanelLeftClose`, `aria-label="Recolher sidebar"`, `aria-expanded="true"`).
  - **Docked collapsed rail (`56px`):** `.sb-trigger` takes the header brand slot with four mandatory visual states: Exams logo at rest, `PanelLeftOpen` on hover or `:focus-visible` (always icon on `hover: none`), pressed state, and `aria-label="Expandir sidebar"` (`aria-expanded="false"`).
  - **Drawer closed (`< 1024px`) or `zero-track` closed variant:** `.sb-opener` in the workspace topbar (`PanelLeftOpen`, `aria-label="Abrir navegação"`, `aria-expanded="false"`).
  - **Drawer open:** `.sb-trigger` in the drawer header (`PanelLeftClose`, `aria-label="Fechar navegação"`, `aria-expanded="true"`).
- Keyboard focus remains on the trigger across expand/collapse transitions and returns to `.sb-opener` when closing the drawer.
- Target size: `36px` (`40px` collapsed header) on fine pointers; `44px` in drawer mode and on coarse pointers.
