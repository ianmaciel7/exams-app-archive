# Task views, filters and open components (2026-12-25)

Collected while prototyping a Tasks tab for Open Artifact. General knowledge, link-only: no vendor image is stored here
because redistribution rights are not established. Each item reports whether the original author saw a static help-article image or read text. Original pixels were not independently recovered in this review. Companion to [ClickUp inventory](clickup/README.md) and [ReUI catalog](reui-2026-12-18.md).

## ClickUp: what was observed

The original author reported static images embedded in official help articles (small, about 420 px wide), not an authenticated runtime. Hover and motion were not observed. Rows lacking an exact source locator remain unverified; they are candidates for follow-up, not reproduced evidence.

| Piece | Evidence | Observation |
| --- | --- | --- |
| Views bar | real screenshot | A row of tabs under the location header, each with icon and label (Board, Calendar, List, Gantt, Timeline), "+ View" last. Selected tab: darker text and a 2 px underline, no pill. Source: https://help.clickup.com/hc/en-us/articles/19063083658135-Intro-to-the-Views-Bar |
| Views bar order and menu | text only | Order is Overview, pinned, unpinned; overflow goes to a "more" menu; right click on a tab offers rename, pin, private, protect, duplicate, delete. Same source. |
| Toolbar under the views bar | real screenshot | Rounded chips with icon and label. Left: "Group: Status", "Subtasks: Collapse all", "Columns". Then "Filters", "Me mode", "Assignees", "Show closed". An active chip gets a tinted fill; the filter chip becomes "1 Filter", "3 Filters". Right: search, "Customize", a solid "New task" button. |
| Subtasks menu | real screenshot | Caption, then three choices (collapse all, expand all, as separate tasks) with a check on the current one and a hint line. |
| Filter panel | real screenshot | Card titled "Filters" with a close button. Each row: "Where", field select, operator select (is, is not, greater than, has), value select (searchable list), trash icon. From the second row "Where" becomes an AND/OR switch. "+ Add filter" under the rows; nested groups are indented. Footer: help link and a "Templates" button for saved filters. Source: https://help.clickup.com/hc/en-us/articles/6308875427223-Use-filters-to-search-tasks |
| List groups | real screenshot (partial) | Group header: caret, coloured status pill, count, "..." and "+". Text source adds "New" at the bottom of a group and collapse by caret (official help article "Customize List view" on help.clickup.com; exact address not recorded). |
| Board | real screenshot (layout only) | Column tinted by status colour; header is a status pill and a count with "..." and "+"; white cards with title and a row of small icons (assignee, date, flag, tag); "+ Add Task" at the bottom of each column. Collapsed column not seen. Source: https://help.clickup.com/hc/en-us/articles/6310080798615-Add-a-Board-view |
| Table | real screenshot (layout only) | Row numbers, Name, Assignee, Status pill, Due date, Priority flag, "+" as the last header to add a column; dense fixed-height rows. Cell editing and column pinning are text only. Source: https://help.clickup.com/hc/en-us/articles/6329890854935-Table-View-beta |
| Calendar view of a list | not seen | Only a marketing mock-up of the planner calendar was found (https://clickup.com/features/calendar-view): sidebar with task search and sections, week grid, current-time line. Month/week of a list's Calendar view still to be captured. |
| Two levels | real screenshot (partial) | "Everything" shows the same views bar and toolbar as a single list; a list shows its own name first; the board shot shows a "Space / List" breadcrumb. Sidebar tree not seen. |

Notes for touch: a static screenshot does not show hover. Long-press and context-menu behavior on iOS was not tested. Provide a visible "more" button as an independent access path; verify any long-press alternative on authorized devices.

## Linear: display options and delegation (text only)

Read through Context7 (`/websites/linear_app`). Views can group by status, assignee, project or priority, with
display properties chosen per view. An issue is delegated to an agent while a person stays the assignee:
https://linear.app/docs/agents-in-linear and https://linear.app/docs/assigning-issues.

## Open components that match each piece

The original author reported reading license files on 2026-12-25. This review has not authenticated the license/version combination; verify exact files and notices before any reuse. The table is link-only, not permission to copy.

| Piece | Open equivalent | Licence | Notes |
| --- | --- | --- | --- |
| Filter rows and active-filter chips | [bazzalabs/ui](https://github.com/bazzalabs/ui) `data-table-filter` | MIT | Active filter is one chip in four parts: subject, operator, value, remove. Has a mobile container with scroll. |
| Board, calendar, list | [shadcnblocks/kibo](https://github.com/shadcnblocks/kibo) `packages/kanban`, `calendar`, `list` | MIT | Kanban uses dnd-kit. |
| Board with keyboard moves, data table toolbar and filters | [sadmann7/diceui](https://github.com/sadmann7/diceui) | MIT | Has a kanban end-to-end test and data-table filter menus. |
| Issue row, grouped list | [ln-dev7/circle](https://github.com/ln-dev7/circle) | MIT | Open clone of Linear's interface. |
| Filters, Data Grid, Kanban, Calendar, Gantt | ReUI, see [reui-2026-12-18.md](reui-2026-12-18.md) | MIT for the free repository | Already catalogued here. |

Search note: shoogle.dev (a search engine over shadcn registries) returned mostly shadcnblocks blocks, part of which
are paid, when scraped; another session found Frimousse (emoji picker, MIT) through it. Check the licence at the
source for every result.

## Task tools for agents (MCP) compared

The historical matrix reflects the reported tool lists and documentation; “no” means not identified in that evidence, not proof of product-wide absence.

| Capability | ClickUp MCP | Linear | Backlog.md (MIT) | Open Artifact `ArtifactTasks` (draft, 2026-12-25) |
| --- | --- | --- | --- | --- |
| Create, read, update a task | yes | yes | yes | yes (start, read, edit) |
| Filter the list | yes (filter tasks) | yes | yes (`--ready` list) | not yet |
| Move or reassign | yes (move, merge) | delegate to an agent, person stays assignee | yes | take and release; pass to another agent not yet |
| Comments | yes | yes | ask and answer on a task | yes |
| Done criteria | checklists | sub-issues | acceptance criteria (`--ac`) | not yet (planned as subtasks) |
| Time tracking | yes | no | no | no |
| Human approval step | no | no | no | yes: a task waits for the owner to approve or check |

Sources: ClickUp MCP tool table at https://developer.clickup.com/docs/mcp-tools (Context7
`/llmstxt/developer_clickup_llms_txt`); Linear docs above; https://github.com/MrLesk/Backlog.md. The Linear and
Backlog.md columns were filled from documentation, not from running the tools.

## Proposed coordination pattern (not a verified product comparison)

An orchestration record can separate assigned work, blocked state, review readiness, completion and checklist steps. Distinguish the person who owns a task from the agent that currently executes it. This is a design hypothesis, not proof of Claude or Open Artifact behavior; private session observations are excluded.

## Circle running (seen 2026-12-26)

Original author's sources: live demo of `ln-dev7/circle`, https://circle.lndev.me, and its code. Text only, no image kept. The exact runtime revision and source commit were not recorded here; observations are historical, not revalidated.

- **Toolbar**: tabs "Active / Backlog / All issues" as pills on the left; on the right "Filter", a chart button, "Display" and "Agent".
- **Display** is one popover for everything about how the list looks: a "List | Board" segmented control, "Grouping" and "Sub-grouping" selects, "Ordering" select, a switch "Order completed by recency", a "Completed issues" select, switches "Show sub-issues" and "Show empty groups", and "Display properties" as chips that toggle (ID, Status, Assignee, Priority, Labels, Project, Due date, Created, Cycle). The chips apply to list rows and board cards alike. Code: `components/layout/headers/display-options.tsx`.
- **List row**, left to right: priority icon, id, status icon, bold title, then on the right label chips, project chip, cycle, due date, created date, assignee avatar. Group header: tinted with the status colour, icon, name, count, "+" at the right end. Code: `components/common/issues/issue-line.tsx`, `group-issues.tsx`.
- **Board card**: priority icon and id at the top left, status icon at the top right; title on two lines at most; label and project chips; created date at the bottom left, avatar at the bottom right. Columns are 348 px wide with the same tinted header and "+". Dragging uses react-dnd; a drop shows "Drop to update status". Code: `issue-grid.tsx`.
- **Filter**: a menu with a search box, then the fields (Status, Status type, Assignee, Priority, Labels, Project, Cycle), each opening its values. Circle does not write this itself: it uses bazza/ui's `data-table-filter` (`issue-filter-trigger.tsx`, `issue-filter-columns.tsx`), and the applied filters show as chips in a bar that appears only when there is one.
- **Reported historical use in Open Artifact (not revalidated)**: the prototype's "Exibir" panel, board card, column header and searchable filter menu follow these; the real Tasks tab has List, Board and Display. Rewritten without React-specific libraries or Tailwind; Circle is credited in the repository's NOTICE.

## Open clones of ClickUp and Linear (searched 2026-12-30)

Found with a GitHub repository search for "clickup clone" and "linear clone", sorted by stars. The licence was read in each repository's LICENSE file only where stated. Original author reported code read, not run. No image kept. Exact commit is recorded only where listed; no visual parity claim.

| Repository | What it is | Licence | Last push seen |
|---|---|---|---|
| `goshops-com/open-clickup` | Self-hostable ClickUp clone: hierarchy, List, Board, Calendar, Gantt and Table, saved view per list, bulk actions, command palette. Next.js, React, Tailwind, Radix, dnd-kit. | MIT (LICENSE read) | 2026-11-23 |
| `tuan3w/linearapp_clone` | Linear clone in React and Tailwind. | MIT (as GitHub reports; LICENSE not opened) | 2024-08-16 |
| `ln-dev7/circle` | Linear clone, see "Circle running" above. | MIT | see above |
| `techmely/tickup`, `AshishS-1123/ClickUp-Clone`, `thenameiswiiwin/linear-clone` | Clones with no licence file reported by GitHub. | none stated: read for ideas only, copy nothing | 2023 |

What `goshops-com/open-clickup` shows, from its README and `components/views/`:

- **List** (`list-view.tsx`): a header row with column names (name, assignee, due date, priority, custom fields); groups headed by a coloured status pill with the count and "+ Add Task"; a "+ Add Task" row at the end of each group; a subtask toggle and comment count beside the title; tags as chips before the assignee avatars.
- **View tabs**: List, Board, Calendar, Gantt, Table, then "+ View"; on the right Assignee, Filter, Sort, search and the "Add Task" button.
- **Bulk bar** (`bulk-bar.tsx`): fixed at the bottom centre, dark, with a count badge and "selected", then Status, Priority and Assign menus that open upwards, Delete, and a clear button. Selection works in List, Board and Table; the README lists keyboard `J`/`K` to move, `X` to select, `E` or Enter to open.
- **View state** (`lib/view-state.ts`): filters (priorities, assignees, tags), one sort field with direction, group by status, assignee, priority or none; applied on the client and saved per view.
- **Task**: opens as a modal addressed by a query parameter, so the link can be shared.

Reported historical use in Open Artifact (not revalidated): the prototype's multi-select, bulk bar and end-of-group "+ Nova tarefa" row follow this repository, rewritten without React or Tailwind and credited in the file. Not taken: Gantt, custom fields, time tracking.

### More references checked on 2026-12-30

Shallow clones read on 2026-12-30; nothing installed or run. "Checked" below means the file was opened or listed in the clone. Anything not listed here was not read.

| Source | Licence, as read | Use |
|---|---|---|
| `wzhudev/reverse-linear-sync-engine` (commit `45dc91e`) | No LICENSE file. The README ends with "Creative Commons Attribution 4.0 International". It is a written study, not a library. | Ideas, with attribution if quoted. |
| `go2usman/flowspace` (`a272e27`) | LICENSE: MIT. README says future cloud-only features will be proprietary. | Candidate; verify exact license and notices before reuse. |
| `tuan3w/linearapp_clone` (`cdba4ff`) | LICENSE: MIT, 2021. | Candidate; verify exact license and notices before reuse. |
| `croffasia/itsaplan` (`6a6bb92`) | LICENSE: AGPL-3.0. README: `packages/runner` alone is Apache-2.0; a commercial licence is offered. | Ideas only. No code into an Apache-2.0 project, except possibly `packages/runner` after reading its own LICENSE. |
| `AshishS-1123/ClickUp-Clone` (`7048750`) | No LICENSE file. | Ideas only. |
| Article "Attack of the SaaS Clones", https://martinalderson.com/posts/attack-of-the-saas-clones | Not read here; address reported by another session. | Not assessed. |

Publicly listed files for further comparative research (not read line by line); no code or internal protocol reuse is proposed:

- FlowSpace: `packages/flowspace-front/src/components/tasks/` has `task-list.tsx`, `kanban-board.tsx`, `kanban-column.tsx`, `task-card.tsx`, `task-detail-panel.tsx`.
- Linear App Clone: `src/pages/Home/IssueList.tsx`, `IssueRow.tsx`, `IssueContextMenu.tsx`; `src/pages/Board/IssueBoard.tsx`, `IssueCol.tsx`, `IssueItem.tsx`; `src/components/IssueFilterModal.tsx`, `TopFilter.tsx`, `ViewOptionMenu.tsx`, `IssueModal.tsx`; `src/components/contextmenu/` (status, priority, label menus).
- Linear sync study: only a README term inventory was reported; the underlying explanation was not read. A vendor-neutral follow-up can examine consistency, offline behavior, recoverability and conflict handling through authorized public interfaces and synthetic fixtures; no internal protocol or implementation inference is made.
- Itsaplan: agent code under `apps/api/src/modules/agents/` (core, approvals, runner, schedules); the word "delegate" appears there. How a person and an agent share an issue was not read.

A summary written by another agent from web search results, without access to the repositories, is kept outside this archive; its unverified claims are not repeated here.
