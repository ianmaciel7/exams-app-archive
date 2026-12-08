# Exams v0.1.0 Design System

**Status: draft, not approved.** The visual direction used here, brand "Corte" (round 6, #375, decided by Claude), is **provisional**. The owner has **not approved any brand direction**, palette, typeface or symbol. Issue #174 is not satisfied by this draft.

Scope: only what v0.1.0 (Learning Workspace) needs to view, answer, correct and navigate questions. All content in previews is synthetic Portuguese; no real exam text or answer keys.

## Content fundamentals

- Interface copy is Portuguese, short and literal ("Responder", "Refazer", "Ver explicação"); sidebar toggle tooltips and accessible labels use "Open sidebar" / "Close sidebar".
- Natural capitalisation ("Analista de TI"); acronyms upper case.
- State what is known. Missing keys, annulled items and unsupported formats are named, never graded.
- Never invent counts, banca, classification or official commentary.

## Visual foundations

- Quiet navigation on `canvas`, reading on `surface`; `primary` (near black on light, near white on dark) is for the main action and current page; `accent` is for draft selection, links and focus, never for results. `tile-*` colors identify exams and never encode state.
- Results use `correct`, `incorrect` and `warning`, always with icon or shape and text. Correct and incorrect are similar in lightness: never rely on colour.
- `line` is decorative; control boundaries use `control-border`.
- IBM Plex Sans for interface and reading, IBM Plex Mono for IDs and code (SIL OFL 1.1, loaded from Google Fonts; system fallback offline).
- Radii 6 / 8 / 10 / 12. Flat: only drawer and tooltip cast shadows.
- Layout: sidebar 280px or 0, page up to 1056px start aligned, statement 74ch, options 82ch, drawer below 1024px viewport, narrow rules below a 560px reading container.

## Interaction and accessibility

- 2px `accent` focus ring, distinct from selection.
- Targets 36px (44px touch); option rows at least 44px; no hover-only essential action on touch.
- Native radios and buttons; accessible names, `aria-expanded`, `aria-pressed`, `aria-current`.
- Motion tokens are starting values; reduced motion removes transitions and animation.

## Iconography

Outline 24px grid, `currentColor`. Panel (left divider, no arrow), scissors, check, cross, chevrons and four status glyphs. See the Icons component.

## Using it

Load `tokens.css` and `components/bundle.css`, put `class="ds"` on the root and `data-theme="dark"` for dark. Domain components are markup and CSS contracts shown in each preview; the reference catalog uses a demo-only shared script. Neither implies a production framework choice.

## Component families

The [component catalog](catalog.md) separates UI primitives and compositions, AI Elements references, and Learning Workspace domain components. Native gallery groups keep their existing names. The release domain covers reading, answering, correction and exam navigation. AI Elements use synthetic fixtures for reference.

Catalog previews share the design-system tokens. The gallery has bounded automated evidence in the [catalog audit](../catalog-audit.md). Remaining acceptance is tracked in [#279](https://github.com/ianmaciel7/exams-app/issues/279).

## Visual review

- Compare three [logo studies](../../07-brand-exploration/logo-studies/README.md) at 16, 24, 32 and 40 px, in light and dark contexts and in the sidebar.
- Try the [Paper color proposal](palette-paper.md) with its opt-in stylesheet. Review action and focus, result states, and reading contrast in both themes.

## Interaction review

- Use the [Tooltip](api/components/Tooltip.md) contract for short supplementary hints. Give icon-only actions an accessible name and keep instructions, input errors and grade feedback visible. Use a popover for interactive content.
- The Sidebar, SidebarToggle and AnswerOption previews use a common icon hint with keyboard dismissal and viewport positioning. The hint repeats the button action visually; the button carries its own accessible name. Review chart labels separately and compare the rendered sidebar glyph and control placement with the owner decisions in [#174](https://github.com/ianmaciel7/exams-app/issues/174).
- Check actual narrow viewports, 200% zoom, keyboard and screen readers, touch targets, focus return, reduced motion, and computed contrast of the rendered states. Token contrast and scripted catalog coverage establish a baseline for these checks.

## Changes from previous version

None: first version; nothing earlier was approved or reused.

## Official reference examples

The isolated preview project imports the documented official examples. Each generic UI or AI card offers a selector, using the existing design tokens in both themes. UISidebar, AIMessage and Sonner are separate cards. See the [source manifest](../shadcn/src/official/manifest.json) and [smoke results](../shadcn/official-smoke-results.json). Initial render evidence is not full accessibility or production parity.

## Canonical color direction (#300)

Use tokens.json / tokens.css and the [token API](api/tokens.md) for the active Grok Bot-inspired color-only direction; prior palette studies are historical. Color roles, not a global replacement of hex values, determine usage. Do not use decorative entity fills as semantic feedback. Existing component geometry, font choices, motion and interaction contracts are unchanged.

Verification for #300: run `python artifacts/v0.1.0/08-design-system/tools/contrast.py` (116/116 token pairs) and `python artifacts/v0.1.0/08-design-system/tools/color-parity.py` (canonical JSON/CSS, mirrors, shadcn source and compiled preview, prototype theme declarations and brand specimens). The prototype state suite passed 20/20. Chromium browser run in synthetic mode passed 65/66; the only failure is the pre-existing scissors touch target (44px layout size scaled to an effective 40px). Three hard-coded color assertions were replaced with canonical role assertions, not disabled. See the new evidence at `../../11-interactive-prototype/evidence/color-alignment-20261207/`; older evidence is preserved. No real question material was used in captures. The registered motion film is not included in parity and requires native reconciliation. No production or full accessibility approval is implied.

### Color follow-up (#300)

The Motion Film's tracked native modules now map both four-color player palettes and additional surface, semantic and primary-button roles to the canonical tokens. The parity checker includes the film sources. Coarse-pointer scissors keep a stable 44px hit box; desktop hover/press and blade animation remain unchanged. Existing screenshots and prior 65/66 browser result are historical. Native playback and the post-fix browser suite must be confirmed separately; no claim of runtime verification is made here.

<!-- open-artifact:usage (generated, do not edit) -->
## Consuming this system (generated — do not edit)

Load the compiled tokens; every token is a CSS custom property and every text style a class:

```html
<link rel="stylesheet" href="tokens.css">
```

Themes: `light`, `dark`. The first applies by default; set `data-theme="<id>"` on any element to switch its subtree.

For example `var(--canvas)`, `var(--space-2)`, `var(--radius-control)`.

Text styles are classes: `<h1 class="exam-title">`.


## Index (generated — do not edit)

- `api/tokens.md` — Tokens
- `api/components/Accordion.md` — Accordion
- `api/components/AIMessage.md` — AIMessage
- `api/components/Alert.md` — Alert
- `api/components/AlertDialog.md` — AlertDialog
- `api/components/AnswerOption.md` — AnswerOption
- `api/components/AspectRatio.md` — AspectRatio
- `api/components/Attachment.md` — Attachment
- `api/components/Avatar.md` — Avatar
- `api/components/Badge.md` — Badge
- `api/components/Breadcrumb.md` — Breadcrumb
- `api/components/BreadcrumbLinks.md` — BreadcrumbLinks
- `api/components/Bubble.md` — Bubble
- `api/components/Button.md` — Button
- `api/components/ButtonGroup.md` — ButtonGroup
- `api/components/Calendar.md` — Calendar
- `api/components/Card.md` — Card
- `api/components/Carousel.md` — Carousel
- `api/components/ChainOfThought.md` — ChainOfThought
- `api/components/Chart.md` — Chart
- `api/components/Chat.md` — Chat
- `api/components/Checkbox.md` — Checkbox
- `api/components/Checkpoint.md` — Checkpoint
- `api/components/CodeBlock.md` — CodeBlock
- `api/components/Collapsible.md` — Collapsible
- `api/components/Combobox.md` — Combobox
- `api/components/Command.md` — Command
- `api/components/Confirmation.md` — Confirmation
- `api/components/Context.md` — Context
- `api/components/ContextMenu.md` — ContextMenu
- `api/components/DataTable.md` — DataTable
- `api/components/DatePicker.md` — DatePicker
- `api/components/Dialog.md` — Dialog
- `api/components/Direction.md` — Direction
- `api/components/Drawer.md` — Drawer
- `api/components/DrawerPanel.md` — DrawerPanel
- `api/components/DropdownMenu.md` — DropdownMenu
- `api/components/Empty.md` — Empty
- `api/components/ExamHeader.md` — ExamHeader
- `api/components/ExamNavigationItem.md` — ExamNavigationItem
- `api/components/FeedbackStatus.md` — FeedbackStatus
- `api/components/Field.md` — Field
- `api/components/FileTree.md` — FileTree
- `api/components/HoverCard.md` — HoverCard
- `api/components/Icons.md` — Icons
- `api/components/InlineCitation.md` — InlineCitation
- `api/components/Input.md` — Input
- `api/components/InputGroup.md` — InputGroup
- `api/components/InputOtp.md` — InputOtp
- `api/components/Item.md` — Item
- `api/components/Kbd.md` — Kbd
- `api/components/Label.md` — Label
- `api/components/Marker.md` — Marker
- `api/components/Menubar.md` — Menubar
- `api/components/Message.md` — Message
- `api/components/MessageScroller.md` — MessageScroller
- `api/components/ModelSelector.md` — ModelSelector
- `api/components/NativeSelect.md` — NativeSelect
- `api/components/NavigationMenu.md` — NavigationMenu
- `api/components/PageLayout.md` — PageLayout
- `api/components/Pagination.md` — Pagination
- `api/components/Plan.md` — Plan
- `api/components/Popover.md` — Popover
- `api/components/Progress.md` — Progress
- `api/components/PromptInput.md` — PromptInput
- `api/components/Question.md` — Question
- `api/components/QuestionActions.md` — QuestionActions
- `api/components/Questionnaire.md` — Questionnaire
- `api/components/Queue.md` — Queue
- `api/components/RadioGroup.md` — RadioGroup
- `api/components/Reasoning.md` — Reasoning
- `api/components/Resizable.md` — Resizable
- `api/components/ScrollArea.md` — ScrollArea
- `api/components/ScrollToTop.md` — ScrollToTop
- `api/components/Select.md` — Select
- `api/components/Separator.md` — Separator
- `api/components/Sheet.md` — Sheet
- `api/components/Sidebar.md` — Sidebar
- `api/components/SidebarToggle.md` — SidebarToggle
- `api/components/Skeleton.md` — Skeleton
- `api/components/Slider.md` — Slider
- `api/components/Solution.md` — Solution
- `api/components/Sonner.md` — Sonner
- `api/components/Sources.md` — Sources
- `api/components/Spinner.md` — Spinner
- `api/components/StackTrace.md` — StackTrace
- `api/components/Subagent.md` — Subagent
- `api/components/Suggestion.md` — Suggestion
- `api/components/Switch.md` — Switch
- `api/components/SystemState.md` — SystemState
- `api/components/Table.md` — Table
- `api/components/Tabs.md` — Tabs
- `api/components/Task.md` — Task
- `api/components/Terminal.md` — Terminal
- `api/components/TestResults.md` — TestResults
- `api/components/Textarea.md` — Textarea
- `api/components/Toast.md` — Toast
- `api/components/Toggle.md` — Toggle
- `api/components/ToggleGroup.md` — ToggleGroup
- `api/components/Tool.md` — Tool
- `api/components/Tooltip.md` — Tooltip
- `api/components/Trace.md` — Trace
- `api/components/Typography.md` — Typography
- `api/components/UISidebar.md` — UISidebar
- `api/assets.md` — Assets
- `api/assets/Logos.md` — Logos
- `api/assets/Icons.md` — Icons
- `api/README.md` — v0.1.0 Design System — agent reference
<!-- /open-artifact:usage -->
