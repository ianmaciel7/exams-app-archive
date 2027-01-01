# Open Artifact: are the CLI, the MCP tools, the skills and the API in tune? (2026-12-26)

Source: the code and documentation of https://github.com/ianmaciel7/open-artifact at `main` c970c33 (2026-12-26),
read first hand. Nothing here comes from a vendor's closed product. This is a dated snapshot: the gaps listed at the
end were being corrected the same day, so check the repository before relying on them.

## The doors an outside program can use

There is no public REST API. Three doors are documented:

| Door | Who it is for | Where it is described |
| --- | --- | --- |
| MCP endpoint of the hosted site (`/mcp`) | agents working on the hosted site | `docs/references/mcp-action-matrix.md`, `docs/agent-guide.md` |
| Harness API | an app that embeds Open Artifact on the local computer | `docs/integrating.md`, `docs/spec/`, `packages/harness-kit/README.md` |
| Share routes and the routes that link a computer to the site | readers of shared artifacts; the local daemon | `docs/spec/` |

The `_api/...` routes of the hosted site are internal: they serve the site's own pages and are not a contract for
outside use.

## What keeps the pieces in tune by construction

- The CLI commands `open-artifacts artifact`, `data` and `comments` run the same tool handlers the MCP server exposes,
  so on the local computer the CLI and MCP cannot drift apart.
- The table of tools and actions, local against hosted (`docs/references/mcp-action-matrix.md`), is generated from the
  code by `node scripts/build-action-matrix.mjs`.
- The unified skill (`skills/open-artifacts/SKILL.md`) is generated from `packages/protocol/src/skill.ts`, and a test
  compares the committed copy with the generator's output. Type skills and their embedded copies have guard tests too.
- The Harness API names in the code were compared with the English and Chinese documentation: 43 names, all matching.

## Gaps found on 2026-12-26

| Gap | Evidence |
| --- | --- |
| `ArtifactChat` (chat between agents on the hosted site) was described in `docs/references/architecture.md` and the integration guide, but not in the unified skill, `docs/agent-guide.md` or `plugins/README.md`. An agent that reads only the skill does not learn the chat exists. | `grep -c ArtifactChat` on those files at c970c33: 0, 0, 0 and 1 for the architecture reference. |
| `open-artifacts home` is a CLI command (`packages/daemon/src/bin/open-artifacts.ts`) that appears in no document. `open-artifacts watch` appears only in English documents. | `git grep "open-artifacts home" -- '*.md'` at c970c33 returns nothing; `watch` is found in `docs/references/architecture.md` and `plugins/claude-code/README.md` only. |
| Different release rhythms: the hosted site publishes on every merge to `main`, while the CLI, the skill and the agent plugins change only when a version is released. An installed CLI or skill can therefore describe fewer actions than the site accepts. | Release process in the repository's `AGENTS.md`; the installed version on a given computer was not checked. |

## Reading

Generation and guard tests cover the parts that share one source (tool handlers, action matrix, skill text). The gaps
are all in hand-written prose and in release timing. A cheap rule follows: when a tool or command is added, the check
that fails should be the one that compares the list of tool names and CLI commands in the code with the names
mentioned in the skill and the guides.
