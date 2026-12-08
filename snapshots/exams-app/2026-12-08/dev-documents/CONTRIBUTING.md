# Contributing

## Getting started

Read [README.md](README.md) and [AGENTS.md](AGENTS.md). Select an existing issue and milestone, inspect its acceptance criteria, dependencies and linked branch, and preserve unrelated work. Foundation #246 uses `ai/dobwvko2z-foundation`; verify `dev` and the working branch at the start and end.

## Issues and milestones

Use English for new or revised project-authored material. Issues should state objective, scope, requirements, deliverables, acceptance criteria, constraints, dependencies, references and evidence. Ordinal sequences start at 01. Follow the native metadata completeness gate in [AGENTS.md](AGENTS.md), inspect actual project options and avoid duplicate issues or unapproved scope changes.

## Branches, commits and pull requests

Use the issue-linked branch and focused commits. A pull request should describe its purpose, scope, linked issue, evidence, validation and known limitations. Keep originals, provenance, identifiers, comments, history and references when changing research. Inventory the affected files and create a recoverable backup before moving them.

## Validation and approval

Review the diff and run `git diff --check`. For changes to the migration tool, run `node --test scripts/foundation-migrate.test.mjs`. For affected whiteboards, run the native Open Artifact checker and review the changes in context. Record visual and accessibility evidence where applicable, and report failures and gaps accurately. Document rollback steps when applicable. Foundation requires owner approval before merging into `dev` or closing the issue.

## Optional repository files

Assessed for #246; none is created without a real need or an owner decision.

| File | Decision | Reason |
|---|---|---|
| `LICENSE` | Deferred | The owner has not chosen a licence; third-party rights in research material differ and are unverified. |
| `CODE_OF_CONDUCT.md` | Deferred | No conduct policy has been chosen; the section below states expectations only. |
| `CHANGELOG.md` | Not applicable | There are no releases. |
| `SUPPORT.md` | Not applicable | No support channel exists beyond public issues and the private security route. |
| `.github/CODEOWNERS` | Deferred | One owner; add if more reviewers join. |
| `.github/ISSUE_TEMPLATE/`, `.github/PULL_REQUEST_TEMPLATE.md` | Deferred | Templates must complement native fields and relationships; wait for the owner's workflow decision. |

## Security and conduct

Follow [SECURITY.md](SECURITY.md), protect private data and respect third-party rights. Collaborate respectfully and keep research evidence distinct from approved product requirements. Use Conventional Branch-compatible `ai/<task-id>-<english-kebab-case-description>` for shared AI task branches. The Task ID is a unique immutable nine-character lowercase alphanumeric value registered in GitHub Project 6; preserve the native issue number and Development link. Keep main, stag and dev as project exceptions. Create task branches with `gh issue develop`, verify local and remote refs, and use separate Git worktrees for parallel agents. Never force-push, discard unrelated work, or rename an open PR head without a verified replacement and preserved review history. Historical refs are not active work branches.
