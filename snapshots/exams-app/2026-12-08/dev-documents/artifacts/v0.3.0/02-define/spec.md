# v0.3.0 - Daily Practice - Define

Draft Define baseline 0.1 | 2026-12-07 | Issue #201 (with #185) | Milestone v0.3.0

Status: **drafted by Claude under the owner's blanket delegation ("choose yourself; I will review at the end", 2026-12-07). Every decision below is "decided by Claude, pending Ian's review". Nothing here is an approval by the owner.** The issue checklist stays open until the owner reviews this document. Define does not choose layout, colors, components, animations or production architecture.

## 1. Problem, goal and scope

After v0.1.0 (read and answer real questions) and v0.2.0 (discover and select questions), the owner still has to decide manually what to study each day, loses the trail of what was answered when the page closes, and cannot easily return to what was missed. v0.3.0 turns the question workspace into a daily practice loop: set up a short practice session, answer, review mistakes and hits, find questions never answered, track a simple daily goal, and resume exactly where the work stopped, even after closing the page. Success means a personal-use prototype where yesterday's work is visible today, not a production service.

In scope: practice session setup and resume; configurable automatic question selection (#185); manual selection; daily goal; attempt history; review of mistakes and hits; list of unanswered questions; durable local continuity between sessions.

Out of scope (belongs elsewhere or excluded): timers, mock exams, scores, official grades and cutoffs (v0.4.0, v4.x); spaced repetition, due dates, review scheduling and rating controls (v0.5.0); reports, charts, period or topic analytics, retention curves (v0.6.0); named notebooks, collections, saved lists, notes, flashcards, tagging; streaks, badges, rankings, reminders and notifications; accounts, authentication, backend, multi-device sync, export, sharing; AI selection or explanation; CRUD or visual importer of exams/questions; global settings screen (v0.4.0 at the earliest); any new question interaction type beyond #197's verified single choice. Native Open Artifact page; no Next.js, Firebase, backend or production infrastructure.

## 2. Inherited contracts and dependencies

- v0.1.0 (#158, #197, #245, #164, #174, #175): single Question identity, stable IDs, read-only fixtures (schema v1, 130 items: DATAPREV CNS003 Type 1 and PPSA public matrix), single-choice states, explicit Answer, source-backed correction, sidebar contract, accessibility and motion gates. Preserve the approved Design System, identity, components and motion; v0.3.0 is a delta, not a rebuild.
- v0.2.0 (#198, Define still open at the time of writing): search, filters, sorting and counts for selecting questions. v0.3.0 consumes a selected set of question IDs from it **only if v0.2.0 Define approves that output**; until then the practice pool is limited to exam and status (see D-07). No v0.2.0 requirement is restated or changed here.
- Later releases reuse this one: v0.4.0 reuses the selection preference and temporary session; v0.5.0 may reuse the preference for scheduled review without anticipating its algorithms; v0.6.0 reads the attempt history. The history record (section 4) must therefore be complete enough to be read later but is not an analytics model.

## 3. Functional requirements

| ID | Requirement | Source |
| --- | --- | --- |
| FR-01 | Provide an entry point to Daily Practice from the existing workspace. Placement is an IA decision; the v0.1.0 exam reading flow stays unchanged and reachable. | #201, milestone 12 |
| FR-02 | Practice setup shows today's goal progress, the active session to resume (if any), the pool choices and the selection mode. Opening it never starts or modifies a session by itself. | #201 |
| FR-03 | A practice session is a temporary ordered list of question IDs (no copies, no collection). One active session at a time. | #185, D-01 |
| FR-04 | Pool choices: Unanswered, Mistakes, or Both, restricted to the loaded exams (or to the v0.2.0 selected set when approved). Each choice shows its real count; a count of zero is shown as such. | D-06, D-07 |
| FR-05 | `Select questions automatically` switch, off by default, with on/off states and a visible description of what it does. Always explicit; never answers or advances for the user. | #185 |
| FR-06 | Automatic on: the user sets the quantity; the system fills the session from the chosen pool without duplicates, in the deterministic order of D-08, no AI. Manually chosen questions are kept and count toward the quantity. | #185, D-08 |
| FR-07 | Automatic off: the user adds and removes questions manually from the pool, with a live count and an explicit confirmation before starting. | #185 |
| FR-08 | Selection review before start: count, list in session order, removal of any item, insufficiency notice ("N of M available", never padded), empty state, and a clear Start action. Toggling the switch never silently replaces or discards selections and never changes a session already in progress. | #185 |
| FR-09 | During a session the existing Question behavior applies (select, eliminate, Answer, correction, Retry per v0.1.0, with the history change in BR-04). Session shows position (n of N) and answered count. | #158 |
| FR-10 | Finishing (last question submitted) or leaving early shows a plain summary: answered, correct, incorrect, ungraded, annulled, left unanswered. No score, grade or percentage ranking. | D-10 |
| FR-11 | Resume: on reopening, an interrupted session is offered with Resume (restores page, question, draft selection, eliminations) or Discard (explicit confirmation). Resume never auto-submits. | D-09 |
| FR-12 | Daily goal: one numeric target of questions per day, adjustable inline, default 10, range 1 to 200. Shows progress today and a distinct reached state. Counts per D-04. No streak. | #201, D-04 |
| FR-13 | Attempt history: every submitted answer is stored as an immutable attempt. A question view can list its previous attempts (date, selected option, outcome, key revision). | #201, D-05 |
| FR-14 | Review mistakes and hits: lists questions by latest graded outcome (incorrect or correct), grouped by exam, showing the previous answer and the official key with provenance. A review can start a new practice session from the listed questions. | #201, D-06 |
| FR-15 | Unanswered list: questions that have no submitted attempt; a draft selection does not count as answered. Can start a practice session from it. | #201, D-06 |
| FR-16 | Clear practice data: one explicit action, scoped to all practice data (history, goal progress, active session), with a confirmation that states what will be deleted. Source fixtures are never touched. | D-11 |
| FR-17 | Storage failure or unsupported store version: show a clear notice, keep the app usable in memory for the current session and never overwrite or silently lose existing stored data. | D-12 |
| FR-18 | Empty, first-use, loading, insufficient-data and error states for every list above. No invented progress or sample history shown as the owner's own. | NFR-05 |

## 4. Business rules, data and state contract

BR-01. Question identity, exam identity, source revision, fixture schema and practice records stay separate. Practice data references questions by exam ID + stable question ID + question revision and never copies content. A new source or key revision never rewrites past attempts; attempts keep the revision they were made against.

BR-02. A session holds ordered question IDs, no duplicates, built from either manual picks, automatic picks or both. Edits to the selection are allowed only before Start. After Start the list is frozen; adding questions mid-session is not offered.

BR-03. The automatic switch is a preference of the session setup, remembered as the last used value, default off. It affects only the setup of the next session. Turning it off keeps the current selection as a manual starting point; turning it on keeps manual picks and fills only the remaining slots.

BR-04. Retry (v0.1.0) is revised as follows: Retry resets the editable state of that question for the current session and the next submission creates a **new** attempt. Earlier attempts are never deleted or edited. This supersedes the v0.1.0 statement that Retry discards the previous result; it is the only v0.1.0 rule changed by this release, and it is a deliberate owner-delegated divergence recorded in D-05.

BR-05. Latest graded outcome of a question = the outcome of its most recent submitted attempt whose key status is graded. Annulled and ungraded attempts are kept in history, never counted as correct or incorrect, and are excluded from Mistakes and from "correct" counts. Missing, withdrawn or ambiguous keys follow v0.1.0 FR-07.

BR-06. Day boundary for the goal: the device's local calendar day. A change of time zone is not reconciled retroactively.

BR-07. Continuity: session state and attempts are saved after each meaningful change (selection, elimination, submission, page) so closing the page loses at most the change in progress. Source content is never modified.

BR-08. The store is versioned (store schema v1), independent from fixture schema v1. Unknown newer versions are rejected without altering stored data; opaque unknown fields are preserved. Technology for the store is a design/implementation decision and must not require a server.

BR-09. Synthetic demonstration history, when needed for review or empty-state demos, is explicitly labeled synthetic, stored apart from real attempts, and removable with the Clear action. Real exam content and personal records are never invented.

Minimal conceptual records (not a committed schema): attempt {attemptId, sessionId?, examId, questionId, questionRevision, selectedOptionId, eliminatedIds, outcome (correct, incorrect, ungraded, annulled), keyRevision?, submittedAt}; session {sessionId, orderedQuestionIds, selectionMode (manual, automatic, mixed), pool, createdAt, status (active, finished, discarded), position, drafts}; practiceGoal {dailyTarget}; preference {automaticSelection, lastQuantity, lastPool}.

| From | Action | To / result |
| --- | --- | --- |
| No session | Start with valid selection | Active session at question 1 |
| No session | Start with empty or invalid selection | No session; guidance shown |
| Setup, switch off | Turn on | Manual picks kept and pinned; remaining slots await fill |
| Setup, switch on | Turn off | Selection unchanged and becomes manual |
| Setup, switch on, pool smaller than quantity | Fill | Fill with all available; insufficiency notice; user may Start or adjust |
| Active | Submit answer | Attempt stored; goal progress updated per D-04 |
| Active | Close page / reopen | Resume or Discard offered |
| Active | Discard (confirmed) | Session ended without deleting stored attempts |
| Active, last submitted | Finish | Finished; summary shown |
| Submitted | Retry | Editable again; next submission is a new attempt |
| Any | Clear practice data (confirmed) | History, goal progress and active session removed; fixtures untouched |

## 5. Non-functional requirements

| ID | Requirement | Verification target |
| --- | --- | --- |
| NFR-01 | Source fidelity and traceability inherited from v0.1.0. | Compare against fixtures; key provenance stays visible in review. |
| NFR-02 | Responsive reading and controls on narrow mobile, tablet, desktop and landscape; no global horizontal overflow. | Same viewports as v0.1.0 AC-11 plus setup and review screens. |
| NFR-03 | WCAG 2.2 AA applicable checks; the switch exposes name, description and state; counts and goal progress have text equivalents; keyboard, touch, visible focus, reduced motion. | Real DOM and screens in #203. |
| NFR-04 | Continuity: no state loss across reload, navigation, resize, theme, and rapid toggling. | Interrupt and resume cases. |
| NFR-05 | Data honesty: all counts derive from stored attempts and loaded fixtures; no fabricated metrics. | Cross-check counts against stored attempts. |
| NFR-06 | Privacy: practice data stays on the device; no network dependency, credentials or analytics. | Inspect the runtime; no outbound data calls. |
| NFR-07 | Maintainability: clear boundary between source fixtures and practice store; versioned store. | Review of data model. |
| NFR-08 | Performance and motion: p95 local interaction <= 100 ms after load on a recorded device; selecting up to the full 130-item pool without perceptible delay; all feedback follows approved motion tokens. Measured in #203; no result claimed here. | #203 trace. |
| NFR-09 | Scope integrity: no excluded item in section 1; no component outside the approved Design System without a recorded gap. | Feature and component inventory. |

## 6. Acceptance criteria (planned, not executed)

| ID | Given / when / then | Requirements |
| --- | --- | --- |
| AC-01 | First use with no history: setup opens with goal at 0 of 10, pool counts equal the loaded questions (all Unanswered, zero Mistakes), clear empty states, no fabricated data. | FR-02,04,18; BR-09 |
| AC-02 | Switch defaults to off; with it off the user picks questions manually, sees the live count and must confirm before Start. | FR-05,07,08 |
| AC-03 | Switch on, quantity 10, pool Unanswered: exactly 10 distinct questions are selected in the D-08 order; repeating the fill gives the same list. | FR-06; BR-02 |
| AC-04 | Switch on with 3 manual picks and quantity 10: the 3 remain and 7 are added without duplicates. Turning the switch off keeps all 10; nothing is replaced. | FR-06,08; BR-03 |
| AC-05 | Pool smaller than quantity: fill takes all available, shows "N of M available", does not pad, and Start remains possible. Empty pool disables Start with an explanation. | FR-08 |
| AC-06 | Start session, answer 3, close the page, reopen: Resume offered at the saved question with drafts and eliminations; Discard needs confirmation and keeps the attempts already stored. | FR-11; BR-07 |
| AC-07 | Submit correct, incorrect, ungraded and annulled cases: each creates one attempt; goal counts per D-04; annulled and ungraded never appear in Mistakes or as correct. | FR-12,13; BR-05 |
| AC-08 | Retry a submitted question and answer again: two attempts exist; the question's latest graded outcome is the newer one; the older attempt remains visible. | BR-04; FR-13 |
| AC-09 | Review mistakes: lists exactly the questions whose latest graded outcome is incorrect, with previous answer and official key plus provenance; starting a session from it creates the matching session. | FR-14 |
| AC-10 | Unanswered list excludes questions with a submitted attempt and includes questions with only a draft selection. | FR-15 |
| AC-11 | Reaching the goal shows the reached state once per day; raising or lowering the goal updates progress at once; at local midnight a new day begins at 0. | FR-12; BR-06 |
| AC-12 | Clear practice data requires confirmation naming what is deleted; afterwards history, progress and session are gone, fixtures intact, and first-use state returns. | FR-16 |
| AC-13 | Simulated storage failure and an unknown store version: notice is shown, app works in memory, stored data is not altered. | FR-17; BR-08 |
| AC-14 | Regression: all v0.1.0 acceptance criteria (AC-01 to AC-17) still hold, and v0.2.0 discovery behavior, once approved. | #158, #198 |
| AC-15 | Keyboard, touch and screen reader paths cover the switch, quantity, manual add/remove, Start, Resume/Discard, goal, review lists; no hover-only action, no color-only state. | NFR-03 |
| AC-16 | Viewports 390x844, 960x432, 1280x800, zoom, light/dark if supported, reduced motion; real DOM and screens captured. | NFR-02,03,08 |
| AC-17 | Inspect features and runtime: no excluded item, no server or network data call, no new dependency, no redistribution of gated content. | NFR-06,09 |

Fixtures: the 130 source-verified items stay read-only. Test histories are synthetic and labeled. All criteria are planned, not passed; evidence belongs to #202 and #203.

## 7. Decisions - decided by Claude, pending Ian's review

| ID | Decision | Rationale and alternative |
| --- | --- | --- |
| D-01 | A session is a temporary list of question IDs, not a notebook or collection. | Milestone 12 and #185 exclude collections; reuse in v0.4.0. |
| D-02 | Persistence is local to the device (no server); mechanism left to design and implementation. | Contract excludes backend; milestone requires continuity between sessions. This supersedes v0.1.0 D-05 (in-session only) for practice data only. |
| D-03 | One active session at a time. | Simpler resume and no merge rules; multiple sessions can be revisited later. |
| D-04 | Daily goal counts distinct questions with at least one submitted attempt that day, excluding annulled; retries of the same question do not add. Default 10, range 1 to 200, adjustable inline. No streak or reminder. | Avoids gaming by retry; streaks are gamification outside scope. |
| D-05 | Retry keeps old attempts and creates a new one on resubmission (BR-04). | The milestone requires attempt history; the v0.1.0 clear-on-retry rule would erase it. |
| D-06 | Mistakes = latest graded outcome incorrect; Unanswered = no submitted attempt; ungraded and annulled are excluded from both. | Never fabricate correctness (v0.1.0 FR-07). |
| D-07 | Pool: Unanswered, Mistakes or Both, limited to loaded exams or the v0.2.0 selected set once approved. Discipline, banca and other facets depend on v0.2.0 and are not defined here. | Avoids duplicating or contradicting #198. |
| D-08 | Automatic order is deterministic: exam in sidebar order, then source question order; mistakes are listed before unanswered when the pool is Both. No random shuffle, no weighting by difficulty or schedule. | Testable and explainable; scheduling is v0.5.0. |
| D-09 | Resume offers Resume or Discard; it never auto-submits; Discard keeps stored attempts. | Protects history. |
| D-10 | Session end shows plain counts only; no score or percentage ranking. | Scores and mock exams belong to v0.4.0; analytics to v0.6.0. |
| D-11 | Clear practice data is all-or-nothing and confirmed; no per-attempt delete or edit in this release. | Keeps history trustworthy; finer control can follow. |
| D-12 | Storage failure falls back to in-memory use with an explicit notice. | No silent loss. |
| D-13 | Automatic selection preference scope is the next practice session setup and it is remembered; default off; no global settings screen before v0.4.0. | #185 initial proposal. |
| D-14 | Time spent per question is not recorded; only the submission time. | Timers are v0.4.0 and analytics v0.6.0. |
| D-15 | Folder path is 02-define, following v0.1.0 D-08, although milestone 12 text still says 1-define. | Consistency with the existing release. |
| D-16 | Delivered here as Markdown (spec.md). Conversion to a native Open Artifact Docs document is pending because it must be done with Open Artifact on the owner's PC. | The v0.1.0 Define used the native Docs plus spec.md mirror. |

## 8. Risks and open questions for the review

- v0.2.0 Define is not approved yet, so the pool and filter input (D-07) may need adjustment once it is.
- BR-04/D-05 changes one v0.1.0 rule; the v0.1.0 prototype, wireframes and validation evidence must be updated by the design stages if the owner accepts it.
- The 10-per-day default, the 1 to 200 range, the no-shuffle order and the all-or-nothing clearing are judgment calls the owner may want to change.
- Local-only storage means data is lost if the browser data is cleared; no export is offered in this release.

## 9. Traceability and completion gate

Sources: #201 (this Define), #185 (automatic selection), milestone 12, #198 (v0.2.0), v0.1.0 spec.md and acceptance-reconciliation.md, roadmap contract of milestones 1, 2, 3 and 13. References listed in the issues (Anki, LearnHouse, Moodle, H5P, Flowplan and others) are research inputs only and were not evaluated for this draft.

- [x] Scope, exclusions, data, states, rules and acceptance criteria drafted (by Claude).
- [x] Inherited requirements and dependencies mapped (section 2).
- [x] Doubts, risks and decisions recorded (sections 7 and 8).
- [ ] Owner review and approval of this Define (pending).
- [ ] Native Open Artifact Docs version of this document (pending, D-16).

Primary issue: https://github.com/ianmaciel7/exams-app/issues/201 ; related: https://github.com/ianmaciel7/exams-app/issues/185 , https://github.com/ianmaciel7/exams-app/issues/198 , https://github.com/ianmaciel7/exams-app/issues/158 ; milestone: https://github.com/ianmaciel7/exams-app/milestone/12 . Downstream: #202 (Prototype), #203 (Validation).
