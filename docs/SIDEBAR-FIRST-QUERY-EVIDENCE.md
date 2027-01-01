# Sidebar first-query regression: evidence and attribution protocol (#180)

Status: proposed reproduction/acceptance plan, not an executed benchmark or a claim that first-query retrieval is fixed. Source baseline: `ad3800fed76cc6665b35d6f00e661731bdd83936`. The reproduction in [#180](https://github.com/ianmaciel7/exams-app-archive/issues/180) identifies missing specification/decisions in the initial answer followed by additional recovery after user prompts. That observation does not on its own identify the failing layer.

## What can be checked without historical content

The [public concept taxonomy](../config/knowledge-concepts.json) contains `ui.navigation.sidebar`, English "Sidebar", Portuguese "Barra lateral", both exact aliases, and curated member IDs `visual:official-linear-15`, `visual:shadcn-sidebar-demo-light`, and `visual:shadcn-sidebar-demo-dark`. These are external visual reference pointers, not approved Exams App specifications or proof of current implementation. Verify the resolved identity and catalog snapshot separately for each language using the existing [resolve/context contract](CONTEXT-RETRIEVAL.md). Do not substitute these external references for authorized historical records or claim that their visuals have been inspected merely because the catalog resolves.

The prior [#29 multi-step report](../reports/MULTI-STEP-SEARCH-COVERAGE.md) and [regression tests](../tests/test_context_coverage.py) use an explicit exhaustive query and a controlled corpus. Those checks of source enumeration, multi-stage results, partial degradation and image inspection level remain useful. They do not prove that an ordinary one-word first query through the deployed ChatGPT connector discovers the specifications or that the answer cites them. This plan complements them; do not rerun the exhaustive corpus merely to assert the regression is fixed.

## Paired first-turn reproduction (no private records in public artifacts)

Use the two exact first-turn inputs **sidebar** and **barra lateral** in separate fresh authorized conversations. No file or branch names, follow-up hints, source labels, earlier chat context, or manual selection. Start with the same frozen retrieval environment/snapshot and comparable parameters; note any version or connector difference rather than comparing unlike indexes.

For each input:

1. Capture the first normal request and all normal tool calls initiated before the agent responds, in chronological order. Do not add another user prompt to enable expansion. Preserve scope, actual query text, returned locator identities, tool status and timing in the authorized evidence channel.
2. Inventory the first retrieval's distinct locators by evidence class using the table below. Do the same for the entire first tool-call sequence; record which calls discover, open or inspect each locator. A catalog match is not an opened document. A source file is not an executed behavior.
3. Compare the first assistant answer with that inventory. For each fact, identify its evidence class, exact locator/version and whether the claim was justified by the content actually observed. Record what is missing or historical without claiming it is the current rule.
4. After the first-turn evidence is frozen, use the exact same input on the appropriate authorized CLI and compare with the MCP result, then verify a small set of previously identified locators by exact version. These are diagnostic controls, never additional successes for the initial response. No private queries or record contents go to the public repo, Pages, or unrelated third-party services.
5. If authorized, test the omitted facet directly using a focused query as a final diagnostic. Record whether it exists in the frozen index and can be opened. Do not seed the first-turn conversation with that knowledge.

Record first-call, first-turn tool sequence and first-answer evidence separately, in both languages. Counts are distinct identities, not duplicate occurrences; use the #182 packet accounting where available. Capture end-to-end wall time and measured token/call counts if exposed; missing timing/token values are unknown, not zero. This is a diagnostic protocol, not a new gold set or threshold.

## Required evidence classes and inspection depth

| Class | What qualifies in the first-turn packet | What does not qualify |
|---|---|---|
| Specification | An exact, applicable spec locator with version; inspected text supports its stated requirements | a generic sidebar name or unrelated public design example |
| Decision/history | Source revision and relevant decision; relation to earlier/later rules documented or uncertain | the newest search rank or date used as proof of current approval |
| Prototype and implementation | Pinned locator with inspected source or authorized observed behavior, distinguished by artifact kind | assuming a prototype is shipped or a file name proves a behavior |
| Tests | Identified tests and their assertion/observed result if run, version, and scope | a test path without assertion, or a test source treated as a successful run |
| Captures | Historical and current references separated; record whether pointer/metadata, opened pixels or authorized dynamic observation | a screenshot index, filename, or static image used as proof of timing |
| Version/validity | Exact commit/path and applicability evidence for a rule, or explicit unresolved alternatives | treating a recovered old revision as current without a decision |
| Missing/unavailable | Distinguish absent from the returned packet, unavailable connector/source, or confirmed missing within the inspected scope | declaring absence from the archive merely because no first-turn result appeared |

Use the behavior groups from #180 as labels, not preloaded answers: peek/resize; sections/fixadas; drag/drop and ordering; object types/menus; workspace switching/shortcuts; mobile; states/accessibility. For each group, record specification, observed source/runtime, and test/capture support independently. An uninspected screenshot cannot fill a missing specification or runtime column. Do not assign a current width (or other rule) solely from a historical capture or unverified version ordering.

## Fictional diagnostic controls (no real project source)

These four controls illustrate attribution, not measured outcomes or retrieval fixtures. All labels and locators are synthetic.

| Control | First call / remaining first-turn calls | First answer | Required attribution |
|---|---|---|---|
| A | prototype pointer initially; later automated calls discover/open spec-A and decision-A | references spec-A and decision-A, labels prototype historical | initial rank incomplete, first-turn expansion recovered the requirement |
| B | same as A, but first answer cites only prototype | omits spec-A despite opened evidence | first-turn synthesis omission; don't blame index alone |
| C | prototype pointer only; focused diagnostic after frozen first turn opens spec-A | explicit missing spec | discovery/expansion omission; direct opening confirms availability only at tested locator/time |
| D | spec-A opened, historical capture listed, applicable current decision unavailable; no result from exact-version control | cites historical spec, labels capture metadata only, flags current decision unknown | evidence availability unresolved; no current rule or visual observation claim |

If the connector fails before retrieval, keep that attempt separate from search ranking and first-answer quality. If CLI and MCP differ on pinned scope or build, establish the comparable versions first; do not silently attribute the difference to ranking. Keep confidential locator-level evidence in an authorized channel; only publish aggregates/fictional examples following repository policy.

## Acceptance boundary

This plan is for the specific first-query failure, not #137 index membership, #139 normalization performance, #181 graph identity, #182 packet ledger or #184 independent multidomain benchmark. No shared retrieval function, thresholds, index or plugin changed. For closure of #180, obtain actual first-turn results in fresh ChatGPT MCP and CLI sessions, all expected evidence/behavior facets with applicable versions or explicit gaps, comparison against a frozen baseline, and replicate on the additional components named in the issue. A structural document or existing CI is not that evidence.
