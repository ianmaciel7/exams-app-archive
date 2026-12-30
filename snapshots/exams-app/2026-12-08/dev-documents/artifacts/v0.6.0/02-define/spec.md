# v0.6.0 - Learning Analytics - Define

Review candidate 0.1 \| 2026-12-07 \| Issue #208 \| Milestone #13

Status: **review candidate, not approved.** The owner delegated every Define decision for v0.6.0 to Claude and will review at the end (owner message, 2026-12-07). Each choice below is therefore recorded as "decided by Claude, pending owner review"; none is an owner approval. Issue #208 stays open until the owner reviews this document. No Ideation, design, implementation or validation is authorized or claimed by this Define.

## 1. Problem, goal and scope

After v0.1.0 to v0.5.0 the owner can read, answer, practice, take timed mock exams and review questions, but cannot yet see what that history says: where errors concentrate, whether results are improving, whether goals are met and whether reviewed material is retained. Without that view the history cannot guide what to study next, which is the purpose of the product. The goal of v0.6.0 is a set of interactive, read-only reports derived from the recorded history, in which every number can be traced to the questions and attempts that produced it. Success means correct, explainable numbers and honest handling of small or missing data in the cumulative personal-use prototype, not production readiness.

In scope: reports by period, discipline, subject, board (banca), exam (prova) and question type; attempts, correct, incorrect and accuracy; time; evolution over time; goals; retention; period comparison; sample size indication; strengths and weaknesses; recurring errors; drill-down to questions and attempts; accessible table equivalents for every chart; empty, partial and error states; metric definitions derived from history and versioned.

Out of scope: official grades, notices, cutoffs and projections (v4.x); any prediction, ranking against other people, community statistics, AI-written insight or study recommendation; editing, deleting or importing history; creating goals or changing the review algorithm (owned by v0.3.0 and v0.5.0); persistent notebooks, collections or custom groupings; export or sharing of reports; knowledge graph, notes, flashcards; visual CRUD or importer; authentication, backend, database or production infrastructure. No framework, chart library, color, layout measurement or animation decision is made in Define. Native Open Artifact Page remains the prototype target; this Docs artifact is the requirements deliverable.

## 2. Inherited requirements and dependencies

v0.2.0 to v0.5.0 Defines are being written in parallel and are not yet approved. v0.6.0 therefore consumes the minimal source-event contract in section 5 and marks every predecessor-dependent rule as provisional. If a predecessor Define is later approved with different semantics, the predecessor wins for source data and this document adjusts only derived-metric definitions, through a new metric version (BR-01, D-18).

| Source | Inherited requirement or decision | Effect on v0.6.0 |
| --- | --- | --- |
| [#158 / v0.1.0 Define](../../v0.1.0/02-define/spec.md) | Stable question identity separate from display order and session response; correction only against a verified key; annulled, ungraded and unsupported are not incorrect; source is read-only; no real exam content in tracked files. | Outcome classes and denominators (BR-03); no regrading (BR-04); synthetic fixtures only (NFR-05). |
| [#164 Validation](https://github.com/ianmaciel7/exams-app/issues/164) | Independent probe of the real DOM, evidence without real exam text, no approval implied by passing checks. | Acceptance criteria are written to be verifiable by DOM and data comparison. |
| [#174 Design System](https://github.com/ianmaciel7/exams-app/issues/174) | Cumulative approved system; documented components, states and accessibility; no duplicate equivalents. | Reuse existing components; the Data Visualization component (catalog item 28) and any missing component are requested in v0.6.0 Design System, not invented here. |
| [#175 Motion Design](https://github.com/ianmaciel7/exams-app/issues/175) | Functional motion only, interruption, reduced motion. | Chart and panel transitions are optional and must respect reduced motion (NFR-07). |
| [#197](https://github.com/ianmaciel7/exams-app/issues/197) / [#245](https://github.com/ianmaciel7/exams-app/issues/245) | Single choice is the only verified format for both pilots; fixture schema v1; attempts store question, interaction, option and key revisions. | Question type filter has one real value for pilots; attempt snapshots feed history. |
| [#248 MIG-01 to MIG-20](https://github.com/ianmaciel7/exams-app/issues/248) | Versioned contracts, deterministic upgrade, integrity checks, historical records authoritative. | Metric definitions are versioned and rebuildable (FR-17, AC-17); MIG-05, MIG-06, MIG-14 and MIG-19 apply as listed in the issue. |
| [#198 / v0.2.0](https://github.com/ianmaciel7/exams-app/issues/198) | Classification filters and metadata vocabulary for discipline, subject, board, organ, exam, role, year and format. | Same dimensions and the same value vocabulary in analytics filters. |
| [#201 / v0.3.0](https://github.com/ianmaciel7/exams-app/issues/201), [#185](https://github.com/ianmaciel7/exams-app/issues/185) | Attempt history, goals, continuity between sessions. | Primary source of attempts and goals (provisional). |
| [#204 / v0.4.0](https://github.com/ianmaciel7/exams-app/issues/204) | Timed mock exams, scoring per exam rules, results history. | Source of recorded time and mock-exam context (provisional). |
| [#206 / v0.5.0](https://github.com/ianmaciel7/exams-app/issues/206), [#196](https://github.com/ianmaciel7/exams-app/issues/196) | Scheduled review of existing questions, review outcomes, retention. | Source of review events and retention (provisional). |
| [Milestone #13 roadmap](https://github.com/ianmaciel7/exams-app/milestone/13) | Content is prepared externally; no persistent custom groupings; official grades and cutoffs belong to v4.x. | Resolves the "v3.x" wording in the issue text (D-01). |

## 3. Functional requirements

| ID | Requirement | Source |
| --- | --- | --- |
| FR-01 | A Learning Analytics area is reachable from the existing workspace navigation. Opening it shows the overview for the default period and scope without a fake route or intermediate page; it follows the sidebar rules of v0.1.0 FR-11. | #208, #158 |
| FR-02 | Period control with presets (last 7 days, last 30 days, last 90 days, all time) and a custom start and end date. Default is last 30 days. Dates use the device time zone. A future date or an end before the start is rejected with guidance and the previous valid period is kept. The selected period is always displayed in text. | #208 |
| FR-03 | Filters for discipline, subject, board (banca), exam (prova) and question type. Values within one dimension combine as OR and different dimensions as AND. Options come only from values present in the history. Missing classification appears as an explicit "Unclassified" value, never hidden or guessed. Active filters are visible, individually removable and clearable together; the result count is always shown. | #208, #198 |
| FR-04 | Core metrics: graded attempts, correct, incorrect, accuracy, distinct questions attempted. Ungraded, annulled and unsupported attempts are reported separately and excluded from accuracy (M-01 to M-06). | #208, #158 |
| FR-05 | Attempt basis control: "all attempts" (default) or "first attempt per question". Every metric states the basis in use. | D-04 |
| FR-06 | Time metrics (total, mean and median per question) use only durations present in the source events and always state coverage (for example "time recorded for 40 of 55 attempts"). Missing time is never estimated; with no time data the section shows an explicit empty state. | #208, #204 |
| FR-07 | Evolution chart of attempts and accuracy per bucket: day for periods up to 35 days, week up to 180 days, month beyond. Buckets without attempts are shown as gaps, not zero. Buckets below the sample threshold are visibly marked. | #208 |
| FR-08 | Goals: read-only progress against goals defined in v0.3.0, with attainment for each bucket and for the period. No goal creation or editing here. Without goals the section shows an empty state naming where goals are defined. | #208, #201 |
| FR-09 | Retention: review volume (completed and overdue as recorded) and retention rate (M-09) for the period and filters, with sample size. Without review events the section shows an empty state. | #208, #206 |
| FR-10 | Period comparison: the selected period against the immediately preceding period of equal length (default) or a custom comparison period. Show both values, the difference in percentage points and both sample sizes. No "improved" or "worsened" wording when either side is below the threshold; show "insufficient sample" instead. No baseline data shows "no comparison period data". | #208 |
| FR-11 | Sample indication: every rate is shown with its n. A rate whose group has fewer graded attempts than the threshold (10, D-05) is visibly muted, labelled "insufficient sample" and excluded from rankings and comparisons. No significance or confidence claim is made. | #208 |
| FR-12 | Strengths and weaknesses: up to five lowest-accuracy and five highest-accuracy groups at discipline or subject level and at board and exam level, restricted to groups at or above the threshold. Ties break by larger n, then name. Labelled "relative to your own history". | #208 |
| FR-13 | Recurring errors: questions with at least two incorrect graded attempts in the scope, ordered by number of incorrect attempts, showing whether the latest attempt was correct. Reuses the drill-down destination. | #208, product intent |
| FR-14 | Drill-down: every metric value, chart point or bucket, breakdown row and ranking row opens the exact questions and attempts behind it. The count of listed attempts equals the number shown. Each attempt shows time stamp, context (exam browsing, practice, mock exam, review), selected option, outcome, key revision and recorded duration when present. Each question links to its existing question page; filters and period are preserved and restored on return. | #208 |
| FR-15 | Breakdown tables by discipline and subject hierarchy, board, exam and question type with attempts, correct, incorrect, accuracy and n; sortable by any column with keyboard support. | #208 |
| FR-16 | Every chart has an equivalent data table with the same numbers, units and caption, reachable from a visible control; meaning is never conveyed by color alone. | #208, NFR-02 |
| FR-17 | Reports are computed from historical records at view time. Each metric has an identifier and version, and a "how this is calculated" disclosure shows definition, denominator and exclusions. Derived values are not a source of truth, are reproducible deterministically and never alter history. | #208, #248 |
| FR-18 | States: empty history, empty result for the current filters, partial data (missing time, goals, reviews or classification), loading only when real work occurs, and error for an invalid or unsupported event schema. An error in one report does not block the others, and the reason is stated. | #208, #158 FR-13 |
| FR-19 | Analytics are strictly read-only: no action edits, hides, deletes or regrades attempts. | #208 |
| FR-20 | Period, filters, basis, selected view and scroll are kept while navigating to drill-down and elsewhere in the session. Persistence across sessions follows the mechanism approved in v0.3.0; analytics adds no storage of its own for derived values. | #208, #201 |
| FR-21 | Responsive behavior on desktop, tablet and narrow mobile: charts adapt, wide tables scroll locally, no essential control is hidden or hover-only. | NFR-03 |

## 4. Business rules, metrics and report states

BR-01. Historical attempt, review, goal and mock-exam records are authoritative. Reports are derived, versioned and rebuildable. A change to a metric definition creates a new metric version and never rewrites history; the displayed version is visible (FR-17).

BR-02. Only an explicit Answer submission is an attempt. Draft selections and eliminations are not. A mock-exam answer counts when the exam is finished or time ends according to the v0.4.0 rule (provisional).

BR-03. Outcome classes are correct, incorrect, ungraded, annulled and unsupported. Accuracy uses only correct and incorrect. The other classes appear as separate counts and are never merged into incorrect.

BR-04. Outcomes are the ones stored with each attempt against the key revision then in force. A later key revision does not regrade past attempts; drill-down may flag that the key was revised since.

BR-05. Time is used only when recorded. It is never inferred from timestamps between attempts, and attempts without time are excluded from time metrics and counted in the coverage text.

BR-06. A period assigns an attempt by its submission time converted to the device time zone; the start day and end day are inclusive. The previous period for comparison has the same number of days and ends the day before the selected start.

BR-07. Rates are shown as whole percentages rounded half up, with the exact fraction (correct of graded) in the table and drill-down; differences are computed from unrounded values and shown in percentage points. Buckets and groups without data show a dash, never 0%.

BR-08. The first-attempt basis uses each question's first graded attempt in the whole history; it counts in a period only if that attempt falls in the period and passes the filters.

BR-09. Groups at or above the threshold of 10 graded attempts are reportable. The threshold is one named parameter shown in the disclosure and is not a statistical claim.

BR-10. Reports describe only the owner's recorded behavior. No text predicts a result, states mastery or knowledge, compares with other people or official scores, or recommends content.

BR-11. Reconciliation invariant: for any displayed count, the drill-down lists exactly that many attempts, and totals across a complete breakdown equal the overview total. Unclassified is part of every breakdown so totals reconcile.

BR-12. Classification comes only from fixture metadata (v0.1.0 contract and v0.2.0 vocabulary). No taxonomy, discipline or subject is invented for a question lacking one.

Metric definitions (all version 1, provisional on the source-event contract):

| ID | Metric | Definition | Exclusions |
| --- | --- | --- | --- |
| M-01 | Graded attempts | Count of attempts with outcome correct or incorrect | ungraded, annulled, unsupported |
| M-02 | Correct | Count of attempts with outcome correct | none |
| M-03 | Incorrect | Count of attempts with outcome incorrect | none |
| M-04 | Accuracy | M-02 divided by M-01 | groups with M-01 = 0 show a dash |
| M-05 | Non-graded attempts | Counts of ungraded, annulled and unsupported, separately | none |
| M-06 | Distinct questions | Count of distinct question identifiers with at least one attempt | none |
| M-07 | Time | Sum, mean and median of recorded durations; coverage = attempts with duration / attempts | attempts without duration |
| M-08 | Goal attainment | Buckets (or the period) meeting the goal / buckets with an active goal | buckets without an active goal |
| M-09 | Retention rate | Successful scheduled reviews / graded scheduled reviews; success follows the v0.5.0 outcome mapping (provisional: correct on a scheduled review) | reviews not graded, unscheduled practice |
| M-10 | Period delta | Accuracy (or another rate) of the selected period minus the comparison period, in percentage points | either side below the threshold |
| M-11 | Recurring error | Question with at least two incorrect graded attempts in scope | questions with one incorrect attempt |

| View state | Trigger | Behavior |
| --- | --- | --- |
| Empty history | No attempts exist | Explanation and a link to an existing way to answer questions; no charts |
| Empty result | Filters or period match nothing | Zero counts, active filters shown, one-step clear; no 0% |
| Partial | Time, goals, reviews or classification missing | Affected section shows explicit empty or unclassified state; other sections work |
| Ready | Data present | Overview, charts and tables with disclosure |
| Error | Invalid or unsupported event schema | Report names the reason, keeps other reports, never reads partial data silently |

## 5. Data and fixture contract

Source events consumed (conceptual minimum, not a committed schema, provisional until v0.3.0 to v0.5.0 are approved). Attempt: attemptId, questionId, questionRevision, interactionRevision, examId, sourceId, context (browse, practice, mock exam, review), submittedAt with offset, selected option identifiers, outcome, keyRevision, durationMs optional. Classification per question: board and exam from source metadata; discipline, subject and question type when present. Goal: identifier, period type, target, validity interval. Mock-exam session: sessionId, start, finish, time limit, scoring result per v0.4.0. Review event: reviewId, questionId, scheduledFor, reviewedAt, outcome. Derived report models are computed, not stored as authority.

The v0.1.0 session responses carry no time stamps and no duration, so a persistent attempt history from v0.3.0 is a hard dependency for any real report. If persistence between sessions is not proven in the Open Artifact (v1.0.0 obligation), v0.6.0 is demonstrated on a synthetic history and the limitation is recorded.

Fixtures: a deterministic synthetic attempt-history fixture, generated by a script from a recorded seed, labeled synthetic, containing no real exam text, no real personal history and no source answers. It must cover at least 90 days; several disciplines and subjects; two boards and several exams; all five outcome classes; repeated attempts and recurring errors; attempts with and without duration; questions without classification; a key revision after an attempt; groups above and below the threshold; a period with no attempts; goals met and missed; scheduled reviews with success and failure; and a second version (an upgraded schema) from which the same reports must rebuild identically. Real pilot data (DATAPREV 2026 CNS003 Type 1, 70 questions; PPSA 2025 public matrix, 60 questions) provide only real question identity, exam and board metadata; their sources carry no discipline or subject classification, so those appear as Unclassified unless a later verified fixture supplies it. No taxonomy is invented. Rights restrictions of v0.1.0 D-07 continue to apply.

## 6. Non-functional requirements

| ID | Requirement | Verification target |
| --- | --- | --- |
| NFR-01 | Correctness and traceability | Independent recomputation of every displayed metric from the fixture, and the BR-11 invariant, match exactly. |
| NFR-02 | Accessibility | WCAG 2.2 AA applicable checks; table equivalent for every chart; keyboard access to points and rows; text or shape in addition to color; accessible names for filters and states; screen-reader announcement when results change. |
| NFR-03 | Responsive reading | Desktop, tablet, narrow mobile and landscape; no global horizontal overflow; local scrolling for wide tables. |
| NFR-04 | Performance | Recomputing reports after a filter or period change on a representative fixture of 20,000 attempts targets p95 at or below 250 ms after load, measured in Validation with device and browser recorded; no result is claimed here. |
| NFR-05 | Privacy and rights | Only synthetic history in tracked files; no real attempt history, candidate data, credentials or unlicensed content. |
| NFR-06 | Determinism and versioning | Same input and metric version always give the same output; the displayed version identifies the definition. |
| NFR-07 | Motion | Chart and panel transitions, if any, are functional, interruptible and disabled under reduced motion. |
| NFR-08 | Locale | Dates, numbers and percentages use pt-BR formatting consistent with the prototype interface; documents remain in English. |
| NFR-09 | Scope integrity | No feature of another release, no production infrastructure, no dependency chosen in Define. |

## 7. Acceptance criteria (not executed)

| ID | Given / when / then | Requirements |
| --- | --- | --- |
| AC-01 | Given the synthetic history, open Learning Analytics; the overview for the last 30 days appears with period text, basis, active filters and result count; no fake route. | FR-01, 02, 03, 05 |
| AC-02 | Change the period by preset and by custom dates; a future date or an end before the start is rejected and the previous period is kept; all figures update together. | FR-02, BR-06 |
| AC-03 | Combine filters across discipline, subject, board, exam and type; OR within a dimension, AND across; Unclassified is selectable; clear all restores the period scope. | FR-03, BR-12 |
| AC-04 | Compare displayed graded, correct, incorrect, accuracy and distinct counts with an independent recomputation; ungraded, annulled and unsupported are separate and absent from accuracy. | FR-04, BR-03, NFR-01 |
| AC-05 | Switch to first-attempt basis; counts equal each question's first graded attempt in the history that falls in the period; the basis is shown on every metric. | FR-05, BR-08 |
| AC-06 | With mixed duration coverage, time metrics use recorded durations only and display coverage; with no durations an explicit empty state appears. | FR-06, BR-05 |
| AC-07 | Evolution uses the stated bucket size per period length, shows gaps for empty buckets and marks buckets below the threshold; the table equivalent matches the chart. | FR-07, 16, BR-07 |
| AC-08 | Goals show attainment per bucket and period from v0.3.0 goals; with no goals the empty state appears; no goal can be created or edited. | FR-08 |
| AC-09 | Retention rate and review volume match recomputation from review events; with no reviews the empty state appears. | FR-09, M-09 |
| AC-10 | Period comparison shows both values, difference in points and both n; with a side below the threshold or no data it shows "insufficient sample" or "no comparison period data", never a direction word. | FR-10, FR-11 |
| AC-11 | Groups below the threshold are muted, labelled and absent from rankings and comparisons; threshold value is visible in the disclosure. | FR-11, BR-09 |
| AC-12 | Strengths and weaknesses list at most five each, ordered with the stated tie rule, labelled relative to the owner's history; recurring-error questions match M-11. | FR-12, 13 |
| AC-13 | From each of a total, a chart bucket, a breakdown row and a ranking row, drill-down lists exactly the counted attempts; each shows the required fields; return restores period, filters, basis and scroll. | FR-14, 20, BR-11 |
| AC-14 | Every chart has an equivalent table reachable by keyboard; no meaning depends only on color; tables sort by keyboard. | FR-15, 16, NFR-02 |
| AC-15 | Empty history, empty result, partial data and an unsupported event schema each show the specified state; other reports remain usable and no partial data is read silently. | FR-18 |
| AC-16 | After any interaction in analytics, attempt, review and goal records are byte-identical to before; no control edits, hides or regrades history. | FR-19, BR-01 |
| AC-17 | Rebuild reports from the original and the upgraded fixture; counts, denominators, accuracy, retention and drill-down references are identical, and any intentional metric-version difference is documented. | FR-17, NFR-06, MIG-05, 06, 14, 19 |
| AC-18 | A key revised after an attempt does not change the stored outcome in any report; drill-down flags the revision. | BR-04 |
| AC-19 | On 390x844, 960x432 and 1280x800, charts adapt, wide tables scroll locally, no essential control is hidden or hover-only; keyboard, touch and screen-reader paths work. | FR-21, NFR-02, 03 |
| AC-20 | At 20,000 attempts, filter changes recompute within the target on a recorded device; reduced motion disables non-essential transitions; no text predicts, ranks against others, quotes official scores or recommends content. | NFR-04, 07, BR-10 |

All acceptance criteria are planned, not passed. Test fixtures are synthetic and labeled. Validation evidence belongs to the v0.6.0 Validation issue (#210).

## 8. Decisions recorded by Claude (pending owner review)

| Decision | Resolution (decided by Claude, pending owner review) | Reason |
| --- | --- | --- |
| D-01 Official grades and cutoffs | Out of scope and assigned to v4.x. The issue text says v3.x; the milestone roadmap decision of 2026-12-07 says v3.x is knowledge management and v4.x holds official grades, notices and cutoffs. | Follows the later, explicit roadmap. |
| D-02 What is an attempt | Explicit Answer submission only. | Consistent with v0.1.0 FR-06. |
| D-03 Default period | Last 30 days, presets 7, 30, 90, all time, plus custom dates. | Recent behavior is the useful default for study planning. |
| D-04 Basis | All attempts by default, first attempt per question as a switch. | Repetition inflates accuracy; the owner needs both. |
| D-05 Sample threshold | 10 graded attempts per group, a single named parameter. | Simple, visible, no false statistical claim. |
| D-06 Comparison | Previous period of equal length, or a custom one. | Predictable and easy to explain. |
| D-07 Buckets | Day up to 35 days, week up to 180, month beyond. | Keeps roughly 5 to 35 points per chart. |
| D-08 Time | Only recorded durations, with coverage; never inferred. | No invented data. |
| D-09 Regrading | None; stored outcome stands, key revision is flagged. | Preserves historical meaning and MIG integrity. |
| D-10 Retention | Share of successful graded scheduled reviews; mapping provisional on v0.5.0. | v0.5.0 owns review semantics. |
| D-11 Fixtures | Deterministic synthetic history; no real personal history in Git. | Privacy and rights (D-07 of v0.1.0). |
| D-12 Goals | Read-only display of v0.3.0 goals. | Goal management belongs to v0.3.0. |
| D-13 Recurring error | At least two incorrect graded attempts in scope. | Smallest rule that shows repetition. |
| D-14 Accessible alternative | Mandatory table for every chart. | Issue requirement and WCAG practice. |
| D-15 Folder | artifacts/v0.6.0/02-define/, the stage folder of artifacts/STAGES.md; #208 and the milestone text still say 1-define. | One stage standard applies to every release. |
| D-16 Missing classification | Explicit Unclassified bucket in filters and breakdowns. | Totals reconcile and nothing is guessed. |
| D-17 Number format | pt-BR for dates, numbers and percentages. | Matches the prototype interface. |
| D-18 Predecessor conflicts | Approved predecessor Defines win for source data; v0.6.0 revises derived metrics under a new version. | Avoids rewriting upstream decisions. |
| D-19 Performance target | p95 at or below 250 ms for 20,000 attempts, measured later. | Recomputation is heavier than the 100 ms of v0.1.0 simple interactions. |

## 9. Risks and open questions

| ID | Risk or question | Handling |
| --- | --- | --- |
| R-01 | v0.2.0 to v0.5.0 Defines are unapproved; source events may change. | Provisional contract (section 5); reconcile on their approval (D-18). |
| R-02 | Real pilot sources have no discipline or subject classification, so discipline reports are sparse on real data. | Unclassified bucket; synthetic fixture covers the full model; classification stays out of scope until a verified fixture supplies it. |
| R-03 | Small samples can mislead. | Threshold, muted values, n everywhere, no significance claims. |
| R-04 | Persistence between sessions is unproven in Open Artifact; without it real history cannot accumulate. | Record the limitation; demonstrate on synthetic history; v1.0.0 must prove persistence. |
| R-05 | Time data may not exist for most attempts. | Coverage display and explicit empty state. |
| R-06 | Metric definitions may drift between releases. | Metric ids and versions, MIG rebuild test (AC-17). |
| R-07 | Wording could imply mastery or prediction. | BR-10 and AC-20 check. |
| Q-01 | Should the owner prefer a different threshold, default period or recurring-error rule? | Owner may change any D-xx at review; values are single parameters. |

## 10. Traceability and completion gate

- [x] Dependencies and inherited requirements mapped, including decisions and sources from #164, #174 and #175 (section 2).
- [x] Scope, exclusions, data and fixtures, states, flows, rules and verifiable acceptance criteria written and recorded in a native Docs artifact.
- [ ] Scope, exclusions, fixtures, states, flows and acceptance criteria confirmed with the owner. Pending: the owner delegated the decisions and will review at the end.
- [ ] Owner approval of this Define recorded. Pending.
- [ ] Predecessor Defines v0.2.0 to v0.5.0 approved and reconciled with section 5. Pending.

Primary issue: https://github.com/ianmaciel7/exams-app/issues/208 ; milestone: https://github.com/ianmaciel7/exams-app/milestone/13 ; related: #164, #174, #175, #185, #196, #197, #198, #201, #204, #206, #245, #248.
