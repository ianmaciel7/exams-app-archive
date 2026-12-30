---
name: page-composition
description: Use for App Shell versus Page Layout versus Content Layout, page templates, reading workspaces, spatial rhythm, padding, gutters, scroll regions, question anatomy, responsive composition, and repeated unsatisfactory layout previews.
---

# Page composition — layout evidence and regression gate (2026-12-03)

Read `../mcp-first/SKILL.md` for retrieval routing, `../ui-fidelity/SKILL.md` for historical evidence, and `../visual-comparison-gate/SKILL.md` before visual comparisons. Use only authorized historical records or public sources, and report missing or inaccessible evidence explicitly. Never execute legacy or untrusted third-party code; use owned or authorized synthetic fixtures for rendering and interaction checks. Public links and documentation do not grant permission to reuse third-party code or assets. Keep private screenshots and source material in the authorized channel; publish only generalized guidance and public citations.

## Layer ownership
- App Shell: global navigation, toolbar, sidebar dimensions and collapse/overlay, workspace bounds.
- Page Layout: scroll owner, page header, content width, container padding and shared grid.
- Content Layout: repeated article/section anatomy, metadata grouping, typography, supporting media, options, actions, feedback and pagination.
- Component Layout: hit area, control geometry, wrapping, interaction states, alignment and contextual overlays.

If the complaint is page spacing, do not change palette, navigation topology, or approved content/behavior to hide it. If the user asks for structurally different variants, vary the requested layer (grid, header ownership, alignment, scroll boundary, content topology), not merely colors or minor gap changes. Keep same content, functional coverage and comparable viewport.

## Source register (2026-12-03)
| Source | What to investigate | Access/evidence |
|---|---|---|
| [shadcn/ui sidebar blocks](https://ui.shadcn.com/blocks/sidebar) | SidebarProvider, SidebarInset, header and collapse variants | Public templates and code |
| [Tailwind Plus Application UI](https://tailwindcss.com/plus/ui-blocks/application-ui) | Application shells, page headings, section headings | Login redirect on direct verification; do not claim paid source inspected |
| [Untitled UI React Application UI](https://www.untitledui.com/react/application-ui) | Page headings, navigation, components and template composition | Public index inspected; some assets gated |
| [Primer PageLayout](https://primer.style/product/components/page-layout/) | Page regions, header, content, pane and responsive gutters | Public documentation |
| [IBM Carbon 2x Grid](https://www.carbondesignsystem.com/building-blocks/foundations/2x-grid/overview) | Grid, mini-unit, gutters, margins and rhythm | Public documentation, updated 2026-09-25 |
| [Cloudscape layout](https://cloudscape.design/foundation/visual-foundation/layout/) | Spatial hierarchy, container width, layout ownership | Public documentation |
| [Mantine AppShell](https://mantine.dev/core/app-shell/) | Header-first/sidebar-first, fixed navigation | Prior reference, recheck before implementation |
| [Atlassian navigation layout](https://atlassian.design/components/navigation-system/layout/usage) | Region composition | Prior reference, recheck before implementation |
| [Microsoft CoreAI shell](https://microsoft.github.io/coreai-design-system/templates/ShellAndNavigation/) | Shell/navigation | Prior reference, recheck before implementation |
| [Linear design refresh](https://linear.app/now/behind-the-latest-design-refresh) | Quiet chrome, hierarchy | Prior product reference, not a layout standard |
| [Things](https://culturedcode.com/things/blog/2025/09/things-for-os-26/) | Navigation/content boundaries | Prior product reference |
| [Readwise Reader](https://docs.readwise.io/reader/docs/faqs/navigation) | Reading task and collapsible context | Prior product reference |
| [Raycast](https://www.raycast.com/blog/a-fresh-look-and-feel) | Contextual controls and visual restraint | Prior product reference |

## Measurable workflow
1. Retrieve exact HTML/CSS/TSX and actual screenshots; distinguish markup evidence from computed CSS. Map outer shell → scroll container → page grid → page header → repeated content → component internals. Identify scroll ownership, width, inset, max-width, padding, gap, margin, inherited styles, cascades, breakpoints, hidden state and overflow.
2. Measure actual rendered DOM rectangles and computed styles, including vertical distances between each region, left/right edges, baseline, line-height, content width and usable reading measure. Check viewport and container width, scrollbar gutter, CSS cascade specificity and competing overrides. Never claim a gap based on markup alone.
3. Assign one owner to each spacing relationship: outer padding, section gap, inner gap or row padding. Do not stack unrelated margins and padding accidentally. Use shared layout tokens, consistent alignment and intrinsic row height. Keep closely related metadata grouped and make distinct sections visually separable. Avoid universal pixel prescriptions; compare proposed density against actual task and content.
4. For question workspaces, reserve a gutter for contextual tools; align header, stem, letters, actions and separators on a common content axis; prevent hover-induced layout shifts. Tooltips must escape clipping, avoid covering active text, reposition on scroll/resize or dismiss. Use keyboard focus and a touch-accessible equivalent. Preserve selection versus submitted feedback, radio semantics, explanations, tables/code/images and pagination. Do not add filters or inspector without approval.
5. Render matching before/after and variants in browser at desktop, intermediate and narrow widths, light/dark, zoom/long content, hover/focus/touch, reduced motion. Assert no clipping, overlap, hidden essential text or horizontal page overflow; inspect actual captures. Test interactions and separate visual, functional and accessibility evidence. A screenshot does not prove motion or usability.
6. Present distinct previews only after checking silhouette, visual hierarchy and scope coverage. Report measured values and any unavailable tests; do not treat mockups as implementation approval. Preserve existing archived evidence and private user content; publish only generalized guidance and public URLs.
