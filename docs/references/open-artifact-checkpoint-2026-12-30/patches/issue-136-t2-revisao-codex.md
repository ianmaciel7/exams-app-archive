Changes needed

## Findings

**High — Write-only MCP grants can receive stored document contents.** `packages/server-sdk/src/frame/db.ts:532`, `packages/host/src/node/rooms.ts:531`, `packages/host/src/node/frames.ts:726`, `packages/host-cloudflare/src/room-calls.ts:179`. The new error path forwards the full existing document in `current`. OAuth grants scopes independently (`packages/host/src/core/mcp/oauth.ts:91`). A connection with only `artifacts.write` and editor access can receive document data on a rejected set even though get requires `artifacts.read` (`packages/host/src/core/mcp/tools.ts:2072`). At the MCP error boundary in `tools.ts:638`, omit document snapshots when the grant lacks read access. Keep the refusal and recovery hint. Add a write-only grant test for guarded and unguarded refusals alongside the full-scope cases.

**Medium — The race assertions also pass with serial requests.** `packages/host/test/mcp-idempotency.test.ts:251,372,469`. Client B still has to initialize while A is connected. One success and one conflict is exactly the sequential outcome. Warm both clients and hold the first write at a test barrier until the second request reaches the host. Count committed changes for both data stores to catch a duplicate same-value write that leaves the same hash. If testing only reconnects, narrow the claims instead.

**Low — Replay checks miss duplicate creation.** `packages/host/test/mcp-idempotency.test.ts:289`. The same URL and replay flag verify the response. An extra artifact left in the catalog would go unnoticed. Assert the catalog gained exactly one artifact across both calls.

**Low — The Cloudflare unguarded case changes the request.** `packages/host-cloudflare/test/room-node.test.ts:435`. The original create used an explicit null guard. The last assertion checks missing-guard error forwarding on an existing document. To exercise identical retries, create a second document without a guard and repeat that same request.

## What I ran

Node 22.24.0 with `node --import ./scripts/test-env.mjs --test` and `--experimental-test-isolation=none` for individual counts. All 31 passed, none skipped. The room-node suite passed 11, mcp-idempotency passed 4, and server-sdk frame passed 16. The initial sandbox denied loopback binding. The host tests passed with loopback enabled.

I reversed the production hunks in memory and reran the five new tests against the original implementation. Three failed as expected. Both ArtifactData tests stopped at the first guarded conflict with missing metadata, and RoomClient rejected the first conflict payload. The two publish tests passed unchanged and cover existing behavior. The publish test checks touch counts and reconnects, including token refresh. Both data tests check returned hashes and documents, and only the whiteboard race reads back stored state. The original-code failures occur before the unguarded assertions.

I found no weakened existing test or check, change to commit ordering, or new write corruption path. The added snapshots are collected before the write plan commits. No screen changes or accessibility impact.

## What I did not check

I reviewed authorization and injection handling statically. I did not exercise restricted grants, force a dropped response or overlapping writes, run deployed Workers, run the full suite or typecheck, or use external services.
