# v0.4.0 - Assessment - Define

Define baseline 0.2 (draft for owner review; reconciled with the merged v0.2.0 and v0.3.0 Define baselines) \| 2026-12-07 \| Issue #204 \| Milestone #2

Status: draft delivered for review. The owner delegated every open decision of this release to the author ("choose yourself, I will review at the end", 2026-12-07). Each choice below is therefore recorded as **decided by Claude, pending Ian's review**. None of it is an approval by the owner, and no downstream design, implementation or validation result is claimed. The #204 checklist stays open until the owner reviews this baseline.

## 1. Problem, goal and scope

Through v0.3.0 the owner studies one question at a time with immediate correction. That does not train the exam situation: a fixed set of questions, a clock, no feedback until the end, skipped and doubtful questions, a final score. v0.4.0 adds assessment sessions (mock exams) on top of the approved question flow. The prototype stays a cumulative, personal-use native Open Artifact Page with simulated or externally prepared data; success means a faithful, uninterrupted exam journey on desktop and mobile, not production readiness.

In scope:

- Two kinds of mock exam: **official** (one preloaded exam, every item in source order) and **custom** (a set selected through the inherited v0.2.0 filters and the v0.3.0 automatic or manual selection, without duplicates).
- Setup with a review of the selection, optional time limit and the scoring rule that will apply.
- An assessment session: countdown or no-limit timer, question navigator, skip, mark for review, change or clear an answer until delivery, explicit delivery, automatic delivery on expiry, abandon.
- Correction only after delivery; score by the rule attached to the exam; result summary; read-only review of every question with the official key status; assessment history.
- Distinction between study mode (immediate feedback, inherited) and assessment mode (no key before delivery).

Out of scope for v0.4.0: persistent notebooks or collections (a selection exists only for the session it configures); scheduled or spaced review (v0.5.0); performance analytics, trends and error patterns across attempts (v0.6.0); official grades, cutoff scores, eliminatory minimums, ranking and projections (v4.x); creating, editing or importing questions or exams in the UI; shuffling; proctoring or anti-cheating; multiple simultaneous sessions; multi-user, accounts, backend, database, payments, production infrastructure; AI; exporting or printing results. No framework, vendor, component, color, layout measurement, animation or architecture decision belongs in Define.

## 2. Inherited baseline (continuity contract, issue #187)

This release is a delta of the approved previous prototype, not a rebuild. Predecessors are read in semantic order: v0.1.0 (#158 spec baseline 0.3, #197, #245, #248; Design System #174, motion #175; prototype #168; validation #164), v0.2.0 (#198) and v0.3.0 (#201, #185). The v0.2.0 and v0.3.0 Define baselines are merged in dev (`artifacts/v0.2.0/02-define/spec.md`, `artifacts/v0.3.0/02-define/spec.md`) and are read here as drafts delegated to Claude and pending the owner's review, like this one. This document defers to them for their own capabilities and states in section 4 exactly which of their rules it relies on (open item OI-01).

| ID | Inherited capability | Origin | Treatment in v0.4.0 | Evidence required later |
| --- | --- | --- | --- | --- |
| IH-01 | Question is one object with stable ID, revision, source number, ordered content blocks, shared stimulus and media; source order authoritative; no raw HTML | v0.1.0 FR-03, BR-01, BR-05 | Reused unchanged inside the session | Regression check in #187 |
| IH-02 | Single-choice response, selecting changes draft only | v0.1.0 FR-04, BR-02 | Reused; correctness hidden until delivery | AC-04 |
| IH-03 | Reversible elimination (scissors); eliminating a selected option clears it | v0.1.0 FR-05 | Reused as a draft aid inside the session; counted in no score | AC-05 |
| IH-04 | Explicit Answer, key feedback, annulled and ungraded handling, key provenance labels; Retry now creates a new attempt without erasing earlier ones | v0.1.0 FR-06, FR-07, BR-03, BR-04, D-04; v0.3.0 BR-04, D-05 | Per-question Answer and Retry are replaced by session delivery; the same outcome vocabulary and provenance labels are used after delivery; attempts are recorded at delivery (FR-21) | AC-09, AC-10, AC-23 |
| IH-05 | Paginated question list with page navigation | v0.1.0 FR-09, D-03 | Study mode only. The session uses a one-question-at-a-time or list view chosen in Ideation; Define fixes only the navigator contract (FR-08) | Design stages |
| IH-06 | Sidebar contract: open by default, dock or drawer, one toggle, no rail, focus restoration | v0.1.0 FR-11, BR-08 | Unchanged; assessment entries are added without a second shell | AC-17 |
| IH-07 | Exam metadata, counts, provenance and labels; no invented relations | v0.1.0 FR-01, FR-02, L01 | Reused for exam identity in setup, result and history | AC-01 |
| IH-08 | Fixture schema versioning, rejection of unknown versions, isolated deterministic upgrade | v0.1.0 FR-15, #245, #248 MIG-05, MIG-06, MIG-14, MIG-17 | Extended to assessment records (FR-17, AC-19) | AC-19 |
| IH-09 | Combinable filters, search, ordering, counts, empty and error states; the filtered result set is a temporary selection (DQ-10, D-10); no spoilers before Answer (BR-15) | v0.2.0 #198 | Consumed read-only by custom setup; BR-15 extends to setup, navigator and announcements of an assessment | AC-03, AC-04 |
| IH-10 | Automatic or manual session selection, pool choices Unanswered, Mistakes or Both, deterministic order (D-08), no duplicates, review before start, preference default off and remembered (BR-03, D-13) | v0.3.0 #185, FR-03 to FR-08 | Reused for custom setup; assessment adds only its own count and time inputs and shares the preference | AC-03 |
| IH-11 | Immutable per-question attempt history, durable local store with its own schema version (BR-07, BR-08, D-02), in-memory fallback on storage failure (FR-17, D-12), clear-data action (FR-16, D-11) | v0.3.0 #201 | Assessment records are a new record kind in the same store; attempts are written at delivery | AC-12, AC-18, AC-23 |
| IH-12 | Light and dark theme, reduced motion, touch and keyboard operation, accessible names | v0.1.0 NFR-03, #174, #175 | Applies to every new control | AC-16 |
| IH-13 | No server; local persistence only. v0.1.0 D-05 (in-session only) is superseded for practice data by v0.3.0 D-02 | v0.1.0 D-05, v0.3.0 D-02 | Assessment data uses the same local mechanism (D-09) | AC-12 |

Divergences from an approved predecessor require an explicit decision. Three exist in this release and are decided in section 8: D-02 (study Answer and Retry do not appear inside an assessment), D-08 (a question that belongs to an active assessment shows no key in study mode) and D-15 (assessment resume never waits for the owner after the deadline, unlike v0.3.0 D-09, which never auto-submits a practice session).

## 3. Functional requirements

| ID | Requirement | Source |
| --- | --- | --- |
| FR-01 | Offer an Assessment area with three states: set up a new mock exam, resume the active one, and see history. At most one assessment is active at a time; starting another while one is active asks to resume or abandon the active one. | #204, D-07 |
| FR-02 | Official mock exam: choose one preloaded exam; the session contains exactly its available items in source order, with the exam's identity, available count and, if known, official total. A subset dataset is labelled as a subset. | #204, v0.1.0 BR-06 |
| FR-03 | Custom mock exam: build the set from the inherited v0.2.0 filters and the v0.3.0 selection (pool choices Unanswered, Mistakes or Both; automatic on or off, default off). The selection contains no duplicate stable question IDs, shows the selected count, reports insufficient or empty pools and lets the owner remove or add questions manually before starting. Starting freezes the set; changing it later never alters a running or finished session. | #204, #185, #198 |
| FR-04 | Eligibility: a custom set contains only questions whose interaction is supported (single choice). Questions without a verified key and annulled questions are eligible and are counted according to FR-12; eligibility never depends on key status, and setup shows no per-question or aggregate key status (v0.2.0 BR-15). Unsupported formats and malformed items are listed as excluded with the reason, never silently dropped. Instruction-only blocks are not questions. | v0.1.0 BR-06, FR-14 |
| FR-05 | Setup shows before starting: kind, exam or filter summary, question count, time limit, scoring rule with its provenance and verification status (the maximum score is shown only after delivery, because it would reveal annulled or ungraded items), and the study versus assessment difference (no correction until delivery). Start is disabled with an explanation when the set is empty or the limit is invalid. | #204 |
| FR-06 | Time limit is optional. With a limit the timer counts down; without one it counts up. An official duration is offered as the default only when it is verified in a cited source; otherwise there is no default and no invented duration. The owner may set minutes in whole numbers, at least 1. | D-04 |
| FR-07 | Timer: derived from timestamps (start and deadline), not from ticks, so that tab visibility changes, throttling and reload do not change the remaining time. There is no pause. Remaining time is visible during the session. When the limit is reached the session is delivered automatically (FR-11) and the owner is told why. | D-05 |
| FR-08 | Navigator: every question is reachable by number from any position, with a state for each: current, unanswered, answered, skipped, marked for review (independent flag that combines with the others). The navigator also shows totals for answered, unanswered, skipped and marked. Previous and next are available and bounded. | #204 |
| FR-09 | Skip and mark: Skip is an explicit action that moves on without answering and flags the question as skipped until it is answered; the skipped question stays reachable. Mark for review is a toggle independent of answered state. Both survive navigation, resize and reload recovery. | #204 |
| FR-10 | Responding: select, replace, eliminate and restore alternatives follow the inherited rules. The response stays editable until delivery. No correctness, key, explanation or colour hint is shown before delivery, including in the DOM, accessible text or any announcement. Clearing an answer must be possible; the inherited elimination of the selected option satisfies this, and Design may add a dedicated control. | IH-02, IH-03, BR-04 |
| FR-11 | Delivery: an explicit Deliver action opens a confirmation that states the number of unanswered, skipped and marked questions and remaining time; confirming finalizes the session. Delivery is idempotent: a double activation, or a click that races with expiry, produces exactly one finalized result. After delivery responses and timing are read-only. | #204, D-06 |
| FR-12 | Correction and scoring happen only at delivery, against the answer-key revisions and scoring rule frozen at session start (BR-A2). Outcomes per question are correct, incorrect, blank, annulled, ungraded (no verified key). Annulled and ungraded items are never reported as correct or incorrect. The score follows the attached scoring rule (section 5); it is labelled "official rule" only when the rule is verified from a cited source, otherwise "prototype count, not an official score". | #204, D-03 |
| FR-13 | Result: score and maximum under the rule, counts of correct, incorrect, blank, skipped-at-delivery, marked, annulled and ungraded, percentage of graded items correct, time used and time limit, end reason (delivered, expired, abandoned) and exam or selection identity. No cutoff, approval status, ranking or projection. | #204, v0.4.0 scope |
| FR-14 | Post-delivery review: every question can be opened read-only with the response, eliminations, official key status and provenance label, and any explanation that exists (labelled by origin, never invented). The owner can narrow the review list to incorrect, blank, annulled, ungraded or marked items and return to the full list. This status narrowing is part of the result, not the v0.2.0 question filter. | IH-04, D-10 |
| FR-15 | Abandon: an explicit action with confirmation. Abandoning before any response discards the session; abandoning later records it in history as abandoned with its responses and no score. The owner may choose Deliver instead from the same confirmation. | D-07 |
| FR-16 | History: finalized and abandoned assessments are listed newest first with date, kind, exam or selection label, question count, score or abandoned status, and time used. Opening an entry shows its frozen result and review read-only. Empty history has an explicit empty state. No trends, charts across attempts or aggregates (v0.6.0). Running the same exam again creates a new attempt and never overwrites an earlier one. | #204, D-11 |
| FR-17 | Continuity: an active session is saved after each meaningful change in the durable local store of v0.3.0 (BR-07, BR-08) and survives reload, close and reopen. On resume the remaining time is recomputed from the deadline; resume never submits anything before the deadline. If the deadline passed while away, the session is delivered as expired with the responses present at that moment, and the owner is told. On storage failure or an unsupported store version the inherited fallback applies (v0.3.0 FR-17): the session continues in memory with an explicit notice, stored data is never overwritten, and a reload then ends the session as abandoned-with-responses. | #204, D-09 |
| FR-18 | Versioned records: assessment, session and result records carry a schema version. A reader rejects unknown or newer versions explicitly without altering stored data. An earlier-version fixture is upgraded by a separate deterministic transformation that preserves attempt IDs, question IDs and revisions, selections, eliminations, skipped and marked flags, scoring rule, timing and finalized result, and that is idempotent. | #204, #248 MIG-05, MIG-06, MIG-14, MIG-17 |
| FR-19 | Study versus assessment: each screen states which mode is active. While a session is active, study-mode Answer for a question that belongs to it is unavailable with a notice and no key is revealed; other questions remain usable. | D-08 |
| FR-20 | System states: loading and error appear only for real data work; unavailable exam or question data, storage failure and unsupported version show a plain message with a retry or leave action, and never fabricate a result. | v0.1.0 FR-13 |
| FR-21 | Attempt records: at delivery or expiry each answered item is written as an immutable per-question attempt in the v0.3.0 history, tagged with the assessment attempt ID, key revision and outcome; blank items write nothing. Nothing is written before delivery. The Mistakes and Unanswered pools, the per-question history and the daily goal read these attempts under the unchanged v0.3.0 rules (BR-05, D-04, D-06). A session abandoned without delivery writes no per-question attempts. | v0.3.0 FR-13, BR-05 |

## 4. Interfaces consumed from earlier releases

v0.4.0 relies only on these interfaces of the merged baselines; any later change to them must reconcile this document (OI-01).

- **Question pool:** a list of stable question IDs with revision, exam ID, source number, interaction kind, key status and optional classification (discipline, subject, board, organization, role, year). Optional metadata stays optional.
- **Filter state:** the v0.2.0 filters produce a list of question IDs (the filtered result set is only a temporary selection, DQ-10); v0.4.0 never reimplements filtering or search, and obeys BR-15 (no spoilers before Answer) in every setup count, label and announcement.
- **Selection state:** the v0.3.0 selection (automatic on or off, count, manual add and remove, insufficiency and empty states) produces an ordered list of question IDs for a temporary session.
- **Continuity and history:** the v0.3.0 durable local store (own schema version, rejection of unknown newer versions, in-memory fallback, all-or-nothing clear action) holds assessment records as a new record kind, not a second store. Question references use exam ID, stable question ID and revision (v0.3.0 BR-01).

## 5. Business rules and state contract

BR-A1. A session references questions by stable ID and revision; display order is separate from identity. Order is deterministic: official exams in source order, custom sets by exam then source number unless the owner reorders manually in setup. Questions and options are never shuffled (inherits BR-05).

BR-A2. Starting a session freezes a snapshot: ordered question references with revisions, answer-key revisions and statuses, the scoring rule, the time limit and the schema version. Later fixture or rule changes never alter a running or finalized session. A corrected source produces a new revision and affects only later sessions.

BR-A3. Scoring rule (conceptual, not a committed schema): `{ruleId, label, provenance, verificationStatus, pointsCorrect, pointsIncorrect, pointsBlank, annulledPolicy, weights?}`. Default for every exam without a verified rule: 1 point per correct, 0 for incorrect and blank, annulled items excluded from the maximum, ungraded items excluded from the maximum, labelled "prototype count". An official rule is transcribed by fixture preparation from the exam's notice with source, date and hash; if the notice cannot be read or the rule is ambiguous, the default applies and says so. Negative marking or weights exist only when a verified rule defines them. The rule is data; the UI never hard-codes a contest's rules.

BR-A4. Question states inside a session: unanswered, answered, skipped, with an independent marked flag; at delivery each graded item resolves to correct, incorrect or blank, and others to annulled or ungraded. A question is answered when it has a selection; an eliminated option is not a selection. Skipped clears when the question is answered and returns if the answer is cleared and the owner skips again.

BR-A5. Session states: draft (setup), active, delivered, expired, abandoned. Transitions: draft to active on Start; active to delivered on Deliver; active to expired when the deadline passes; active to abandoned on confirmed Abandon; draft to discarded on cancel. Delivered, expired and abandoned are terminal and read-only; only one terminal transition can ever occur.

BR-A6. Time: remaining equals deadline minus now, floored at zero, computed from stored timestamps. Time used equals end minus start. The prototype relies on the device clock; changing it is not detected and is not an anti-cheating concern. No pause exists, so leaving the tab does not stop the clock.

BR-A7. Keys are read only at delivery. Before delivery no key class, attribute, label or announcement exists for questions of an active session, and PPSA public-matrix marks stay hidden until then. After delivery the matrix provenance label is mandatory (inherits BR-04, D-04).

BR-A8. Duplicate prevention is by stable question ID across the whole set, including questions drawn from different exams; the same source question under two exam identities is not assumed equal unless the fixture declares one stable ID.

BR-A9. A shared stimulus is shown with every selected question that references it and does not count as a question. Selecting a subset of a stimulus group keeps the stimulus and its original ordering for each selected member; the owner is told when a stimulus group is only partly included.

BR-A10. Assessment attempts never mutate source content, study-mode responses or earlier attempts. A study response and an assessment response to the same question are separate records.

| From | Action | To / result |
| --- | --- | --- |
| Setup | Start with valid set | Active; snapshot frozen; timer starts |
| Setup | Start with empty or insufficient set | Not started; explanation |
| Active | Select, eliminate, restore, clear | Draft response updated; no feedback |
| Active | Skip | Question flagged skipped; moves on |
| Active | Mark or unmark | Flag toggled |
| Active | Navigate by number, previous, next | Position changes; state preserved |
| Active | Deliver and confirm | Delivered; corrected; result built once |
| Active | Deadline reached | Expired; delivered automatically; result built once |
| Active | Reload or close, then reopen before deadline | Active with recomputed time |
| Active | Reopen after deadline | Expired with the responses present |
| Active | Abandon and confirm | Abandoned (or discarded when no response) |
| Active | Deliver and expiry race | Exactly one terminal state and one result |
| Delivered, expired, abandoned | Any edit | No mutation |
| Delivered, expired | Open review or history entry | Frozen result, read-only |
| Any | Run the same exam again | New attempt; earlier ones unchanged |

## 6. Data contract and fixtures

Real contest content, keys and personal answers are never committed. The sources remain the two verified pilots of v0.1.0: DATAPREV 2026 Desenvolvimento de Software, booklet CNS003 Type 1 (70 items, five alternatives, one annulment, item 58) and PPSA 2025 Desenvolvimento de Sistemas public matrix (60 items, four alternatives, matrix-marked keys), 130 single-choice items in total. They are used locally only. Distributable previews and tests use the synthetic schema v1 fixture and its assessment extension. No official scoring rule or official duration is asserted by this Define; both are data to be verified (D-03, D-04).

Conceptual assessment record, not a committed schema: `{schemaVersion, attemptId, kind (official or custom), selectionSource (examId or filter and selection summary), questionRefs[{examId, questionId, revision, position}], keySnapshot[{questionId, keyRevision, status}], rule, timeLimitSeconds or null, status, startedAt, deadlineAt or null, endedAt, endReason, responses[{questionId, selection, eliminatedIds, skipped, marked, lastChangedAt}], result (frozen)}`.

Synthetic fixture minimum for assessment: one official exam with a correct, incorrect, blank, annulled and ungraded item; a custom selection containing a duplicate candidate; an exam too small for the requested count; a shared stimulus with a partial group; a delivered attempt, an expired attempt and an abandoned attempt; one earlier-schema active attempt for upgrade tests; one record with an unknown newer version. All labelled synthetic.

## 7. Non-functional requirements

| ID | Requirement | Verification target |
| --- | --- | --- |
| NFR-01 | Integrity of results: frozen snapshot, single terminal transition, no change of finalized scores by later data or rule changes | Tests on the state module and fixtures |
| NFR-02 | Accessibility (WCAG 2.2 AA applicable checks): keyboard-only exam journey, visible focus, navigator semantics with state in text and shape beyond colour, confirmation dialogs with focus containment and restoration, touch targets, reduced motion | Browser run plus assistive-technology notes; limits recorded |
| NFR-03 | Timer accessibility: the remaining time is not announced every second; announcements occur at meaningful thresholds and at expiry; the visual timer is separate from authoritative state and offers a way to read the time on demand | AC-14 |
| NFR-04 | Responsive: desktop, tablet, 390x844, 320x640 and landscape 960x432; navigator and timer stay reachable without global horizontal overflow | AC-17 |
| NFR-05 | Continuity: rapid navigation, resize, theme change, sidebar toggle and tab switching never lose responses, flags, position or time | AC-12, AC-17 |
| NFR-06 | Performance target inherited: p95 interaction response at most 100 ms after load on a recorded representative device, with a full 70-item session; measured in validation, not claimed here | #187 |
| NFR-07 | Privacy and security: no network dependency, no real answers or keys in the repository, no raw HTML execution, no key in the DOM before delivery | Leak scan and DOM checks |
| NFR-08 | Scope integrity: no persistent collection, analytics, scheduling, cutoffs, AI or production infrastructure | AC-20 |

## 8. Decisions recorded by Claude (pending Ian's review)

Every row is decided by Claude under the owner's delegation, pending the owner's review. Reverting any of them returns to Define.

| ID | Decision | Rationale |
| --- | --- | --- |
| D-01 | Canonical path is `artifacts/v0.4.0/02-define/`, matching the v0.1.0 precedent; the `1-define/` path in the issue and milestone is historical. | v0.1.0 D-08; no duplicate folder |
| D-02 | Inside an assessment there is no per-question Answer and Retry; correction is a single session-level event. | Mock exams withhold feedback; avoids partial reveal |
| D-03 | No official scoring rule is asserted. Rules are data with provenance; the default is a labelled "prototype count". Cutoffs, eliminatory minimums and ranking stay in v4.x. | Official rules are unverified here; the roadmap places grades in v4.x |
| D-04 | No default duration unless verified in a cited source; the owner sets minutes or chooses no limit. | Avoids invented official data |
| D-05 | No pause. Time is deadline-based. Expiry delivers automatically. | Exam realism; deterministic recovery |
| D-06 | Deliver requires a confirmation that lists unanswered, skipped and marked counts; expiry needs none. | Prevents accidental finalization |
| D-07 | One active assessment at a time; abandon is explicit and recorded; before any response it is discarded. | Simpler state and history |
| D-08 | While a session is active, study Answer is disabled for its questions with a notice, and no key is shown. | Keeps correction secret until delivery |
| D-09 | Persistence uses the v0.3.0 durable local store; its failure fallback applies (FR-17). | Do not create a second storage model |
| D-10 | Review can narrow by outcome and marked flag; this is a result view, not the v0.2.0 filter. | Needed to study mistakes; no new search scope |
| D-11 | History is a list with frozen results and no aggregates; running again creates a new attempt. | Analytics belongs to v0.6.0 |
| D-12 | No question or option shuffling in any session. | Source order authoritative (BR-05) |
| D-13 | A question without a verified key is eligible for official exams (as in the source) and for custom sets, counted as ungraded and excluded from the maximum; this is disclosed only in the result, never in setup. | Honest handling without spoilers (v0.2.0 BR-15) |
| D-14 | Result percentage is correct over graded items only. | Annulled and ungraded items are not graded |
| D-15 | Assessment resume after the deadline delivers the session as expired without asking; before the deadline it never submits. This is the only intended divergence from v0.3.0 D-09. | The deadline is part of the exam rule; a practice session has none |
| D-16 | The existing all-or-nothing clear action of v0.3.0 (D-11) also deletes assessment records and attempts; its confirmation must name assessments explicitly. No per-assessment delete in this release. | One data-clearing model; no hidden leftovers |
| D-17 | One active practice session and one active assessment may coexist; study Answer on a question of the active assessment is blocked wherever it appears (FR-19), including inside the practice session. | Independent lifecycles with a single secrecy rule |
| D-18 | Per-question time is not recorded; only session start, end and deadline. | Inherits v0.3.0 D-14; per-question timing is analytics (v0.6.0) |

## 9. Acceptance criteria (planned, not executed)

| ID | Given / when / then | Requirements |
| --- | --- | --- |
| AC-01 | Given the preloaded exams, open Assessment; each exam shows identity, available count and subset label where applicable, with no illustrative count presented as official. | FR-01, FR-02; IH-07 |
| AC-02 | Start an official session; it contains every available item in source order with the exam identity, and the timer reflects the chosen limit or counts up when none. | FR-02, FR-05, FR-06 |
| AC-03 | Build a custom set with filters and the selection preference on and off; duplicates never appear, count and insufficiency are shown, manual add and remove work, and unsupported items are listed as excluded. | FR-03, FR-04; BR-A8 |
| AC-04 | During setup and an active session select A then B, eliminate B, restore B; only the inherited states occur and no correctness, key status or colour appears in counts, visible text, accessible names, DOM attributes or announcements. | FR-05, FR-10; BR-A7 |
| AC-05 | Eliminate the selected option and verify it counts as unanswered; restore it without automatic selection. | FR-10; BR-A4 |
| AC-06 | Navigate by number to first, last and a middle item, with previous and next bounded; each navigator state (current, unanswered, answered, skipped, marked) is distinguishable by text or shape and totals are correct. | FR-08, FR-09; NFR-02 |
| AC-07 | Skip a question, answer it later, and mark and unmark it; flags follow BR-A4 and survive navigation, resize and reload. | FR-09; BR-A4 |
| AC-08 | Deliver with unanswered, skipped and marked items; the confirmation shows the counts, double activation yields one result, and afterwards every response is read-only. | FR-11; BR-A5 |
| AC-09 | Correct, incorrect, blank, annulled and ungraded items resolve to the right outcome with the right provenance label; annulled and ungraded are never correct or incorrect. | FR-12, FR-13; IH-04 |
| AC-10 | The score and maximum follow the attached rule; a rule without verification shows "prototype count, not an official score"; a verified rule shows its source; a rule with unreadable provenance falls back to the default and says so. | FR-12; BR-A3 |
| AC-11 | Let the limit expire with responses present; the session is delivered automatically once, the owner is told, and the result equals delivering at that instant. A click on Deliver racing with expiry yields one result. | FR-07, FR-11; BR-A5 |
| AC-12 | Reload and reopen before the deadline; responses, flags, position and a recomputed remaining time are restored and nothing is submitted. Reopen after the deadline; the session is expired with the responses present. Simulated storage failure keeps the session in memory with a notice and never overwrites stored data. | FR-17; D-09, D-15 |
| AC-13 | Abandon after responses and before any response; the first is recorded as abandoned without a score, the second is discarded; neither affects other history. | FR-15 |
| AC-14 | With a screen reader, the timer is not announced every second, threshold and expiry announcements occur, and the time can be read on demand. | NFR-03 |
| AC-15 | Open review after delivery; every question shows response, key status, provenance and explanation only if it exists; narrowing by outcome and marked flag works and returns to the full list; no edits are possible. | FR-14 |
| AC-16 | The whole journey works with keyboard only and on touch; dialogs trap and restore focus; reduced motion and dark theme preserve meaning. | NFR-02; IH-12 |
| AC-17 | At 390x844, 320x640, 960x432, 768x1024 and 1280x800, navigator, timer, Deliver and sidebar stay reachable without global horizontal overflow; sidebar rules of v0.1.0 hold. | NFR-04, NFR-05; IH-06 |
| AC-18 | History lists delivered, expired and abandoned attempts newest first; opening one shows its frozen result; running the same exam again adds an attempt without changing the earlier one; empty history shows an empty state. | FR-16 |
| AC-19 | Upgrade an isolated earlier-version synthetic fixture; scores, selections, flags, rule and timing are unchanged, repetition is idempotent, an unknown newer version and corrupt data are rejected without altering originals. | FR-18; NFR-01 |
| AC-20 | Inspect features and runtime; no persistent collection, analytics, scheduling, cutoff, ranking, AI, creation or import of questions, and no production infrastructure. | NFR-08 |
| AC-21 | While a session is active, study Answer on one of its questions is unavailable with a notice (also inside an active practice session) and no key is revealed, and other questions work normally. | FR-19; D-08, D-17 |
| AC-22 | Edge cases: one-question exam, set larger than the pool, shared stimulus partly included, missing media, long labels and code, an exam with every item annulled, and storage failure each show a clear state without fabricated content. | FR-04, FR-20; BR-A9 |
| AC-23 | Deliver an assessment with correct, incorrect, blank and annulled items; the v0.3.0 history gains immutable attempts for answered items only, tagged with the assessment attempt, the Mistakes pool and per-question history reflect them, nothing is written before delivery or for an abandoned session. | FR-21; IH-11 |

All criteria are planned. Validation evidence belongs to #187 and the implementation and validation issues of this milestone, and must come from real DOM, screenshots and traces.

## 10. Journeys handed to the next stages

J-01 official mock exam from setup to result; J-02 custom mock exam with automatic or manual selection; J-03 resume after reload; J-04 expiry; J-05 early delivery with skipped and marked items; J-06 abandon; J-07 review of mistakes and history. User Flows and Wireframes choose the screens; Define fixes only the states and outcomes above.

## 11. Risks and open items

| ID | Item | Treatment |
| --- | --- | --- |
| OI-01 | The merged v0.2.0 and v0.3.0 baselines are themselves delegated drafts pending the owner's review. | Reconciled on 2026-12-07 (this baseline 0.2); if the owner changes them, reconcile again. Their text wins for filters, selection and continuity. |
| OI-02 | Resolved by v0.3.0 D-02 and BR-07 (durable local store). Kept for the record. | FR-17 and D-09 follow it. |
| OI-03 | Official scoring rules and durations of the two pilot exams are unverified. | Fixture preparation reads each notice locally; PDFs never enter the repository; default rule applies meanwhile. |
| OI-04 | One-question-at-a-time versus list view inside a session. | Decided in Ideation, not Define (IH-05). |
| OI-05 | Time thresholds for timer announcements. | Chosen in Design and Motion with accessibility evidence. |
| R-01 | Device clock manipulation or sleep can change time. | Accepted for a personal prototype; documented, no anti-cheating. |
| R-02 | Hidden key leakage through DOM or announcements. | AC-04 and the leak scan inherited from v0.1.0. |
| R-03 | Scope creep into analytics, scheduling or cutoffs. | NFR-08 and AC-20. |
| R-04 | Migration contract is large (MIG-01 to MIG-20). | Only the fixture and UI-state subset applies here (FR-18); no production migration. |

## 12. Traceability and completion gate

Primary issue [#204](https://github.com/ianmaciel7/exams-app/issues/204); milestone [#2](https://github.com/ianmaciel7/exams-app/milestone/2); continuity [#187](https://github.com/ianmaciel7/exams-app/issues/187); related [#158](https://github.com/ianmaciel7/exams-app/issues/158), [#185](https://github.com/ianmaciel7/exams-app/issues/185), [#198](https://github.com/ianmaciel7/exams-app/issues/198), [#201](https://github.com/ianmaciel7/exams-app/issues/201), [#248](https://github.com/ianmaciel7/exams-app/issues/248). Predecessor baseline: [v0.1.0 spec](../../v0.1.0/02-define/spec.md).

- [x] Scope, exclusions, requirements, state and business rules, data contract, edge cases and verifiable acceptance criteria documented.
- [x] Dependencies and inherited requirements mapped (section 2 and section 4).
- [x] Doubts, risks and decisions recorded; every decision labelled as decided by Claude, pending Ian's review.
- [ ] Owner review of this baseline (pending).
- [x] Reconciliation with the merged v0.2.0 and v0.3.0 Define baselines (OI-01), 2026-12-07.
- [ ] Design, implementation and validation evidence (downstream issues; nothing here is tested).
