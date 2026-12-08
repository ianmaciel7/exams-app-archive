# Foundation retrospective code and security review

Reviewed merged PR #251 (head 1522c58ffcf3084fe677eb268af5b5bae75f9a19, merge 43a60915dc67381332abadcb5af9490581d00e58). This is a targeted retrospective review, not an independent GitHub approval or a full penetration test.

## Findings and remediation

- The historical migration tool still referenced the retired research directory. Corrected both paths and added a regression test using the actual archived source and index.
- Historical replay could default to a live destination. Apply now requires an explicit isolated target and rejects known historical/live migration destinations. Isolation still requires caller verification; native writes were not replayed.
- Manifest audit accepted arbitrary paths and duplicate destinations. Restrict paths to the canonical source tree, including resolved-path containment, and reject duplicate destinations. Add regression tests to CI.
- Root guidance incorrectly implied dev must remain at the initial commit after Foundation was merged. Updated the guidance and historical tag designation.

## Security review

GitHub reports the repository private and Pages disabled (Pages API returned 404). Earlier independent Foundation integrity CI passed. Gitleaks 8.30.1 scanned 35 commits reachable from the reviewed dev commit and returned 32 candidates: 26 in the SHA-256 move manifest (match ranges include the recorded digest) and six in historical third-party HTML captures. Three of the latter are JWT-shaped values with deployment-related claims, two are token-shaped values and one is associated with a script nonce/signature. No credential validity or privileges were tested. Treat these six as potentially sensitive third-party capture data; do not execute or redistribute the original HTML, publish the research, or disclose token values. The source collection is already private and subject to the existing reference-only restrictions. No claim is made that prior public copies were retracted, or that any third-party token was revoked. The owner must coordinate with the respective provider if actual credential exposure is suspected; do not alter immutable historical source bytes or rewrite history without a separate authorized remediation plan.

The scan report remains local and redacted. This review does not establish absence of secrets in binary files, historical refs outside dev, or third-party credentials. Existing license, native runtime, candidate-only document and visual limitations remain in the acceptance record.

## Verification

Five Node migration tests and two Python audit regression tests passed. Native writes were not executed. The follow-up PR must pass the Foundation integrity workflow; the previous PR's green check does not validate new changes. No merge or independent approving review is inferred.
