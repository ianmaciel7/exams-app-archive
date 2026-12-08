# Capacities benchmark — validation handoff and agent lifecycle (follow-up 8)

2026-12-08. Exams App dev baseline 265c3d1cc40b6575d5bb6904fcd6c515b80710f0. Capacities installed desktop build 1.74.3 / 34355. This pass separates actual regression evidence from future milestone validation; it does not approve scope or certify unimplemented features.

## Coverage and blockers

Original rubric remains 55/60 documented (91.7%), five outstanding (8.3%). No denominator change. The local checkout contains release directories through v1.0.0, with only a Define draft under v0.2.0 in the inspected directory; no v3.x or v5.x release directories were present. Therefore the later integrated workspace/graph/reader/editor/AI implementations cannot be validated from this checkout. Capacities had no visible main window when checked at start; no new runtime session was launched, no objects were edited or created. The existing prototype and installed source were tested/inspected instead.

## Executed regression evidence — v0.1.0 only

From artifacts/v0.1.0/11-interactive-prototype on Windows dev checkout:

- node --test tests/state.test.mjs: 28/28 pass, zero failed/skipped.
- node tests/browser-verify.mjs --no-local --evidence-dir <temporary directory>: 80/80 checks passed, exit 0; 26 synthetic screenshots produced, temporary directory removed. The optional real-data pass was explicitly skipped. One check verifies that skip; this is the suite's reported 80/80, not 80 distinct feature requirements.
- Actual browser tests cover default expanded sidebar, one toggle per state, no rail, zero width when explicitly closed; dock at 1024px versus overlay at 1023px in this release; focus moves to the replacement toggle, keyboard Enter/Space, drawer focus trap, Escape/backdrop close, preserved preference across resize, no overflow at 320/390/768/960/1280/1920 viewport cases. Emulated coarse pointer and reduced motion, forced colors, question selection/correction, scroll restoration, pagination and independent question/option shuffle invariance passed. Explicit invalid/missing fixture errors do not silently fall back to synthetic data.
- These are evidence of the current two-region learning prototype, not the later three-region App Shell, real physical touch, a screen-reader audit, the Capacities runtime, or future graph/PDF/editor/AI features. Keep later milestone breakpoints and approved behavior independent of v0.1.0's 1024px rule.

## Five outstanding rubric items — downstream traceability

| Item | Define / quality | Prototype | Validation | Evidence still required |
|---|---|---|---|---|
| Workspace R20 | #177–183 | App Shell implementation issues | #184 | Integrated panes, continuous resize, measured motion, focus/keyboard, reduced motion and physical touch; baseline browser suite above is partial. |
| Graph R08 | #195/#214 | #215 | #188 | Representative deterministic 30/300/1000-node fixtures, frame-time/latency/memory and accessible textual navigation. |
| Reading R08 | #216 | #218 | #189 | Source-permitted representative PDF render/text/anchor checks and keyboard/touch. |
| Knowledge R08 | #219 | #220 | #190 | Owner-reviewed template/board scope and runtime editor/undo/drag/selection/accessibility. |
| AI R08 | #235 | #236 | #192 | Owner-reviewed simulated chat contract and runtime cancellation/retry/stale-result/focus/scroll tests. |

Discovery's documented draft is linked to #199/#200: preserve approved v0.1.0 regression behavior, reconcile draft display options against current shuffle/page controls, and apply AC-D01–21 only after approval. No gate passed by this crosswalk.

## Additional Agentic Workspace evidence — separate from original rubric

Read-only targeted inspection of installed AIChat34355 and AIMessage34355 confirms two related but distinct client lifecycles:

- Tool part lifecycle includes input available, approval requested/responded, output available and output error. Pending approval requires an eligible tool, active assistant turn and no previously recorded execution ID. UI treats denied calls explicitly, correlated with toolCallId; denial does not imply execution.
- Client maintains pending approvals, in-flight ID set, recorded execution IDs, undo records and undone IDs. Duplicate/in-flight guards and active-turn checks prevent some repeated local dispatch. Tool execution receives validated input, captures relevant snapshot, returns result keyed by toolCallId; failure branches attempt restoration. Some calendar actions do not get undo records. This is not a distributed idempotency/authorization guarantee.
- Execution helper maps an in-flight promise by call ID, supports AbortController and optional timeout, invalidates work on interruption, clears map on reset, and checks cancellation before running. Rejecting a wrapper promise is not proof of aborting an already-committed external effect.
- Turn outcome is distinct from tool-part state. Reconnect/resume logic and generation guards prevent some stale continuation. Pending tool parts can become explicit interrupted errors on terminal turn failure; completed/visible results can be reconciled with transport error instead of silently replayed. Already-decided approval continuation uses a turn/call-set identity guard.
- UI supports separate mutation preview, approve/deny, result, failure and selective undo. Preserve original authority boundaries; do not infer backend permissions, audit durability, security, transactionality or exactly-once dispatch from shipped UI. No tools executed in Capacities.

Candidate simulated acceptance cases for #240/#241/#242, not approved scope: wrong/unknown target or schema; missing permission; preview versus final arguments mismatch; duplicate approve; denial without mutation; cancellation before dispatch and during execution; timeout with uncertain effect; late result after navigation; reconnect with completed call; failed rollback/undo; multiple independent calls. Record turn ID, call ID, target ID/revision, status and fixture outcome; redact payloads and no real network or tool effects. Distinguish simulated result from real execution. Approval must bind to specific immutable call/arguments and not be inferred from model text. Do not retry uncertain effects blindly.

## Governance

No issue closed, no product code changed, no later prototype created. Follow-up 7 already defines fixture candidates; this pass routes them to execution and validation issues and adds current baseline regression evidence. Source files and private content not copied. Five rubric questions stay open rather than awarding points for plans.
