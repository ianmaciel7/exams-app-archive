# Foundation acceptance and handoff

Date: 2026-12-07. Issue #246. Working branch: ai/dobwvko2z-foundation.

## Verified delivery

- [Integrity audit](foundation-audit-current-20261207.json): zero errors; 1,082 original element IDs, 302 original blob records and 4,991 source hashes preserved. Three migration tests pass.
- [Live rendering](foundation-current-render-validation-20261207.json): all 13 boards render; 18/18 Radix SVGs restored. [Local navigation](foundation-directory-validation-20261207.json): 13/13 links open and return in mobile emulation.
- [Contest inventory](contest-full-package-summary-20261207.json): 259 files; 181 distinct readable PDFs. Public role matrices and available official keys verified as documented in the contest audit.
- Owner authorized resolving the remaining acceptance gates, including making Exams App private despite possible Pages impact. The repository is private; the separate backup repository is private, owner-only and has no Pages site. Exams Archive remains unchanged and public.
- Both off-machine ZIP assets in the owner-only foundation-20261207 backup release have GitHub-reported SHA-256 digests identical to the locally verified archives. Contest archive: 369,126,682 bytes, SHA-256 07f3d2d0a74ee948fd1c0f2f2b6794f5f4b63b4a23d50e09c21b99ffa3f78db5. Reference recovery archive: 354,211,617 bytes, SHA-256 6164205b6e5791bfaca80f5048dc6371bce5ff1f160dcc3c1829ba84aa2fa99d, covering 1,191 records including the notice.

## Accepted exceptions and ongoing restrictions

The owner's authorization is the basis for the Foundation handoff with the following documented exceptions, not a claim that missing evidence exists or that third-party rights have been granted.

- Use the 13 linked native boards and same-host accessible directory in place of unsupported native tabs. Native minimum zoom, detail clipping and direct touch behavior remain runtime limitations. DOM checks do not certify every visual detail.
- Candidate-only PPSA materials and unresolved exact-version/hash gaps remain unavailable or unverified. Use verified available sources only; do not infer an answer key or access candidate accounts without authorization.
- Retain rights-unverified or restricted materials for reference only; do not redistribute without applicable permission. [Source disposition register](source-disposition-20261207.csv) records 1,190 such items. Privacy reduces current exposure but does not grant rights, retract prior copies or remediate separate repositories. GitHub Pages still responded publicly after the visibility change; no new research deployment was performed. Do not publish restricted research through Pages.
- No license for the project as a whole is inferred. No application implementation, release, or automatic merge is authorized by Foundation acceptance.

The Foundation delivery is accepted with these limitations for personal research use. Leave dev unchanged and preserve the remaining roadmap issues.
