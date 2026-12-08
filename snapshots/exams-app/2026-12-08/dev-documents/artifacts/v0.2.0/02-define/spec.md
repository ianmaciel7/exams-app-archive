# v0.2.0 - Question Discovery - Define

Define draft 0.1 | 2026-12-07 | Issue #198 | Milestone #11

Status: **drafted by Claude under the owner's blanket delegation ("Escolha você mesmo e no fim, quando tiver feito tudo, eu faço revisão", 2026-12-07). Every choice below is "decided by Claude, pending owner review". It is not owner approval.** Nothing here approves design, a prototype or a later release. Scope comes from milestone #11 and issue #198 only; no capability is added beyond them.

## 1. Problem, goal and scope

In v0.1.0 the owner reads and answers the questions of one exam at a time. With 130 items across two exams (and more later) there is no way to find the questions that matter: those of one discipline, one board, one year, or those not yet answered. v0.2.0 adds **discovery over the preloaded question collection**: text search, combinable filters, sorting, counts, pagination, clearing filters, and explicit empty/error states, ending in the same complete, answerable question as in v0.1.0. Success is a fast, trustworthy way to narrow the collection and keep working, with zero spoilers and zero invented classification. It is not production search.

In scope (milestone #11, unchanged):

- text search; combinable filters by discipline/subject, board, organ, exam, role, year, format and status;
- sorting, result count, pagination, clear filters;
- empty, no-result and error states;
- selecting questions from the preloaded collection and answering them in the existing flow.

Out of scope: any CRUD or visual importer of exams/questions; custom or persistent collections, saved filters or saved searches; mock exams, timer, scores, reports, spaced repetition; notes, tags created by the user, AI, ranking by learned weakness; fuzzy/semantic search; backend, database, authentication, production search engine; any v0.3.0+ capability (practice sessions, review queues, analytics). No framework, vendor, layout, color, component or animation decision is made in Define.

## 2. Inherited requirements (non-regression)

All of v0.1.0 remains in force: [Define 0.3](../../v0.1.0/02-define/spec.md) FR-01-FR-15, BR-01-BR-09, AC-01-AC-17, the [question type system](../../v0.1.0/02-define/question-type-system/catalog.md), the [fixture contract](../../v0.1.0/02-define/data-fixtures/README.md), the approved Design System, motion rules, brand B Prumo and the validated prototype behavior ([12 Validation](../../v0.1.0/12-validation/README.md), still unapproved by the owner). In particular:

- a result is the **same QuestionItem** as in v0.1.0 (select, eliminate, Answer, Retry, feedback), not a copy or a summary card that answers differently (BR-01, FR-04-FR-08);
- source order of options, stimuli and content blocks is unchanged (BR-05); correctness is never revealed before an explicit Answer (BR-04);
- session state is keyed by exam + stable question ID and survives search, filtering, paging, sidebar toggling and resize (BR-07);
- the exam sidebar, exam page and pagination of v0.1.0 keep working unchanged; discovery is an addition, not a replacement.

## 3. Data reality (what can be filtered)

The v0.1.0 fixtures (schema v1, 130 real items locally, synthetic items in Git) carry these properties. Facets are defined from what exists, never from what would be convenient.

| Facet (stable ID) | Source of values | Availability |
| --- | --- | --- |
| `exam` | exam record (name, display label) | present |
| `organ` | exam/source record (e.g. DATAPREV, PPSA) | present |
| `board` | source record (expected FGV for DATAPREV, IDCAP for PPSA, to be confirmed from the fixture/source record at Prototype; unknown if absent) | present or `unknown` |
| `role` | exam record (role/specialization) | present |
| `year` | exam record | present |
| `discipline` | `source_section` of the item (e.g. Língua Portuguesa, Conhecimentos Específicos); this is the exam's own block heading, not a taxonomy | present for the two pilots |
| `subject` (assunto) | **not in the pilot sources** | absent unless an additive classification overlay exists (D-03) |
| `format` | interaction kind (single choice; unsupported kinds as `unsupported`) | present |
| `status` | session state (BR-03), derived, never stored in the fixture | derived |

No board syllabus, topic, difficulty, "performance of the community" or statistic exists in the sources and none is invented.

## 4. Functional requirements

| ID | Requirement |
| --- | --- |
| DQ-01 | A discovery view lists questions from the whole preloaded collection (all exams), as complete QuestionItems in the order given by the active sort. It shows a header with the total count and the filtered count ("N of M"), reflecting the real dataset (BR-06). |
| DQ-02 | **Text search.** One input; case- and accent-insensitive; whitespace-separated terms combine with AND; a quoted phrase matches contiguous text; matching is by normalized substring. No stemming, fuzzy matching or synonyms. Empty input means no text filter. |
| DQ-03 | Search covers the visible text of: question number and stable ID, stimulus text, stem, option text, and the classification labels. It **never** indexes answer keys, matrix marks, key status, feedback or explanations, so a query cannot reveal correctness. Image-only options and media are searchable only through their human-readable description if one exists, and the result states when a match came from a description. |
| DQ-04 | **Combinable filters** over the facets in section 3: AND across facets, OR within a facet. Applied filters are visible as removable items and each has an accessible name. Facets with no data in the loaded collection are hidden, not shown empty; facets with a single value stay available. |
| DQ-05 | **Faceted counts.** Each filter value shows the number of questions that would result if chosen, given the other active facets. Zero-count values stay visible but are not selectable, unless already selected (then removable). Counts and the result count update together. |
| DQ-06 | **Status filter (no spoilers).** Values: unanswered, draft-selected, submitted-correct, submitted-incorrect, submitted-ungraded, annulled, unsupported (BR-03). Correct/incorrect/annulled/ungraded are only counted once revealed by an explicit Answer. Source-side key status (an item whose key is annulled or missing) is not filterable before it is revealed. Retry returns the item to unanswered and re-evaluates every active filter. |
| DQ-07 | **Sorting.** Default: source order (exam order, then source question number), deterministic and stable. Alternatives: exam newest first (year descending, then source order), question number ascending/descending within the filtered set, discipline (source block order). No relevance score, no learned or personalized order, no random order. Sort never changes identity or position within a source. |
| DQ-08 | **Pagination.** Bounded pages of complete items with previous/next and explicit page, count "questions X to Y of N". Default page size 2 (preserves v0.1.0). A page-size control with 2, 5 and 10 is added, session-only. Changing search, filters, sort or page size returns to page 1 and the top of the list; changing only page keeps filters. |
| DQ-09 | **Clear filters.** One action clears every filter and the text, and another removes a single filter. Sort and page size are preferences, not filters, and are kept by clear. Clearing returns to page 1. |
| DQ-10 | **Selecting questions.** Selecting a result means opening/working that question in place with the existing QuestionItem; no checkboxes, no persistent selection, no saved set. The current filtered result set is the only "temporary selection" and it lives in the session; it is not a collection (milestone #11). Question IDs, not list positions, identify items. |
| DQ-11 | **Context.** Each result shows its exam, discipline and number (and other classification available) as informational labels, linking to the exam page only if a real destination exists (v0.1.0 rule: no fake navigation). Opening the exam page from a result lands on the same question's page when feasible; otherwise on the exam page with an honest label. |
| DQ-12 | **Empty and error states.** (a) Empty collection: explicit message, no controls that cannot work. (b) No results: states the active filters and offers Clear. (c) Invalid fixture, classification overlay or contract version: explicit error naming what was rejected, previous valid data kept (FR-15). (d) Loading appears only if real data work happens (FR-13); no invented progress. |
| DQ-13 | **Unknown and missing values.** An item lacking a facet value is grouped under a visible "Unknown" value of that facet; it is never dropped and never given an invented value. An item that is unsupported or has missing media still appears and is filterable. |
| DQ-14 | **Session continuity.** Search text, filters, sort, page size, page, scroll and every response survive: switching to an exam page and back, theme change, resize, sidebar close/reopen. Reload/close starts a new session (v0.1.0 D-05 still applies); no durable filter storage. |
| DQ-15 | **Announcements and focus.** Result count, "no results" and error are announced to assistive technology; typing does not move focus; filter changes keep focus on the control used; activating Clear moves focus to a stable, meaningful target. |
| DQ-16 | **Derived index.** The search/filter index is derived from the authoritative fixtures at load, rebuilt deterministically, never edited by the user, and never the source of truth (D-06). |

## 5. Business and data rules

BR-10. Facet and value identifiers are stable and separate from display labels, ordering and language. Rename changes only the label. Merge keeps an alias map from old to new value IDs so past references resolve. Unknown values map to `unknown`. Removed values drop out of facets but never from the questions that carried them.

BR-11. Filtering, searching and sorting are pure functions of (authoritative fixtures, optional classification overlay, session responses, query state). Same inputs produce the same ordered result on every run.

BR-12. The classification overlay (D-03) is additive to schema v1: keyed by stable question ID plus the content revision it was prepared for, with a provenance field per value. A mismatching revision marks the entry stale and it is not applied, with a visible notice. Overlay values never overwrite source properties and are never generated by the prototype.

BR-13. The search/filter contract has its own version (`discovery_contract_version`, starting at 1), declared next to the fixture schema version. Unsupported versions are rejected explicitly without mutation, as in v0.1.0 FR-15. Selected/answered question IDs are preserved across supported upgrades (milestone data-evolution criterion, #248 MIG-01-MIG-20 apply by reference, no new infrastructure).

BR-14. A query state (text, facet selections, sort, page size) has a canonical serialized form used only for tests and in-session restore. It is not a URL, route or deep link in this release.

BR-15. No spoilers: no count, label, ordering, highlight, empty state or announcement may reveal correct options, key status or explanations before an explicit Answer on that item.

## 6. Non-functional requirements

| ID | Requirement | Verification target |
| --- | --- | --- |
| NFR-D1 | Interaction speed: search and filter on the loaded collection feel immediate; target p95 from input to updated results and counts <= 100 ms on a recorded representative device after load, for 130 items and a larger synthetic set of at least 1,000 items. No result is claimed here. | Measured in #200 with device/browser recorded. |
| NFR-D2 | Accessibility (WCAG 2.2 AA applicable): labelled search and filter controls, keyboard operation of every filter, visible focus, results/state not conveyed by color alone, announced counts, touch targets, reduced motion. | #200 plus assistive-technology limits recorded. |
| NFR-D3 | Responsive: search, all filters, sort, page size and Clear usable at 320, 390, 768, 960x432, 1280, 1920 px and zoom, with no global horizontal overflow and no essential control hidden. | #200 captures. |
| NFR-D4 | Fidelity and non-regression: v0.1.0 AC-01-AC-17 re-run on the discovery results; no question content altered by indexing or display. | #200 matrix. |
| NFR-D5 | Privacy/security: no real question text, key or personal data in Git; synthetic fixtures for committed tests; query text is never sent anywhere; no untrusted HTML rendered, including in highlights. | leak scan reused from v0.1.0. |
| NFR-D6 | Maintainability: facets, values, contract version and overlay are declarative data; adding a facet value requires no UI code change. | review of the prototype. |
| NFR-D7 | Scope integrity: native Open Artifact Page; no framework, backend or production service; no later-release feature. | feature list check. |

## 7. Acceptance criteria (planned, not executed)

| ID | Given / when / then | Covers |
| --- | --- | --- |
| AC-D01 | Given the loaded collection, open discovery: total and filtered counts equal, all questions reachable, default source order, header before list. | DQ-01, DQ-07 |
| AC-D02 | Search a term with uppercase and accents ("Ação" vs "acao"): same results; two terms narrow with AND; a quoted phrase matches only contiguous text; empty input restores all. | DQ-02 |
| AC-D03 | Search for a word that appears only in an answer key, matrix mark or explanation: no result from those fields; the query cannot reveal correctness. | DQ-03, BR-15 |
| AC-D04 | Select values in two facets and two values in one facet: AND across, OR within; chips removable one by one; counts match an independent recount. | DQ-04, DQ-05 |
| AC-D05 | Facet counts update with every other facet; a zero-count value is visible and not selectable; a selected value that drops to zero is still removable. | DQ-05 |
| AC-D06 | Status filter before any Answer: only unanswered/draft exist, no correct/incorrect/annulled value is counted. After Answer on correct, incorrect, annulled and missing-key synthetic items, each appears under its own status; Retry moves it back and updates the visible list and counts. | DQ-06, BR-15 |
| AC-D07 | Each sort option gives a deterministic, repeatable order; changing sort keeps filters; default equals v0.1.0 source order. | DQ-07, BR-11 |
| AC-D08 | First, last, single-page, exact-multiple and empty-result sets: correct "X to Y of N", disabled bounds, page size 2/5/10 re-partitions without losing or duplicating an item; any filter/sort change returns to page 1. | DQ-08 |
| AC-D09 | Clear all removes text and filters and returns page 1 with sort/page size kept; removing a single filter works; focus lands on a stable target. | DQ-09, DQ-15 |
| AC-D10 | Answer, eliminate and Retry inside a result behave exactly as in v0.1.0 (AC-04-AC-08); the same state shows on the exam page and in discovery. | DQ-10, inherited |
| AC-D11 | No-result query shows active filters and Clear; empty collection shows its own state; an invalid overlay/contract version is rejected with a named reason, previous data kept. | DQ-12, BR-13 |
| AC-D12 | Item without a facet value appears under Unknown and is filterable; unsupported and missing-media items stay in results and filters. | DQ-13 |
| AC-D13 | Search text, filters, sort, page size, page and scroll survive exam switch and return, theme change, resize and sidebar toggle; reload starts clean. | DQ-14, v0.1.0 AC-10 |
| AC-D14 | Rename a value label and merge two values in the overlay: IDs and responses preserved, old IDs resolve through the alias map, counts consistent. | BR-10, BR-13 |
| AC-D15 | Stale overlay entry (revision mismatch) is not applied and is flagged; source properties are never overwritten. | BR-12 |
| AC-D16 | Same inputs run twice, and with the index rebuilt, give identical ordered results and counts. | BR-11, DQ-16 |
| AC-D17 | Keyboard-only and touch paths cover search, each facet, sort, page size, Clear and answering; announced count; no hover-only function; no color-only state. | NFR-D2, DQ-15 |
| AC-D18 | Widths 320 to 1920 and zoom: every control reachable, no global overflow. | NFR-D3 |
| AC-D19 | Larger synthetic set (>= 1,000 items): p95 measured and recorded with device; failure is reported, not hidden. | NFR-D1 |
| AC-D20 | Feature and network inspection: no excluded module, no foreign request, no real content in tracked files. | NFR-D5, NFR-D7 |
| AC-D21 | v0.1.0 AC-01-AC-17 re-run unchanged on the cumulative prototype. | NFR-D4 |

All criteria are planned, not passed. Evidence belongs in #200 (Validation) and #199 (Prototype).

## 8. Decisions (decided by Claude, pending owner review)

| ID | Decision | Rationale and alternative |
| --- | --- | --- |
| D-01 | Discovery is one view over the whole collection, with exam as a filter; the v0.1.0 exam page stays. Where it sits in the navigation is an IA decision (#199 stages). | Filtering across exams is the point of the release. Alternative: filters inside each exam page only; rejected as it cannot cross exams. |
| D-02 | Discipline facet = the item's own `source_section`; board/organ/role/year from exam/source records. No new taxonomy. | Real and source-backed; consistent with "do not invent taxonomy". |
| D-03 | Subject (assunto) exists only through an optional additive classification overlay keyed by question ID + content revision, with provenance. The pilots ship without one, so the Subject facet is hidden for real data. Synthetic fixtures get an overlay to exercise it. | The sources have no syllabus; fabricating subjects would break the fidelity rule. Alternative: classify with AI or by hand now; rejected (out of scope, unverified). |
| D-04 | Text search: normalized substring, AND of terms, quoted phrases, no fuzzy/stemming; never indexes keys or explanations. | Predictable and spoiler-safe; fuzzy/semantic search is not in the milestone. |
| D-05 | Filters: AND across facets, OR within; counts are faceted; zero-count values visible but disabled. | Standard, testable, avoids dead ends without hiding structure. |
| D-06 | Index is derived and rebuilt at load; not persisted. | Satisfies "search indexes are derived from authoritative fixtures". |
| D-07 | Status filter uses only revealed session states. | Prevents spoilers (BR-04). |
| D-08 | Sort options: source order (default), newest exam first, number asc/desc, discipline. No relevance sort. | Deterministic; relevance would need a ranking model not approved. |
| D-09 | Page size default 2, optional 2/5/10, session-only. | Preserves v0.1.0; 130 items at 2/page is 65 pages, so a bigger option is needed. Alternative: default 10 (earlier owner note); not applied because v0.1.0 approved 2 and non-regression wins. |
| D-10 | "Selecting questions" means working a result in place; the filtered set is a temporary session selection, not a collection. No checkboxes or saved set. | Matches milestone ("temporary selections are not persistent collections") and avoids pulling in v0.3.0. |
| D-11 | No filters or search persistence beyond the session; no URL state. | Consistent with v0.1.0 D-05 and no-routes rule. |
| D-12 | Filter/search state is a separate versioned contract (`discovery_contract_version` 1); schema stays v1 because overlay fields are additive. | Satisfies the data-evolution criterion without a schema bump. |
| D-13 | Result-set size target for performance tests: the 130 real items plus a >= 1,000 item synthetic set. | Exposes scaling issues early, without a backend. |
| D-14 | Document language is English; labels shown to the owner stay Portuguese as in the prototype. | Repository rule. |

## 9. Dependencies and risks

Dependencies: v0.1.0 prototype and fixtures (draft, unapproved); Design System, motion and brand decisions of v0.1.0; extended synthetic fixture with varied boards, organs, years, disciplines, an overlay with subjects, and a >= 1,000-item set (Prototype task, not Define); native Open Artifact page host (known port problem on the owner's PC, see 11-interactive-prototype.md).

| Risk | Mitigation |
| --- | --- |
| Filter values mostly absent in real data (no subjects) make the feature look thin. | Say so; ship the overlay mechanism; no invented values (D-03). |
| Search or counts leak answers. | BR-15, DQ-03, DQ-06, AC-D03, AC-D06. |
| Facet and count logic diverges from the QuestionItem state. | Single source of truth for session state; counts recomputed from it (BR-11). |
| Many controls overwhelm narrow screens. | NFR-D3 binds design; Define does not pick the layout. |
| v0.1.0 unapproved by owner when v0.2.0 starts. | Treated as cumulative base; regressions are caught by AC-D21. |

## 10. Open questions

No question blocks Define: each was decided above and is open for review. Items to confirm during review: D-01 (discovery placement), D-03 (hide Subject for real data), D-09 (page size default) and D-10 (what "select" means).

## 11. Traceability and completion state

Sources: milestone #11, issue #198 (and its data-evolution criterion), #199, #200, v0.1.0 Define 0.3 and its validation draft, the Foundation research catalog (Karakeep, Linkwarden, BookOrbit, Kavita, Moodle, ReUI Filters, Dice UI Query Builder, TanStack Virtual: study references only, none adopted).

Issue #198 criteria, honestly:

- Confirm scope, exclusions, data, states, flows and criteria with the owner: **drafted; owner confirmation pending** (delegation, not approval).
- Map dependencies and inherited requirements: **done** (sections 2, 3, 9).
- Record doubts, risks, verifiable criteria and approval in a native Open Artifact Doc: **Markdown source written here; native Doc conversion and the owner's approval are pending.**

Therefore #198 stays open until the owner reviews.
