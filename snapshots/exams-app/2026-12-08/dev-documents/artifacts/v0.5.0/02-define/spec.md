# v0.5.0 - Agendado - Define

Define draft 0.1 \| 2026-12-07 \| Issue #206 (with #196) \| Milestone #3 \| Status: decided by Claude, pending Ian's review

Status: the owner delegated all Define decisions to Claude and will review at the end (instruction of 2026-12-07). Every decision below is therefore labeled "decided by Claude, pending Ian's review"; none is an owner approval, and no downstream design, prototype or validation result is approved or claimed. Issues #206 and #196 stay open: their owner-confirmation criteria are not met until Ian reviews this document.

Language note: this document is in English as required by AGENTS.md. Product labels (Agendado, Em breve, Mais tarde, Algum dia, Nunca) are kept in the owner's original wording where the issue defines them.

## 1. Problem, goal and scope

After v0.1.0 to v0.4.0 the owner can find, practice and assess questions, but nothing tells them when to see an already answered question again. Agendado closes that loop: after a corrected answer the owner states, subjectively, when they want to review the question; the prototype keeps a queue of due, upcoming and overdue questions and runs review sessions over them. Success means a coherent, deterministic, inspectable review loop on the existing questions in the personal-use prototype, not a production scheduler.

In scope (v0.5.0):
- The post-answer review-timing prompt of #196 (Em breve / Mais tarde / Algum dia / Nunca), inline below the correction.
- A scheduling state per Question, derived from review events; due, upcoming, overdue and excluded groupings with derived counts.
- Agendado navigation entry, queue page and review session (start, answer, correction, timing choice, interrupt, resume, finish).
- Rescheduling, undo/change of a choice, restoring a question excluded with Nunca.
- Review history per question and per session; retention and memorization indicators derived only from recorded events.
- Review settings (small, bounded set; see D-06).
- Simulated, synthetic review-history fixtures with a separate seed step.

Out of scope: a Flashcard or card object (the only unit is the existing Question, regardless of format); any other module; AI, tutor or generated explanations; analytics dashboards and cross-discipline performance (v0.6.0); notebooks, collections, notes, graph (v3.x); official grades and cutoffs (v4.x); backend, database, authentication, push notifications, e-mail or calendar reminders, production infrastructure; a proprietary or imposed SRS algorithm (the prototype uses the explicit, replaceable profile of D-02); visual import or editing of questions. No component, color, layout measurement or animation is chosen in Define.

Inheritance (semantic order, not GitHub ids): v0.1.0 (approved Define baseline, `artifacts/v0.1.0/02-define/spec.md`, FR-01 to FR-15, BR-01 to BR-09, fixture schema v1, sidebar decisions); v0.2.0 Question Discovery (#198); v0.3.0 Daily Practice (#201, #185); v0.4.0 Assessment (#204). The v0.2.0 to v0.4.0 Define documents are being written in parallel. Until they are merged, this document inherits only what their issue bodies state, marked "candidate" in the dependency table (section 8); a conflict is resolved in favor of the merged predecessor Define and recorded as a delta here.

## 2. Functional requirements

| ID | Requirement | Source |
| --- | --- | --- |
| FR-01 | Show the review-timing prompt inline below the result/correction area of a question, only after an explicit Answer has been confirmed and the correction state is available, in study mode and in review sessions. Never before submission; never reveals the key. | #196, #206, v0.1.0 FR-06/07 |
| FR-02 | The prompt asks "When do you want to review this question?" with four distinct actions bound to stable codes SOON, LATER, SOMEDAY, NEVER. No choice is preselected or inferred from correct/incorrect; the subjective rating is independent of the objective result. | #196 |
| FR-03 | One valid choice per attempt. After choosing, show immediate contextual confirmation (what was chosen and, when computed by a defined rule, the next review date). The owner can change the choice or undo it for that attempt. | #196 |
| FR-04 | Not choosing never blocks navigation or Retry. Without a choice the question's existing scheduling state is unchanged (a new question stays unscheduled; a scheduled one keeps its due date). | #196 |
| FR-05 | NEVER removes the question from scheduling only; it does not delete the question, any attempt or any history. The question is shown as excluded and can be restored later. | #196 |
| FR-06 | Scheduling attaches to the stable identity of the existing Question (examId + questionId, v0.1.0 BR-01). No copy, card or second object is created. | #196, #207 |
| FR-07 | Agendado is a navigation entry in the existing sidebar (one entry, no new module chrome). Its badge shows the derived count of due plus overdue questions, or none when zero. | #206 |
| FR-08 | The Agendado page groups scheduled questions as overdue, due today and upcoming, plus a distinct excluded (Nunca) group, with derived counts that always equal the number of items in each group. Groups are informational groupings, not a component choice. | #206, v0.1.0 FR-01 |
| FR-09 | Each queue item shows exam, question number and stable ID, scheduled date, how late or how soon, last timing choice and last review outcome, and opens the full question (same card as v0.1.0, not a reduced copy). | #206, v0.1.0 FR-03 |
| FR-10 | Start a review session from the page over the due and overdue questions. The queue is a snapshot taken at start; ordering per BR-05. If nothing is due, offer no session and show the empty state with the next due date if one exists. | #206 |
| FR-11 | In a session the owner answers the question as in v0.1.0 (select, eliminate, Answer, correction), then sees the timing prompt, then moves to the next item. Progress (position, remaining, answered, rated) is derived, never invented. | #206, v0.1.0 FR-04 to FR-08 |
| FR-12 | A session can be interrupted at any time and resumed with its remaining items, selections and ratings intact; it can be abandoned explicitly. A resumed session never silently re-queues finished items or alters ratings already given. | #187, #206 |
| FR-13 | Finishing a session shows a derived summary (reviewed, correct, incorrect, ungraded/annulled, ratings by code, next due date) and returns to the page with updated counts. | #206 |
| FR-14 | Reschedule a scheduled or excluded question at any time using the same four choices from the queue or from the question card. Restoring an excluded question requires choosing one of the first three; there is no implicit return to the previous date. | #206, #196 |
| FR-15 | Per-question review history lists, in order, each review event: timestamp with time zone, session or study context, attempt link, objective result, chosen code, resulting due date, profile version, and supersession if changed. Nothing in it is editable except through a new event. | #206 |
| FR-16 | Retention and memorization indicators are derived only from recorded events: for each question the count of reviews and the share answered correctly in reviews; for the queue the same aggregate and the current streak of correct reviews. Annulled and ungraded reviews are excluded from retention and labeled as such. Without data show "no data", never a default percentage. | #206 |
| FR-17 | Review settings (D-06): interval profile choice among the predefined profiles, session size limit (10, 20 or all; default all), and whether the prompt is also offered for annulled/ungraded results (default yes, excluded from retention). Changing a setting affects future choices only and never rewrites history. | #206 |
| FR-18 | Hide the prompt and ignore scheduling inside an exam (v0.4.0 mock exam) while it is in progress. After delivery, when answers are reviewed with corrections, the prompt is available under the exam's correction policy and does not alter the exam result. | #196, #204 |
| FR-19 | The prompt and the scheduling state are available for every question already in the dataset regardless of how it was reached (sidebar exam page, discovery results, daily practice, assessment review, Agendado). Unsupported-format questions (v0.1.0 FR-14) are not schedulable and are labeled as such. | #206, #198, #201 |
| FR-20 | Reject incompatible or invalid review data explicitly (unknown schema/profile version, dangling question reference, invalid code, impossible date) and keep the previous valid state. Unknown rating codes are preserved as opaque and shown as "unknown", never mapped. | #248, #196 (MIG) |
| FR-21 | Loading, error and retry states appear only when actual data work occurs (v0.1.0 FR-13). A failure to record a choice keeps the prompt visible with an explicit retry and does not mark the question scheduled. | v0.1.0 FR-13, #196 |
| FR-22 | Empty states exist for: no scheduled questions, nothing due today, no history, no excluded questions, session with no items, data unavailable. Each states the reason and the next possible action. | #206 |

## 3. Business rules and state contract

BR-01. The Question is the only reviewable unit. A review attaches to examId + questionId + questionRevision. If a source correction creates a new question or key revision, history keeps its original revision; the schedule is kept and flagged "content revised since last review" so the owner can see why a past result may no longer apply. No silent reinterpretation.

BR-02. Schedule state is derived, not authoritative. The authoritative data are append-only review events. For each question, the current state is computed from its latest non-superseded event by a pure function of (events, profile definitions, reference date). Rebuilding the state from the events must give identical output.

BR-03. Scheduling states per question: unscheduled (no event or only unrated reviews), scheduled-upcoming, scheduled-due (due date equals today), scheduled-overdue (due date before today), excluded (latest effective choice is NEVER), unschedulable (unsupported format or missing identity). Annulled and ungraded questions may be scheduled; they carry a result label.

BR-04. Due rule (D-03): the due date is a local calendar date, computed in the owner's time zone at the moment of choice as choiceDate plus the profile interval in days, stored together with the IANA zone. A question is due on that date from local midnight, overdue the day after. Changing the device time zone does not move stored dates; display converts the date label, not the stored value. The clock is injected so tests and fixtures are deterministic; the default is the device date.

BR-05. Session queue order (D-04): overdue first by days late descending, then due today by earliest due date, then source order (exam order, then question order) as the stable tie-break. Order is fixed at session start; later changes elsewhere do not reorder a running session.

BR-06. Timing choice semantics (D-02): the chosen code maps to an interval defined by a named, versioned profile, never hard-coded in views. The initial profile `prototype-fixed-v1` is Soon = 1 day, Later = 7 days, Someday = 30 days, Never = no schedule; intervals do not grow with repetition because the owner states the timing each time. These numbers are prototype hypotheses to validate in #186, not a claim about retention science and not a copy of any proprietary algorithm.

BR-07. Choice, change and undo are events. A change appends a new event that supersedes the previous one for the same attempt; undo appends a superseding "no choice" event that restores the schedule that existed before the attempt. History is never deleted. A question has at most one effective choice per attempt.

BR-08. Retry (v0.1.0 FR-08) clears the response of that question only and does not touch the schedule. A new confirmed Answer after Retry is a new attempt and may produce a new choice. Reviews inside a session are attempts linked to the session id.

BR-09. Retention is computed from objective results of review attempts only: correct reviews divided by gradable reviews. It is shown with its denominator. It is not derived from the timing choice. Never claim long-term retention from a few events; the label states the number of reviews.

BR-10. Exam integrity: while a v0.4.0 exam is in progress no prompt, badge change or queue mutation may leak the correctness or timing of exam items. Counts shown in the sidebar are frozen to the pre-exam values until delivery.

BR-11. Source content stays read-only (v0.1.0 BR-09). Scheduling data is separate from source data, fixture manifest and session responses; each keeps its own version.

BR-12. Persistence follows the cumulative prototype contract inherited from v0.3.0 Daily Practice (continuity between sessions). If that Define keeps in-session storage only, schedule and history are in-session too and the validation explains it; this release adds no storage mechanism, backend or database (D-07).

BR-13. Time handling: all stored instants are ISO 8601 with offset; due dates are calendar dates plus zone. Daylight-saving shifts and zone changes are covered by tests with synthetic zones. A date in the past at seed time is allowed only through the fixture's relative-offset mechanism (D-08).

| From | Action | To / result |
| --- | --- | --- |
| Unscheduled | Answer, then choose SOON/LATER/SOMEDAY | Scheduled; due = date + interval; confirmation shown |
| Unscheduled | Answer, then choose NEVER | Excluded; no due date |
| Unscheduled | Answer, no choice | Unscheduled; navigation not blocked |
| Scheduled | Answer in a session, choose a code | New effective event; due recomputed from the choice date |
| Scheduled | Answer, no choice | Unchanged due date |
| Scheduled | Change choice for same attempt | Superseding event; due recomputed |
| Scheduled | Undo choice for same attempt | Superseding no-choice event; previous schedule restored |
| Scheduled | Reschedule from queue | New event of type reschedule; due recomputed |
| Scheduled / unscheduled | Choose NEVER | Excluded; history intact |
| Excluded | Restore with SOON/LATER/SOMEDAY | Scheduled from the restore date |
| Excluded | Restore with NEVER or close | Stays excluded |
| Due/overdue | Start session | Queue snapshot; items in BR-05 order |
| Session item | Interrupt | Session paused; progress saved |
| Paused session | Resume | Continue with remaining items; finished ratings unchanged |
| Session | Finish last item | Summary; counts and badge updated |
| Any | Navigate, switch exam, toggle sidebar, resize, theme | Preserve session, prompt and choice state (v0.1.0 BR-07, BR-08) |
| Unsupported | Open | Source content and notice; no prompt, not schedulable |

## 4. Data and contract

Fixtures stay on the v0.1.0 schema v1 for source content. Review data is a separate versioned document so source and review versions move independently (BR-11).

Conceptual minimum (not a committed implementation schema):
- reviewManifest {reviewSchemaVersion, sourceFixtureVersion, profileId, profileVersion, referenceDate, zone}
- profile {id, version, label, intervals {SOON, LATER, SOMEDAY}, neverMeansExcluded}
- reviewEvent {id, questionRef {examId, questionId, questionRevision}, attemptId, sessionId?, kind (choice, reschedule, restore, undo), code?, occurredAt, zone, dueDate?, profileId, profileVersion, objectiveResult (correct, incorrect, ungraded, annulled), supersedes?}
- reviewSession {id, state (active, paused, finished, abandoned), snapshotOrder [questionRef], startedAt, finishedAt?, settingsSnapshot}
- derived (never stored as truth): schedule state, due/overdue/upcoming counts, retention aggregates.

Rating codes SOON, LATER, SOMEDAY, NEVER are stable identifiers independent of display labels. Labels are Em breve, Mais tarde, Algum dia, Nunca in the Portuguese UI and Soon, Later, Someday, Never in English; changing a label never changes stored data.

Evolution policy (MIG-01 to MIG-20 from #248, scoped to this release): the review document has its own schema version and each event records the profile version used. Changing the algorithm or intervals creates a new profile version; existing events are never rewritten. Recalculation is an explicit, deterministic, idempotent derivation from events under the selected profile version; it shows a dry-run diff of affected due dates and never duplicates scheduled items. Unknown newer review schema versions are rejected without overwriting. Seed generation is separate from upgrades and never reseeds over existing history (MIG-16). Obligations of MIG-01, MIG-04, MIG-05, MIG-06 and MIG-14 are verified on synthetic fixtures in #186; the rest of #248 is out of this release. Production migration, backup infrastructure and real user-history migration remain future work.

Fixtures: synthetic review history over the existing 130-item pilot dataset (DATAPREV CNS003 Type 1, PPSA public matrix) labeled synthetic, never real owner history. The seed provides at least: unscheduled, due, upcoming, overdue (short and long), excluded, annulled item scheduled, ungraded item scheduled, an interrupted session, a finished session, a superseded choice, a source revision flagged, an unknown-code event and a corrupt event for rejection. Source content of the pilot exams is not redistributed; if rights are not verified, public previews use fully synthetic questions (v0.1.0 D-07).

## 5. Non-functional requirements

| ID | Requirement | Verification target |
| --- | --- | --- |
| NFR-01 | Determinism and traceability | Same events, profile and reference date always give the same states, counts and queue order; every due date traces to an event and a profile version. |
| NFR-02 | Accessibility | WCAG 2.2 AA applicable checks: the four choices are real controls with accessible names, one group label for the question, keyboard operation, visible focus, state conveyed beyond color, confirmation announced politely, undo reachable, touch targets, reduced motion, light and dark. |
| NFR-03 | Responsive reading | Prompt, queue and session usable at 320 to 1920 px, landscape and zoom 200%; no horizontal page scroll, clipping or hidden essential action. The prompt appears without causing layout shift of the correction above it. |
| NFR-04 | Continuity | Selection, prompt state, session progress, page and scroll survive navigation, resize, sidebar toggle and theme change; no duplicate events from double activation. |
| NFR-05 | Privacy and security | Review data is synthetic or local to the owner; no real candidate data, credentials or network dependency; no execution of embedded content. |
| NFR-06 | Performance | p95 interaction response <= 100 ms after load for choice, undo and queue regrouping at the pilot volume, measured in #186 and recorded with device and browser; no measured result is claimed here. |
| NFR-07 | Motion | Contextual reveal and confirmation do not delay function or focus; reduced-motion alternative; contract and timings come from the approved v0.1.0 motion system, new values are hypotheses. |
| NFR-08 | Scope integrity | No flashcard object, no imposed SRS, no module beyond Agendado, no AI, no backend. Design stages choose components; Define does not. |

## 6. Acceptance criteria (not executed)

| ID | Given / when / then | Requirements |
| --- | --- | --- |
| AC-01 | Given an unanswered question, nothing from the prompt or key is visible; after Answer with an available correction the prompt appears below the result with four distinct actions and no preselection. | FR-01, FR-02 |
| AC-02 | Correct, incorrect, annulled and ungraded results all show the same prompt; no option is suggested by result. | FR-02, FR-17 |
| AC-03 | Choose Soon then Later for the same attempt; one effective choice, confirmation shows the new due date, history shows a superseded event. Undo restores the prior schedule. | FR-03, BR-07 |
| AC-04 | Skip the prompt and navigate away or Retry; question schedule unchanged; navigation not blocked. | FR-04, BR-08 |
| AC-05 | Choose Never; question leaves due/upcoming counts, appears in the excluded group, attempts and history remain; restore with Later schedules it from the restore date. | FR-05, FR-14 |
| AC-06 | Same question reached from sidebar exam page, discovery and Agendado shows one shared schedule; no duplicate scheduled item. | FR-06, FR-19 |
| AC-07 | Fixture with overdue, due and upcoming items shows group counts equal to group contents and a badge equal to due + overdue; zero hides the badge. | FR-07, FR-08 |
| AC-08 | Start a session; items follow BR-05 order; late items first, source order breaks ties; progress counts are derived. | FR-10, FR-11, BR-05 |
| AC-09 | Interrupt mid-session and resume after navigation or reload per the persistence contract; remaining items and prior ratings intact; no item re-queued. | FR-12 |
| AC-10 | Finish a session; summary values match the recorded events; counts and badge update; empty state shows the next due date. | FR-13, FR-22 |
| AC-11 | Reschedule from queue and from card; a restored excluded question needs one of the first three choices. | FR-14 |
| AC-12 | Open per-question history; events are ordered, show zone, profile version and supersession; none can be edited. | FR-15, BR-02 |
| AC-13 | Retention shows reviews count and correct share; annulled/ungraded excluded and labeled; with no reviews shows "no data". | FR-16, BR-09 |
| AC-14 | Change a review setting; only future choices change; history and existing due dates are untouched. | FR-17 |
| AC-15 | During a v0.4.0 exam no prompt or count change is visible; after delivery and correction review the prompt is available and the exam result is unchanged. | FR-18, BR-10 |
| AC-16 | Unsupported-format item is readable, labeled and not schedulable. | FR-19, v0.1.0 FR-14 |
| AC-17 | Corrupt event, unknown schema/profile version, dangling reference, impossible date: rejected with explanation, previous valid state kept; unknown rating code preserved as unknown. | FR-20 |
| AC-18 | Recompute schedule from events twice and under a new profile version via dry run; identical result, no duplicates, history unchanged. | NFR-01, MIG |
| AC-19 | Change time zone and cross a daylight-saving boundary with synthetic zones; stored due dates stay fixed; displayed labels are correct. | BR-04, BR-13 |
| AC-20 | Source revision after a review is flagged on the queue item and question card; history retains the original revision. | BR-01 |
| AC-21 | Double activation of a choice or rapid navigation yields one event. A forced write failure keeps the prompt with retry and no scheduled state. | NFR-04, FR-21 |
| AC-22 | Keyboard, touch and screen reader paths cover choose, change, undo, start, resume, reschedule; light and dark; reduced motion; 390x844, 960x432, 1280x800 and 200% zoom. | NFR-02, NFR-03, NFR-07 |
| AC-23 | Inspect features and runtime: no flashcard object, no extra module, no backend, no excluded v0.6.0+ analytics. | NFR-05, NFR-08 |
| AC-24 | Run the cumulative v0.1.0 to v0.4.0 regressions on the same data; none lost. | all predecessor ACs |

All acceptance criteria are planned, not passed. Fixtures are synthetic and labeled. Validation evidence belongs to #186 and the Prototype issue #207.

## 7. Decisions - decided by Claude, pending Ian's review

| Decision | Resolution | Reason / revisit trigger |
| --- | --- | --- |
| D-01 Unit and naming | Only the Question is reviewed; UI name Agendado; Flashcard objects do not exist. | Roadmap rule in milestone #3 and #196. |
| D-02 Algorithm | Explicit, versioned, replaceable profile `prototype-fixed-v1`; fixed intervals 1 / 7 / 30 days; Never = excluded; no growth by repetition, no FSRS, no Readwise-copied algorithm. | Smallest deterministic rule that is inspectable and matches the owner-stated "adapt behavior, do not impose a proprietary algorithm". Revisit after #186 if the intervals feel wrong or the owner picks another model. |
| D-03 Date semantics | Local calendar date in the owner's zone; due from local midnight; overdue the day after; injected clock. | Day granularity is enough for a daily-study product and is testable. |
| D-04 Queue order | Overdue (most late first), due today, then source order. | Stable, explainable ordering with no hidden scoring. |
| D-05 Session design | Snapshot queue at start; pausable and resumable; optional size limit; finishing shows derived summary. | Matches #187 interrupted/resumed state and avoids queue drift. |
| D-06 Settings | Only three: profile among predefined, session size (10, 20, all), offer prompt for annulled/ungraded (default yes). No free interval editor, no per-discipline rules, no global settings page required (consistent with #185 proposal of no global settings before v0.4.0). | Keeps "review settings" real but small; extra settings are scope growth. |
| D-07 Persistence | Follows the v0.3.0 Define persistence contract; no new mechanism; if v0.3.0 stays in-session, Agendado is in-session with seeded history. | Avoids inventing storage; dependency recorded. |
| D-08 Fixtures | Synthetic review history seeded by relative offsets from the reference date, separate from schema upgrades; never real owner history. | Deterministic due/overdue states and MIG-16. |
| D-09 Retention meaning | Objective review results only; denominator shown; annulled/ungraded excluded; no percent without data. | Avoids claiming memory science and respects v0.1.0 BR-04. |
| D-10 Unsupported / annulled | Unsupported not schedulable; annulled and ungraded schedulable but excluded from retention. | Subjective timing remains meaningful; no fake correctness. |
| D-11 Exams | No prompt and frozen sidebar counts during an exam in progress; prompt available only in post-delivery correction review. | Protects v0.4.0 integrity (BR-10). |
| D-12 Rating labels | Stable codes; Portuguese labels from the issue, English labels as translation; labels never stored. | Localization safety (#196 MIG item). |
| D-13 Reschedule | Reschedule uses the same four choices, no free date picker. | Smaller surface; picker can be added if validation shows need. |
| D-14 Folder | `artifacts/v0.5.0/02-define/` following v0.1.0 D-08; milestone text "1-define" is legacy. | Consistency with the existing release. |
| D-15 Native doc | Repository carries this `spec.md`; the native Open Artifact Docs folder (`doc/`) is not generated in this cloud session. | See section 9. |
| D-16 Design deltas | New reusable component needs (inline prompt, queue item, session progress, summary, history list, empty states) are reported to Design System stage; Define selects none. | Rule: every prototype component comes from the Design System; missing ones are flagged. |

## 8. Dependencies and traceability

| Source | Inherited requirement | State |
| --- | --- | --- |
| v0.1.0 spec (merged) | FR-01 to FR-15, BR-01 to BR-09, schema v1, sidebar and focus decisions, Question identity, correction rules | Merged baseline |
| #162 correction and feedback | Prompt anchors to the correction state | Merged in v0.1.0 line |
| #196 owner decision 2026-12-04 | Four choices, post-answer, no auto choice, Never excludes only, reschedule, no flashcard | Source of FR-01 to FR-05 |
| #198 v0.2.0 | Search/filter reach all questions; Agendado shares data | Candidate (issue body only) |
| #201 / #185 v0.3.0 | Attempt history, continuity, auto selection | Candidate; persistence in D-07 depends on it |
| #204 v0.4.0 | Exam in progress and post-delivery correction | Candidate; BR-10 / FR-18 depend on it |
| #248 | MIG-01, 04, 05, 06, 14 for review data | Scoped here |
| #186 | Cumulative validation, regressions, gate | Downstream owner of AC execution |
| #207 | Prototype in `artifacts/v0.5.0/10-interactive-prototype/` | Downstream |

Completion gate:
- [x] Scope, exclusions, data, states, flows and criteria documented.
- [x] Inheritance and dependencies mapped; candidate items marked.
- [x] Algorithm, date, session, settings and persistence decisions recorded as Claude-decided.
- [ ] Ian reviews and confirms or changes decisions D-01 to D-16 (#206 first criterion).
- [ ] v0.2.0 to v0.4.0 Define documents reconciled with candidate dependencies (delta list, if any).
- [ ] Native Open Artifact Docs version created for this document (D-15).

Primary issues: https://github.com/ianmaciel7/exams-app/issues/206 , https://github.com/ianmaciel7/exams-app/issues/196 ; milestone: https://github.com/ianmaciel7/exams-app/milestone/3 ; related: #162, #185, #186, #187, #198, #201, #204, #207, #248, #246.

## 9. Open items and risks

- Owner review pending for every decision; none is an approval. If Ian changes D-02, only the profile table and AC-18 change.
- Predecessor Defines (v0.2.0 to v0.4.0) may alter navigation, persistence or exam policy; reconcile before design starts.
- Interval values are hypotheses; retention numbers from synthetic fixtures prove mechanics only, not learning outcomes.
- Native Docs artifact not generated here; regenerate from this file on the owner's machine with Open Artifact and keep both in sync (project rule: repository wins on divergence).
- No tests, screenshots or runtime evidence exist for this release yet; none is claimed.
