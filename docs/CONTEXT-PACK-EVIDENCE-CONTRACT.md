# Context-pack evidence accounting: public synthetic acceptance contract (#182)

Status: proposed acceptance contract, not implemented functionality or measured retrieval quality. Reviewed against main `ad3800fed76cc6665b35d6f00e661731bdd83936`. Scope: ordinary public/synthetic evidence only. No historical records, live services, ranking changes, or new corpus.

## Read the existing response correctly

- [Federated search](../scripts/federated_retrieval.py) deduplicates eligible evidence before ranking; identical blobs or exact public source pointers can retain multiple occurrences under one result. Different claims that cite the same source are not necessarily duplicates.
- `available_by_type` is the count of deduplicated, relevance-filtered candidates; it is not inventory coverage. `returned_by_type` counts actual delivered results.
- `missing_evidence_types` is calculated on the diversified, limit-selected candidates before the budget is applied, so it cannot alone establish which evidence was delivered.
- `omitted_for_budget` and the `budget_truncated:<count>` entry in `gaps` describe selected results excluded by the budget. Candidates outside the limit need separate accounting; the existing response does not expose a continuation cursor or a complete facet ledger.
- `sources_consulted`, `sources_omitted` and `sources_unavailable` describe channel disposition, not source/fact recall. A consulted channel with no matching result differs from an unavailable channel, and a result does not by itself validate a fact.

## Bounded synthetic packet

The following is a hand-authored fixture for evaluating the future packet ledger. IDs, dates, locators, claims and content here are fictional; no remote source is to be opened or indexed. This is not a new gold-set query or a benchmark result.

| Raw record | Evidence identity | Facet | Locator / meaning |
|---|---|---|---|
| P1 | pointer-A | reference | synthetic://manual#rules; catalog one |
| P2 | pointer-A | reference | same locator; catalog two |
| C1 | concept-A | concept | synthetic://ontology#a |
| R1 | claim-A-v1 | historical rule | synthetic://rule/v1; states manual save, fictional parsed date 2026-01-01 |
| R2 | claim-A-v2 | later rule | synthetic://rule/v2; states automatic save, fictional parsed date 2026-02-01 |
| T1 | test-A | verification | synthetic://tests#a; reports checked rule v1 only |

Packet request: explain the fictional save behavior and verification, retaining references and asking for evidence of the applicable rule. No claim is made about any real application.

Observe two controlled stages, independent of model wording or rankings:

1. The full fixture has 6 occurrences, 5 evidence identities, and 1 duplicate occurrence. P1/P2 are navigation pointers, not two independent confirmations. R1/R2 remain distinct evidence even if a real implementation links both to the same source. T1 validates only v1, not v2.
2. Simulate a bounded, deterministic selection of pointer-A, concept-A, claim-A-v1 and test-A (limit 4); claim-A-v2 remains outside the limit. Simulate budget exclusion of test-A. Deliver the three selected identities, retain both occurrences on pointer-A, and record one limit omission and one budget omission. A fictional external channel is additionally unavailable, with an unknown candidate count. There is no claim of an actual latency or token count.

Expected interpretation:

| Facet / state | Available eligible identities in fixture | Returned | Explanation |
|---|---:|---:|---|
| reference | 1 | 1 | 2 occurrences, 1 distinct pointer |
| concept | 1 | 1 | delivered |
| rule versions | 2 | 1 | second version outside limit |
| verification | 1 | 0 | budget omission, not absence |
| separate unavailable channel | unknown | 0 | not searched successfully; no denominator |
| optional unmatched facet | 0 | 0 | searched successfully in this finite fixture, no match |

The numbers are fixture facts, not a new schema emitted by the current implementation. Coverage of the delivered fixture is three distinct identities of five, not four independent sources because pointer-A has two occurrences. The future pack should mark the question of the applicable rule unresolved; with both versions present it can name the divergence, dated pointers and distinct claims. Publication of a later date alone does not prove supersession or current applicability. Do not treat one version as definitive without additional evidence of validity/supersession.

## Proposed acceptance checks for the orchestrator

- Keep raw occurrence count, unique evidence count, selected count and delivered count separate. The fixture above yields 6, 5, 4 and 3 respectively. Preserve original record locators and do not count duplicates as independent proof.
- A pure packet-level check should classify each requested facet as returned, outside result limit, excluded by budget, no match within the consulted scope, not consulted, or unavailable. Unknown counts remain unknown. For an expected facet with more than one eligible record, report partial delivery rather than just a boolean.
- A page continuation, when implemented, should preserve query/snapshot/filter identity, avoid redelivery of the same evidence identity, and make the omitted facet retrievable without requiring its source name in a new user query. This is a future acceptance requirement, not a present cursor implementation.
- Classify dated or contradictory statements as distinct claims, retain both source locators, and only mark resolved when authoritative evidence supports the resolution; otherwise surface the remaining question.
- Report unsupported/missing facts and channels prominently. Never infer total archive coverage from a finite fixture, a saturated top-k response, a channel count, or a complete set of expected fixture types.

## Relationship to other verification work

The existing [source dedup tests](../tests/test_public_source_dedup.py), [federated retrieval tests](../tests/test_federated_retrieval.py), [public projection tests](../tests/test_public_context_payload.py) and [context-retrieval contract](CONTEXT-RETRIEVAL.md) already cover individual result behavior and limits. This packet-level contract is an additive acceptance plan, not a replacement for those tests. A future implementation should measure the actual packet against the hand-labeled fixture before changing the shared retriever.

- #137 concerns exact membership and index reconciliation; #139 concerns taxonomy work and performance. Neither should be interpreted as pack recall.
- #181 owns the typed identity/relationship model; this contract consumes its distinction between occurrence, evidence and relationship without defining a second identity store.
- #184 owns independent retrieval gold sets, cross-client measurement, and thresholds. This fixture tests accounting semantics only; do not add it to measured recall or change any baseline threshold.
- Full #182 acceptance remains open: short PT/EN queries in the requested domains, actual channel expansion/reconciliation, executable pack/page tests, source/fact recall and precision, latency, tokens and calls versus a frozen baseline in authorized tests. This document contains no test-run claim.
