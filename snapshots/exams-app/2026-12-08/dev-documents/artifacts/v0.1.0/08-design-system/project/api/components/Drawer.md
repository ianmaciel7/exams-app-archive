# Drawer

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


The sidebar below a 1024px viewport.

- Width `min(280px, 85%)`, backdrop, `shadow-drawer`; open by default.
- Closes only by its toggle, backdrop or Escape. Choosing an exam does **not** close it (owner decision and BR-08; this replaces the older milestone line).
- While open the workspace is `inert` and focus stays inside; after closing, focus goes to the reopen button.
- Same Sidebar content and ExamNavigationItem: no second component.
- Preview is static; Escape, focus trap and 220/200ms transitions are prototype work.

Preview: `components/Drawer/preview.html`.
