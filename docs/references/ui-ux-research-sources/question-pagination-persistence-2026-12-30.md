# Single-page pagination / paginação de página única; answer persistence / preservação de respostas (#134)

Consulted 2026-12-30. Supplement to [question-platform comparison](question-platform-comparison-2026-11-26.md) (#95), not a replacement. This document contains an original acceptance plan and evidence limitations, not new observations of either external product. No account interaction, real questions, answers, screenshots or restricted content were accessed or collected. No retry of the previously blocked ExamTopics site.

## Evidence and scope

- **D** — statements verified in official public help documentation; no runtime proof.
- **H** — archived historical observation with provenance; not evidence of current product behavior.
- **U** — unresolved or unavailable in reviewed sources; neither retention nor loss inferred.
- **P** — proposed synthetic acceptance criterion, not an observation or approved product contract.

| ID | Source and provenance | What it establishes / does not establish |
|---|---|---|
| QC-D1 | [QConcursos help: solving questions](https://suporte.qconcursos.com/pt-BR/articles/11649035-como-resolver-questoes-na-central-de-preparacao), publisher QConcursos, dated 2026-10-15; public text read 2026-12-30 | D: selecting an option and explicitly answering are separate acts; results and study resources follow. Does not specify retention when changing pages or sets. |
| QC-D2 | [QConcursos help: question filters](https://suporte.qconcursos.com/pt-BR/articles/12118570-como-usar-os-filtros-de-questoes), same publisher/date/access | D: filters include prior resolution/outcome and can reapply a previous search. This is evidence about search/history, not restoration of a particular choice or pending draft. |
| QC-D3 | [QConcursos help: custom mock exam](https://suporte.qconcursos.com/pt-BR/articles/11655126-como-criar-um-simulado-personalizado), same publisher/date/access | D: completed mock results and test history available. Does not establish resuming an unfinished attempt or navigating a practice list. |
| QC-D4 | [QConcursos help: question notebook](https://suporte.qconcursos.com/pt-BR/articles/11655308-como-criar-um-caderno-de-questoes), same publisher/date/access | D: question membership can be saved in a notebook. Does not establish answer persistence. |
| QC-H1 | [Historical QConcursos interaction matrix](https://github.com/ianmaciel7/exams-app-archive/blob/ad3800fed76cc6665b35d6f00e661731bdd83936/snapshots/exams-app/2026-12-08/dev-documents/artifacts/1-research/sources/12-history-previews/selected-historical-design/exams-app/docs/Documentos/02-referencias/qconcursos/matriz-interacoes.md), archived 2026-12-08, observation dated 2026-11-19; pinned text read 2026-12-30 | H: quantity-per-page label and segment-change warning about filters; historical source distinguishes label/observed warning from inferred reload. Does not show one-page footer or restored answer. |
| ET-H1 | [Historical ExamTopics interaction matrix](https://github.com/ianmaciel7/exams-app-archive/blob/ad3800fed76cc6665b35d6f00e661731bdd83936/snapshots/exams-app/2026-12-08/dev-documents/artifacts/1-research/sources/12-history-previews/selected-historical-design/exams-app/docs/Documentos/02-referencias/examtopics/matriz-interacoes.md), archived 2026-12-08, observation dated 2026-11-19; pinned text read 2026-12-30 | H: historical reveal and next-page navigation (capture IDs 14 and 16); source says page 2 contents were not inspected in detail. Reveal is not evidence of a durable submitted answer. |
| ET-H2 | [Historical ExamTopics navigation flow](https://github.com/ianmaciel7/exams-app-archive/blob/ad3800fed76cc6665b35d6f00e661731bdd83936/snapshots/exams-app/2026-12-08/dev-documents/artifacts/1-research/sources/12-history-previews/selected-historical-design/exams-app/docs/Documentos/02-referencias/examtopics/fluxo.md), same archived/observation/access dates | H: multi-page footer documented (48 pages) and historical mobile captures listed; no single-page proof. #134 records a sign-in/registration gate on the subsequent capture; no attempt to cross it. |
| ET-U1 | [Issue #95](https://github.com/ianmaciel7/exams-app-archive/issues/95) and [issue #134](https://github.com/ianmaciel7/exams-app-archive/issues/134), public issue descriptions, read 2026-12-30 | U: prior direct ExamTopics access 403; no current authorized help/source for the requested state verified here. No retry, account, or payment. |

Official help and historical archive text are used as references and summarized; no media copied. Licenses for redistribution of provider screenshots/content were not assessed. Consult dates differ from capture dates.

## Comparative gap matrix

| Behavior | QConcursos | ExamTopics |
|---|---|---|
| Single-page results footer/controls | U; QC-H1 confirms a page-size label only | U |
| Multi-page result controls | H: numbered navigation noted in #134/QC-H1; exact first/last controls U | H: historical next-page control and total pages, ET-H1/2; current and previous/last controls U |
| Unsubmitted choice after page forward and return | U; QC-D1 establishes distinct selection/submission only | U; ET-H1 reveal is not submitted answer |
| Submitted answer after page forward and return | U; QC-D1/2 suggest outcome history, not restored selection | U; gate and no proof of submission semantics (ET-H1/2) |
| Unsubmitted choice after another question set and return | U; segment warning concerns filters only, QC-H1 | U |
| Submitted answer after another question set and return | U; completed mock history/notebook membership are different contracts, QC-D3/4 | U |
| Reload/close/reopen (draft vs submitted) | U | U |
| Warning, loss/recovery, accessibility and mobile detail | U, except historical filter warning only | U, except historical gate and mobile capture existence |

A single-page result cannot perform a next-page transition: mark that route not applicable, not as a successful persistence test. A temporary visible selected state is not evidence of saved submission, and a saved filter is not an attempt. If the external product lacks an explicit submission in the studied flow, classify that check as unavailable, not failed.

## Original synthetic acceptance matrix (P)

Fixture A: set A contains two neutral identifiers A1/A2, page size 3 (one page). Fixture B: set B contains B1–B5, page size 2 (three pages, uneven last page). Fixture C: alternate set with C1/C2. All choices are neutral labels X and Y, without any correct answer or exam question. Use separate fresh attempts for each case; match set, attempt, item ID and revision, never row index. Each test has an independent before/after observation.

| Case | Transition | Proposed acceptance | QConcursos status | ExamTopics status |
|---|---|---|---|---|
| PG-01 | A, initial footer | total 2, single page; no actionable next/previous, no phantom page 2; stable keyboard focus | U | U |
| PG-02 | B first → middle → last → first | totals 5, 3 pages; first prev disabled/absent, middle both available, last next disabled/absent; no overlap or missing item IDs | U (historical numbered controls only) | U (historical multi-page next only) |
| PG-03 | No items | total 0 and empty state; no valid navigation or silent clamping to nonexistent content | U | U |
| AP-01 | B1 select X without submit; page 2 then page 1 | distinguish draft from submission; proposed draft retains X with no grading/duplicate submission, or explicit documented discard warning if policy differs | U | U |
| AP-02 | B1 explicitly submit X; page 2 then page 1 | matching attempt shows same submitted choice/status; no second submission or unintended feedback; do not silently lose acknowledged result | U | U |
| AP-03 | A1 select X without submit; set C then A | transition is set change, not pagination; retain draft or warn explicitly per separate policy; never apply X to C1 | U | U |
| AP-04 | A1 explicitly submit X; set C then A | same attempt restores submitted state; C remains untouched; distinct new attempt never inherits old submission silently | U | U |
| AP-05 | B1 selected-only; reload/reopen same attempt | inspect draft state separately; characterize retained, recoverable, explicitly discarded or unknown | U | U |
| AP-06 | B1 submitted with confirmation; reload/reopen same attempt | submitted choice/status and receipt recover for same attempt, without duplicate result; inspect policy if new attempt | U | U |
| AP-07 | Synthetic save failure while navigating | retain local draft and show recoverable warning; never label unconfirmed selection submitted; retry idempotent | U | U |

Proposed product-policy choice: keep drafts scoped to the specific attempt, do not infer carryover across new attempts, and disclose any deliberate discard before leaving. This is an original recommendation, not an observed or authorized change to Exams App.

## Evidence collection later (authorized access only)

Run PG-01/02 then AP-01–04 on separately identified fresh synthetic cases, only if an authorized product test fixture or sandbox exists. No real question content or answer keys should be retained. For each row record: product/surface and version if known; exact URL (no account secrets); date/time/time zone; device, viewport, browser, account state (anonymous/test-authorized only); fixture/attempt/item identifiers; page size, total count, visible controls; selected/draft/submitted/acknowledged state before leaving; destination, warning/gate; state after return; capture IDs or reason none. Never equate inaccessible with discarded. Record U when blocked; no bypass.

Outcome vocabulary: retained (same state visible), recoverable (explicit restore succeeds), discarded (confirmed loss according to documented action), unverified (missing access/evidence). For submitted rows also record whether a distinct receipt or history entry establishes same attempt; historical page text alone is insufficient.

Current result: D/H sources reviewed and synthetic acceptance matrix prepared; actual one-page, page-return and set-return observations remain unverified. Canonical index updates and real CLI/MCP retrieval for the bilingual concepts remain to be coordinated separately; this supplemental document alone does not satisfy #134 or #95 completion. No Exams App change.
