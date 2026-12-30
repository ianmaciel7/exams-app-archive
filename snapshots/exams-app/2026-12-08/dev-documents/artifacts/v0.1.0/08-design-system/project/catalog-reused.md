# Catalog: reused domain components

DS03 notes for reference names served by an existing component, kept here so that component's files stay unchanged. Draft, not approved.

## ui.sidebar (existing component Sidebar)

Reference: https://ui.shadcn.com/docs/components/base/sidebar (2026-12-07). Preview: components/Sidebar/preview.html (updated with Logo Hover Toggle).

### Responsibility

Provide persistent or collapsible navigation and contextual tools.

### Anatomy

Header (static Exams logo + wordmark and dedicated right-aligned close button), section label, exam list.

### Variants

Docked; closed (zero track, logo hover toggle at topbar start); drawer below 1024px (see Drawer). No icon rail by owner decision.

### Sizes

--sidebar-width 280px, closed 0.

### States

Expanded, Expanded + Hover (visible right close button highlighted + Close sidebar tooltip), Collapsed, Collapsed + Hover (PanelLeft + Open sidebar tooltip), drawer. Item states are documented in ExamNavigationItem. loading/error: not applicable to the preloaded list.

### Tokens and themes

--canvas, --selected, --hover, --ink, --sidebar-width; light and dark in the existing preview.

### Accessibility

State-specific toggle button with aria-label, aria-expanded, and aria-controls; aria-current on the selected exam.

### Keyboard and touch

Toggle and items are buttons; focus-visible, Enter and Space supported; 44px toggle on touch without relying on hover.

### Responsive

Docked from 1024px, drawer below.

### Motion and reduced motion

--motion-hover (120ms) opacity cross-fade between logo and PanelLeft; --motion-pressed (80ms) pressed feedback; --motion-expand / --motion-collapse for shell. Reduced motion removes transitions.

### Usage

Exam navigation only in v0.1.0; contextual tools are not in scope.

### Acceptance criteria

One visible control per state (right close button when expanded, logo hover open button when collapsed); anchored tooltips; zero layout shift; closed leaves no track or rail; selection preserved.
