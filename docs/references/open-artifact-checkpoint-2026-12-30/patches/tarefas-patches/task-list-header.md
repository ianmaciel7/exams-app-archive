 end-of-group **+ New task** button focuses `task-ask`.
- [docs/hosting.md](file:///home/user/wt-tasks/docs/hosting.md) & [docs/hosting.zh-CN.md](file:///home/user/wt-tasks/docs/hosting.zh-CN.md): Documented the List view column header row (hidden below 900px) and end-of-group **+ New task** button in English and Simplified Chinese.
- [e2e/README.md](file:///home/user/wt-tasks/e2e/README.md): Updated the `host-tasks.test.mjs` coverage summary.

### Commands run and results
- `npx tsc --noEmit -p tsconfig.json`: **Passed** (exit 0, no errors).
- `node --import ./scripts/test-env.mjs --test packages/library-page/test/*.test.ts`: **Passed** (297 tests across 72 suites, 297 passed, 0 failed).
- `npm run build`: **Passed** (exit 0, built all editors, shell, home page, and support runtime in 136.4s).
- `E2E_CHROME=/opt/pw-browsers/chromium ... node --test e2e/host-tasks.test.mjs`: **Failed** because running Chromium directly as root requires `--no-sandbox`.
- `E2E_CHROME=/usr/bin/google-chrome OA_E2E_SHOTS=... node --test e2e/host-tasks.test.mjs` (`/usr/bin/google-chrome` wraps `/opt/pw-browsers/chromium` with `--no-sandbox` when run as root): **Passed** (1 test, 1 passed, 0 failed; no page errors; inspected `tasks-list.png` and `tasks-board.png`).
- `git add -N . && git diff > /mnt/project-files/tarefas/patches/task-list-header.patch && git reset -q`: **Passed** (wrote 229 lines to [task-list-header.patch](file:///mnt/project-files/tarefas/patches/task-list-header.patch)).

### What did not run
- Full workspace `npm test` and other E2E suites outside `e2e/host-tasks.test.mjs` were not run (only the requested typecheck, `packages/library-page/test/*.test.ts`, `npm run build`, and `e2e/host-tasks.test.mjs` were run).
- No commits, pushes, or remote/GitHub operations were run.
