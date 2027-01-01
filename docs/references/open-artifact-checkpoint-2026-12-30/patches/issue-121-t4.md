# issue-121-t4

Written by Antigravity (Gemini). Patch: fila-codex/issue-121-t4.patch (git apply on main). Not re-run by Claude unless said elsewhere.

REPORT

### What the issue asks against `main` (`0ec58325`)
- **Hosted MCP — `Artifact call` scope & role enforcement for write-effect type actions — Done on `main` (regression-tested):**
  - [packages/host/src/core/mcp/tools.ts](packages/host/src/core/mcp/tools.ts#L1970-L2015) (`#callOp`): rejects reserved `open-artifacts.*` names with `invalid_argument`, defaults unknown/refused actions to `effect: 'write'`, and enforces `#reach(args.url, 'editor', 'artifacts.write', ...)` for write-effect actions (and `#reach(..., 'viewer', 'artifacts.read', ...)` plus `maySnapshotPage` on `page` and `design` `board` snapshots) before `this.#action(...)` runs.
  - [packages/host/src/node/mcp.ts](packages/host/src/node/mcp.ts#L50-L56) and [packages/host/src/node/mcp.ts](packages/host/src/node/mcp.ts#L150-L165): exposes built-in type actions with their `effect` (`design-system` `name-version`, `docs` `create`/`update`/`delete`/`batch`, and `page` `info`, with `LINK_REFUSED_ACTIONS` filtered out).
- **Hosted MCP — revoked connection refusal — Done on `main` (regression-tested):**
  - [packages/host/src/core/mcp/routes.ts](packages/host/src/core/mcp/routes.ts#L149-L161) and [packages/host/src/core/mcp/routes.ts](packages/host/src/core/mcp/routes.ts#L191-L201): `mcpAgent` validates every `/mcp` Bearer token against `catalog.findAgentTokenByAccess` (`revoked_at IS NULL AND access_expires_at > now` in [packages/host/src/core/catalog/catalog.ts](packages/host/src/core/catalog/catalog.ts#L2077-L2083)), returning HTTP `401` (`invalid_token`) before `HostTools` or `AccessCache` runs, whether revoked via `/oauth/revoke` or `POST /api/open-artifacts.auth.tokens.revoke` ([packages/host/src/core/mcp/oauth.ts](packages/host/src/core/mcp/oauth.ts#L593-L604)).
- **Local daemon — equivalent refusals per `docs/references/mcp-action-matrix.md` — Done on `main` (regression-tested):**
  - [packages/daemon/src/tools.ts](packages/daemon/src/tools.ts#L681-L690), [packages/daemon/src/tools.ts](packages/daemon/src/tools.ts#L1923-L1931), [packages/daemon/src/tools.ts](packages/daemon/src/tools.ts#L2166): refuses write-effect `Artifact call`, `Artifact publish`, and `ArtifactData` writes for sessions with `may: { modify: false }` or read-only harness roles (`not_granted`) without mutation.
  - [packages/daemon/src/tools.ts](packages/daemon/src/tools.ts#L707) and [packages/daemon/src/tools.ts](packages/daemon/src/tools.ts#L736-L737): refuses hosted-only `Artifact` actions/arguments (`LOCAL_REFUSALS` in [packages/protocol/src/tools.ts](packages/protocol/src/tools.ts#L118-L146)) with `unsupported` and hosted-only tools with `unknown_tool` without mutation.
  - [packages/daemon/src/daemon.ts](packages/daemon/src/daemon.ts#L4621-L4641): refuses `/mcp` requests with missing/wrong Bearer token or browser `Origin` with HTTP `401` (`-32001`) without mutation.
- **Minor observation (not a write bypass, left untouched):** in [packages/server-sdk/src/frame/core.ts](packages/server-sdk/src/frame/core.ts#L1988-L1990), `frameActions.info` omits `effect: 'read'` (unlike hosted `pageTypeInfo` in [packages/host/src/node/mcp.ts](packages/host/src/node/mcp.ts#L163)), so the local daemon conservatively treats `info` on `page` as `effect: 'write'` for `may: { modify: false }` sessions. No write gets through.

### Changed files
- Added [packages/host/test/mcp-type-action-permissions.test.ts](packages/host/test/mcp-type-action-permissions.test.ts) — 3 end-to-end tests on a real Node host (`startHost` + real embedded type server + real `frames` for `page`) covering `design-system`, `docs`, and `page` across missing scopes, non-editor roles, revocation via both `/oauth/revoke` and `POST /api/open-artifacts.auth.tokens.revoke` (after warming `AccessCache`), reserved actions, and positive controls.
- Added [packages/daemon/test/mcp-type-action-permissions.test.ts](packages/daemon/test/mcp-type-action-permissions.test.ts) — 3 end-to-end tests on a real local `Daemon` with `design-system` (`createTypeServer`) and built-in `page` (`frame-host`) covering read-only sessions (`may: { modify: false }` and `role: 'reviewer'`), unauthenticated/wrong-token/browser-Origin `/mcp` requests, and every hosted-only action, argument, and tool documented in [docs/references/mcp-action-matrix.md](docs/references/mcp-action-matrix.md).

### Tests run and results
- `node --test packages/host/test/mcp-type-action-permissions.test.ts packages/daemon/test/mcp-type-action-permissions.test.ts` — **6/6 passed** (`fail: 0`, `skipped: 0`). Passed on `main` as-is (no product bug found; kept as regression tests).
- `node --test packages/host/test/mcp-type-action-permissions.test.ts packages/host/test/mcp-authz-matrix.test.ts packages/host/test/mcp-actions.test.ts packages/host/test/action-matrix.test.ts packages/host/test/mcp-host-e2e.test.ts packages/daemon/test/mcp-type-action-permissions.test.ts packages/daemon/test/skill-permissions.test.ts packages/daemon/test/tools.test.ts` — **61/61 passed** (`fail: 0`, `skipped: 0`).
- `npm run typecheck` — **passed** (exit code `0`).

### What is left undone
- T121-4 covers only the permissions scenario of issue #121; other scenarios in the issue #121 matrix (`T121-1`, `T121-2`, `T121-3`, `T121-5`, `T121-6`) and production/Worker deployment verification remain outside this slice.
- Full `npm test` and `npm run e2e` were not run (only the narrowest relevant suites and `npm run typecheck` per instructions).
- Changes are uncommitted in the working tree as requested.
