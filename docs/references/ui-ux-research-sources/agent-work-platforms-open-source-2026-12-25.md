# Open source projects that coordinate AI agents with tasks (checked 2026-12-25)

Collected as historical reference for projects, people, agents, tasks and memory. License labels are the original author's metadata observations, not license clearance or permission to copy. Verify the exact revision, applicable license files, third-party notices and compatibility before reuse. No code is copied here.

Licence, description and activity were read from each repository's GitHub metadata on 2026-12-25. The code of these
projects was not read yet: what each one does internally is still to be checked.

| Project | What it is | Agent model | Licence | Historical reuse notes (not clearance) |
| --- | --- | --- | --- | --- |
| [paperclipai/paperclip](https://github.com/paperclipai/paperclip) | App to manage AI agents at work: goals, roles, budgets, work assigned to teams of agents. TypeScript. | Agent is a first-class participant. | MIT | Candidate to review for compatibility and required notices. First place to look for an agent profile and role model. |
| [BloopAI/vibe-kanban](https://github.com/BloopAI/vibe-kanban) | Kanban board that hands tasks to Claude Code, Codex, Gemini CLI, Copilot, Cursor and others. Rust. | Agent executes a task. | Apache 2.0 | Reported same license; exact applicable terms not audited. The company announced it is sunsetting; the project continues community maintained. |
| [DanWahlin/ai-agent-board](https://github.com/DanWahlin/ai-agent-board) | Small drag-and-drop board (Backlog, In Progress, Review, Done) that picks an agent per task. TypeScript. | Agent executes a task. | MIT | Candidate to review for compatibility and required notices. Small enough to read whole. |
| [ln-dev7/circle](https://github.com/ln-dev7/circle) | Open clone of Linear's interface (React, shadcn). | None. | MIT | Already the reference for the task row in the Open Artifact tasks prototype. |
| [multica-ai/multica](https://github.com/multica-ai/multica) | Team workspace for coding agents: one shared board for Antigravity, Claude Code, Codex and more. Go. Self-hostable. | Agent is a first-class participant. | Not a standard licence (GitHub reports "Other") | Ideas only until the licence text is read. |
| [makeplane/plane](https://github.com/makeplane/plane) | Open source alternative to Jira, Linear and ClickUp. | Assignable agents are in paid editions (not verified in code). | AGPL-3.0 | Ideas only. Do not copy code. |
| [croffasia/itsaplan](https://github.com/croffasia/itsaplan) | Self-hosted alternative to Linear and Plane where teams and AI agents work side by side; ships an MCP server. | People and agents side by side. | AGPL-3.0 | Ideas only. Do not copy code. |

## How closed products model agents (official documentation)

- Linear: an agent is an app user installed by a workspace admin, with access per team. A person delegates an issue to
  an agent and stays the assignee, responsible for it. Sources: https://linear.app/docs/agents-in-linear and
  https://linear.app/docs/assigning-issues (read through Context7, library `/websites/linear_app`).
- ClickUp: workspace roles are owner, admin, member and guest; a guest is invited to the workspace and then given
  access to specific folders, lists or tasks. Comments exist on tasks, on lists and in chat views. Source:
  https://developer.clickup.com/reference/inviteguesttoworkspace (Context7 library
  `/websites/developer_clickup_reference`). How ClickUp models AI agents was not checked.
