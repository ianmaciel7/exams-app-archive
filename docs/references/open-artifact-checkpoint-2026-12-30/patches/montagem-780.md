# Patch for issue 780 (release: 404 on the just-uploaded version)

- Patch: `fila-codex/montagem-780.patch`, made on `origin/main` at `f2edf6bc`. Apply with `git apply`.
- Written by Claude (thread "Delegar fila ao Codex e Antigravity"). Not reviewed by anyone else yet: `deploy/` is a sensitive path, so the review must come from a session that did not write it.

## What it changes
- New `deploy/cloudflare/uploaded-version.mjs`: `readUploadedVersion(read)` reads again only on status 404, after 1, 2 and 4 seconds, then throws the first error unchanged. Any other failure is thrown at once.
- `deploy/cloudflare/deploy-existing.mjs`: the API error now carries `status`; the single `GET` of the uploaded version goes through `readUploadedVersion`. The upload and the activation are not retried.
- `deploy/cloudflare/RELEASE-VALIDATION.md`: one clause on step 5.
- New `deploy/cloudflare/uploaded-version.test.mjs` (4 tests; `npm test` already globs `deploy/cloudflare/*.test.mjs`).

## What was run
- `node --import ./scripts/test-env.mjs --test deploy/cloudflare/uploaded-version.test.mjs scripts/security-defaults.test.mjs scripts/pr-sensitive-review.test.mjs`: 20 of 20 pass.
- Without the change (helper reduced to one read, `deploy-existing.mjs` restored): 3 of the 4 new tests fail (404 then 200; 404 that stays; the source check that only this read is retried).
- `node --check deploy/cloudflare/deploy-existing.mjs`: ok.
- Not run: the full `npm test`, typecheck (plain `.mjs`), Windows, and a real release (it cannot be tried without publishing).

## For the pull request
`Closes #780`, `Refs #393`, label `priority:P0`. No regression in appearance: nothing people see changes. No zh-CN counterpart exists for `RELEASE-VALIDATION.md`.
