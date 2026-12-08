# Question Type System - v0.1.0 Define

Issue #197 \| 2026-12-07 \| Task ID ulucc2f09 \| Owner-authorized Define delivery, 2026-12-07. This is a cumulative conceptual contract, not a new application implementation or approval of future question formats. The merged Define specification and pilot audit are authoritative for v0.1.0.

## QT01 - Interaction families and release boundaries

One Question entity; one or more stable interaction IDs; interaction, stimulus, presentation content and evaluation are orthogonal. Only single choice is in scope for the two selected pilots. Deferred rows are candidates, not promises or assigned release dates. The evidence column names the basis for taxonomy, not observed support in an exam.

| Interaction | Response and cardinality | Correction when documented | Status / evidence |
| --- | --- | --- | --- |
| Single choice | One option ID, A-N, variable count, radio group | Exact ID match; annulled/missing separate | v0.1.0: DATAPREV 70 x 5, PPSA 60 x 4; QTI choice |
| Multiple choice | Set of stable option IDs; min/max/exact/free per source | Set match; partial only if source states rule | Deferred; QTI choice/Moodle |
| Judgment | One enum (true/false, yes/no) or independent rows | Match each response; aggregate only if defined | Deferred; Moodle True/False |
| Matrix | Row ID to permitted choice set, bounds by row | Row match or source-defined aggregate | Deferred; QTI match |
| Matching | Pair IDs, one/many, reuse constraints | Pair/set match | Deferred; QTI match/associate |
| Ordering | Ordered list of unique IDs, reorder/remove | Sequence match | Deferred; QTI order/Moodle |
| Cloze | Named blanks; text/select/token response per blank | Per-blank documented rule | Deferred; QTI inline choice/text entry; Moodle Cloze |
| Short answer | Text; normalization only when stated | Source-defined exact/accepted strings | Deferred; QTI text entry/Moodle |
| Numerical/calculated | Number, unit, precision, range; preserve generated instance | Explicit tolerance/unit/range | Deferred; Moodle Numerical/Calculated |
| Essay | Long text, explicit constraints, draft | Manual/rubric or self-assessment; pending | Deferred; QTI extended text/Moodle Essay |
| Drag and drop | Token and target IDs; placement/reuse bounds | Match or ordered placements | Deferred; QTI graphic gap match/Moodle |
| Hotspot | Stable region/point IDs, single/multiple, normalized coordinates | Region/point rule | Deferred; QTI hotspot/select point |
| Hottext | Stable marked segment IDs; not native copy selection | Segment ID or set match | Deferred; QTI hottext |
| Graphic interaction | Region association, order, position, drawing | Explicit geometry/rubric only | Deferred; QTI graphic interactions; no drawing engine |
| Slider | Numeric value, min/max/step | Source-defined exact/range | Deferred; QTI slider |
| Upload/media | File or recording reference and limits | Manual/rubric; no real upload in demo | Deferred; QTI upload/media |
| Composite | Map of interaction IDs to independent responses | Per interaction; aggregate only when stated | Deferred; QTI multiple interactions |
| Practical | Code/SQL/configuration/simulation response; no execution by default | Explicit rubric or future approved isolated assessment | Deferred; not an execution engine |
| Instruction/stimulus | No answer, reusable ordered content | Not scored or counted as answerable | Supported as content in v0.1.0 |
| Unknown/custom | Preserve source data, read-only warning | No inferred correction | Safe fallback in v0.1.0; QTI custom interaction conceptual reference |

## QT02 - Stem structure and grouping

A direct question, EXCEPT/incorrect, assertions, assertion-reason, statement combination, V/F sequence, column association, interpretation, case/study, multipart or special instruction does not itself determine interaction. A multiple-choice sequence remains single choice. Shared stimuli use stable IDs, source pages and ordered references, and are not answerable items. PPSA questions 1-10 share a passage; preserve its original relationship. All eight shared source groups are documented in the #245 source verification. Prototype visual fidelity remains #164.

## QT03 - Content fidelity

Ordered blocks in stimulus/stem/options/explanation: plain/rich text, safe Markdown, lists, quotations, links, emphasis, sub/superscript, math, code/SQL/JSON/XML, images and alt/caption, diagrams/SVG, graphs, tables including merged cells, maps, source references and licensed audio/video. Preserve source spelling, formatting, order, option labels, indentation and assets. Overflow is local to complex content; readable reflow, keyboard and screen reader access; missing asset clearly indicated. Never execute code or render unsanitized HTML. Do not infer alt text, explanation, taxonomy, or missing content as official. The fixture is source-verified locally; prototype visual fidelity is not certified.

## QT04 - Conceptual identity, revision and component contract

QuestionMetadata: stable question ID, source exam ID/edition/variant/number, immutable content revision, source references, optional classification. QuestionStimulus: stable ID and ordered references. QuestionContent: ordered typed blocks or source-backed fallback. QuestionInteraction: discriminator, stable ID, option IDs/labels, constraints, response shape. QuestionFeedback: independently versioned key/status, evaluation rule, explanation origin. QuestionReview: future scheduling preference (#196), independent of result. Keep exam identity, source revision, fixture schema version, interaction revision, key revision and attempt distinct; a new source revision cannot silently change historical attempts. QuestionList/QuestionItem reuse rendering by discriminator; no duplicate object types or pages. QTI-inspired only; no QTI XML import/export or conformance claim.

## QT05 - State and accessibility contracts

For single choice: unanswered to draft-selected to submitted-correct/incorrect/ungraded/annulled; retry resets current item only. Selected can change until submission. Eliminating a selected option clears it; restore never automatically selects. Eliminated options are not selectable. Explicit Answer requires valid selection. Selection never reveals key; feedback locks editing until Retry. Missing key and annulled are distinct and never incorrect by default. Unknown interaction remains readable and unavailable for submission. Native radio semantics; accessible names, Tab/arrow/Space, keyboard/touch elimination, no hover-only functionality, visible focus, contrast and announced feedback. Motion is immediate, interruptible, reduced-motion aware and does not shift reading layout. Design system tokens, wireframes, screenshots and runtime tests belong to the appropriate downstream issues, not claimed here.

For deferred formats specify applicable normal/hover/pressed/focus/selected/disabled/read-only/empty/partial/invalid/draft/submitted/graded/pending/manual/error states before activation. Drag has select-then-target or keyboard equivalent; ordering has move buttons; grid has narrow stacked representation; hotspot has equivalent target list when feasible. Composite uses stable subresponse IDs, preserves drafts and context, and never reveals another item's answer. Do not show scissors on incompatible controls. No default score, shuffle, penalty, tolerance or partial credit.

## QT06 - Correction semantics

Match by immutable option IDs, not labels or indices. DATAPREV final key: 69 matched and question 58 annulled; PPSA public matrix: 60 inline marks, explicitly labeled matrix-derived, not candidate-specific final keys. No fabricated key, official explanation or score. Future grading rules: exact, set, sequence, pairs, fields, numerical tolerance and rubrics only with source rules. Distinguish unanswered, invalid, correct, incorrect, partial, annulled, missing key, pending. Preserve attempt snapshot (question/interaction/key revision and order), no silent regrading. Simulation/review scheduling are outside v0.1.0.

## QT07 - Roadmap and activation gate

v0.1.0 supports the selected pilots' single-choice interaction and source content; unknown fallback. Later Learning releases may extend objective interactions and assessment/review only after source evidence and their Define approval. External Integration uses typed stable contracts, not duplicated data. Knowledge Management may add object views/relations without duplicating Question. Specialization may extend certification-specific formats only with real sources; AI cannot silently alter keys or grade as official. Use current roadmap by semantic version, not historical milestone numbers. No promised release allocation for deferred formats.

## QT08 - Traceability and validation

Evidence: [merged Define spec](../spec.md), [pilot structural audit](../pilot-structural-audit.json), #245 data preparation, #248 data evolution, #160 question rendering and #164 validation. Acceptance matrix: interaction -\> source -\> content/stimulus -\> release status -\> response state -\> correction -\> evidence. Pilot source evidence is the audit, not a screenshot or implemented UI. For every newly approved family require representative labeled fixture, explicit cardinality/invalid cases, source-key handling, stable identity/revision conversion, responsive/wireframe/design/motion examples, keyboard/touch and screen-reader checks, visual evidence and execution results. No application/prototype test is marked passed in this Define deliverable.

## Official references (verified 2026-12-07)

- 1EdTech QTI 3.0.1 implementation guide, final release 2024-10-01: https://www.imsglobal.org/spec/qti/v3p0/impl
- Moodle 5.1 question-type catalog: https://docs.moodle.org/501/en/question\_types
- W3C ARIA APG Radio Group Pattern: https://www.w3.org/WAI/ARIA/apg/patterns/radio/
- Source-dependent pilot audit and Foundation handoff are local repository evidence. No claim that every external taxonomy family occurs in the pilots.

Owner authorized completion, review and integration on 2026-12-07. Downstream design/validation gates remain; no application implementation or future format is approved.

## QT09 - Concrete pilot traceability and future activation

| Interaction / source | Content and stimulus | Release status | States and correction | Evidence |
| --- | --- | --- | --- | --- |
| Single choice, DATAPREV CNS003 Type 1 | 70 items, 350 options; 5 shared stimuli | Approved v0.1.0 | Draft selection, explicit Answer, correct/incorrect, annulled, retry; 69 final-key matches, one annulled | ../pilot-structural-audit.json; ../data-fixtures/source-verification.json |
| Single choice, PPSA public matrix | 60 items, 240 options; 3 shared stimuli; includes image alternatives | Approved v0.1.0 | Same draft and retry contract; matrix-derived correction only, no candidate-specific key inference | ../data-fixtures/source-verification.json; #245 |
| Instruction/shared stimulus | 8 linked source groups, no independent response | Approved content, not graded | Readable, preserved reading context | ../data-fixtures/source-verification.json |
| Unknown/custom | Unrecognized source payload and provenance retained externally | Read-only fallback in v0.1.0; no grading | Unsupported/unavailable, no submission | FR-14; #160/#164; synthetic migration rejection test |
| Every other QT01 family | Source and cardinality to be verified at activation | Deferred, not supported in this release | Per QT01/QT05/QT06; no inferred scoring | Applicable future Define issue; no observed pilot evidence |

For each deferred family the QT01 row is its individual taxonomy record, not a claim of an observed source. QT09 resolves the observed pilot evidence and explicitly records deferred source status. No release number assigned by assumption.

### Single-choice state coverage and downstream gates

Anatomy: question metadata, shared stimulus when linked, ordered stem, radio option group with optional media, independent reversible elimination control, explicit Answer, status/feedback and Retry. A long option or unavailable media does not silently erase the item. Applicable states: normal, hover, focus-visible, pressed, selected, disabled/eliminated, read-only/submitted, empty/unanswered, invalid, draft, graded-correct, graded-incorrect, ungraded, annulled, unavailable and source-error/loading only when real work occurs. Partial-credit and pending-manual-review are not applicable to the approved single-choice scoring contract. Preserve selection, focus and scroll during navigation; restoring an eliminated option does not select it. No hover-only touch action, no color-only result, no grading during selection.

#172 wireframes cover anatomy and responsive variants; #174 defines tokens, component states and accessible contrast; #175 defines motion and reduced-motion examples; #176 supplies final visual states; #160/#168 integrate the approved format and state transitions; #164 captures actual screenshots and functional, keyboard, touch and screen-reader results. Composite and other deferred types require the corresponding future release Define and validation gates; no claim of implementation now.

### Version and compatibility policy

Read/write v1 for local pilot fixtures; v0 is supported only as an isolated synthetic legacy rename through a pure upgrade. Optional additive fields retain prior meaning and opaque extensions; a rename requires explicit mapping and lossless projection, a breaking interaction/cardinality change requires a new approved schema and cannot silently reinterpret historic responses. Reject unsupported newer versions and unrecognized executable interactions without mutating their source payload. Retain original source and present a read-only unsupported notice only when the renderer has safe content. Never infer a scoring rule.

The fixture converter preserves question and option identity, source/key/media references, historical option order, response ID, evaluation rule and stored outcome. It does not regrade, create attempts or require a database. See ../data-fixtures/fixture\_upgrade.py and ../data-fixtures/test\_fixture\_upgrade.py for isolated synthetic evidence; runtime attempts and production compatibility belong to future releases/#248.
