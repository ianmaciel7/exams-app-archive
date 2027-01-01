**Save status:** The read-only sandbox rejected both approval requests to write `result-deploy.md` with “approval request failed.” The report is printed below. No repository files were changed and no network was used.

# Workers Builds diagnosis for f2edf6bc

## 1. Post-upload steps, in order

Paths are relative to `deploy/cloudflare/`. D denotes `deploy-existing.mjs`.

| Step | File:line | Operation |
|---|---|---|
| 1 | D:94–98,106–109 | Check Wrangler exit, parse JSONL and validate uploaded version ID. |
| 2 | D:110–118 | Fetch uploaded version and verify all existing bindings and values. |
| 3 | D:120–123 | Manual promotion only. Recheck push gates and main via `release-checks.mjs:4` and `promotion-main-guard.mjs:2`. |
| 4 | D:124–125,41–53 | Verify routing and ensure the original version remains active at 100%. |
| 5 | D:126,94–98 | Run `wrangler versions deploy <id>@100% --yes`. A lost response or nonzero exit after server acceptance could fail despite activation. |
| 6 | D:127,29–38, `route-policy.mjs:2–9` | **After activation**, fetch `/subdomain` and require `enabled=true`, `previews_enabled=false`. Network, HTTP, JSON, API or assertion errors can fail immediately. |
| 7 | D:128–132 | Log activation and synchronously remove temporary files. Cleanup errors can fail an already-live deployment. |

Steps 1–4 precede activation. No rollback or smoke test follows activation. Wrangler 4.173.1 source was unavailable locally.

## 2. Most likely failure

**Evidence:** `checks-f2edf6bc.json` contains one Workers Builds run, 17:18:04–17:27:27 UTC, with empty failure text and dashboard links only. The reported 17:27:23 modification does not prove activation or identify the deployed SHA.

**Leading hypothesis:** A transient final routing read at **D:127**, assuming this SHA went live. It is the only explicit remote check after Wrangler succeeds, has no retry and can fail within four seconds. The 30-second timeout alone cannot explain that interval.

Routing already passed at D:124. `RELEASE-VALIDATION.md:18–20` says deployment leaves routing unchanged. The December 29 incident remains unconfirmed.

## 3. How to confirm

Cloudflare → open-artifacts → Builds → production build `62e76a4e-241f-477d-acab-c5af999e2579`.

Match the uploaded version ID against the 100% deployment and `Tested release f2edf6bc…` in Deployments (`RELEASE-VALIDATION.md:24–28`).

- `Cloudflare preflight failed` with `/subdomain`, or `Expected workers.dev` at D:127 confirms step 6.
- `Wrangler failed: versions deploy` points to step 5.
- `Activated version` proves step 6 passed. Inspect cleanup and subsequent build logs.

## 4. Smallest proposed fix

If transient reads are confirmed, replace only D:127’s GET with bounded retries after 1 and 2 seconds for network errors, HTTP 429 or 5xx. Expose HTTP status at D:37 for classification.

Keep the strict routing assertion outside retries and fail on exhaustion. Never repeat activation. No fix applied.