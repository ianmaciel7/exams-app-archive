# Assessment exchange: versioned item semantics, score interpretation and events

Research slice for [#97](https://github.com/ianmaciel7/exams-app-archive/issues/97). The [domain research guide](domain-research-2026-11-26.md) already covers item-bank lifecycle, QTI versions, observed facility/discrimination, testing standards and activity-event interoperability. This note adds one concrete cross-boundary acceptance scenario: a versioned assessment is imported, attempted, exported, imported again and revised, without silently changing the old score or counting repeated event delivery as learning.

Consulted 2026-12-30; original fictional items and records only. No real exam or answer key, student or user record, research dataset, restricted PDF, existing application, private index or active system accessed. Source inspection is not an implementation or certification.

Search aliases: item version / versao de item; assessment form / versao de prova; scoring policy / regra de correcao; QTI exchange / intercambio QTI; Caliper event / evento de atividade; facility / facilidade observada; discrimination / discriminacao; validity / validade; reliability / confiabilidade; accessibility / acessibilidade; attempt / tentativa; response / resposta; regrade / nova correcao.

## Primary sources and evidence scope

| ID | Source | Classification and limitation |
|---|---|---|
| AV-S1 | [1EdTech QTI overview](https://www.1edtech.org/standards/qti) and [version comparison](https://www.1edtech.org/standards/qti/versions), consulted 2026-12-30 | Publisher overview; QTI 3.0 released May 2022, exchanges assessment content, response and scoring structures, with accessibility improvements over earlier versions. Explains capability, not our implementation or lossless conversion between every version. |
| AV-S2 | [1EdTech QTI 3.0 Best Practices and Implementation Guide](https://www.imsglobal.org/spec/qti/v3p0/impl/), specification version 3.0.1, document v2.0, final release 2024-10-01; sections 2.3.3, 2.4, 3.1 and 6 | Official technical guidance: distinguishes QTI identifiers from markup IDs, response/outcome declarations, accessibility markup and support-specific content, and packaging. Not a complete normative conformance audit; public availability is not permission to republish specification material or third-party items. |
| AV-S3 | [1EdTech Caliper Analytics 1.2 specification](https://www.imsglobal.org/spec/caliper/v1p2), consulted 2026-12-30, Assessment Profile and Appendix A.3 | Official technical standard: event IDs are UUID URNs; actor, action, object and time identify activity. AssessmentItemEvent has Started, Skipped and Completed actions; the latter may identify generated response. Our retry/dedup policy is a proposed implementation contract, not asserted to be required by the standard. |
| AV-S4 | [Moodle Quiz statistics report 5.3](https://docs.moodle.org/503/en/Quiz_statistics_report), vendor documentation, page revision 2026-12-24 | Describes facility as mean item mark percentage and discrimination as an association with overall score. First and all attempts differ. Unusual statistics indicate investigation; not sufficient to prove a defective question or assessment validity. No live Moodle test. |
| AV-S5 | [NCME measurement glossary](https://ncme.org/resources/professional-learning/glossary/) and [AERA/APA/NCME Testing Standards open-access index](https://www.testingstandards.net/open-access-files.html), consulted 2026-12-30 | Professional reference: validity evaluates support for a specified use/interpretation of scores, while reliability concerns consistency and measurement error. Official 2014 edition available; this note does not claim a complete review or application of all Standards chapters. |
| AV-S6 | [W3C WCAG 2.2 Recommendation, 2024-12-12](https://www.w3.org/TR/2024/REC-WCAG22-20241212/) | Normative accessibility criteria where applicable, e.g. non-text alternatives, keyboard operation, name/role/value. QTI support for accessibility does not establish actual delivered-content accessibility, equitable scoring or validity. |

Sources are links and brief paraphrases, not copied items. No restricted sample or proprietary assets attached.

## Why preserve the version?

A bank item's logical identity is not the same as its authored revision, exam form, response, scoring-policy revision or reported result. A versioned import should distinguish semantic equivalence from byte identity: different XML serialization may describe the same supported item, while a changed prompt or scoring rule can change meaning even when an identifier is unchanged.

Proposed internal fields (not QTI attribute names or a claimed mapping): item ID/revision and package source/hash; stable response-option IDs; test form/revision, ordered item-revision references, attempt ID and timestamps, original response, scoring-policy revision, resulting points/max, and accessibility-related content/conditions from the authored item. Keep score records immutable; authorized regrading creates an attributable derived result linked to the original. Do not publish real correct responses/scoring keys in a public delivery runtime, analytics event or learner-facing data export. The fictitious expected answers below belong only to the proposed QA fixture, not any real test.

## Single synthetic scenario: versioned exchange, attempt and result

Fictional neutral items, not from an exam. Both use fixed single choice and a one-point all-or-nothing rule, no real response history.

| Logical item | Authored revision | Original question / options (IDs) | Synthetic expected scoring |
|---|---|---|---|
| shapes | R1 | A tray has two circles. One more circle is added. How many circles are on the tray? two (n2), three (n3), four (n4). | n3 = 1 point; others = 0. |
| shapes | R2 | Same tray starts with two circles. Two more circles are added. How many circles are on the tray? Same option IDs. | n4 = 1 point; others = 0. |
| order | R1 | A fictional schedule lists morning followed by noon and then evening. Which period follows morning? noon (p-noon), evening (p-evening). | p-noon = 1 point; other = 0. |

Form F1 refers to shapes R1 + order R1. Form F2 refers to shapes R2 + order R1. In a disposable fixture, attempt A1 picks n3 and p-noon on F1: expected result 2/2. Export/reimport F1, then publish F2 within the fixture. A2 picks the same option IDs on F2: expected result 1/2. Reopening A1 must still return 2/2 with F1 and original policy. The same score, percentage or option ID across versions is not automatically comparable.

A QA author may create original QTI 3.0.1 content for this scenario and validate it against the selected profile/schema, then import/export with one explicitly supported target. No sample XML is declared conformant by this note. If supporting QTI 2.2 as an additional format, record the mapping and unsupported accommodation/interaction features rather than silently losing them; unsupported imports remain uncommitted.

| Check ID | Proposed operation | Expected result / observation |
|---|---|---|
| AV-01 | Import fixture F1, export and reimport in a new temporary store, then repeat | Stable item/option identity, form references, wording/language, response constraints, scoring outcomes, feedback and declared accessibility data preserved to the supported profile. Compare semantic fields and exact fixture asset hashes where present; serialization may differ. No duplicate logical records on an acknowledged replay under the chosen policy. |
| AV-02 | Attempt A1 before importing changed shapes R2; open A1 and attempt A2 | A1 remains 2/2, A2 is 1/2; attempts retain source form and item revisions, displayable provenance. Explicit regrade, if supported, has its own policy/result record and does not overwrite the old answer/score history. |
| AV-03 | Produce a Caliper-inspired event trace for started/completed/skipped and a duplicate delivery of one event ID; process in temporary store | Navigation and activity do not change scoring by themselves. A replay of the same event does not double-count a unique attempt or completed response under the fixture's proposed dedup contract. Store delivery receipts separately where needed; preserve distinct legitimate attempts. Validate any actual Caliper payload against profile separately, do not call this prose trace conformant. |
| AV-04 | Reorder choices in delivered view and operate each item via keyboard and assistive technology; use an equivalent textual view of a simple original circle diagram for a count task, if included | Selected option ID, not ordinal or visual position, controls score; text alternative conveys the intended stimulus without unintended answer cues or barriers. Record accessible names/roles, focus and navigation, expected score and observed AT behavior. No claim of equivalence until construct/alternative review. |
| AV-05 | Attempt export with an unsupported version/interaction/support metadata; interrupt a fixture import before acknowledgment | Explicit diagnostic and declared loss or refusal; not a silent scoring change or partially committed form. Original fixture and prior scores unchanged, retry safely reconciles. No publishing real answers, personal metadata or protected material. |

## A small statistical counterexample (arithmetic, not calibration)

For four fictional response records, let independent rest-of-test rank R be high/high/low/low (exclude the studied item to avoid part-whole correlation). Hypothetical binary scores:

| Candidate | Rest score group | Item X | Item Y |
|---|---|---|---|
| example-1 | high | 1 | 0 |
| example-2 | high | 1 | 0 |
| example-3 | low | 0 | 1 |
| example-4 | low | 0 | 1 |

Both X and Y have an observed facility of 2/4 = 0.5 in this particular table. A simple illustrative high-minus-low proportion difference is +1 for X, -1 for Y. This is not asserted to be Moodle's discrimination formula, a reliable item estimate, an IRT parameter or a threshold for excluding items. Four fabricated rows do not support statistical or causal conclusions. If the cohort or attempt policy changes, the facility can change without revision of the item.

A low or reversed association is a review signal: inspect the intended construct, scoring rule, ambiguous wording, distractor behavior, accessibility, exposure and sampling. Reliability/precision concerns measurement error; validity concerns whether evidence supports a specified use of the scores. Neither is proven by a valid QTI package, correct toy arithmetic, activity counts or high facility. Define cohort, attempt policy, item revision, missing/blank/invalid responses and score denominator before displaying descriptive statistics. Do not infer ENEM/TRI, adaptive calibration, high-stakes prediction or rank equivalence from these fixtures.

## Proof and remaining work

For AV-01..05 record source SHA, fixture/package and revision hashes, supported standard/profile, schema/semantic validation output, option IDs, scoring policy, result comparison and accessibility observation version. Where events are tested, preserve sanitized fictional ID/attempt linkage, dedup counts and result traces. Separate authoritative scoring evidence from analytics delivery. All scenarios are NOT EXECUTED; no application change or certification. The official INEP guide's text/page, real validity and reliability methodology, empirical calibration, additional interactions, full JSON/catalog and CLI/MCP retrieval, independent runtime/AT checks and plugin synchronization remain open. Fixtures never substitute real evidence or justify making actual answer keys public.
