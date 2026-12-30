# v1.0.0 - Integrated Learning - Define

Draft baseline 0.1 \| 2026-12-07 \| Issue #211 \| Milestone #14

Status: **Draft for owner review. Not approved.** The owner delegated every open decision of this release to Claude and will review at the end. Each decision below is labeled "Decided by Claude, pending owner review". None of them is an owner approval, and none closes #211: its criteria stay open until the owner approves this Define. This document specifies requirements only. No prototype, test or measurement is claimed.

## 1. Problem, goal and scope

v0.1.0 to v0.6.0 each add one capability. v1.0.0 adds no new capability. It specifies and later validates that the capabilities work as one daily loop for one person:

1. find questions (v0.2.0);
2. solve them and see the source-backed correction (v0.1.0);
3. come back on another day and continue (v0.3.0);
4. review mistakes (v0.3.0);
5. take a timed mock exam, see the score and result (v0.4.0);
6. review the questions that are due (v0.5.0);
7. read the charts and open the questions and attempts behind every number (v0.6.0).

Success means one continuous journey with no dead end, no contradiction between screens, and no number that cannot be traced to a real attempt. It does not mean production readiness. v1.0.0 closes the Learning generation only. External integration (v2.0.0), knowledge management (v3.x), specialization (v4.x) and AI (v5.x) are later generations.

In scope: integration contracts between the six releases, the cross-release data and state rules, the cross-session persistence proof, the regression gate, and the acceptance criteria for the integrated prototype.

Out of scope: any administrative management (creating, editing, importing or deleting exams, questions or answer keys through the UI), notebooks or persistent collections, notes, knowledge graph, object types and inspector, official grades, cutoffs and projections (v4.x), external integration (v2.0.0), AI, accounts, authentication, backend, production database, payments and production infrastructure. Temporary study and mock-exam selections are not persistent collections. No framework, vendor, component, color, layout measurement or animation is chosen here. Design stages choose them.

Delivery target: the native Open Artifact Page remains the cumulative prototype. This Docs artifact is the requirements deliverable.

## 2. Inheritance map

v1.0.0 inherits every approved predecessor by semantic order (v0.1.0, v0.2.0, v0.3.0, v0.4.0, v0.5.0, v0.6.0), not by GitHub ID. Nothing below is re-specified. Where a release Define is not merged yet, the issue text is the source and the row says so.

### 2.1 Release capabilities

| Release | Capability the loop depends on | Source | Status of source |
| --- | --- | --- | --- |
| v0.1.0 | Preloaded exams, paginated full questions, select, eliminate, explicit Answer, source-backed correction, Retry, sidebar. FR-01 to FR-15, BR-01 to BR-09, AC-01 to AC-17. | `artifacts/v0.1.0/02-define/spec.md`, #158, #197, #245 | Define merged and authorized. Prototype and validation drafts exist (#168, #164). |
| v0.2.0 | Text search, combinable filters, sorting, counts, pagination, clear filters, empty and error states, selecting questions from the loaded bank. | #198 | Define open. Release Define takes precedence for its own behavior. |
| v0.3.0 | Daily practice, goals, attempt history, continuity across sessions, configurable automatic selection (#185), review of errors and correct answers, unanswered questions. | #201, #185 | Define open. |
| v0.4.0 | Official and filter-based mock exams, no duplicates, timer, navigation, skipped and marked questions, submission, post-submission correction, scoring by exam rules, result, history. | #204 | Define open. |
| v0.5.0 | Spaced review of existing questions, due, future and overdue, post-answer review feedback (#196), retention, rescheduling, history, settings. | #206, #196 | Define open. |
| v0.6.0 | Interactive reports by period, subject, topic, board, exam and type; evolution, goals, retention, period comparison, sample size; drill-down to questions and attempts; accessible tables; empty states. | #208 | Define open. |

### 2.2 Quality gates inherited from #164, #174 and #175

#164 (Validation), #174 (Design System) and #175 (Motion Design) are the v0.1.0 stage issues that hold the cumulative quality contract. They are still open, so their gates are inherited as written. v1.0.0 applies them to every integrated screen, not only to the v0.1.0 screens.

| Inherited item | Source | What it requires in v1.0.0 | Where it is verified |
| --- | --- | --- | --- |
| Cumulative UI/UX and non-regression contract | milestone #14, #164 | Requirement-to-source-to-component-to-evidence matrix; no generic replacement of approved components; regression across all releases | AC-17, AC-18, AC-21 |
| DS01 to DS04 (tokens, hierarchy, iconography, component states) | #164 gate | Applied to every new screen and chart. Reuse first, record deltas. | #174 deliverable, AC-18 |
| QA01 (container-based layout, 320 to 1920 px, +/-1 px at limits, 200% zoom) | #164 gate | Includes timer, charts, tables, filters and review screens | AC-16 |
| QA02 (WCAG 2.2 AA) | #164 gate | Includes live timer announcements, chart text alternatives, accessible tables | AC-15, AC-16 |
| QA03 and MI13 (pointer, touch and keyboard arbitration, no essential drag-only action) | #164 gate | Includes chart selection and mock-exam navigator | AC-15 |
| MD01 to MD03, MI01 to MI07 (motion contract, playground, interruption tests) | #164, #175 | Every animation has a contract and a reduced-motion alternative. MD03 applies only if an animated identity is approved. | AC-19 |
| MI08 to MI16 (choreography, animated icons, perceived performance, progressive disclosure, optical continuity, gestures, lifecycle, adaptive motion, craft review) | #164, #175 | Timer, review feedback and chart transitions must not simulate progress or hide state | AC-19 |
| MI17 to MI21 (frame pacing, first-frame stability, non-blocking interaction, state synchronization, reproducible stress tests) | #164 | Stress cases include rapid navigation between areas and returning from background during a timed exam | AC-19, AC-20 |
| EV01 to EV03 (traceability, real evidence, anti-AI-slop) | #164 | Screenshots, DOM measurements, recordings and manual review. No automatic closure. | AC-21 |
| Scissors elimination contract (SVG blades, 120 ms fade, no layout shift, same component everywhere options appear) | #164, #175 | The same component is used in practice, mock exam, error review and scheduled review. A static icon is not acceptable. | AC-05, AC-19 |
| Sidebar contract (open by default, one toggle per state, no rail, no right panel, focus restoration) | #158, #164 | Preserved. See D-03 for how new areas are reached. | AC-14 |
| Right panel intentionally absent | #164, #194 | No right region, inspector or reserved width in v1.0.0. It starts in a later release. | AC-14 |
| DS01 to DS06 catalog coverage, missing = 0 | #174 | Any component needed by the six releases must exist in the cumulative Design System. A missing one is reported, not built in parallel. | AC-18 |
| Define handoff: AC-01 to AC-17 runtime and 130-item fidelity comparison | #164, #174, #175 | Still owed by v0.1.0 validation. v1.0.0 re-runs the regression subset but does not take over the v0.1.0 owner checks. | AC-17 |
| Data evolution and migration acceptance (MIG-01, 05, 06, 14, 16) | #164, #248 | See section 5.4 | AC-12, AC-13 |

Research references in these issues (Flowplan, AFFiNE, AppFlowy, LearnHouse, Frappe Learning, Moodle, Formbricks, Anki, BookOrbit, Readest, Readwise) are research only. They are not requirements, dependencies or approvals. Reuse needs verified source revision, license, runtime behavior and accessibility.

### 2.3 Items not inherited

The v0.1.0 default "in-session continuity only; reload starts a new session" (D-05, BR-07) is superseded by v0.3.0 and v1.0.0 for attempt history and resumption. See D-01.

## 3. Functional requirements

IDs use the prefix IL to avoid clashing with the FR numbers of earlier releases. Each requirement integrates behavior defined by its source release.

| ID | Requirement | Source |
| --- | --- | --- |
| IL-01 | One entry point per area: exams and questions, practice, mock exams, scheduled review, reports. Each is reachable from the persistent navigation in at most two interactions and returns to the same place. | v0.1 to v0.6; D-03 |
| IL-02 | Find questions by search and filters. A result can be opened as a normal question, added to a practice session, or used to build a mock exam. Counts shown in filters, sessions and reports use the same definition of "available question". | v0.2.0, v0.3.0, v0.4.0 |
| IL-03 | Solve a question with the approved interaction: select, eliminate, explicit Answer, correction against the verified key, Retry. The same question component behaves identically in practice, error review, scheduled review and (under exam rules) mock exams. | v0.1.0, #175 |
| IL-04 | Every submitted answer creates one immutable attempt record linked to the stable question ID, the question revision, the key revision, the selected option, the outcome, the time, and the context in which it happened (free reading, practice, mock exam, scheduled review). | v0.3.0; BR-I01 |
| IL-05 | Close and reopen the artifact on another day: the person sees where they stopped (exam and page, open practice session, running or finished mock exam, due reviews) and can continue without re-entering anything. If persistence is not available, the limitation is shown plainly instead of a fake resume (see D-02, section 5.2). | v0.3.0, #211 |
| IL-06 | Review mistakes: list the questions answered incorrectly (and, when chosen, correctly), open each at its source context, and re-answer it. Re-answering creates a new attempt and never edits the old one. | v0.3.0, BR-I02 |
| IL-07 | Unanswered questions are findable and can start a practice session. Annulled, ungraded and unsupported items are kept out of accuracy figures but remain visible as their own state. | v0.3.0, v0.1.0 BR-03 |
| IL-08 | Take a timed mock exam built from an official exam or from filters. The timer is shown, announced accessibly, and survives navigation inside the mock exam. Skipped and marked questions are tracked. Correction appears only after submission. | v0.4.0 |
| IL-09 | After submission show the score and result by the rules recorded for that exam, per question outcomes, and the saved result in history. If the scoring rule is not verified, show the correct count and state that no official score is available. Never invent points. | v0.4.0; D-04 |
| IL-10 | After a correction, the person can choose when to review the question again (Soon, Later, Someday, Never, as named in #196). The choice is independent of correctness, can be changed, and "Never" removes the question from scheduling only. | v0.5.0, #196 |
| IL-11 | Open the scheduled review queue: due, overdue and future items, with real counts. Answering a due item records an attempt (IL-04) and updates the schedule by the rule defined in v0.5.0. | v0.5.0 |
| IL-12 | Open reports for period, subject, topic, board, exam and type. Charts and tables show only values derived from stored attempts, reviews and results. A sample-size note is always visible. | v0.6.0 |
| IL-13 | Every indicator opens the items that produce it: a count opens the list of questions or attempts counted, with the same filters and the same number. The list can be opened as a practice session. | v0.6.0, #211 |
| IL-14 | Every chart has an accessible table or text equivalent. Selecting a chart element and selecting its row give the same result. | v0.6.0, NFR-03 |
| IL-15 | Empty, first-use, loading (only when real data work occurs), error and recovery states exist for every area. A new person with no history sees honest empty states, not sample numbers. | all releases; #164 MI10 |
| IL-16 | Navigating between areas preserves the work in progress in each of them (open question draft, filter set, mock-exam answers, scroll and page) for the current session, and the saved state across sessions where IL-05 allows it. | v0.1.0 FR-10; D-02 |
| IL-17 | No screen exposes an administrative function: no create, edit, import or delete of exams, questions or keys. Content arrives from files prepared outside the UI. | #211, milestone #14 |
| IL-18 | A person can clear their own study history (attempts, reviews, results) only through one explicit, confirmed, clearly labeled action that never touches exam content, and that action is documented as a prototype aid. | D-08 |

## 4. Business rules and invariants

These rules hold across all six releases. If a release Define states a narrower rule for its own screen, that rule applies there and must not break these.

BR-I01. **Attempts are immutable.** A submitted attempt is never edited or deleted by another feature. Corrections of the source (a new key revision) create new evaluations, not rewritten history. The attempt keeps the key revision that judged it.

BR-I02. **Retry is not erase.** In v0.1.0, Retry clears the question's response for the session. From v0.3.0 on, Retry clears the current draft and starts a new attempt. The previous attempt stays in history and in reports. See D-05.

BR-I03. **One definition of counted attempt.** A question outcome counts toward accuracy only when it is submitted-correct or submitted-incorrect. Annulled, ungraded, unsupported and unavailable outcomes are counted separately and shown. The same rule feeds practice summaries, mock-exam results, review statistics and reports.

BR-I04. **Context is recorded, not inferred.** Each attempt records one context: free reading, practice, mock exam or scheduled review. Reports can split by context. A mock-exam attempt is not also a practice attempt.

BR-I05. **A mock exam owns its answers until it is submitted.** While a mock exam is running, answers are drafts of that session. They do not become attempts in history and do not trigger review feedback. At submission each answered question becomes one attempt in the mock-exam context, all with the same submission time, and the result record points to them. Correctness is hidden until submission.

BR-I06. **Time rules.** Elapsed time is measured from a real clock and stored as a start time and a deadline or accumulated duration, not as a counter that stops when the page is hidden. Time zone and the date used for "day" are recorded with each record. A mock exam closed while running follows D-06.

BR-I07. **Derived values are rebuildable.** Charts, counts, goals, streaks and due lists are derived from attempts, reviews, results and the fixtures. They are never edited directly. Rebuilding them from the same data must give the same values.

BR-I08. **Scheduling does not judge.** The review choice (Soon, Later, Someday, Never) and the schedule never change an attempt, a score or a correction. Never excludes a question from the queue only.

BR-I09. **Source content is read-only and revision-aware.** If a question or key gets a new revision, old attempts keep pointing to the revision they used. Reports state when figures mix revisions. No silent re-grading.

BR-I10. **Same question, same identity.** Practice, mock exam, review and reports refer to one question by its stable ID. No copy, flashcard or duplicate object is created for a scheduled review (#196, #198).

BR-I11. **Selections are temporary.** A practice selection or mock-exam selection is a session object. It is not a notebook or collection. It may be remembered only as part of its session or result record.

BR-I12. **Honest data.** No number, score, cutoff, ranking, community statistic or official comment is shown unless it comes from a verified source or from the person's own records. Illustrative data is labeled illustrative everywhere it appears.

BR-I13. **Pilot content rights.** Real exam text, keys, images and the person's history stay local and out of the repository. Distributable previews and test fixtures are synthetic and labeled. This extends D-07 of v0.1.0.

Cross-release state map (conceptual, not a schema):

| Object | Created by | Changed by | Never changed by |
| --- | --- | --- | --- |
| Exam, question, key (source fixture) | External preparation | New revision from external preparation | Any UI action |
| Draft response and eliminations | Select, eliminate | Select, eliminate, restore, Retry | Navigation, theme, sidebar |
| Attempt | Answer (or mock-exam submission) | Nothing | Retry, reports, scheduling |
| Practice session | Start practice | Add, remove, finish | Reports |
| Mock-exam session | Start mock exam | Answer, mark, skip, timer, submit | Anything after submission |
| Result | Mock-exam submission | Nothing | Re-scoring without new revision |
| Review choice and schedule | Review feedback, queue rules | Re-choose, reschedule, answer a due item | Attempts, results |
| Goal | Person sets it | Person edits it | Attempts |
| Report figure | Derived | Rebuilt | Edited |

## 5. Data, persistence and migration contract

### 5.1 Data kinds

Four kinds of data stay separate in the integrated prototype:

1. **Source content**: exams, questions, options, stimuli, media, keys, source revisions. Read-only, prepared outside the UI by the #245 fixture process. Fixture schema v1 stays the supported reader.
2. **Study records**: attempts, practice sessions, mock-exam sessions and results, review choices and schedule events, goals. Written only by the prototype.
3. **Preferences**: sidebar state, theme, automatic-selection setting (#185), review settings.
4. **Derived data**: counts, charts, due lists, streaks. Rebuilt from kinds 1 and 2.

Each kind has its own version identifier. A study record references a question by `question ID + revision` and a key by `key revision`. Question content revisions, attempts, assessments, reviews and derived reports never share one version number.

### 5.2 Cross-session persistence

Resuming on another day is the core of this release, so persistence is a requirement with a proof obligation, not an assumption.

The persistence mechanism is chosen in Ideation and the Prototype stage. Define sets the contract and the evidence:

- P-01. Study records and preferences survive closing and reopening the artifact, a browser or app restart, and a gap of at least one calendar day, on the host where the owner uses it.
- P-02. The proof is a recorded protocol: create known records, close, reopen after a restart, compare counts and IDs, repeat after a simulated date change. Record host, browser or app version, storage used and date.
- P-03. If the Open Artifact Page host cannot keep data, the prototype states the limitation on first use and wherever resumption would be implied. It must not show a resume option that cannot work. This is the "limitation registered" outcome the issue allows.
- P-04. A clock control used only for validation (to move "today" forward) is a test aid. It is not a product setting and is not present in a normal run.
- P-05. Persisted study records contain no real exam text. They hold IDs and revisions only, so a local history file never carries rights-restricted content.
- P-06. If storage fails, is full, or holds an unreadable or newer version, the prototype keeps working read-only for content, reports the problem, does not overwrite the stored data, and does not claim saved state it did not save.

### 5.3 Validation fixtures

The distributable fixtures are synthetic and labeled. For the integrated loop the validation needs, at minimum:

- a content fixture with several exams, mixed outcomes (correct, incorrect, annulled, ungraded, unsupported), a shared stimulus, and one question with two key revisions;
- a study-history fixture that spans several days, with attempts in all four contexts, several mock-exam results, scheduled items in due, overdue and future states, and enough attempts per subject to show both a sample-size warning and a stable figure;
- an empty history (first use);
- a history written by an earlier prototype version (section 5.4);
- a corrupt history and a history with a newer unknown version.

Real pilot content (DATAPREV 2026 and PPSA 2025) is used locally and never committed. Dates in history fixtures are generated relative to a fixed validation date so results are reproducible.

### 5.4 Version policy and migration

v1.0.0 does not build production migration infrastructure. It applies the #248 contract only to the prototype's own data:

- Define the cumulative learning-data version. A fresh start and an upgrade are different paths (MIG-01).
- Keep readers for the version written by each earlier prototype release that persisted study records. Reject unsupported newer versions without overwriting them (MIG-05).
- Validate counts, stable IDs, references, attempts, scores and review history before and after any upgrade (MIG-06).
- Test fresh initialization, upgrade from the previous version, repeat execution, incompatible version, corrupt data and interruption on synthetic fixtures (MIG-14).
- Never reseed over person history. Seeds and transformations are separate (MIG-16).
- Hand the approved contracts to #248 for v2.0.0. Whatever the prototype does not prove stays listed as a limitation, not as passed.

## 6. Non-functional requirements

| ID | Requirement | Verification target |
| --- | --- | --- |
| NFR-01 | Traceability: every figure, score and list item can be traced to attempts, results or fixtures. | AC-09, AC-10 |
| NFR-02 | Responsive use of every area on desktop, tablet, narrow mobile and landscape, with no global horizontal overflow. Wide tables and charts scroll locally or reflow. | AC-16 |
| NFR-03 | WCAG 2.2 AA where applicable: keyboard, focus, names, live timer announcements that are not noisy, chart alternatives, no information by color alone. | AC-15 |
| NFR-04 | Continuity: state, focus, scroll and drafts stay coherent during rapid navigation between areas, resize and theme change. | AC-11, AC-20 |
| NFR-05 | Privacy: no credentials, no real exam content, no personal history in tracked files. No network dependency assumed. | AC-22 |
| NFR-06 | Maintainability: stable identities, clear data boundaries, explicit versions. | AC-12, AC-13 |
| NFR-07 | Performance: simple local interactions p95 <= 100 ms after load on a recorded device (target inherited from v0.1.0 D-11, not a result). Reports with the largest fixture must render and respond within a target to be set from the first measurement. Record hardware and browser. | AC-20 |
| NFR-08 | Scope integrity: no administrative function, persistent collection, note, graph, AI or later-generation feature. | AC-23 |

## 7. Acceptance criteria (not executed)

All criteria are planned. None passed. Evidence goes to the Validation stage and the issues it names.

| ID | Given / when / then | Requirements |
| --- | --- | --- |
| AC-01 | **Daily loop.** Starting from an empty study history, a person finds questions with a filter, answers some correctly and some incorrectly, reviews the mistakes, takes a timed mock exam, sees the score, answers a due review and opens a report, without leaving the prototype or entering data by hand. Every step has a visible way forward and back. | IL-01 to IL-13 |
| AC-02 | **Resume on another day.** After creating a practice session and a half-finished reading position, close the artifact, restart the host, advance the validation clock by one day and reopen. The same position, session and counts return. If persistence is unavailable, the limitation is shown before any resume would be implied. | IL-05; P-01 to P-04 |
| AC-03 | **Find to solve.** A filtered result opens a question in context. Count in the filter equals the number of items listed. Adding the result to practice adds exactly those items once. | IL-02 |
| AC-04 | **Correction.** Selecting never corrects. Answer corrects against the verified key, shows the key origin, locks the response, and creates one attempt. Repeating the action creates no second attempt. | IL-03, IL-04 |
| AC-05 | **Same component everywhere.** Elimination with the approved scissors, selection and Answer behave the same in free reading, practice, error review and scheduled review. Mock-exam answers follow exam rules. No parallel option component exists. | IL-03; #175 |
| AC-06 | **Retry and history.** Retry a submitted question. The draft clears, a new attempt can be made, and the previous attempt stays visible in history and still counts in reports. | IL-06; BR-I01, BR-I02 |
| AC-07 | **Special outcomes.** Annulled, ungraded, unsupported and unavailable items are shown with their own state, kept out of accuracy, and counted in their own total in practice, mock exam and reports. | IL-07; BR-I03 |
| AC-08 | **Mock exam.** Build a mock exam from filters with no duplicate. Run it with the timer, skip and mark questions, navigate, submit. Correctness is hidden until submission. The result lists per-question outcomes and lands in history. Closing while running follows D-06. Timer expiry submits what was answered. | IL-08, IL-09; BR-I05, BR-I06 |
| AC-09 | **Score honesty.** For an exam with a verified scoring rule, the score matches an independent hand calculation on a fixture. For an exam without one, only counts are shown and the absence of an official score is stated. | IL-09; BR-I12 |
| AC-10 | **Scheduled review.** Choosing Soon, Later, Someday or Never after a correction schedules, reschedules or excludes the question consistently across the queue, counts and history. Never keeps the question and its attempts. Due, overdue and future counts match the queue. | IL-10, IL-11; BR-I08, BR-I10 |
| AC-11 | **State across areas.** Move between all areas repeatedly. Drafts, filters, mock-exam answers, scroll, page and the open session are intact, and no attempt is created by navigation. | IL-16 |
| AC-12 | **Derived values rebuild.** Delete the derived data and rebuild from attempts, reviews and results. Every count, chart value, goal and due list equals the original. | BR-I07 |
| AC-13 | **Versions.** Fresh initialization, upgrade from an earlier version, repeat upgrade, newer unknown version, corrupt record and interrupted upgrade behave as in section 5.4. History and IDs are preserved and no valid data is lost. | 5.4; MIG-01, 05, 06, 14, 16 |
| AC-14 | **Shell preserved.** Sidebar default open, one toggle per state, dock or drawer by width, no rail, no right panel, focus returns after dismissal, all areas reachable. | IL-01; #158, #164 |
| AC-15 | **Accessibility.** Keyboard, touch and screen reader paths cover every action, the timer announcements, chart selection and table equivalents, with visible focus and no color-only meaning. | NFR-03 |
| AC-16 | **Responsive.** At 390x844, 960x432 and 1280x800, plus the #164 matrix (320 to 1920 px, 200% zoom, light and dark), no area has global overflow, clipping or hidden essential control. | NFR-02 |
| AC-17 | **Regression.** The v0.1.0 AC-01 to AC-17 subset that applies to the integrated shell still holds after integration, and each release's own acceptance criteria are re-run. | #164, #158 |
| AC-18 | **Design System reuse.** A component audit shows every screen uses cumulative Design System components with no unrecorded parallel implementation, and the DS catalog coverage stays missing = 0. | #174 |
| AC-19 | **Motion.** Each animation has its contract, interruption works (rapid repeat, change of target, resize during motion), reduced motion gives an equivalent static signal, and no animation simulates progress or hides state. Scissors animation is a real articulated gesture. | #175; MI01 to MI21 |
| AC-20 | **Stress and timing.** Rapid area switching, large history, long content, background and return during a timed exam, and slow data give correct state from the first frame, with recorded hardware, browser, trace and observed failures. | NFR-04, NFR-07; MI17 to MI21 |
| AC-21 | **Evidence.** The validation record has real screenshots in light and dark on desktop and mobile, interaction recordings, test results, a manual review and a requirement-to-evidence matrix. Items not tested are marked not tested with the reason. | #164 EV01 to EV03 |
| AC-22 | **Privacy.** A scan of tracked files finds no real exam text, no key option IDs tied to real exams and no personal history. | NFR-05; BR-I13 |
| AC-23 | **Scope.** Inspection of the feature list and runtime finds no administrative function, persistent collection, note, graph, AI, backend, authentication or later-release feature. | NFR-08; IL-17 |
| AC-24 | **Clear history.** The clear-history action asks for confirmation, removes only study records, leaves content and preferences intact, and the prototype returns to the first-use state. | IL-18 |

## 8. Decisions

All decisions below were delegated to Claude by the owner on 2026-12-07 ("choose yourself, I review at the end"). Each is **decided by Claude, pending owner review**. None is an owner approval. The owner may reverse any of them, and any reversal returns the dependent stages to Define.

| ID | Decision | Reason | Effect if reversed |
| --- | --- | --- | --- |
| D-01 | Persistence of study records across sessions is required and must be proven in the Open Artifact host, or the limitation is recorded and shown. This supersedes the v0.1.0 in-session-only default for attempts and sessions only. Source content stays read-only. | The issue demands resuming on another day. v0.1.0 D-05 was scoped to one release. | If session-only stays, IL-05, AC-02 and the history parts of reports reduce to one session. |
| D-02 | The persistence mechanism is not chosen in Define. Ideation proposes it and Prototype proves it against P-01 to P-06. | Define must not choose architecture. | None. |
| D-03 | Areas are reached from the persistent navigation without adding a right panel, a rail or a global search. How the sidebar lists the areas is decided in Information Architecture within the sidebar contract. | The sidebar contract fixes behavior but v0.1.0 listed only exams. | IA and flows change. |
| D-04 | Mock-exam scoring follows only rules found in the verified source (edital or equivalent) and recorded in the fixture. Without a verified rule, show counts and no score. Annulled items follow the recorded rule, or are shown unscored when none is recorded. | Official figures must not be invented (#211, BR-I12). | A fallback score would need an owner-approved, labeled estimate rule. |
| D-05 | Retry starts a new attempt and keeps the old one. In v0.1.0 alone, with no history, Retry still behaves as specified there. | Immutable history is needed for review and reports (BR-I01). | Reports would lose repeated attempts. |
| D-06 | A mock exam closed while running keeps its deadline on the real clock. On return, if time remains the session resumes with the remaining time. If the deadline passed, it is submitted with the answers already given and shows that it ended by time. v0.4.0 Define may refine this for its own screen without breaking BR-I06. | Matches a real timed exam and avoids a pause that would let the timer be bypassed. | A pause option would change timing, scoring comparability and history. |
| D-07 | Mock-exam answers become attempts only at submission, in the mock-exam context (BR-I05). | Keeps correctness hidden and avoids half-graded history. | Per-answer attempts would break exam rules. |
| D-08 | One clear-history action exists as a prototype aid (IL-18). It never clears content and needs explicit confirmation. | Validation and first-use testing need a clean start without administrative content management. | Without it, tests need file deletion outside the UI. |
| D-09 | The release has three kinds of evidence: synthetic fixtures for distributable previews, real pilot content locally only, and a recorded validation protocol. | Inherits v0.1.0 D-07 and BR-I13. | None. |
| D-10 | Review feedback after a mock exam is offered when answers are reviewed, not during the exam. | Respects #196 on exam policy. | Would interrupt a running exam. |
| D-11 | Reports state sample size and period for every figure and use no estimate, cutoff or projection. Official grades and projections belong to v4.x. | Scope from milestone #14 and #208. | Would pull v4.x forward. |
| D-12 | When a release Define differs from this one on a single-release behavior, that Define applies on its own screen, and any conflict with BR-I01 to BR-I13 is returned to this document for a decision. | Keeps one owner per rule. | None. |
| D-13 | The Define deliverable is `artifacts/v1.0.0/02-define/`, following the current stage numbering used by v0.1.0, although the issue text names `1-define`. | v0.1.0 decision D-08 made the same choice. A duplicate folder is not created. | Move the folder. |

## 9. Doubts and risks

| ID | Item | Type | Handling |
| --- | --- | --- | --- |
| R-01 | The Open Artifact Page host may not keep data across restarts. On the owner's PC the page host once failed to start (port reservation, see the v0.1.0 prototype notes), so the native view is untested. | Risk, blocking for AC-02 | Prove or record limitation (P-03). Do not claim persistence from a static server run. |
| R-02 | The Define documents for v0.2.0 to v0.6.0 are not merged. Their final rules may differ from the issue text read here. | Risk | D-12. Reconcile when each lands. List differences in the review evidence. |
| R-03 | Scoring rules for DATAPREV and PPSA are not in the verified fixtures. | Doubt | D-04. Verify from the edital before showing a score. If absent, counts only. |
| R-04 | The DATAPREV preliminary and final keys differ for annulment. The PPSA public matrix is not a candidate-specific key. | Risk | BR-I09 and revision labels. Do not mix without stating it. |
| R-05 | Report quality depends on enough history. With little data, charts mislead. | Risk | Sample-size note, empty states, honest wording (IL-12, IL-15). |
| R-06 | Cumulative regression grows with each release. | Risk | Regression matrix (AC-17) with a recorded list of checks per release. |
| R-07 | The v0.1.0 runtime and fidelity checks (#164) are still owed and v1.0.0 depends on them. | Dependency | Not taken over. Record the state in the validation record. |
| R-08 | Timer accuracy when a page is hidden or the device sleeps. | Risk | BR-I06 and AC-20. Use a real clock, test background and return. |
| R-09 | Local history stored by the host may be lost on reinstall, and there is no export in this release. | Risk | State the limitation. Portability belongs to #248 and v2.0.0. |
| R-10 | Several areas may compete for the same screen space in the sidebar and top bar. | Risk | IA and wireframes. Keep the contract: one toggle per state, no rail, no right panel. |
| Q-01 | Should the owner want a per-question export of history before v2.0.0? | Open question | Not required. Raise at review. |
| Q-02 | Should goals be daily counts only, or also time-based? | Open question | Follow v0.3.0 Define. v1.0.0 only integrates. |

## 10. Traceability and completion gate

Sources, in order: the owner's instructions; issue #211 and milestone #14; this repository's root documents; the v0.1.0 Define and its acceptance reconciliation; issues #164, #174, #175, #185, #196, #198, #201, #204, #206, #208, #248; the research collection as evidence. Public product references are research, not requirements.

Checklist for #211 (all stay open until the owner approves):

- [ ] Confirm scope, exclusions, data and fixtures, states, flows and acceptance criteria with the owner. **Open.** The owner delegated and will review at the end. Sections 1, 3, 4, 5 and 7 are the proposal.
- [x] Map dependencies and inherited requirements, including decisions and sources of #164, #174 and #175 (section 2). **Done as a draft.** The map must be re-checked once the v0.2.0 to v0.6.0 Defines merge (R-02).
- [ ] Record doubts, risks, verifiable criteria and approval in a native Open Artifact Docs document. **Partly done.** Doubts, risks and criteria are in this file (sections 7 to 9). The native Docs copy and the owner's approval are not done. The native Docs artifact must be created with the Open Artifact tool on the owner's machine, because it is not available in this cloud session. No Docs file was invented.

No downstream stage (Ideation, Information Architecture, User Flows, Wireframes, Brand, Design System, Motion, High Fidelity, Prototype, Validation) starts from this draft until the owner approves it.

Primary issue: https://github.com/ianmaciel7/exams-app/issues/211 . Milestone: https://github.com/ianmaciel7/exams-app/milestone/14 . Related: #158, #164, #174, #175, #185, #196, #197, #198, #201, #204, #206, #208, #245, #246, #248.
