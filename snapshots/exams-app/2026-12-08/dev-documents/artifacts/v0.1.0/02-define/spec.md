# v0.1.0 - Learning Workspace - Define

## Current scope revision: v0.1.0-workspace-2026-12-08

**Status: reconciliation required; historical approval below applies only to the earlier baseline.** The dated owner decision in milestone 1 and issues #360, #361 and #362 supersedes contradictory restrictions below. Preserve original question content, explicit answer, elimination, retry, provenance, pagination and stable identities. The historical specification remains evidence, not an alternative current scope.

| ID | Current requirement |
| --- | --- |
| WS-01 | Two-region adaptive shell: Home, Pinned, Contests, local shortcut groups; one sidebar toggle, contextual topbar, basic tabs, back/forward, independent scrolling. |
| WS-02 | Pin/unpin stable destination references, deduplicate, add picker, context menu, section create/rename/collapse/reorder/remove; manual/alphabetical ordering and drag/cancel with keyboard/touch alternative. Never delete source content. |
| WS-03 | Sidebar expanded/rail/peek/resize/mobile drawer, accessible disclosure and focus return. Reconcile historical zero-track with existing 264/56px reference; default requires explicit design contract, not silent approval. |
| WS-04 | Local profile and dedicated Settings gear, appearance light/dark/system, Focus Mode and visible exit/Escape, shortcuts/help; fullscreen only when supported; no sidebar timer. |
| WS-05 | Working Home and preloaded read-only contest/exam pages; contextual display settings for questions per page and independent question/alternative ordering without altering source IDs or official order. Preserve responses, tab, scroll and selection across navigation. |
| WS-06 | Shared page patterns, loading/empty/error/retry, accessibility, reduced motion, persistence limits and no fake account/sync. |
| WS-07 | Complete canonical Sidebar component gallery including labeled future-only fixtures; integrated app exposes only current supported capabilities. Preserve approved brand, palette and type. |
| WS-08 | Search v0.2.0, Daily Practice v0.3.0, Assessments v0.4.0, Scheduled v0.5.0, Performance v0.6.0; advanced spaces/inspector/object management v3.x. No new milestones, production dependencies or backend. |
| WS-09 | Stage-specific current rendered evidence and behavioral tests for this revision; no approval until drift and #360/#361/#362 acceptance criteria are resolved. |

The original FR-09/BR-05 ordering restrictions apply to authoritative source data, not the newly authorized independent presentation preferences. FR-11 and previous tab/settings exclusions are superseded by WS-01–08. Other historical requirements remain applicable unless explicitly superseded.


Approved Define baseline 0.3 \| 2026-12-07 \| Issue #158 \| Task ID gtjqxss5w

Status: Define delivery authorized for review and integration into dev by the owner on 2026-12-07. The functional scope was approved in the issue/milestone; this specification records the integrated baseline. Functional defaults are included in the authorized Define delivery; no downstream implementation or test result is approved by this integration. Foundation #246 and the #197/#245 Define deliverables are accepted and integrated. Downstream design and validation gates remain.

## 1. Problem, goal and scope

The owner needs to study real contest questions without repeatedly opening separate exam and answer-key files. The personal-use prototype demonstrates a continuous reading and answering journey: open the workspace, choose a preloaded exam, read complete questions, select and eliminate alternatives, explicitly submit, see source-backed correction and feedback, reset and navigate. Success means faithful content and stable context on desktop and mobile, not production readiness.

In scope: read-only preloaded exam/question/source content, exam sidebar, contextual exam page, paginated full questions, response selection, reversible elimination, explicit correction, available key/feedback, retry and in-session continuity. The exam header precedes the question list. Short display labels may be used without replacing official role names. Question is one conceptual entity, not an object engine.

Out of scope: administrative CRUD or UI importer; filters, sorting, search, discussion, votes, mock exams, timer, scores/reports, SRS, flashcards, notes, collections, AI, inspector, tabs, spaces, graph, Object Studio, advanced PDF reader, user accounts, auth, backend, database, payments and production infrastructure. No framework, vendor, final component, color, layout measurement or animation decision in Define. Native Open Artifact Page is the target prototype; this Docs artifact is the requirements deliverable.

## 2. Functional requirements

| ID | Requirement | Source |
| --- | --- | --- |
| FR-01 | Show preloaded exams with contest, year, role/specialization and actual available question count. Never label illustrative counts as official. | #158, #245 |
| FR-02 | On choosing an exam, show its identity and metadata followed directly by its full question list; no intermediate route or card-only substitute. Breadcrumb is contextual information, not invented navigation. | #158, #194 |
| FR-03 | Show question number, stable ID and available provenance/classification; retain source ordering, stimulus, full text, alternatives and media. Missing metadata is explicitly unknown or omitted with explanation. | #158, #197 |
| FR-04 | Render the approved interaction for each question; single-choice objective questions, verified for both selected pilot sources. Selecting changes draft response only; never reveals correctness. | #158, #197 |
| FR-05 | For eliminable options, toggle elimination independently; eliminated options cannot be selected, eliminating a selected option clears selection, restoring does not silently select it. | #158, #197 |
| FR-06 | Explicit Answer action confirms only a valid selection; block duplicate submission, preserve chosen option and question revision; no auto-correction. | #158 |
| FR-07 | Use verified key for correct/incorrect feedback; identify key provenance and revision. Missing, withdrawn, annulled or ambiguous key is not incorrect. Show explanation only if available, label its origin, never invent official commentary. | #158, #197, #245 |
| FR-08 | Submitted response is read-only until Retry. Retry clears response and eliminated options for that question only; other questions are unaffected. | #158 |
| FR-09 | Navigate previous/next and explicit page with bounded pagination and complete question items, maintain original order and correct counts. Default: two complete questions per page, a prototype navigation decision rather than an official exam property. | #158 |
| FR-10 | Switching exam and returning restores its page, draft/submission, elimination and reading context by stable IDs in the current session. Sidebar toggles and resize must not reset them. | #158 |
| FR-11 | Sidebar opens by default across desktop/tablet/mobile; dock when space allows, overlay drawer otherwise; only explicit close/reopen changes preference. Closed track is absent; one toggle per state; no collapsed icon rail or right panel. | #158 owner decisions 03-04 Dec |
| FR-12 | Exam entries support normal, hover, focus, pressed, active and long labels; handle empty/unavailable data and error where applicable. On touch, essential functions do not require hover. | #158 |
| FR-13 | Show loading/error/retry only when actual data work occurs; no invented progress. Keep other available questions accessible when one item is unsupported or its media is missing. | #158, #197 |
| FR-14 | Unsupported format: preserve readable source content and identify unsupported interaction; do not coerce to single choice, invent a result or count instructions as questions. | #197 |
| FR-15 | Honor fixture schema version; reject incompatible/invalid input explicitly and preserve valid previous state. UI does not mutate source content. | #245, #248 |

## 3. Business rules and state contract

BR-01. Source question identity is stable, separate from display order, option labels, exam identity, source revision and session response. A corrected source creates a documented content/key revision; no silent replacement of past response meaning.

BR-02. Each valid option has a stable identity and source label. Single-choice permits at most one non-eliminated option. Clicking a new option replaces the previous selection. Clearing selection is possible through elimination or Retry; clicking the selected option again leaves it selected.

BR-03. Question states are unanswered, draft-selected, submitted-correct, submitted-incorrect, submitted-ungraded, annulled, unsupported and unavailable. Invalid data is not a valid answer. Elimination is an independent draft state. Exact-match correction applies only to confirmed single-choice keys; no aggregate scoring or partial credit unless scope is expressly revised.

BR-04. A submitted answer locks editing until Retry; answer-key reveal occurs only after explicit confirmation for graded items. No key exists means show unavailable/ungraded, never fabricate correctness. For annulled items, show annulled with source status, not normal correct/incorrect. Candidate-only answer sheets/keys are not public fixtures.

BR-05. Source order is authoritative. Do not shuffle options, questions, or shared stimuli. A shared stimulus retains association and ordering. Do not execute embedded code or raw untrusted HTML.

BR-06. Exam count must reflect the actual available dataset. For a subset, distinguish available count from official total (if known). Instruction-only blocks are not answerable questions. A missing/malformed question is flagged rather than silently dropped.

BR-07. Store draft and submitted state keyed by exam + stable question ID within the session. Switching page/exam, resizing, opening/closing sidebar, or changing theme does not clear state. Reload/close starts a new session; no durable storage is required for this release.

BR-08. Sidebar preference starts open; explicit toggle, backdrop dismissal or Escape can close an overlay. Selecting exam, viewport resize, orientation and theme do not implicitly close it. Focus returns to the appropriate control after explicit dismissal; no duplicate toggle.

BR-09. The source content is read-only in the UI. External fixture preparation validates provenance, reference integrity, unique IDs, media and answer-key matches before use. Keep source revision, fixture schema and session response distinct.

| From | Action | To / result |
| --- | --- | --- |
| Unanswered | Select valid option | Draft-selected; no correction |
| Draft-selected | Select another valid option | Draft-selected; replaces selection |
| Draft-selected | Eliminate selected option | Unanswered; selection cleared |
| Any editable draft | Restore eliminated option | Same response state; option enabled |
| Draft-selected | Answer | Submitted-correct/incorrect/ungraded or annulled per verified key |
| Unanswered / invalid | Answer | No submission; accessible guidance |
| Submitted | Select or eliminate | No mutation; retry required |
| Submitted | Retry | Unanswered; clear this question only |
| Any | Navigate/switch exam/toggle sidebar | Preserve relevant in-session state |
| Unsupported | Read | Source content and explicit unsupported notice; no false correction |

## 4. Data and question-format contract

Accepted Foundation handoff at dev commit 43a60915dc67381332abadcb5af9490581d00e58. The selected local source bytes match its canonical metadata; all 130 item numbers, option labels and key-marker structures were independently checked. See pilot-structural-audit.json.

| Pilot | Evidence | Remaining gate |
| --- | --- | --- |
| DATAPREV 2026 - Desenvolvimento de Software | Audit reports 41 booklet/key hash matches; CNS003 has four booklet types; key blocks numbered 1-70. FGV final key dated 2026-11-19. | Selected CNS003 Type 1, 20 pages; all 70 items verified structurally against the final key, including one annulment (58). Source review delivered in #245; runtime visual comparison remains #164. Do not infer all variants identical. |
| PPSA 2025 - Desenvolvimento de Sistemas | Audit reports official public 18-page matrix, 60 numbered questions and inline answer markings; local matrix hash match. | Selected 18-page public matrix; all 60 items, four labels each and inline marks verified structurally. Candidate versions and standalone IDCAP keys remain gated. Do not equate public matrix with individual exam/key. |

Official evidence entry points: https://conhecimento.fgv.br/concursos/dataprev26 and https://www.presalpetroleo.gov.br/concurso-publico-ppsa/ . Foundation audit: https://github.com/ianmaciel7/exams-app/blob/6b0322905af516800638f8d47a1093e2e89c613e/artifacts/1-research/contest-documents-audit.md .

Selected pilot dataset: full DATAPREV CNS003 Type 1 and full PPSA public Desenvolvimento de Sistemas matrix, 130 items. Local personal-use references only; if distribution is not authorized, use explicitly synthetic fixtures in distributable previews. Do not redistribute PDFs, candidate data or unlicensed content; the repository is private but privacy does not grant redistribution rights. No real questions, answers or personal records included in this specification.

Conceptual fixture minimum (not a committed implementation schema): manifest {schemaVersion, sourceRevision, sourceURL, sourceHash, verificationStatus, rightsStatus}; exam {id, officialName, displayLabel, year, role, specialization, bookletVersion, orderedQuestionIds, officialTotal?, availableCount}; question {id, revision, sourceLocation, sourceNumber, stimulusRef?, orderedContentBlocks, interactionKind, options, correctionReference, classification?}; option {id, originalLabel, orderedContentBlocks}; answer key {revision, questionId, status, correctOptionIds?, provenance}; session response {examId, questionId, questionRevision, selection, eliminatedIds, submittedState, keyRevision?}. Optional metadata stays optional; no invented taxonomy.

Question type matrix: single choice is the only verified response format for both pilots; multiple choice/judgment are deferred until later scope approval. Shared stimulus, statements, EXCEPT/incorrect prompts and rich content are independent of answer interaction. Other #197 QT01 families remain deferred; preserve source and show unsupported notice rather than misclassify. #197 owns the cumulative catalog and #245 owns fixture creation/validation. Source blocks may include text, lists, math, code, tables and figures as present; no arbitrary executable content.

Version policy: initial fixture schema v1 (contract for #245); supported versions declared in manifest; invalid or unsupported versions fail explicitly; deterministic isolated conversion with stable IDs, verified source/media references, no lost keys or responses. Seeds and transformations are separate; no database migration or production service. #245 owns implementation/evidence.

## 5. Non-functional requirements

| ID | Requirement | Verification target |
| --- | --- | --- |
| NFR-01 | Source fidelity and traceability | Compare ordered text, alternatives, stimuli, figures/tables and answer-key status to authorized sources; retain source locations and revisions. |
| NFR-02 | Responsive reading | Desktop, tablet, narrow mobile and landscape; no global horizontal overflow, clipping or hidden essential controls; local scrolling for wide code/table where necessary. |
| NFR-03 | Accessibility | WCAG 2.2 AA applicable checks; semantic controls, keyboard, visible focus, text/shape beyond color, accessible feedback, accessible toggle state, touch and reduced motion. |
| NFR-04 | Interaction continuity | Selection, focus, page, scroll and session state remain coherent during rapid navigation, resize, toggle and retry; immediate meaningful feedback; no duplicate actions. |
| NFR-05 | Security/privacy | Read-only authorized fixtures; no untrusted HTML execution, private candidate data, credentials, unlicensed content or network dependency assumed. |
| NFR-06 | Maintainability | Stable identities, clear data boundaries and explicit schema/revision support; source data separate from session state; no production architecture imposed. |
| NFR-07 | Performance and motion | Usable reading under representative long-content/media cases; measure response/frames at validation, record hardware/browser and actual evidence; target p95 interaction response \<\= 100 ms on a recorded representative device after load, measured in #164; no measured result claimed. |
| NFR-08 | Scope integrity | Native Open Artifact prototype, no extra product module or future-release feature. Design stages choose components/tokens, not Define. |

## 6. Acceptance criteria (not executed)

| ID | Given / when / then | Requirements |
| --- | --- | --- |
| AC-01 | Given valid preloaded data, open workspace; sidebar visible, each entry shows consistent identity/count, and selected exam page has header then complete list. | FR-01,02,11 |
| AC-02 | Select a different exam; breadcrumb/metadata, list and count update together without fake routes; returning restores prior page and responses. | FR-02,10 |
| AC-03 | Compare each selected source item; text/order/labels/figures/tables and provenance match; missing metadata/assets visibly distinguished. | FR-03,13; NFR-01 |
| AC-04 | Select A then B; only B selected, no key or correctness before Answer; Answer without valid choice cannot submit. | FR-04,06 |
| AC-05 | Eliminate selected B, then restore it; B is cleared and blocked while eliminated, then enabled without automatic selection. Other questions unaffected. | FR-05 |
| AC-06 | Submit correct and incorrect synthetic test cases; exact key match yields appropriate distinct text/icon feedback; submission locks response, repeated action creates no duplicate. | FR-06,07 |
| AC-07 | Missing/unverified/annulled key or unsupported format; no false correct/incorrect result, relevant status/source shown, remaining questions usable. | FR-07,13,14 |
| AC-08 | Retry a submitted question; clear only its answer/eliminations, preserve other state; focus returns to useful control. | FR-08 |
| AC-09 | First/last/empty/single-page dataset and long list; bounded pagination and correct counts, no lost/duplicated questions, preserved order. | FR-09 |
| AC-10 | Switch exam, page, theme, resize and toggle; session states and reading context restored, no unintended submission or reset. | FR-10,11 |
| AC-11 | On 390x844, 960x432, 1280x800 and additional narrow/zoom cases, sidebar default open, dock/drawer adaptive, explicit close gives zero track and one reopen control; no rail/right panel. Escape/backdrop close only when applicable; focus returns. | FR-11,12; NFR-02,03 |
| AC-12 | Keyboard, touch and screen reader paths cover select, eliminate, Answer, Retry, page and toggle; visible focus, accessible labels/feedback, no hover-only action or color-only result. | NFR-03 |
| AC-13 | Long labels, code, images, shared stimuli, absent media and malformed items; no global overflow or silent fabricated content. | FR-03,12,13,14; NFR-01,02 |
| AC-14 | Duplicate IDs, dangling references, invalid key option, unknown version; validator reports errors, rejects invalid fixture without mutation or silent loss. | FR-15; NFR-05,06 |
| AC-15 | Convert isolated synthetic fixture between supported revisions; repeat deterministically, preserve stable IDs and references; reject unsupported version, no database. | FR-15 |
| AC-16 | Inspect feature list and runtime; no excluded module, no live production infrastructure, no redistribution of gated material. | NFR-05,08 |
| AC-17 | Rapid interaction/resize, long content, reduced motion, light/dark if supported; capture real DOM/screens, traces and actual observed failures. | NFR-02,03,04,07 |

Test fixtures are synthetic and labeled as such; no real exam content is supplied in this document. All ACs are planned, not passed. Validation evidence belongs in #164 and implementation issues #160-163/#168.

## 7. Resolved defaults and approval decisions

| Decision | State | Approved resolution / remaining verification |
| --- | --- | --- |
| D-01 exact DATAPREV booklet type and PPSA matrix variant | Verified source; accepted | Selected DATAPREV CNS003 Type 1 and PPSA public matrix; structural audit passed. |
| D-02 full exam versus subset | Accepted default | Complete 70 + 60 source items for local personal use; synthetic fixtures for distributable previews when rights are unverified. |
| D-03 initial exam and page size | Accepted default | DATAPREV selected initially if available; otherwise PPSA, then empty state. Two complete items per page; no UI configuration. |
| D-04 key missing/annulled | Accepted default | Missing key: submitted-ungraded; annulled: explicit annulled feedback after Answer, no fabricated correct option; Retry allowed in both cases. PPSA matrix feedback labeled as matrix-derived. |
| D-05 persistence | Accepted default | In-session continuity only; reload/close starts a new session. |
| D-06 actual response formats | Verified format; accepted | All 130 item structures checked; single choice only, 5 or 4 options. Other interactions deferred; #197 retains cumulative catalog. |
| D-07 rights/privacy and official source revision | Restricted use; verified | Foundation accepted with rights/privacy exceptions. Verified hashes; personal-use local sources only; synthetic public previews. No missing candidate keys inferred. |
| D-08 folder naming discrepancy | Resolved | #158 specifies artifacts/v0.1.0/02-define/ while milestone retains legacy 1-define/ text. Use the current issue path 02-define as canonical; retain legacy references as historical, no duplicate folder. |
| D-09 sidebar contradictions | Resolved by later owner decision | 03-04 Dec #158 wins over older auto-close/56px rail examples. |
| D-10 feedback behavior | Resolved by current issue | Selecting never corrects; explicit Answer shows correction, superseding older exploratory read-only scope. |
| D-11 non-functional thresholds | Accepted target; runtime untested | Candidate target p95 \<\= 100 ms after load for simple local interactions; measure in #164, record device/browser and any failure. |

## 8. Traceability and completion gate

Current source hierarchy: owner decisions in #158 (including 03-04 Dec precedence) and milestone #1, related #197/#245/#248, then read-only Foundation evidence; historical prototypes and public benchmarks are references, not automatic requirements. Do not interpret this draft as a new product-wide vision or design approval.

- [x] Preliminary scope, requirements, state/business rules, edge cases, acceptance criteria, dependencies and unresolved decisions documented.
- [x] Verify selected source hashes and item-level structures; coordinate the scope and downstream fixture checks with #197/#245.
- [x] Reconcile stage order, canonical Define path, functional defaults and integrated Foundation evidence.
- [x] Owner authorized the Define deliverable for review and integration into dev.
- [x] Record review revision and integration on #158; #197/#245 delivered, and downstream design/validation gates retained. Research #166 is consolidated into Foundation.

Primary issue: https://github.com/ianmaciel7/exams-app/issues/158 ; milestone: https://github.com/ianmaciel7/exams-app/milestone/1 ; related: https://github.com/ianmaciel7/exams-app/issues/197 , https://github.com/ianmaciel7/exams-app/issues/245 , https://github.com/ianmaciel7/exams-app/issues/246 , https://github.com/ianmaciel7/exams-app/issues/248 .

## 9. Reconciliation and review readiness - 2026-12-07

Foundation #246 is accepted and integrated. Research #166 is retired as a separate stage; continuous research is maintained in Foundation and applicable downstream stages. No separate research gate remains.

The item-level structural audit records 130 of 130 sequential numbers and expected option labels, 69 DATAPREV final-key matches, one annulled DATAPREV item (58), and 60 PPSA public matrix marks. All three source hashes match the accepted canonical inventory. No question text, answer letters or personal data is published. This is not a visual transcription or content-fidelity certification; #245 owns fixture preparation and item/media comparison, and #164 owns actual prototype validation. The PPSA matrix has a shared stimulus for questions 1-10; preserve that context. Candidate-specific PPSA keys remain unavailable and are not required to use the public matrix with explicit provenance.

The decisions above are defaults accepted for the prototype under the owner's instruction to complete Define. The owner subsequently authorized review and integration into dev on 2026-12-07; this is not independent approval of downstream fixture preparation or prototype validation. No implementation or actual acceptance test is claimed. The release excludes persistent storage, additional interaction families and public redistribution of rights-unverified content. The #197 and #245 Define deliverables are integrated; downstream obligations remain assigned.

Completion readiness: requirements, rules, criteria, source inventory, scope reconciliation and functional defaults are documented. Owner authorized review and integration; #245 source verification is delivered, and #164 retains runtime fidelity validation.

### Implementation handoff details

The open sidebar has one close toggle at the end of its own header; the closed sidebar has one reopen toggle at the start of the workspace header, with no residual track, rail, separator or gap. Use the existing approved left-panel outline icon without an arrow; no right-panel toggle in this release. Preserve selection and scroll. Accessible names, tooltip, keyboard, touch, visible focus and focus restoration are required. Theme control stays in the sidebar if present. Do not duplicate toggles in question headers. These are inherited owner decisions, not a new component or styling selection.

Metadata is informational unless a real destination exists. Preserve stable source identifiers, original role/specialization and verified counts; use Analista de TI as a short preview label when appropriate. No fake navigation or relation pages. Record source-origin labels for final-key correction versus matrix-marked feedback. Fixture generation and visual validation remain separate deliverables.

Approved prototype defaults are explicit: DATAPREV Type 1 first, PPSA public matrix second; two items per page; no reload persistence; no direct deselection by repeated click; Retry resets the current item; p95 local interaction target 100 ms. Owner approval applies to these choices, not to a future implementation or validation result.

## 10. Final Define reconciliation

All three Define deliverables are integrated: #158 (PR #252), #197 (PR #254), #245 (PR #255). The owner authorized completion and integration. The functional defaults D-01 through D-06 and D-11 are accepted for this prototype specification, not measured runtime outcomes. D-07 remains a rights restriction. The canonical path is 02-define. This section supersedes historical draft status and independent-gate statements above.

The two selected sources contain 130 single-choice items, 590 options, 8 shared stimuli and 21 source-derived media assets with 21 descriptions. See [source verification](data-fixtures/source-verification.json), [fixture guide](data-fixtures/README.md), [question taxonomy](question-type-system/catalog.md) and [acceptance reconciliation](acceptance-reconciliation.md). No source content is distributed. The local source-verified fixture is not a certification of rendered visual typography or assistive technology. PPSA public matrix marks are not candidate-specific final keys.

L01: preserve exam, edition, source, institution/board, role and classification identifiers where available, and distinguish real links from informational labels. The current fixture has exam, source, item, interaction, option, stimulus and media IDs; other source-backed classification is optional. No fabricated relations or destination pages. Future object links, individual object views and right panel belong to #194 and their respective approved releases.

The v0.1.0 sidebar has no global duplicate toggle in page/question headers. Use accessible names, expanded/controls semantics where applicable, tooltip, visible focus, explicit keyboard/touch actions, reduced motion and focus restoration; #174 specifies visual states, #175 motion, #160/#168 implement approved controls, #164 verifies DOM, screenshots and responsive behavior. No right-panel runtime is required here. No prototype tests are marked passed by Define.

Version policy: source fixture schema v1 is the supported reader/writer contract; synthetic legacy v0 is migrated by a separate pure transformation with stable IDs, source/key/media references and attempt snapshots preserved. Unknown newer versions and unsupported interaction types are rejected without altering originals; optional opaque extension fields are retained. No production migration, persistent attempt system or new release feature is authorized.

The final review evidence records integration and scope disposition for each original checkbox. Criteria requiring downstream design or executable prototype validation remain explicit obligations there, not falsely reported as completed runtime tests.

## Change Request — Configurable Page Size and Independent Ordering (#332)

Owner-requested scoped amendment \| 2026-12-08 \| Issue #332 \| Task ID p4n8k2v6m \| Amends: FR-09, BR-05, D-03 (Milestone #1 / v0.1.0).

Status: Scoped Define amendment to the approved #158 baseline. All existing approved #158 requirements, business rules, data contracts, non-functional requirements, and acceptance criteria above remain preserved verbatim except where explicitly amended below for configurable page size and independent view ordering. No unrelated requirement is reopened, no application framework/backend/auth/database/filtering/search/mock-exam scope is added, and no downstream Design System (#333), Interactive Prototype (#334), or Validation (#164) stage is approved by this amendment. Native Open Artifact Docs mirror synchronization belongs to #312.

### 1. Scoped functional requirements (FR-09a..FR-09d)

| ID | Requirement | Amends / Source |
| --- | --- | --- |
| FR-09a | **Configurable page size:** Replace the fixed two-question limit with a per-contest selectable page size supporting `2`, `5`, `10`, `20`, and `50` complete questions per page. Preserve `2` as the initial default. Handle short final pages (`1` to `pageSize - 1` items without padding or loss), single-page datasets (`1 <= totalQuestions <= pageSize`, `totalPages = 1`, disabled boundary controls), and empty datasets (`0` items, bounded disabled pagination, explicit empty-state notice). | Amends FR-09, D-03; #332 |
| FR-09b | **Independent question ordering:** Support three per-contest question display modes: `original` (default, authoritative source order), `reverse` (inverse of source order), and `random` (deterministic seeded unbiased permutation, e.g., Fisher–Yates driven by a dedicated `questionOrderSeed`). Provide an explicit `Reshuffle questions` action that rotates `questionOrderSeed` and affects only question order, without altering page size, alternative order, or `optionOrderSeed`. | Amends FR-09, BR-05; #332 |
| FR-09c | **Independent alternative ordering:** Support two per-contest alternative/choice display modes: `original` (default, authoritative source option order) and `random` (deterministic seeded unbiased permutation, e.g., Fisher–Yates driven by a dedicated `optionOrderSeed` combined with canonical `question.id`). Provide an explicit `Reshuffle alternatives` action that rotates `optionOrderSeed` and affects only alternative order, without altering page size, question order, or `questionOrderSeed`. | Amends BR-05; #332 |
| FR-09d | **Explicit restore defaults and page/anchor continuity:** Provide an explicit `Restore defaults` action that resets the current contest's page size to `2`, question order to `original`, and alternative order to `original` without deleting or mutating any draft selection, submitted answer, grading state, or eliminated alternative. On page-size or question-order changes, preserve the current first-visible question (canonical `question.id` anchor) on the target page when practical, clamping the resulting page to `[1, totalPages]` with deterministic fallback to page `1` when empty or invalid. Scope view preferences (`pageSize`, `questionOrder`, `questionOrderSeed`, `optionOrder`, `optionOrderSeed`, `page`) per contest within the current session; switching contests and returning restores them alongside responses. | Extends FR-09, FR-10; #332 |

### 2. Scoped business rules (BR-05a..BR-05c)

BR-05a. **Canonical identity, provenance, and grading invariance.** Source numbering (`sourceNumber`), stable `question.id`, stable `option.id`, and source provenance remain immutable regardless of display order. Draft selections, eliminations, submission payloads, answer-key verification, feedback, and Retry MUST always key by canonical `question.id` and `option.id`—never by displayed choice letter (`A`/`B`/`C`/`D`/`E`) or rendered array index. Changing page size, changing question or alternative order, reshuffling, or restoring defaults MUST NOT trigger automatic grading, alter a submitted outcome, or lose draft/submitted/eliminated state. Retry resets only the targeted question's response and eliminations and never resets contest view preferences.

BR-05b. **Safety and eligibility rules for ordering.** Source order remains authoritative whenever reordering is unsafe or eligibility is unknown:
- **Order-dependent alternatives:** Skip alternative shuffling and preserve source option order for any question whose alternatives are marked ineligible, have unknown/unverified shuffle eligibility, or contain order-dependent references—including explicit letter/label references (e.g., `"a alternativa A"`, `"opções B e C"`), positional/aggregate references (e.g., `"todas as anteriores"`, `"nenhuma das anteriores"`, `"ambas"`, `"somente as alternativas acima"`), or sequential/numerical dependencies where order carries semantic meaning.
- **Grouped and shared-stimulus questions:** Keep questions linked to a shared stimulus (including the 8 documented shared-stimulus groups across DATAPREV and PPSA, such as PPSA questions 1–10) or explicit inter-question dependencies safely ordered as a cohesive unit (or in source order when reordering would break reading context), never orphaning a dependent item from its stimulus.
- **Accessible safety feedback:** Whenever alternative shuffling or question reordering is skipped or constrained for safety/eligibility reasons, display localized (pt-BR), non-intrusive, accessible UI feedback (visible text paired with programmatic association such as `aria-describedby` or a polite status notice) explaining why source order was preserved.

BR-05c. **Seeded determinism and session-only persistence boundary.** Random question order and random alternative order MUST use separate seeds (`questionOrderSeed` and `optionOrderSeed`) and an unbiased deterministic permutation (Fisher–Yates) so the same seed reproduces the exact same order across page navigation, contest switches, sidebar toggles, theme changes, and viewport resizes. Session-only persistence from BR-07 and D-05 remains the v0.1.0 baseline (reload/close starts a new session; no backend, authentication, or database). Any future reload persistence of view preferences requires a separate reviewed amendment limited to local browser storage (`localStorage`) only.

### 3. Scoped acceptance criteria (AC-18..AC-22, not executed)

| ID | Given / when / then | Requirements |
| --- | --- | --- |
| AC-18 | Given a contest with 70, 60, 1, or 0 items, select page sizes `2`, `5`, `10`, `20`, and `50` in turn; default opens at `2`, total pages and item ranges recalculate accurately without dropped or duplicated items, short final pages render only remaining items, single-page and empty datasets disable out-of-range controls, and changing page size preserves the first-visible question anchor clamped to `[1, totalPages]` (falling back to page `1` when empty/invalid). | FR-09a, FR-09d |
| AC-19 | Given an active contest, switch question order between `original`, `reverse`, and `random` and trigger `Reshuffle questions`; order updates deterministically per seed, source numbering/provenance remain intact, and neither page size nor alternative order/seed changes. Switch to another contest and return; each contest restores its own view settings and page independently. | FR-09b, FR-09d; BR-05c |
| AC-20 | Given an active contest with eligible single-choice questions, toggle alternative order between `original` and `random` and trigger `Reshuffle alternatives`; only choice order changes using `optionOrderSeed`, question order and page size stay unchanged, and selecting/eliminating/submitting/retrying keys strictly by canonical `question.id` and `option.id` with identical grading outcomes across all orderings and after `Restore defaults`. | FR-09c, FR-09d; BR-05a, BR-05c |
| AC-21 | Given questions with order-dependent alternatives (e.g., letter references, `"todas as anteriores"`, `"nenhuma das anteriores"`, `"ambas"`, sequential dependencies, or unknown eligibility) and shared-stimulus groups (e.g., PPSA questions 1–10), enable random ordering; unsafe alternatives stay in source order, shared-stimulus groups preserve cohesive reading context, and accessible localized feedback explains why shuffling was skipped/constrained. | BR-05b; NFR-03 |
| AC-22 | Given draft selections, eliminations, and submitted answers on a contest, change page size, reorder questions, shuffle alternatives, reshuffle each independently, and invoke `Restore defaults`; defaults return to `2` / `original` / `original`, no automatic grading occurs, no response or elimination is lost, and reload starts a fresh session per the session-only baseline. | FR-09d; BR-05a, BR-05c, BR-07 |

All criteria AC-18 through AC-22 are planned, not executed.

### 4. Remaining decisions and downstream handoff

| Item | Owner / Issue | Scope and handoff boundary |
| --- | --- | --- |
| Control anatomy, layout, tokens, and pt-BR microcopy | #333 (08 Design System) | Define where page-size, question-order, alternative-order, reshuffle, restore-defaults, and safety-skip notice controls sit within the existing reading axis on desktop and mobile, preserving #296 pagination and WCAG 2.2 AA contrast/focus/touch targets. |
| Runtime state, seeded permutation, anchor math, and eligibility checks | #334 (11 Interactive Prototype) | Implement per-contest session state, independent `questionOrderSeed`/`optionOrderSeed` Fisher–Yates permutations, first-visible-question anchor clamping, safety-skip rules with accessible feedback, and automated state/browser verification. |
| Native Open Artifact Docs mirror | #312 | Synchronize this Define amendment (#332) to the native Open Artifact Docs mirror once reviewed. |
| Cross-surface validation and evidence | #164 (12 Validation) | Verify AC-18..AC-22 across desktop/mobile viewports, keyboard/touch/screen-reader paths, light/dark themes, and score invariance with real captured evidence. |
| Optional reload persistence (`localStorage`) | Deferred (separate amendment) | Not authorized in #332; session-only continuity (BR-07/D-05) remains active unless a separate reviewed amendment approves `localStorage`-only persistence. |
