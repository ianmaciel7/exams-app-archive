# Release stage standard

This file defines the stage numbers, folder names and expected files for every release under `artifacts/`.

## Order

| Stage | Name | Folder | Template |
| --- | --- | --- | --- |
| 01 | Foundation | `artifacts/1-research/` (shared) | none |
| 02 | Define | `<release>/02-define/` | [spec.md](_templates/02-define/spec.md) |
| 03 | Ideation | `<release>/03-ideation/` | [README.md](_templates/03-ideation/README.md) |
| 04 | Information Architecture | `<release>/04-information-architecture/` | [README.md](_templates/04-information-architecture/README.md) |
| 05 | User Flows | `<release>/05-user-flows/` | [README.md](_templates/05-user-flows/README.md) |
| 06 | Wireframes | `<release>/06-wireframes/` | [README.md](_templates/06-wireframes/README.md) |
| 07 | Brand Exploration | `<release>/07-brand-exploration/` | [README.md](_templates/07-brand-exploration/README.md) |
| 08 | Design System | `<release>/08-design-system/` | [README.md](_templates/08-design-system/README.md) |
| 09 | Motion Design | `<release>/09-motion-design/` | [README.md](_templates/09-motion-design/README.md) |
| 10 | High-Fidelity | `<release>/10-high-fidelity/` | [README.md](_templates/10-high-fidelity/README.md) |
| 11 | Interactive Prototype | `<release>/11-interactive-prototype/` | [README.md](_templates/11-interactive-prototype/README.md) |
| 12 | Validation | `<release>/12-validation/` | [README.md](_templates/12-validation/README.md) |
| 13 | Release | `<release>/13-release/` | [README.md](_templates/13-release/README.md) |

Source: the owner decision of 2026-12-07 recorded in [milestone 1](https://github.com/ianmaciel7/exams-app/milestone/1) ("Stage order and continuous research"). It is the newest statement of the order. Research is continuous and has no stage number of its own.

## Rules

1. One folder per stage and release: `artifacts/<release>/NN-slug/`, two digits, starting at 01.
2. No sibling files or folders with a stage prefix. Notes, tools, evidence and secondary artifacts go inside the stage folder.
3. The stage record is `README.md`. Define keeps `spec.md`.
4. Common subfolders: `evidence/` (captures and results), `tools/` (checks and generators). The interactive prototype keeps `scripts/` and `tests/`.
5. A native Open Artifact is either the stage folder itself or a named subfolder (`board/`, `doc/`). Do not move a registered artifact root without registering it again.
6. Create a stage folder only when the stage starts. Do not add empty folders.
7. A review that spans several stages goes in `artifacts/<release>/12-validation/`.

One documented exception: `v0.1.0/09-motion-film/` stays beside `09-motion-design/`. It is a registered motion artifact, and the stage folder is already the root of another artifact. On 2026-12-08 the owner explicitly approved keeping `09-motion-film/` as a documented sibling exception for `v0.1.0` alongside the approval of stages `04–12`, recorded in [v0.1.0/12-validation/README.md](v0.1.0/12-validation/README.md#stage-approval-ledger--v010-309).

## Cross-stage consistency (mandatory Definition of Done)

No stage is delivered while it contradicts another. A change to tokens, components, screens or behavior updates every affected stage (Design System, High-Fidelity, Interactive Prototype, docs, Claude artifacts) in the same work. High-Fidelity boards are generated from the prototype (`10-high-fidelity/scripts/build-from-prototype.mjs`); `node scripts/check-stage-consistency.mjs` runs in CI. Automated checks do not replace visual review. See `.serena/memories/stage-consistency.md`.

## Older paths still found on GitHub

Issue and milestone texts written before this standard may name other numbers. Read them with this table and do not create those folders.

| Old text | Use |
| --- | --- |
| `1-define/` | `02-define/` |
| `05-information-architecture/` to `12-interactive-prototype/` in v0.1.0 issues | one number lower |
| `2-ideation/` to `10-interactive-prototype/` in later milestones and prototype issues | `03-ideation/` to `11-interactive-prototype/` |
| A prototype path with another release number (for example `artifacts/v2.1.0/` in a v3.1.0 issue) | the release of the issue's milestone |

## Shared research

`artifacts/1-research/` is the Foundation (01) root shared by all releases. Its name is kept because [AGENTS.md](../AGENTS.md) declares it canonical and many records link to it. The numbers under `boards/` and `sources/` are research themes, not release stages. A theme without source files has no folder under `sources/`.

## Cross-stage synchronization (mandatory, #362)

Each release has one current functional revision, distinct from release SemVer and historical approvals. When a requirement, component, token, interaction or page changes, identify all impacted stages 02–12 and update their actual native artifacts, diagrams, artboards, screenshots and tests in the same PR or explicitly block acceptance. Retain historical snapshots and approval records as history, never as current evidence.

Use the current milestone and linked issues as scope authority, Define as the requirements contract, the Design System as the canonical token/component source, Motion Design as the behavior contract, High-Fidelity as static screen/state coverage and the Interactive Prototype as the executable integrated experience. Preserve each stage's purpose; do not copy the finished screen into a wireframe or change approved visual identity. Future-only gallery fixtures must be labeled and absent as dead controls from integrated screens.

For each release, record a revision and requirement-to-stage-to-evidence matrix, source hashes for shared files, visual comparisons at matching viewport/theme/data, native validation and behavioral regressions. Mark stale or missing evidence pending; do not infer approval from issue closures, identical tokens, Git sync or a previous revision. Run `node scripts/check-release-sync.mjs <release> --acceptance` before acceptance; it must pass, and human visual review and owner approval are still mandatory. No release acceptance with unresolved drift.
