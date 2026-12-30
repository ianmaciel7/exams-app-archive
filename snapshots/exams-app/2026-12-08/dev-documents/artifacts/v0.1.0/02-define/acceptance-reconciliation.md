# Define acceptance reconciliation - v0.1.0

Review scope: issues #158, #197 and #245 at dev 6d81b3a7, including their original 27 checklist entries. The owner authorized completion and integration; acceptance here is limited to Define, not future design or implementation. The original issue text remains as historical requirements. References below are relative to this directory.

| Original criterion | Define disposition | Evidence / downstream owner |
| --- | --- | --- |
| #158 dataset and question format approved | Met for selected pilot sources | spec.md D-01/D-02/D-06; pilot-structural-audit.json; #245; owner authorization |
| #158 answering, correction, feedback, navigation | Met as requirements | spec.md FR-04 to FR-10, BR-02 to BR-07 |
| #158 acceptance and limits | Met as specification | spec.md AC-01 to AC-17 |
| #158 approval before progression | Met for Define delivery | Owner authorized review and integration; PRs #252, #254, #255; this reconciliation |
| #158 names, specialization, count | Met | spec.md FR-01, D-01/D-02; source verification |
| #158 select, switch, return, pagination | Met as requirements | FR-02, FR-09/10 |
| #158 explicit answer, elimination, retry | Met as requirements | FR-04 to FR-10; BR-02/03/04 |
| #158 sidebar preference vs adaptive mode | Met as requirements | FR-11, BR-08 |
| #158 sidebar item states | Met as requirements | FR-12 |
| #158 left toggle contract | Met as requirements | FR-11, AC-11, handoff |
| #158 right panel future milestone | Not applicable to v0.1.0; retain future obligation | Explicit exclusion; #194 and applicable later workspace issues |
| #158 no ambiguous duplicate toggle | Define contract met; downstream runtime not tested | spec.md handoff and section 10; #160/#168/#164 |
| #158 accessible toggle states and screenshots | Define contract met; screenshot/DOM testing outstanding downstream | NFR-02/03/04; AC-11/12/17; #174/#175/#164 |
| #158 L01 stable IDs, links and reading | Define contract met; runtime later | FR-02/03, BR-01/09, section 10; #194/#160/#164 |
| #158 page header and question list | Met as requirements | FR-02, AC-01 |
| #158 pilot interaction inventory | Met | #197 QT01/QT09, #245 source verification |
| #158 schema and revision boundaries | Met as contract | spec.md section 4/10; migration tests |
| #197 states, anatomy, variants, tokens, examples | Anatomy and state contract met; actual tokens/examples downstream | QT05/QT09; #172/#174/#176/#164 |
| #197 elimination, response, navigation and access | Define contract met; implementation later | QT05/QT09 and FR-05/06/08/10; #160/#168/#164 |
| #197 motion | Define constraints met; animation examples/runtime downstream | QT05/QT09; #175/#164 |
| #197 grouped and composite | Grouping contract met; composite deferred | QT02/QT05/QT09; 8 source stimuli; future activation |
| #197 stable IDs and independent revisions | Met conceptually | QT04/QT09; fixture manifest and tests |
| #197 historical attempt rule | Met conceptually and synthetic preservation tested | QT06/QT09; fixture_upgrade.py, test_fixture_upgrade.py |
| #197 change compatibility and migration | Met for isolated synthetic contract | QT09 and tests; broader #248 future |
| #245 explicit schema/version, source/revision/IDs | Met | fixture README, generation-summary.json, fixture_upgrade.py |
| #245 integrity before/after upgrade | Met for isolated synthetic fixture; real source bundle separately verified | source-verification.json; inverse projection, source/key/media/attempt rejection tests |
| #245 separation and repeatable attempt preservation | Met for isolated synthetic fixture | generation separate from fixture_upgrade.py; repeat/parallel tests |

Source evidence: 130 questions, 590 alternatives, 130 key statuses (69 DATAPREV final-key matches, one annulment, 60 PPSA matrix marks), 8 stimuli, 21 source media and descriptions. Source text and pixels remain private and are not committed. Review of all 38 source exam pages and source crops plus two PDF text engines is not a guarantee of exact prototype typography or assistive-technology behavior. #164 retains those tests. No candidate-specific PPSA final key was inferred.

Migration evidence: 32 unit tests (13 original and 19 additional); fresh input, deterministic v0 to v1 rename, idempotent v1 copy, parallel conversion, inverse projection, preservation of attempt ID, selection, order, revisions, evaluation rule and outcome; corrupt data and unknown schema/interaction rejected without altering originals. The sample is synthetic, not an implementation of persistent attempts or production migration.

No additional v0.1.0 interaction types or infrastructure are authorized. For mixed checklist criteria, mark only the Define portion as complete and explicitly transfer the later evidence requirement to its responsible issue. Do not mark later runtime tests as passed.