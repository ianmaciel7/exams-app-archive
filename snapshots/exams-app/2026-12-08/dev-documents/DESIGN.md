---
name: Exams App
description: A source-faithful personal learning workspace.
colors:
  canvas: "#F7F7F7"
  surface: "#FDFDFD"
  hover: "#EEEEEE"
  selected: "#E2E2E2"
  ink: "#111111"
  muted: "#5F5F5F"
  line: "#EBEBEB"
  control-border: "#808080"
  accent: "#1D56E8"
  accent-hover: "#1747C2"
  on-accent: "#FFFFFF"
  accent-soft: "#EBF1FF"
  correct: "#1E7A3C"
  correct-soft: "#E8F6EC"
  on-correct: "#FFFFFF"
  incorrect: "#C0262B"
  incorrect-soft: "#FDEBEC"
  on-incorrect: "#FFFFFF"
  warning: "#8A5200"
  warning-soft: "#FEF1DF"
  backdrop: "#11111180"
  primary: "#070707"
  primary-hover: "#2E2E2E"
  on-primary: "#FFFFFF"
  brand-rule: "#1D56E8"
  tile-orange: "#FF7C17"
  tile-blue: "#2792FF"
  tile-green: "#13CA71"
  tile-pink: "#FF52A5"
  tile-purple: "#905CFF"
  tile-yellow: "#F19D3B"
  tile-ink: "#0A0A0A"
  tile-red: "#FF3548"
  tile-teal: "#0BAC9F"
  swatch-brown: "#8F643A"
  swatch-gray: "#777777"
typography:
  exam-title:
    fontFamily: "'IBM Plex Sans', -apple-system, BlinkMacSystemFont, system-ui, sans-serif"
    fontSize: "26px"
    fontWeight: 600
    lineHeight: "32px"
  exam-title-narrow:
    fontFamily: "'IBM Plex Sans', -apple-system, BlinkMacSystemFont, system-ui, sans-serif"
    fontSize: "23px"
    fontWeight: 600
    lineHeight: "28px"
  question-title:
    fontFamily: "'IBM Plex Sans', -apple-system, BlinkMacSystemFont, system-ui, sans-serif"
    fontSize: "20px"
    fontWeight: 600
    lineHeight: "28px"
  question-title-narrow:
    fontFamily: "'IBM Plex Sans', -apple-system, BlinkMacSystemFont, system-ui, sans-serif"
    fontSize: "18px"
    fontWeight: 600
    lineHeight: "26px"
  brand:
    fontFamily: "'IBM Plex Sans', -apple-system, BlinkMacSystemFont, system-ui, sans-serif"
    fontSize: "16px"
    fontWeight: 600
    lineHeight: "24px"
  statement:
    fontFamily: "'IBM Plex Sans', -apple-system, BlinkMacSystemFont, system-ui, sans-serif"
    fontSize: "16px"
    fontWeight: 400
    lineHeight: "27px"
  statement-narrow:
    fontFamily: "'IBM Plex Sans', -apple-system, BlinkMacSystemFont, system-ui, sans-serif"
    fontSize: "15px"
    fontWeight: 400
    lineHeight: "24px"
  option:
    fontFamily: "'IBM Plex Sans', -apple-system, BlinkMacSystemFont, system-ui, sans-serif"
    fontSize: "15px"
    fontWeight: 400
    lineHeight: "24px"
  option-narrow:
    fontFamily: "'IBM Plex Sans', -apple-system, BlinkMacSystemFont, system-ui, sans-serif"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: "22px"
  body:
    fontFamily: "'IBM Plex Sans', -apple-system, BlinkMacSystemFont, system-ui, sans-serif"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: "22px"
  nav-title:
    fontFamily: "'IBM Plex Sans', -apple-system, BlinkMacSystemFont, system-ui, sans-serif"
    fontSize: "14px"
    fontWeight: 500
    lineHeight: "20px"
  small:
    fontFamily: "'IBM Plex Sans', -apple-system, BlinkMacSystemFont, system-ui, sans-serif"
    fontSize: "13px"
    fontWeight: 400
    lineHeight: "20px"
  meta:
    fontFamily: "'IBM Plex Sans', -apple-system, BlinkMacSystemFont, system-ui, sans-serif"
    fontSize: "12px"
    fontWeight: 400
    lineHeight: "18px"
  nav-meta:
    fontFamily: "'IBM Plex Sans', -apple-system, BlinkMacSystemFont, system-ui, sans-serif"
    fontSize: "12px"
    fontWeight: 400
    lineHeight: "16px"
  identifier:
    fontFamily: "'JetBrains Mono', ui-monospace, SFMono-Regular, Consolas, monospace"
    fontSize: "12px"
    fontWeight: 400
    lineHeight: "18px"
  code:
    fontFamily: "'JetBrains Mono', ui-monospace, SFMono-Regular, Consolas, monospace"
    fontSize: "13px"
    fontWeight: 400
    lineHeight: "21px"
rounded:
  radius-control: "10px"
  radius-monogram: "11px"
  radius-surface-narrow: "14px"
  radius-surface: "18px"
  radius-pill: "999px"
spacing:
  space-2: "2px"
  space-4: "4px"
  space-6: "6px"
  space-8: "8px"
  space-10: "10px"
  space-12: "12px"
  space-16: "16px"
  space-20: "20px"
  space-24: "24px"
  space-28: "28px"
  space-40: "40px"
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.radius-control}"
    height: "40px"
    padding: "8px 16px"
  button-primary-hover:
    backgroundColor: "{colors.primary-hover}"
  exam-navigation-selected:
    backgroundColor: "{colors.selected}"
    textColor: "{colors.ink}"
    rounded: "{rounded.radius-control}"
  answer-option-draft:
    backgroundColor: "{colors.accent-soft}"
    textColor: "{colors.ink}"
    rounded: "{rounded.radius-surface-narrow}"
  answer-option-correct:
    backgroundColor: "{colors.correct-soft}"
    textColor: "{colors.correct}"
  answer-option-incorrect:
    backgroundColor: "{colors.incorrect-soft}"
    textColor: "{colors.incorrect}"
  pagination-button:
    rounded: "{rounded.radius-pill}"
    height: "40px"
    width: "40px"
---

# Design System: Exams App

## Overview

**Creative North Star: "The Quiet Exam Desk"**

A focused reading and operating environment: neutral surfaces recede, question content leads, and controls become visible when useful. Preserve the existing product identity and source fidelity while removing unexplained differences in composition, geometry and interaction. This is a reviewable documentation snapshot, not owner approval of a new visual world.

**Key Characteristics:**
- Continuous reading stream, not individual decorative question cards.
- Restrained neutral surfaces with semantic color and compact identity accents.
- Precise alignment, proportional shape and state-driven motion.

Source: `artifacts/v0.1.0/08-design-system/project/tokens.json` at `fccbaa4406a689562bf301ada42446bdf41f2aa4`. Frontmatter is an extracted **light-mode snapshot of the incumbent draft** for DESIGN.md-aware consumers. Dark values and additional tokens remain in the canonical JSON. Never edit the snapshot instead of the canonical token source. Brand and design approval remain pending (#300/#308/#309). Proposed composition changes below are not current token values.

## Colors

Primary: neutral ink-like action fill with on-primary contrast. Accent: draft selection, links and focus. Neutral: canvas, surface, hover, selected, ink, muted and line. Semantic result colors are correct/incorrect/warning; identity tiles are separate from correctness. The decorative line token is not a control boundary.

**The Semantic Color Rule.** Use color for identity, interaction and verified feedback; never rely on color alone.

## Typography

IBM Plex Sans for reading and interface; JetBrains Mono for identifiers and source code. Preserve the incumbent type roles from the frontmatter. Validate Portuguese accents, similar glyphs, line wrapping and long alternatives; final type approval is pending.

**The Reading First Rule.** Use the existing sans roles for source text and UI; mono is for stable IDs and code.

## Layout

Current token baseline: sidebar 280px, topbar 60px, page-max 1056px, logical inset clamp(16px, 4cqi, 48px); statement 74ch and options 82ch. Docked sidebar at viewport >=1024px, overlay below; narrow reading container below 560px. Closed track is zero per current Define, superseding older rail references. The approved consolidated page reference was start-aligned; current CSS and captures may drift. Preserve the approved baseline until a reviewed change is recorded.

The page architecture is AppShell > Sidebar + Workspace > TopBar + ScrollArea > ReadingContainer > PageHeader + QuestionList + Pagination. A Question contains Header, Metadata, Statement, AnswerOptions, Actions, Feedback and Source. TopBar stays outside the scroll owner. Wide code/tables can scroll locally. Use native CSS grid/flex, logical spacing, minmax(0,1fr) and container-aware reflow; do not add a full application shell.

**Proposed evaluation (not approval):** compare 256px sidebar, 56px topbar and a contained 720-800px reading column against incumbent measurements. Compare centered pagination with the approved start-aligned reference; document the owner decision before replacing it. Eliminate scroll-edge clipping and disconnected question actions. Reserve the contextual scissors rail without shifting content. See milestone #1 follow-up issues and #279.

**The Single Reading Axis Rule.** Align exam heading, question content, actions and source to one coherent reading measure; pagination belongs to the list, not an individual question.

References: [Material canonical layouts](https://developer.android.com/develop/adaptive-apps/guides/canonical-layouts), [Google layout basics](https://developer.android.com/design/ui/mobile/guides/layout-and-content/layout-basics), [Apple Split Views](https://developer.apple.com/design/human-interface-guidelines/split-views), [Fluent layout](https://fluent2.microsoft.design/layout), [Primer PageLayout](https://primer.style/product/components/page-layout/), [Atlassian grid](https://atlassian.design/foundations/grid), [Carbon grid](https://www.carbondesignsystem.com/building-blocks/foundations/2x-grid/guidelines).

## Elevation & Depth

**The Flat By Default Rule.** Use tonal separation at rest and shadows only for actual overlay elevation.

The incumbent vocabulary has no shadow on rest surfaces; drawer and tooltip have theme-specific shadows. See canonical JSON and sidecar. Keep focus rings distinct from decorative shadows; avoid double-framing the reading area.

## Shapes

**The Proportional Shape Rule.** Control and surface radii must express scale and function; full capsules are not a default for long answer rows.

Current radii are documented in the frontmatter; verify smaller, consistent control radii and less filled answer-row geometry as proposed changes, not new tokens. Review nested surfaces, monograms, buttons and pagination together.

## Components

- Sidebar and toggle: exam title, role and count; selected, hover, pressed, keyboard focus and long text; one trigger per open/closed state, explicit drawer dismissal. Tooltip and accessible name are localized. [shadcn Sidebar](https://ui.shadcn.com/docs/components/sidebar).
- Breadcrumb: contextual Provas / Concurso / Ano / Cargo; not a link unless a real authorized destination exists (FR-02).
- AnswerOption: native radio semantics, contextual scissors, selected/disabled/eliminated/graded/ungraded states, no layout shift. Compare neutral rest rows to the current filled/capsule appearance in matched evidence. [Radio Group](https://ui.shadcn.com/docs/components/radio-group), [WAI APG](https://www.w3.org/WAI/ARIA/apg/patterns/radio/).
- Primary action: one explicit Answer button, retry after submission, no premature grading. Keep source and feedback within the question group.
- Pagination: reuse #296 family; first/middle/last/one/empty cases, current page and disabled boundaries, noninteractive ellipsis and accessible range. No second pagination algorithm. [USWDS](https://designsystem.digital.gov/components/pagination/), [GOV.UK](https://design-system.service.gov.uk/components/pagination/), [shadcn](https://ui.shadcn.com/docs/components/pagination).
- Scroll to top: coordinate with #317, no duplicate controls.
- Motion: follow [MOTION.md](MOTION.md) for the baseline, functional and expressive motion policy, state contracts, accessibility and validation. Numeric motion tokens remain in the canonical Design System JSON.
- Contracts & references: see [component-contracts.md](artifacts/v0.1.0/08-design-system/component-contracts.md) (#328, draft pending owner review) for the 12 release-critical component anatomy contracts, state matrices, reference mappings, and observed anti-patterns.

**The Explicit Answer Rule.** Draft selection must not reveal the key; submission and retry remain separate, predictable operations.

## Do's and Don'ts

### Do
- Do use canonical semantic tokens and regenerate derived artifacts.
- Do compare matched light/dark, desktop/mobile, keyboard/touch and reduced-motion evidence.
- Do preserve existing functional and approved visual decisions until reviewed changes supersede them.
- Do use component families and contextual source links; retain readable original content.

### Don't
- Don't add unrelated features, frameworks or visual dependencies to the native Page.
- Don't copy proprietary assets or treat external system measurements as Exams requirements.
- Don't introduce fake breadcrumb destinations, decorative nested cards or uncontrolled overrides.
- Don't claim design approval, full accessibility or successful validation without evidence.

### Agent execution contract

Read AGENTS.md, PRODUCT.md, this document, the assigned issue and only linked relevant requirements/components. For motion or interaction tasks, also read [MOTION.md](MOTION.md). For visual tasks read the canonical tokens and current render before historical evidence. Keep source-of-truth precedence and approval gates; never scan thousands of unrelated images or rebuild an existing family just to understand it. Use the existing Open Artifact and token generation workflow, no new framework. Establish before evidence, make one bounded correction batch, confirm once; inspect 320/390/768/1280/1920 and 960x432, light/dark, keyboard/touch/zoom/forced colors/reduced motion as applicable. Run only verified commands from the repository; report failures and untested cases. Link evidence and PR; verify dev at start/end. See #311 for cross-surface validation.
