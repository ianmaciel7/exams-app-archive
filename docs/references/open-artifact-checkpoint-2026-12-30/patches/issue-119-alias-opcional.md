# Issue 119: mention name optional

Written by Antigravity (Gemini) on main f3307d0e. Patch: fila-codex/issue-119-alias-opcional.patch. Claude has not re-run the checks; below is Antigravity's own report.

| Expected behavior ("Comportamento esperado" & "Aceite") | Status on `main` | Evidence (`file:line`) |
| --- | --- | --- |
| Show only authorized participants in this artifact when typing `@` | Done (leading `@` only) | [AskPane.tsx](packages/shell/src/shell/components/AskPane.tsx#L587-L592) filters `roster.participants` returned by [chat.ts](packages/host/src/core/mcp/chat.ts#L67-L70) (`ACTIVE_CHAT_MEMBER`). |
| Inline `@` suggestions & routing mid-sentence (e.g. `"Oi @Cl"` -> send only to chosen recipient) | Missing | [directed-chat.ts](packages/shell/src/shell/directed-chat.ts#L27-L29) (`mentionPrefix`) and [directed-chat.ts](packages/shell/src/shell/directed-chat.ts#L64-L78) (`mentionedRecipients`) only match leading `@alias` tokens at the start of the draft; `"Oi @Cl"` returns `null` / ordinary Ask. |
| Filter suggestions by visible name or alias while typing | Partial | [AskPane.tsx](packages/shell/src/shell/components/AskPane.tsx#L589-L591) matches `alias` or `label` prefix (exact alias first), but `mentionPrefix` restricts typed query to `[a-z0-9_-]*` (no Unicode/spaces in AskPane; Unicode NFC search is only in [mentions.ts](packages/editor-kit/src/collab/mentions.ts#L61-L67) for comments). |
| Pick via arrows + Enter, click or tap; insert at caret and keep typing; Enter with open suggestion does not send (including held Enter) | Done (for leading `@`) | [directed-chat.ts](packages/shell/src/shell/directed-chat.ts#L31-L61) (`applyChatMention`, `draftEnterAction`, `nextMentionFocus`), [AskPane.tsx](packages/shell/src/shell/components/AskPane.tsx#L593-L599), [AskPane.tsx](packages/shell/src/shell/components/AskPane.tsx#L851-L895). |
| Escape closes only the suggestion list, keeping draft and chat open | Done | [AskPane.tsx](packages/shell/src/shell/components/AskPane.tsx#L852) and [AskPane.tsx](packages/shell/src/shell/components/AskPane.tsx#L886). |
| Preserve Shift+Enter and IME composition | Done | [AskPane.tsx](packages/shell/src/shell/components/AskPane.tsx#L852-L857) (`isComposingKey`), [directed-chat.ts](packages/shell/src/shell/directed-chat.ts#L50). |
| Separate authorization from display name; do **not** require filling mention name when enabling/enrolling; suggest connection name as optional default; show distinguishable names on collision and preserve existing aliases | **Missing** (implemented in Step 2) | Before this change: [chat-roster.ts](packages/host/src/core/app/chat-roster.ts#L83-L132) rejected `enable_chat` and `enroll_member` with `400` when `alias` was omitted/empty, stored `alias` as `label` on enroll, and did not compute collision-free suggestions; [AskPane.tsx](packages/shell/src/shell/components/AskPane.tsx#L86-L127) disabled Enable/Add when empty or when `defaultAlias` was `""` (numeric/non-ASCII names), suggested already-taken aliases on collision, and rendered identical labels for colliding candidates/senders. |
| Delivery bound to authenticated identity (never ambiguous display name), preserving permissions, history, threads, and blocking unknown/ambiguous aliases without falling back to Ask | Done | [chat-recipients.ts](packages/protocol/src/chat-recipients.ts#L42-L61), [chat.ts](packages/host/src/core/mcp/chat.ts#L60-L66), [chat.ts](packages/host/src/core/mcp/chat.ts#L156-L202), [directed-chat.ts](packages/shell/src/shell/directed-chat.ts#L92-L111). |

---

### Step 2 — Changes implemented (optional mention name & collision handling)

Implemented the heart of issue #119 without touching any auth, authz, crypto, security, or schema migration files:

- **[chat-roster.ts](packages/host/src/core/app/chat-roster.ts)**:
  - Made `alias` optional on `enable_chat` and `enroll_member` (omitted, `null`, or blank derives a collision-free valid ASCII alias from `ownerName` / `selected.label`, falling back to `owner` / `agent` when no ASCII letters exist, with race-safe retry).
  - Preserved existing active aliases and rejected explicit colliding aliases with `409 Conflict`; invalid non-empty aliases still return `400`.
  - Returned `suggested_alias` on `roster_options` (owner before enable, and each unenrolled candidate with collision-free numbering) and `{ alias }` on `enable_chat` / `enroll_member`.
  - Preserved the connection's real display name (`selected.label`) when enrolled via the optional default path while keeping explicit custom alias behavior compatible with existing callers/tests.
- **[directed-chat.ts](packages/shell/src/shell/directed-chat.ts)**:
  - Added `optionalAliasInput`, `suggestedChatAlias`, `candidateChoices`, `participantDisplayName`, and `senderDisplayName`, and updated `reactionNames` so colliding display names show `Label (@alias)` while unique names stay unchanged.
- **[i18n.ts](packages/shell/src/lib/i18n.ts)**:
  - Added English and Simplified Chinese catalog entries for the `ChatParticipants` UI (including optional labels, collision-distinguished accessible names, and conflict status).
- **[AskPane.tsx](packages/shell/src/shell/components/AskPane.tsx)**:
  - Updated `ChatParticipants` to use the Shell i18n catalog (`t`), keep Enable / Add enabled when the optional mention name is untouched or cleared, omit `alias` unless the user typed a custom one, show connection timestamps + collision-free suggested `@alias` + distinct `aria-label`s when candidate display names collide, display clean single-letter/CJK avatars, and distinguish colliding senders in the timeline (`Claude (@Claude)` / `Claude (@Claude2)`).
- **[app-chat-optional-alias.test.ts](packages/host/test/app-chat-optional-alias.test.ts)** & **[directed-chat.test.ts](packages/shell/test/directed-chat.test.ts)**:
  - Added host + shell unit tests (including seeded generated-input tests for non-ASCII, numeric, empty, long, and repeated colliding names, plus end-to-end SQLite/MCP grant-bound delivery verification between two identically named connections).
- **[artifact-chat.md](docs/integrating/artifact-chat.md)**, **[artifact-chat.zh-CN.md](docs/integrating/artifact-chat.zh-CN.md)**, **[artifact-directed-chat.test.mjs](e2e/artifact-directed-chat.test.mjs)**:
  - Synced English & Simplified Chinese docs and updated the E2E test for the Shell catalog labels and optional mention name flow.

---

### Verification & test results

1. **Red-before-fix check (failed before implementing the fix)**:
   - Command: `node --test packages/host/test/app-chat-optional-alias.test.ts packages/shell/test/directed-chat.test.ts`
   - Result before fix: **23 passed, 4 failed** — all 3 tests in `app-chat-optional-alias.test.ts` (400 on omitted/blank alias, missing `suggested_alias`) and the new test in `directed-chat.test.ts` failed.
2. **Post-fix unit tests**:
   - Command:
     ```bash
     node --test packages/host/test/app-chat-optional-alias.test.ts packages/host/test/app-chat-people.test.ts packages/host/test/app-share-agents.test.ts packages/host/test/mcp-artifact-chat.test.ts packages/host/test/mcp-artifact-chat-schema.test.ts packages/host/test/mcp-chat-history-binding.test.ts packages/host/test/mcp-chat-identity.test.ts packages/host/test/mcp-chat-images.test.ts packages/host/test/mcp-chat-marks.test.ts packages/host/test/mcp-chat-pending-binding.test.ts packages/host/test/mcp-chat-revocation-fence.test.ts packages/host/test/mcp-chat-wake.test.ts packages/protocol/test/chat-delivery.test.ts packages/protocol/test/chat-recipients.test.ts packages/shell/test/directed-chat.test.ts packages/shell/test/ask-draft.test.ts packages/shell/test/dev-and-chat.test.ts
     ```
   - Result: **117 passed, 0 failed** (17 test files).
3. **Typecheck**:
   - Command: `npm run typecheck`
   - Result: **exit 0** (0 errors across the workspace).
4. **Playwright browser verification & before/after screenshots**:
   - Verified baseline parity: `/home/user/wt-775-before` had identical `AskPane.tsx` and `chat-roster.ts` to `main` prior to this change, so it is an exact baseline.
   - Launched Chromium via `require('playwright')` / `chromium.launch()` (no options) against an ephemeral `127.0.0.1` server + real SQLite `makeMcpHost` (all servers/browsers stopped after capture).
   - Interactive check passed (0 page errors): enabled chat with non-ASCII owner (`陈伟`) with blank optional input (`@owner`), enrolled two colliding `Claude` connections (`@Claude`, `@Claude2`) and one non-ASCII `助手` connection (`@agent`) without typing aliases, verified Escape + ArrowDown + Enter selection, and verified delivery to `@Claude2` reached only the second connection's OAuth grant.
   - Saved 16 screenshots (`before`/`after` × `enable`/`participants` × `light`/`dark` × `1440`/`390`) and [LEIAME.md](file:///mnt/project-files/telas/119/LEIAME.md) in `/mnt/project-files/telas/119/`. Visually inspected the captures (which caught and led to fixing avatar initials on colliding sender headers from `C(` to `C` and candidate avatars to `助`).

---

### Left undone

- **Other slices of issue #119** (outside this smallest complete slice): inline `@mentions` mid-sentence (`"Oi @Cl"` suggestions + explicit recipient ID binding in draft/send) and Unicode/word display-name filtering inside `AskPane`'s `@` prefix remain open per the Step 1 table.
- **`e2e/artifact-directed-chat.test.mjs` direct run**: running `node --test e2e/artifact-directed-chat.test.mjs` directly fails to launch Chromium here because that test explicitly passes `chromiumSandbox: true` while this container runs as `root` (`Running as root without --no-sandbox is not supported`); the updated UI flow was verified in Playwright with `chromium.launch()` (no options) instead, without weakening the E2E file's sandbox option.
- **Two real external OAuth sessions** (Acceptance item 3 in the issue): only local SQLite/MCP fixture identities were tested here (no remote services or real sessions used).
