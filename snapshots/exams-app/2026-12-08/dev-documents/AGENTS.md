# Exams App Agent Instructions

## Scope

Use only the tools relevant to the current request. Do not infer product requirements, architecture, implementation choices, or persistent project knowledge from previous attempts.

Foundation #246 was accepted and merged through PR #251. The v0.1.0 prerelease and stage approvals are recorded in `artifacts/v0.1.0/12-validation/README.md` and `13-release/README.md`; later releases have separate status. Preserve the research collection as evidence before release-specific Research. Historical attempts are evidence, not current requirements. Do not implement the application, introduce application dependencies or approve design as part of Foundation. Write new or revised project-authored documentation and technical notes in English; retain original contest names, sources and historical evidence when needed for accuracy.

Source-of-truth order: the current owner instruction; the linked GitHub issue and its native metadata; this file and the other root documents; the research collection as evidence; historical attempts and the Exams Archive as context only. Explicit exclusions for Foundation: application code, application dependencies, backend or authentication, contest CRUD or importers, and approval of design, brand or prototypes.

## Repository structure and environment

When asked to run or open the project, start Open Artifact with `pnpm start` from the repository root and open the relevant artifact; use the standalone prototype server only when specifically requested or needed for a documented verification.

The canonical research root is `artifacts/1-research/`. The original whiteboard (`art_0mx7t708o0bf8ebfe2a515cbc`) was retired as a live board on 2026-12-04; its manifest, element database, agent state and history are archived verbatim under `sources/01-index/original-board/`, and its images live in the thematic boards. Do not delete that archive. Use Open Artifact native operations for managed writes to the thematic boards. Thematic boards are under `artifacts/1-research/boards/`; their current state and limitations are documented in the research README. Local backups under `.foundation-backups/` are ignored by Git and are not off-machine backups. The project has no verified application build or production application. The scoped migration tool and its verified commands are described in `scripts/README.md`; do not invent build or lint commands.

Release stage numbers, folder names and templates are defined in [artifacts/STAGES.md](artifacts/STAGES.md). Follow it over older paths written in issues or milestones; keep one folder per stage.

## Proactive collaboration

- Carry authorized work through to a verified result, including related updates needed to keep documents, artifacts, and project memories consistent with confirmed decisions.
- Anticipate relevant follow-up needs and flag material risks or unresolved issues. Ask before actions that expand the agreed scope or require a consequential choice.
- When delegation is authorized and model selection is available, the primary agent acts as the orchestrator: use a lighter, lower-cost model and appropriate reasoning effort for bounded subtasks where practical, and reserve the stronger model for coordination, difficult judgments and integration. Give each subagent a clear scope and evidence requirements; independently verify its findings and changes before relying on or reporting them. Use a more capable model when the task's complexity or risk warrants it, and disclose when model selection is unavailable. This preference does not override higher-priority instructions or authorize delegation by itself.
- For Codex sessions in this project, if `.codex/config.toml` is absent and local configuration is permitted, create it with `[agents]`, `default_subagent_model = "gpt-6.2-sol"` and `default_subagent_reasoning_effort = "low"`, after verifying that the installed Codex and available model support these settings. If the file exists, preserve its contents and any deliberate user choices; do not overwrite or silently replace them. Report unavailable settings or models. `.codex/` is Git-ignored, so this file is local to the checkout and must not contain secrets. The optional Codex local environment for worktree setup and actions is separate; configure it through the app when needed, using only verified project commands.

## Cross-stage consistency (permanent owner rule, 2026-12-08)

- Design System, High-Fidelity, Interactive Prototype, docs and `dev` must always agree on tokens, components, screens and behavior. Every change in one stage propagates to the others in the same work; compare real content between stages before delivering, not only SHAs. Claude artifacts mirror `artifacts/` (see `.serena/memories/artifact-map.md`); `dev` wins.
- High-Fidelity boards are generated from the prototype (`artifacts/v0.1.0/10-high-fidelity/scripts/build-from-prototype.mjs`). After any change under `11-interactive-prototype/` or the Design System, rerun it. `node scripts/check-stage-consistency.mjs` runs in CI and fails on drift; it does not replace visual review. Details: `.serena/memories/stage-consistency.md`.

## Tool selection

- Use Context7 first for current library, framework, SDK, API, CLI, and cloud-service documentation. Prefer its official-source results; use official vendor documentation when Context7 does not cover the subject.
- Use Serena first in repositories configured with `.serena/`: activate the project, inspect only relevant project context, and prefer symbol-level navigation and edits. Record confirmed, durable project decisions when relevant; avoid speculative or duplicate memories.
- When `.codegraph/` exists and a task requires locating or understanding code, start with a focused CodeGraph exploration naming the relevant file and symbols before text search or reading source files. Use the MCP `codegraph_explore` tool when available, or `rtk proxy codegraph explore` as a fallback. Activate Serena and use its symbol-level tools as required above; the tools are complementary.
- Before changing code, use CodeGraph callers, callees, or impact queries when useful to understand the affected relationships. After changes, use `codegraph affected <file>` when useful to identify candidate tests, then run the appropriate checks; graph results do not prove test coverage or correctness. Check `codegraph status` if index freshness is uncertain. Do not create or refresh an index without code or explicit approval.
- Prefer specific paths and symbol names to limit unrelated historical results. CodeGraph is for indexed code relationships; use the appropriate native tools for artifact data, documents, images, and visual work. If CodeGraph is unavailable or does not answer the question, use a targeted alternative and continue.
- Use RTK for concise command output. Use Context Mode or `ctx` for large outputs, cross-session recovery, and focused retrieval rather than loading large files or logs into context.
- Use Engram only to record validated, durable knowledge when persistence is explicitly useful. Never record credentials, secrets, or unverified assumptions.
- Use Token Saviour to minimize token use; use Ponytail to avoid needless complexity; use Caveman for concise communication when appropriate; and use Grill-me to resolve material ambiguity before making consequential choices.
- Use Impeccable and Especialista em UI/UX only for applicable interface design or review work.
- For UI design tasks read [DESIGN.md](DESIGN.md); for motion, animated iconography or interaction-transition tasks also read [MOTION.md](MOTION.md), then load only the relevant canonical tokens and detailed contracts. Preserve approval gates and avoid duplicate token sources. Follow `## UI context discovery and workflow` below.
- Consult Exams Archive only as a historical evidence source. Verify its relevance and do not treat past decisions as current instructions.
- Use Open Artifact for native documents, spreadsheets, presentations, pages, whiteboards, and related artifacts when the task calls for them. Do not add application dependencies to use it.

## UI context discovery and workflow

Apply this workflow only for UI, design-system, motion, high-fidelity, or interactive-prototype tasks; skip it for non-UI work and never run an automatic whole-repo scan.

- **Source precedence:** `owner instruction > approved release requirements and linked issue > canonical token/artifact sources > derived DESIGN.md / MOTION.md / .impeccable/design.json sidecar > historical / external evidence`. Flag contradictions explicitly instead of silently promoting or approving drafts; brand, palette, type, motion, and stage approvals remain owner-gated (#300, #308, #309, #279, #329, #311).
- **Selective discovery:** Read the assigned issue, [PRODUCT.md](PRODUCT.md), [DESIGN.md](DESIGN.md), [artifacts/STAGES.md](artifacts/STAGES.md), and [MOTION.md](MOTION.md) (when motion, animated iconography, or transitions apply). Use Impeccable context or `design-lookup` when already available in the session; otherwise fall back to targeted file reads below without installing new plugins. Load only the files matching the target stage, surface, and component:
  - Approved requirements (02 Define, #158): [artifacts/v0.1.0/02-define/spec.md](artifacts/v0.1.0/02-define/spec.md) and, when fixture contracts apply, [artifacts/v0.1.0/02-define/data-fixtures/README.md](artifacts/v0.1.0/02-define/data-fixtures/README.md).
  - Canonical tokens and components (08 Design System, #279): [artifacts/v0.1.0/08-design-system/project/tokens.json](artifacts/v0.1.0/08-design-system/project/tokens.json) (canonical source; never edit derived snapshots in place), [artifacts/v0.1.0/08-design-system/project/tokens.css](artifacts/v0.1.0/08-design-system/project/tokens.css), [artifacts/v0.1.0/08-design-system/project/components/bundle.css](artifacts/v0.1.0/08-design-system/project/components/bundle.css), [artifacts/v0.1.0/08-design-system/README.md](artifacts/v0.1.0/08-design-system/README.md), and only the target component folder under `artifacts/v0.1.0/08-design-system/project/components/`. Treat [.impeccable/design.json](.impeccable/design.json) as a derived sidecar.
  - Motion contracts (09 Motion Design, #329): [artifacts/v0.1.0/09-motion-design/README.md](artifacts/v0.1.0/09-motion-design/README.md), [artifacts/v0.1.0/09-motion-design/decision-report.md](artifacts/v0.1.0/09-motion-design/decision-report.md), and [artifacts/v0.1.0/09-motion-design/animated-iconography-catalog.md](artifacts/v0.1.0/09-motion-design/animated-iconography-catalog.md).
  - High-fidelity and interactive prototype (10/11, #168, #312): [artifacts/v0.1.0/10-high-fidelity/README.md](artifacts/v0.1.0/10-high-fidelity/README.md) or [artifacts/v0.1.0/11-interactive-prototype/README.md](artifacts/v0.1.0/11-interactive-prototype/README.md), plus only the specific target files (`index.html`, `css/app.css`, `js/state.js`, `js/app.js`).
  - Validation and approval ledger (12 Validation, #164, #309, #311): [artifacts/v0.1.0/12-validation/README.md](artifacts/v0.1.0/12-validation/README.md).
  - Historical or external evidence: [artifacts/1-research/README.md](artifacts/1-research/README.md) only when explicitly needed; do not scan historical boards or archives by default.
- **Bounded verification:** Capture before-evidence for rendered UI changes, apply one bounded change batch, and run only the verified checks relevant to touched surfaces:
  - From repo root: `python artifacts/v0.1.0/08-design-system/tools/contrast.py`, `python artifacts/v0.1.0/08-design-system/tools/color-parity.py`, `git diff --check`.
  - From `artifacts/v0.1.0/11-interactive-prototype/`: `node --test tests/state.test.mjs`, `node tests/browser-verify.mjs`, `node scripts/leak-scan.mjs`.
- **Change handoff and scope:** Do not add unrelated features, runtime/framework dependencies, or new plugins, and do not claim token-cost improvements without measurements. Handoff must report exact files changed, commands run with actual results, contradictions or pending approval gates, untested matrices/devices, and verified branch/`dev` state.

## Documentation and verification

- Prefer the narrowest authoritative source and inspect current official documentation before installing or configuring a tool.
- Test each changed tool or integration at the smallest safe scope. Report the command or check performed, outcome, and any remaining limitation.
- On failure, preserve evidence, identify the likely cause, and use a safe alternative or request direction; do not invent configuration or commands.
- Use clear Markdown, preserve established source names and paths, and apply more specific nested agent instructions where applicable. Validate only changes and integrations actually made; record visual evidence and limitations where relevant.

## Conventions and testing

- Root documents are Markdown in English; keep paths, identifiers, contest names and quoted evidence in their original form. Use relative links between repository documents.
- Verified checks for the current phase: `node --test scripts/foundation-migrate.test.mjs`, `git diff --check`, and the native Open Artifact checker for boards (see `scripts/README.md`). There is no application build, linter or test suite; do not invent one.
- Reading a board through the native API once deleted an `_agent/edits.json` from the working tree. Read boards and the archived original through the filesystem and confirm with `git status` afterwards.
- Add a nested `AGENTS.md` only for a real subproject that needs extra rules; the nearest file takes precedence where the agent supports it.
- Do not run `apply` for new migration groups without an isolated test, a current backup and a before/after comparison.

## Definition of done

Verify scope, relevant checks, evidence, branch state, security and unresolved limitations before handoff. Foundation requires owner approval before issue closure or merge. Never report unverified tests, visual coverage or external effects as successful.

## Context and memory

- Recover only task-relevant context from prior sessions using `ctx`, transcript tools, or project memory. Do not restore obsolete plans, requirements, or implementation decisions.
- Keep command output small and retrieve targeted sections instead of retaining broad context.

## Security and Git

- Never commit tokens, credentials, private keys, or local configuration containing secrets. Keep credentials in user-managed stores or environment configuration.
- Inspect the current branch and working tree before changes. Preserve unrelated work, use focused commits, do not force-push, and verify the intended branch before handoff.
- For Foundation issue #246, verify `dev` and the linked working branch at the start and end. Do not reset `dev` to its initial commit; Foundation was merged through PR #251. Review follow-up changes on an isolated task branch and require owner approval before merging.

## GitHub issue and project metadata — mandatory completeness gate

- Whenever creating, transferring, reorganizing or updating issues or milestones, inspect the actual repository and GitHub Project (Azithus when applicable), its current fields/options and comparable issues before choosing metadata. Do not assume field names or values.
- For every affected issue, explicitly verify assignees, labels, native issue Type, applicable Fields, Projects membership and project field values (status, priority, stage/order, iteration or other configured fields as applicable), milestone, native parent/sub-issue and blocked-by/blocking Relationships, and Development links when an actual branch or PR exists. A label or body reference is not a substitute for a native metadata field or dependency.
- Set all applicable metadata; do not invent branches, PRs, dates, priorities, types, field options or relationships. Record deliberate non-applicable fields and reasons. For a foundational prerequisite, maintain native dependencies and project ordering where supported; logical numbering starts at 01, never 00.
- Re-read each affected issue and the Project after writes, including sidebar metadata, and compare against intended values. Do not report work as complete if any applicable metadata is absent or unverified. If the connector cannot read/write a field, explicitly identify the field and blocker, and use an authorized supported GitHub interface/CLI when available. Never silently substitute textual notes for native fields.


## Task IDs and branch naming

Use Conventional Branch-compatible `ai/<task-id>-<english-kebab-case-description>` for shared AI task branches. The Task ID is a unique immutable nine-character lowercase alphanumeric value registered in GitHub Project 6; preserve the native issue number and Development link. Keep main, stag and dev as project exceptions. Create task branches with `gh issue develop`, verify local and remote refs, and use separate Git worktrees for parallel agents. Never force-push, discard unrelated work, or rename an open PR head without a verified replacement and preserved review history. Historical refs are not active work branches.
Foundation #246 uses `ai/dobwvko2z-foundation`; Define #158 uses `ai/gtjqxss5w-define`. The `246-foundation` tag is historical evidence only; never recreate a branch with that name. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Cross-stage synchronization (mandatory, #362)

Each release has one current functional revision, distinct from release SemVer and historical approvals. When a requirement, component, token, interaction or page changes, identify all impacted stages 02–12 and update their actual native artifacts, diagrams, artboards, screenshots and tests in the same PR or explicitly block acceptance. Retain historical snapshots and approval records as history, never as current evidence.

Use the current milestone and linked issues as scope authority, Define as the requirements contract, the Design System as the canonical token/component source, Motion Design as the behavior contract, High-Fidelity as static screen/state coverage and the Interactive Prototype as the executable integrated experience. Preserve each stage's purpose; do not copy the finished screen into a wireframe or change approved visual identity. Future-only gallery fixtures must be labeled and absent as dead controls from integrated screens.

For each release, record a revision and requirement-to-stage-to-evidence matrix, source hashes for shared files, visual comparisons at matching viewport/theme/data, native validation and behavioral regressions. Mark stale or missing evidence pending; do not infer approval from issue closures, identical tokens, Git sync or a previous revision. Run `node scripts/check-release-sync.mjs <release> --acceptance` before acceptance; it must pass, and human visual review and owner approval are still mandatory. No release acceptance with unresolved drift.
