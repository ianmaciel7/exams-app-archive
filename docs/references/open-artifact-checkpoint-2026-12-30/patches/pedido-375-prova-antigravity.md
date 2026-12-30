## Asked

Dot's read-only review on `2026-12-30T01:33:11Z` for head `dd02cf8a2d7e71e1ca9279f450e1910b7811606c` states that regular PR tests do not prove the production flow and asks for:
- Proof that the alternative evidence (release markers) ensures **trusted provenance**, **freshness** (current run, not a stale prior pass), and **independent evaluation for the exact revision**, while preserving existing protections and fail-closed behavior ("do not activate when in doubt").
- Confirmation of the sensitive-change gate (no `Sensitive review by ...` exists on `dd02cf8a2d7e71e1ca9279f450e1910b7811606c`; the only review is on `93d10922`) and mergeability (`mergeable: null`, `mergeable_state: "unknown"`).

## Proven here

1. Unit, workflow-contract, preflight, and security-default tests (Node `v24.24.0`, offline, read-only):
   - Command: `node --test deploy/cloudflare/release-checks.test.mjs deploy/cloudflare/promotion-preflight.test.mjs scripts/security-defaults.test.mjs`
   - Output (trimmed): `ℹ tests 38`, `ℹ pass 38`, `ℹ fail 0`, `ℹ skipped 0`, `ℹ duration_ms 299.373758`
   - Covers `release-checks.mjs` (marker exact-name matching, real local `git ls-remote`, sticky `apiSawIncomplete`, wait/header aggregation, sanitized errors, deadline API retry, workflow YAML contract, per-commit concurrency), `promotion-preflight.mjs` (11/11), and `scripts/security-defaults.test.mjs` (4/4).
2. Targeted fixture probe running real `listMarkers` + `waitForReleaseChecks` against a temporary local git repo (using `bun` from a neutral working directory; no network, no repo edits):
   - `real-markers+api-403 => PASS (release markers, 0s)`
   - `real-markers+api-404 => PASS (release markers, 0s)`
   - `real-markers+api-401 => PASS (release markers, 0s)`
   - `real-markers+api-bad-json-shape => PASS (release markers, 0s)`
   - `real-markers+api-absent-then-403 => REFUSE (...GitHub API: not finished; latest lookup could not be read (HTTP 403; HTTP 403)...nothing will be activated.)`
   - `real-markers+api-pending-then-403 => REFUSE (...GitHub API: not finished; latest lookup could not be read (HTTP 403; HTTP 403)...nothing will be activated.)`
   - `real-markers+api-failure => REFUSE (Required workflow ci.yml ended with failure.)`
   - `real-markers+api-403-and-failure => REFUSE (Required workflow ci-windows.yml ended with failure.)`
   - `git-unreadable+api-403 => REFUSE (...git failed with 128...nothing will be activated.)`
   - `wrong-sha-marker+api-green => REFUSE (The marker refs/release-checks/windows/<sha> points at another commit; nothing will be activated.)`
   - Confirms both fail-closed paths AND the exact gap Dot flagged: any local writer's refs pass immediately at `0s` whenever the API never observes absence/pending (including 401/404/bad JSON), with no provenance or rerun freshness check.

## Not proven

1. **Real `release-marker` jobs on `main`** (`.github/workflows/ci.yml`, `.github/workflows/ci-windows.yml`): both are gated by `if: github.event_name == 'push' && github.ref == 'refs/heads/main'`. After merging to `main`, someone with GitHub access must wait for both workflows to succeed on `<sha>` and run `git ls-remote origin "refs/release-checks/*/<sha>"`; proof is both exact refs pointing to `<sha>` with green `Release marker` and `Release marker (Windows)` job logs.
2. **Real Cloudflare Workers Builds production run**: cannot run without Cloudflare access. On the first production push build after merge, check the Workers Builds log for `Required Linux and Windows push checks passed for <sha> (read from: release markers).` (note: `read from: GitHub API` does not prove markers worked).
3. **Anonymous `git ls-remote` rate-limit behavior on shared Cloudflare egress**: cannot be simulated locally; only real production build logs under load show whether GitHub throttles git reads.
4. **Provenance & freshness guarantees Dot requested**: cannot be proven for this design as written—nothing cryptographically binds a marker to a workflow run ID or invalidates it on rerun (requires a design/policy decision or owner acceptance).
5. **Fresh mergeability and sensitive-change review gate**: someone with GitHub access must verify `gh pr view 375 --json mergeable,mergeStateStatus,statusCheckRollup`, run CI against `main`, and post an independent review on `dd02cf8a2d7e71e1ca9279f450e1910b7811606c` containing `Sensitive review by <agent>: <what was checked>`.

## Sensitive read findings

Read in full: `.github/workflows/ci.yml`, `.github/workflows/ci-windows.yml`, `deploy/cloudflare/release-checks.mjs`, `deploy/cloudflare/deploy-existing.mjs`, `deploy/cloudflare/promotion-preflight.mjs`, `deploy/cloudflare/promotion-preflight.test.mjs`, `deploy/cloudflare/RELEASE-VALIDATION.md`, `scripts/security-defaults.test.mjs`.

1. **High (design/gate weakening — intentional trade-off, unapproved on head):** `deploy/cloudflare/release-checks.mjs` accepts `refs/release-checks/{linux,windows}/<sha>` with no provenance, signature, or run ID; any actor or job with `contents: write` can create them. Markers are never deleted or invalidated, so a rerun that fails, cancels, or is pending passes immediately if every API poll returns `403` (or `401`/`404`/malformed JSON).
2. **Medium (gate weakening on permanent HTTP errors):** In `deploy/cloudflare/release-checks.mjs`, non-transient API errors (`400`, `401`, `404`, `422`) and malformed JSON (`!Array.isArray(body?.workflow_runs)`) changed from immediate permanent refusals to `Unreadable`, allowing markers to pass (reproduced above for `401`, `404`, and `{ message: 'unexpected' }`). In `manualGithub` / `promotion-preflight.mjs` mode these still throw and refuse.
3. **Low (env inheritance in `listMarkers`):** `execFile('git', ['ls-remote', ...], { env: { ...process.env, GIT_TERMINAL_PROMPT: '0' } })` passes the full parent env (including `CLOUDFLARE_API_TOKEN` when called from `deploy-existing.mjs`, plus any `GIT_*` / credential-helper vars) to `git`. Errors do not print `stderr` or raw URLs, and `deploy-existing.mjs` validates `repo`, though `waitForReleaseChecks` itself does not.
4. **Low (static check scope in `scripts/security-defaults.test.mjs`):** The relaxed rule isolates `contents: write` strictly to `release-marker` (exact `needs:`, exact `if:`, single write permission, no `uses:`, no `npm`, no extra jobs after it), which is solid, but does not inspect the shell body for `secrets.` or disallowed `gh api` methods/endpoints.
5. **Low (silent marker-job failure & stale PR description):** `continue-on-error: true` keeps the workflow green if marker creation fails (falls back to API). Also, the PR body still describes the pre-`apiSawIncomplete` rule, though committed docs match the code.
6. **Secrets / publishing / permissions check (clean):** In both `ci.yml` and `ci-windows.yml`, `contents: write` is isolated to `release-marker` (`needs: check` / `check-windows`, `push` to `refs/heads/main` on the repository only, no checkout, no `uses:`, no `npm`, only `${{ github.token }}`). The script only calls `POST .../git/refs` (create-only) and `GET .../git/ref/...` (read-only). It cannot publish to Cloudflare, read repository secrets, or alter test-job permissions (still `contents: read`, `persist-credentials: false`).
