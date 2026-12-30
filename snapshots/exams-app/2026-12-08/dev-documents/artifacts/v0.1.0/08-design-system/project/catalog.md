# Component catalog (DS01-DS06, draft)

**Draft, not approved.** Names and responsibilities come from #174 and the official shadcn/ui pages as a reference only. No library, framework, style or API is chosen. Demos use synthetic Portuguese content; AI patterns are local fixtures with no AI. The catalog does not expand v0.1.0 scope.

## Component boundaries

| Family | Owns | Dependencies |
| --- | --- | --- |
| UI | General-purpose controls, overlays, typography, charts and layout. | Tokens and other UI primitives. Accepts content and callbacks from consumers. |
| AI Elements | Assistant messages, prompts, citations and tool activity. | Composes UI. The gallery uses synthetic fixtures. |
| Domain | Reading, answering, correction and exam navigation in the Learning Workspace. | Composes UI and owns exam states and rules. |

UI stays independent of AI Elements and Domain. AI Elements stays independent of exam-specific components. Domain owns the meaning of annulled items, unavailable keys and unsupported formats. AI Elements are reference material for future work under the [v0.1.0 scope](https://github.com/ianmaciel7/exams-app/milestone/1).

The official examples are compiled by the isolated `08-design-system/shadcn` preview project into `components/shared/shadcn-preview.css` and `components/shared/shadcn-preview.js` (demo only). Traceable manifest: `catalog/catalog-manifest.json`.

## UI

### Catalog · UI · Actions

- Button: `ui.button`
- ButtonGroup: `ui.button-group`
- Toggle: `ui.toggle`
- ToggleGroup: `ui.toggle-group`

### Catalog · UI · Forms

- Label: `ui.label`
- Field: `ui.field`, `add.form`
- Input: `ui.input`
- InputGroup: `ui.input-group`
- InputOtp: `ui.input-otp`
- Textarea: `ui.textarea`
- Checkbox: `ui.checkbox`
- RadioGroup: `ui.radio-group`
- Switch: `ui.switch`
- Slider: `ui.slider`
- Select: `ui.select`
- NativeSelect: `ui.native-select`
- Combobox: `ui.combobox`
- Calendar: `ui.calendar`
- Questionnaire: `ui.questionnaire`

### Catalog · Compositions

- DatePicker: `comp.date-picker`
- DataTable: `comp.data-table`
- Typography: `comp.typography`, `pattern.typeset`

### Catalog · UI · Feedback

- Alert: `ui.alert`
- Empty: `ui.empty`
- Progress: `ui.progress`
- Spinner: `ui.spinner`
- Skeleton: `ui.skeleton`, `pattern.shimmer`
- Toast: `ui.toast`
- Sonner: `ui.sonner`

### Catalog · UI · Display

- Badge: `ui.badge`
- Avatar: `ui.avatar`
- Card: `ui.card`
- Item: `ui.item`
- Kbd: `ui.kbd`
- Separator: `ui.separator`
- AspectRatio: `ui.aspect-ratio`
- Attachment: `ui.attachment`
- Marker: `ui.marker`

### Catalog · UI · Disclosure

- Accordion: `ui.accordion`
- Collapsible: `ui.collapsible`

### Catalog · UI · Navigation

- Tabs: `ui.tabs`
- NavigationMenu: `ui.navigation-menu`
- BreadcrumbLinks: `ui.breadcrumb`
- Pagination: `ui.pagination`

### Catalog · UI · Overlays

- Dialog: `ui.dialog`
- AlertDialog: `ui.alert-dialog`
- Sheet: `ui.sheet`
- Popover: `ui.popover`
- Tooltip: `ui.tooltip`
- HoverCard: `ui.hover-card`
- DrawerPanel: `ui.drawer`

### Catalog · UI · Menus

- DropdownMenu: `ui.dropdown-menu`
- ContextMenu: `ui.context-menu`
- Menubar: `ui.menubar`
- Command: `ui.command`

### Catalog · UI · Layout

- ScrollArea: `ui.scroll-area`, `pattern.scroll-fade`
- Resizable: `ui.resizable`
- Carousel: `ui.carousel`
- Direction: `ui.direction`
- UISidebar: `ui.sidebar`

### Catalog · UI · Data

- Table: `ui.table`
- CodeBlock: `ui.code-block`
- Trace: `ui.trace`

### Catalog · Charts

- Chart: `ui.chart`, `chart.area`, `chart.bar`, `chart.line`, `chart.pie`, `chart.radar`, `chart.radial`, `chart.tooltip`

### Catalog · UI · Conversation

- Bubble: `ui.bubble`
- Message: `ui.message`
- MessageScroller: `ui.message-scroller`

## AI Elements

- AIMessage: `ai.message` (separate from the generic UI Message).

- Chat: `ai.chat`
- ChainOfThought: `ai.chain-of-thought`
- Reasoning: `ai.reasoning`
- Checkpoint: `ai.checkpoint`
- Confirmation: `ai.confirmation`
- Context: `ai.context`
- FileTree: `ai.file-tree`
- InlineCitation: `ai.inline-citation`
- Sources: `ai.sources`
- ModelSelector: `ai.model-selector`
- Plan: `ai.plan`
- PromptInput: `ai.prompt-input`
- Queue: `ai.queue`
- StackTrace: `ai.stack-trace`
- Subagent: `ai.subagent`
- Suggestion: `ai.suggestion`
- Task: `ai.task`
- Terminal: `ai.terminal`
- TestResults: `ai.test-results`
- Tool: `ai.tool`

## Domain

| Native gallery group | Components |
| --- | --- |
| Shell | Sidebar, Drawer |
| Navigation | ExamNavigationItem, SidebarToggle, Breadcrumb, Pagination |
| Reading | PageLayout, ExamHeader, Question |
| Answering | AnswerOption, QuestionActions |
| Feedback | FeedbackStatus, Solution, SystemState |

Shared icons are in the Foundations group.

## Aliases and mappings

- `ui.sonner` -> Sonner (separate notification provider).
- `ui.message` -> Message; `ai.message` -> AIMessage.
- `add.form` -> Field (registry-only item).
- `ui.sidebar` -> UISidebar; Sidebar remains the exam-specific composition.
- `ui.breadcrumb`, `ui.drawer` and `ui.pagination` use the generic BreadcrumbLinks, DrawerPanel and Pagination specimens. Breadcrumb, Drawer and Pagination document their exam-specific composition.
- `pattern.shimmer` -> Skeleton; `pattern.scroll-fade` -> ScrollArea; `pattern.typeset` -> Typography; `chart.*` -> Chart.
- Semantic token aliases added: none. Existing tokens are used as they are.

## Sources reconciled 2026-12-07

| Source | Result |
| --- | --- |
| https://ui.shadcn.com/docs/components | 66 names: 63 of the 64 baseline UI names plus data-table, date-picker, typography; sonner is not listed |
| https://ui.shadcn.com/r/styles/base-nova/registry.json | registry:ui includes sonner and form; form is not in the baseline |
| https://ui.shadcn.com/docs/ai-elements | 21 patterns, same names as the baseline |
| https://ui.shadcn.com/docs/changelog | latest entry October 2026 (Trace, Code Block, AI Elements) |
| https://ui.shadcn.com/charts | area, bar, line, pie, radar, radial, tooltips |
| https://ui.shadcn.com/docs/typeset, /docs/utils/scroll-fade, /docs/utils/shimmer | conceptual patterns; the two utility pages were checked for existence only |

No version identifier or snapshot hash is published on these pages; the date is the snapshot.
