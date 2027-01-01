# Passo B (issue 776), v2

Started by Antigravity on an older main, finished by Codex on main b3934a99. Patch: fila-codex/passo-b-776-v3.patch (rebased by Claude onto main dda726fa after the bottom bar entered; three conflicts resolved by keeping both sides).

REPORT

**Issue 776 is implemented and verified on current main.** The three conflicts are resolved, `git diff --check` passes, and the Dev panel remains removed.

### Acceptance criteria

| Requirement | Result |
|---|---|
| Open `duvidas` questions at the top of Chat | Implemented |
| `recado` messages with three quick replies | Implemented |
| Waiting count on Chat, including while closed | Implemented |
| Private artifact owner only | Existing server permissions preserved |
| Answer writes and revision checks | Implemented, including stale-choice protection |
| 40,000-character limit and visible counter | Implemented without silently truncating text |
| `answerPhotos` | Implemented with asset permissions and validation |
| Unsent answers | Preserved across closing Chat and withdrawing questions |
| English and Simplified Chinese | Shell catalog and documentation updated |

Chat uses an independent `questionCount` report. It does not depend on `session.dev` or `dev.open`. The existing `dev` declaration and server access rules still govern question availability.

### Verification

| Check | Result |
|---|---:|
| Frame build | Passed |
| Shell build | Passed |
| Workspace typecheck | Passed |
| `frame-dev.test.ts` | 80 passed |
| `frame-inner-shell-dev.test.ts` | 148 passed |
| `dev-questions.test.ts` | 13 passed |
| `model.test.ts` | 49 passed |
| `ask-draft.test.ts` | 4 passed |
| `snapshot-bar.test.ts` | 18 passed |
| `artifact-directed-chat.test.mjs` | 2 passed |
| **Total** | **314 passed, 0 failed, 0 skipped** |

Both builds emitted an existing JSON import-attributes warning.

### Screenshots

All eight before-and-after screenshots are saved with the [Portuguese LEIAME.md](sandbox:/mnt/project-files/telas/776/v2/LEIAME.md).

| Viewport | Light | Dark |
|---|---|---|
| 1440 × 900 | [Before](sandbox:/mnt/project-files/telas/776/v2/antes-1440-claro.png) · [After](sandbox:/mnt/project-files/telas/776/v2/depois-1440-claro.png) | [Before](sandbox:/mnt/project-files/telas/776/v2/antes-1440-escuro.png) · [After](sandbox:/mnt/project-files/telas/776/v2/depois-1440-escuro.png) |
| 390 × 844 | [Before](sandbox:/mnt/project-files/telas/776/v2/antes-390-claro.png) · [After](sandbox:/mnt/project-files/telas/776/v2/depois-390-claro.png) | [Before](sandbox:/mnt/project-files/telas/776/v2/antes-390-escuro.png) · [After](sandbox:/mnt/project-files/telas/776/v2/depois-390-escuro.png) |

The baseline was built from temporary copies with the applied changes reversed. Screenshots used local fixtures and default Playwright Chromium.

### Changed files

**26 files total**, grouped by area.

- **Page documentation** — `SKILL.md`, `artifact-type.json`, `reference/capabilities.md`, both language versions of `docs/types/page.md` and `docs/artifact-types.md`, and `docs/references/architecture.md`.
- **Protocol** — `dev-notes.ts`, `shell.ts`.
- **Frame SDK** — `client/shell.ts`, `core.ts`, `dev-notes.ts`, `dev.ts`, `wire.ts`.
- **Shell** — `i18n.ts`, `bridge.ts`, `model.ts`, `AskPane.tsx`, `TopBar.tsx`, new `DevQuestions.tsx` and `dev-questions.ts`.
- **Tests** — `frame-dev.test.ts`, `frame-inner-shell-dev.test.ts`, new `dev-questions.test.ts`, and `artifact-directed-chat.test.mjs`.

### Remaining work

No outstanding implementation item from the supplied issue text. Hosted deployment and the full repository test suite were outside this verification run. Owner review of the screenshots remains pending.

All temporary servers were stopped. No commits, pushes, GitHub operations, or changes to prohibited files were made.
