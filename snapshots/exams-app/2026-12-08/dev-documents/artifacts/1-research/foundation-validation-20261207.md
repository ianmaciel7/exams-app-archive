# Foundation follow-up validation — 2026-12-07

Scope: issue #246, branch 246-foundation. No application implementation, new dependencies, merge or approval inferred.

## Compact board layout

The four oversized boards were repacked using their original section memberships, preserving all original element identities, arrow endpoints, assets and non-geometry fields. Displaced children were restored to their original section-relative positions where necessary; sections were enlarged to enclose their members. Packing uses estimated geometry, not a guarantee of native renderer bounds. Each plan was first applied to an isolated byte-preserved board copy with the native whiteboard CLI; all four check results returned no findings. Live native conditional batch writes then verified every element against the planned geometry and previous non-geometry fields.

| Board | Before extent (approx.) | After extent (approx.) | Geometry updates |
|---|---|---|---:|
| 03 Learning & Assessment | 23,720 × 44,537 | 34,360 × 17,575 | 254 |
| 04 Knowledge & Workspace | 21,880 × 59,076 | 39,240 × 19,696 | 303 |
| 08 Visual Foundations & Brand | 21,660 × 26,754 | 27,190 × 15,036 | 167 |
| 10 Design Systems & Source Kits | 21,740 × 30,340 | 32,220 × 16,450 | 81 |

805 elements updated, then three existing back-to-index links repositioned in free visible gaps (03/04/10). The [reversible geometry map](boards/layout-maps/compact-20261207.json) records before/after coordinates and changed dimensions. Local ignored copies contain the pre-change boards. This is an improvement, not complete detail-level visual approval. The 5% native minimum zoom still prevents some large boards from fitting entirely at 1600 × 1000, and native rendering clamps some large sections to 8,000 units. Do not infer that all original internal overlap and text wrapping issues are resolved.

## Interactive browser evidence

[Structured Chromium results](foundation-browser-validation-20261207.json), using the existing installed Playwright and Chromium without adding project dependencies:

- All twelve index cards opened the intended thematic artifacts by actual clicks.
- All 13 boards loaded; every stored element ID appeared in the DOM and the same DOM ID list reappeared after reload. Extra DOM entries include rendered arrow representations.
- All 93 HTML embeds had a native iframe with nonempty rendered text or media. This does not establish visual fidelity or correct behavior for every embedded interaction.
- All 12 return links opened the index via keyboard Enter. Three initially offscreen return links were relocated using native conditional writes; actual pointer-click retests passed on all three at 1600 × 1000.
- Native PNG export produced valid PNG files for all 13 boards, including the previously failing Knowledge & Workspace board after compaction. Exports of 03/04/10 predate the final return-link position change; the contest-board export predates its updated summary. Native whiteboard type 0.1.0 declares PNG as its image export; PDF is not a declared whiteboard export. Local screenshots and export files are stored in the ignored browser-validation folder, not published.
- Native export saves into Downloads without Playwright's download event. The earlier timeouts were reconciled against actual PNG headers, dimensions and SHA-256 hashes, not treated as failed exports when files existed.

The [full integrity audit](foundation-audit-20261207.json) after layout checks 1,082 original IDs, 302 original blob hashes, 4,991 moved source hashes and all 38 classified non-geometry differences: zero errors. Three migration tests pass.

## Historical source links

[Reconciliation](historical-link-reconciliation.csv) covers all 163 previously reported missing relative links: 65 exact paths in the pinned Exams Archive revision, 80 exact paths in the preserved upstream Obsidian revision trees, 1 local extension-normalized target, 5 currently resolving relative paths, 10 documentation examples and 2 external URLs misclassified as local links. No entries remain unclassified. The external destinations were identified from pinned trees or original link syntax, not all fetched live. Historical source files remain byte-identical; use the explicit reconciliation targets rather than altering original evidence.

## Contest documents and privacy

[Public metadata manifest](contest-public-metadata-20261207.csv) contains 110 non-sensitive metadata records. Rehashing confirmed the 178 local PDFs (75 DATAPREV and 103 PPSA; 8,978 pages). A complete 178-entry metadata inventory is retained outside Git, including 68 records withheld from the public manifest for privacy review. Sixty PDF hashes match historical official-download manifest entries. Official-role and answer-key correspondence is separately documented in the [contest audit](contest-documents-audit.md).

Two local JPEGs with filenames suggesting answer sheets decode successfully and share one hash. They remain outside Git; contents, candidate identity and authenticity were not verified. No private image, candidate result or PDF was committed. Board 02 now displays current counts and audit gaps. The separate PPSA candidate-only booklets and standalone preliminary/amended keys require authorized access.

## Source provenance and governance

[Source provenance review](source-provenance-review.csv) covers 4,991 migration-map files; 767 have exact hash-linked provenance records and 3,950 have a nearby license/notice file among 14 such files. These are evidence pointers, not license applicability determinations. Both Exams App and Exams Archive are public and have no repository-wide GitHub license. All source redistribution statuses remain REVIEW_REQUIRED. Do not infer permission from a public URL or adjacent license.

Root governance documents are present; private vulnerability reporting was verified enabled in the previous follow-up. Optional files: LICENSE and any redistribution policy require an owner decision; CHANGELOG is not applicable until a real release; SUPPORT.md, CODE_OF_CONDUCT.md, CODEOWNERS and additional templates are deferred rather than inventing policies, reviewers or duplicating CONTRIBUTING/AGENTS. Claude Code import syntax and installed version were verified earlier; an actual model-session memory load is not established.

## Remaining acceptance gates

- Owner acceptance of the linked-board alternative and current layout, including visual review at detail zoom. Native minimum zoom/clipping and mobile/touch interaction are not fully validated.
- Verify all third-party redistribution rights and unresolved provenance; no new source content was published as part of this follow-up. Choose a private storage policy for material whose redistribution is not permitted.
- Obtain candidate-only PPSA materials through an authorized candidate account, reconcile role-specific document variants, and complete document-level verification as appropriate.
- Keep a recoverable off-machine backup under owner-authorized storage; the public remote branch preserves tracked data but not ignored private files. Actual Claude session instruction loading remains unverified.

These are explicit acceptance blockers, not completed checks. Foundation remains open; no automatic merge or closure.

## Additional verification: full package, Claude Code and mobile

- [Whole-package audit](contest-full-package-summary-20261207.json): 259 files, 249 loose PDFs with 181 distinct hashes and 8,990 unique-PDF pages; all opened successfully. Three distinct PDFs outside the reference subtree were added to the private inventory. Every ZIP member duplicates an existing loose file. See the [contest audit](contest-documents-audit.md) for the five named Library uploads and their verification limits.
- Claude Code 2.1.336: an actual print-mode session with no tools, no MCP servers, project settings only, plan permissions and no session persistence correctly recalled the canonical research root and the specific historical _agent/edits.json read-side effect from AGENTS.md. Exit 0. This supersedes the earlier statement that actual instruction loading was unverified. Root documents and relative links were checked, GitHub private vulnerability reporting is enabled. Filename-pattern checks are not a comprehensive content-level secret audit.
- [Mobile test evidence](foundation-mobile-validation-20261207.json): all 13 boards rendered in Chromium's iPhone 13 emulation (390 x 664; document width 390). Three initially visible links opened by tap, including the index-to-contest link. Hand-mode panning made all 12 return links visible; tapping in Hand mode did not navigate. After switching to Select, only two of the 12 returns opened via tap; ten attempts timed out. At the native 5% floor, several links are roughly 16 x 2.8 pixels. Mobile direct-tap acceptance remains blocked. Use the local master index and separate browser tabs on desktop; do not infer mobile usability from keyboard navigation or desktop export.
- Remaining gates: owner acceptance, detailed visual fidelity/native mobile limitations, rights/provenance, candidate-only documents and exact version/hash gaps, and authorized private off-machine backup. No automatic closure or merge.

## Final technical reconciliation

- [Local navigation directory](boards/local-directory.html) and [browser evidence](foundation-directory-validation-20261207.json): all 13 linked boards opened by touch and returned through browser Back in mobile emulation. Keyboard navigation passed. The directory uses 52px targets and localhost: it is a same-host alternative, not remote access or a fix for native canvas clipping.
- [Content-level screening](foundation-secret-screen-20261207.json): 6,633 tracked text files, zero candidates for the five tested patterns. This is not a comprehensive historical, binary, or entropy-based scan.
- [Source rights classification](source-rights-classification-20261207.json) and [upstream evidence](icon-upstream-verification-20261207.json): 3,797 SVGs and three license files match the pinned upstream Git blobs exactly. The per-file provenance CSV now records those matches. Obsidian developer documentation is flagged for restricted-collection review; the code-snippet exception does not license the whole document. 1,118 other records remain unresolved. Retain applicable notices; do not redistribute restricted material.
- Candidate-only PPSA materials, unresolved third-party rights, owner acceptance of visual layout and authorized off-machine private backup remain acceptance gates. No new private contest documents or third-party source files are included in this publication.
- Concurrent board 10 edits and local runtime changes were preserved separately and excluded from the evidence commits. Prior committed board audit results do not validate those new edits.

## Current-branch integrity reconciliation

- On ai/dobwvko2z-foundation, repaired the native Radix Icons embed e830 after runtime truncation at 16,384 characters. Split into two native embeds of 6,602 and 12,482 characters, respectively, retaining all 18 original SVG cells in their original order and the source/footer text. The isolated native checker returned no findings, then conditional native writes and read-back verified the live documents.
- The e580 text wrap adjustment from 9,900 to 8,000 was reconciled with the same runtime wrap limit already documented for other text elements; text content remains unchanged.
- [Current full integrity audit](foundation-audit-current-20261207.json): 1,082 original IDs present exactly once, 302 original blob records, 4,991 source hashes checked, 12 index targets, zero errors. The audit verifies exact reconstruction of both Radix halves, not merely a field allowlist. All three migration tests passed.
- [Source disposition register](source-disposition-20261207.csv) identifies all remaining 1,190 restricted or rights-unverified records by source group. Treat them as reference-only, with no further redistribution until applicable rights are established. Existing repository history has not been removed or made private; this register is a handling policy, not permission or remediation of existing exposure.
- Candidate-only documents and private off-machine backup still require authorized access or an approved destination. Native mobile canvas limitations and owner visual acceptance remain separate from the passing integrity audit.

## Final live rendering and upstream follow-up

- [Current Chromium render evidence](foundation-current-render-validation-20261207.json): all 13 boards loaded with no missing stored element IDs. The two repaired Radix iframes each rendered nine complete SVGs and the expected labels. This validates DOM rendering, not owner approval of every layout or mobile canvas interaction.
- [Obsidian Help pinned upstream verification](obsidian-help-upstream-verification-20261207.json): all 63 local help records match their original Git blob hashes. The pinned upstream tree has no root license notice; contribution instructions do not establish blanket redistribution permission. The provenance register now records those exact matches while keeping the rights status unresolved.
- Preserve the 1,190 restricted or unverified source records as references; do not further distribute them without applicable rights. Existing public history is not remediated by this policy. Candidate-only PPSA materials and a private off-machine backup destination remain unavailable without explicit access or destination authorization.
