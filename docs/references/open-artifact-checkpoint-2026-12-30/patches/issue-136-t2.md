# issue-136-t2

Written by Antigravity (Gemini). Patch: fila-codex/issue-136-t2.patch (git apply on main). Not re-run by Claude unless said elsewhere.

REPORT

### What issue #136 (T136-2) asks against `main`
- **Done on `main`**:
  - **`Artifact publish` with the same `if_match` sent twice** (update, create with `null`, delete, multi-file atomic batch, and concurrent duplicate retry across reconnect/token refresh): [tools.ts](packages/host/src/core/mcp/tools.ts#L1689-L1868) and [files.ts](packages/host/src/node/files.ts#L204-L320) serialize per-artifact writes, reject stale `if_match` atomically with no second write/event, and return `error.code: "conflict"`, `error.fix`, and `current` carrying each conflicted file's current `sha256` and content (or `null` when deleted).
  - **`Artifact publish` creation with `idempotency_key` sent twice**: [tools.ts](packages/host/src/core/mcp/tools.ts#L1559-L1576) records `mcp_creations` and replays the same `url` with `replayed: true`.
  - **MCP tool error envelope**: [tools.ts](packages/host/src/core/mcp/tools.ts#L628-L633) already lifts `current` from `errorBody(error)` to the top level of the tool result alongside `error`.
- **Missing / broken on `main` (fixed here)**:
  - **Node host type-server action errors stripped `fix` and `current`**: [rooms.ts](packages/host/src/node/rooms.ts#L521-L535) only read `{ code, message }` from the type server's error JSON, dropping `fix` and `current` on repeated `ArtifactData set` calls for db-backed built-in types (`whiteboard`, `data`, `motion`).
  - **Node host frame action errors stripped `fix` and `current`**: [frames.ts](packages/host/src/node/frames.ts#L718-L732) converted `FrameError` to `httpError(error.code, error.message, { status })`, dropping `error.extra.fix` and `error.extra.current` on repeated `ArtifactData set` calls for `page` artifacts.
  - **Cloudflare host room action errors stripped `fix` and `current`**: [room.ts](packages/host-cloudflare/src/room.ts#L223-L237) / [room.ts](packages/host-cloudflare/src/room.ts#L604-L618) and [room-calls.ts](packages/host-cloudflare/src/room-calls.ts#L171-L185) / [room-calls.ts](packages/host-cloudflare/src/room-calls.ts#L209-L220) dropped `fix` and `current` across DO action calls.
  - **Unguarded `ArtifactData set` retry omitted `current`**: [db.ts](packages/server-sdk/src/frame/db.ts#L510-L588) refused a repeated `set` without `if_match` once the document existed (`requireIfMatch: true`), but did not attach `current` (existing document `sha256` and `data`), so the agent could not tell from the refusal whether its first call had landed.

### Changed files
- [packages/host/src/node/rooms.ts](packages/host/src/node/rooms.ts#L521-L535) — forward `fix` and `current` from type-server error responses in `rooms.action`.
- [packages/host/src/node/frames.ts](packages/host/src/node/frames.ts#L718-L732) — forward `error.extra.fix` and `error.extra.current` from `FrameError` in `frames.action`.
- [packages/server-sdk/src/frame/db.ts](packages/server-sdk/src/frame/db.ts#L510-L588) — include `current` (existing `{ path, exists: true, sha256, data }`) when `writeDb` refuses an unguarded `set`/`delete` over an existing document.
- [packages/host-cloudflare/src/room.ts](packages/host-cloudflare/src/room.ts#L223-L237) and [packages/host-cloudflare/src/room-calls.ts](packages/host-cloudflare/src/room-calls.ts#L171-L220) — preserve `fix` and `current` across Durable Object `action` calls.
- [packages/host/test/mcp-idempotency.test.ts](packages/host/test/mcp-idempotency.test.ts) (new) — end-to-end hosted MCP regression tests for T136-2 covering `Artifact publish` (with `if_match` and with `idempotency_key`) and `ArtifactData set` (with `if_match`, `if_match: null`, without `if_match`, and concurrent duplicate retries across reconnects on both `whiteboard` and `page`).
- [packages/host-cloudflare/test/room-node.test.ts](packages/host-cloudflare/test/room-node.test.ts#L406-L451) — regression test for `RoomClient.action('open-artifacts.db.write', ...)` preserving `fix` and `current` on conflict and unguarded retry.

### Tests run, results, and failures before the change
1. **Before the fix (against untouched `main`)**:
   - Command: `node --import ./scripts/test-env.mjs --test packages/host/test/mcp-idempotency.test.ts`
   - Result: **2 passed, 2 failed, 0 skipped**
     - Passed: `Artifact publish` with `if_match` sent twice; `Artifact publish` creation with `idempotency_key` sent twice.
     - Failed:
       - `ArtifactData set sent twice after reconnect on a db-backed type-server artifact carries current version on refusal` — returned `{"error":{"code":"conflict","message":"elements/n1 changed since you read it: nothing was written."}}` (missing `fix` and `current`).
       - `ArtifactData set sent twice after reconnect on a page artifact carries current version on refusal` — returned `{"error":{"code":"conflict","message":"notes/p1 changed since you read it: nothing was written."}}` (missing `fix` and `current`).
2. **After the fix**:
   - Command: `node --import ./scripts/test-env.mjs --test packages/host/test/mcp-idempotency.test.ts packages/host/test/mcp-host-e2e.test.ts packages/host/test/mcp-tools.test.ts packages/host/test/files-concurrency.test.ts packages/host/test/rooms.test.ts packages/server-sdk/test/frame.test.ts packages/type-server/test/whiteboard.test.ts packages/host-cloudflare/test/room-node.test.ts`
   - Result: **141 passed, 0 failed, 0 skipped** (9 suites).
   - Command: `npm run typecheck` (`tsc -p tsconfig.json`)
   - Result: **Passed** (exit code `0`).

### What is left undone
- Changes are left uncommitted in the working tree as requested (no git commit/push or GitHub actions).
- Other scenarios of epic #136 outside this T136-2 slice (T136-3 crash recovery, T136-4 out-of-order/duplicate events, T136-6 queue/cursor limits, conflict diff UI, durable checkpoints, and T136-5 handled separately on `wt-136`) remain for their own slices.
