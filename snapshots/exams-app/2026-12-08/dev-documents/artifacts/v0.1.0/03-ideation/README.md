# 03 Ideation — Learning Workspace v0.1.0

> **Current revision: v0.1.0-workspace-2026-12-08 — reconciled for #360/#361/#362 (owner review pending).** Historical ideation approval below is preserved as baseline evidence. Native whiteboard checked (`0` findings) and rendered in `12-validation/evidence/v0.1.0-workspace-2026-12-08/stages/03-ideation-native.png`; workspace delta (Home, Pinned/custom sections, Settings/Profile, Focus Mode) aligns with the approved quiet-workspace direction.

## Owner decision — 2026-12-07

The owner approved concept A and authorized integration into `dev` for [#167](https://github.com/ianmaciel7/exams-app/issues/167). The approved direction is a consolidated vertical reading list with two complete questions in source order, compact exam navigation, context-first question hierarchy, full source content, reversible contextual scissors, explicit local Answer, clear outcomes with provenance, local Retry, bounded pagination and an adaptive sidebar.

This decision authorizes the direction for [#170](https://github.com/ianmaciel7/exams-app/issues/170). The hypotheses in the handoff remain open for later design and validation. Earlier approval notes below describe the prior revisions.

## Rebuilt board — owner restart, 2026-12-07

The owner cleared the previous board and requested a fresh start. The same native artifact now presents four Define-linked challenges, candidate mechanisms, two provisional concept sequences, shared workspace context, qualitative comparison and downstream questions. A is recommended provisionally; this is not an owner decision. The contextual diagram is illustrative, not a complete screen specification. Static concept cards do not establish usability, responsive behavior or accessibility.

The previous sections below describe earlier revisions and are historical; their element counts and captures do not describe the rebuilt board. Preserve prior evidence in Git history. Research remains continuous and existing scope and source restrictions apply.

Method references: [NN/g How Might We](https://www.nngroup.com/articles/how-might-we-questions/), [Google Solution Sketch](https://designsprintkit.withgoogle.com/methodology/phase3-sketch/solution-sketch) and [Design Council Framework for Innovation](https://www.designcouncil.org.uk/resources/framework-for-innovation/). These inform exploration; the board does not claim a timed sprint or user study.

Status: direction recommended; owner approval pending. Issue [#167](https://github.com/ianmaciel7/exams-app/issues/167), draft [PR #256](https://github.com/ianmaciel7/exams-app/pull/256). Base dev `ff39f561410de90e24805de41b8ccb51cce080b0`. [Native whiteboard](http://127.0.0.1:4800/a/art_0mxdbkzwo62475bba7189ed14) (local).

## Purpose and guardrails

Explore ways to make the already approved learning experience easier to use, then recommend a direction. [Define 0.3](../02-define/spec.md), [milestone 1](https://github.com/ianmaciel7/exams-app/milestone/1), and current owner instructions govern scope. #158, #197 and #245 are integrated. Historical attempts are evidence, not new requirements. No user studies, collaborative votes, measured outcomes, or implemented UI are claimed.

Fixed: contextual exam page, two complete questions in source order, single-choice draft, reversible elimination, explicit Answer, source-backed correction, local Retry, bounded page navigation, in-session continuity, adaptive sidebar default open, one toggle, no closed rail. The owner rejected the selected row's side indicator; use a quiet background and title emphasis. No tabs, filters, search, statistics, timer, additional destinations, CRUD, backend or future modules. The pilot dataset is 70 DATAPREV CNS003 Type 1 and 60 PPSA Desenvolvimento de Sistemas matrix questions; counts denote available items. Sketches use synthetic content only.

## 01–02. Divergent exploration

HMW questions describe desired outcomes, not prescribed mechanisms. IDs below reference Define; candidate generation precedes evaluation. R3, A3, N3 and F3 support fixed requirements rather than reopen those decisions. No forced idea quota or simulated workshop.

| Challenge | Requirement | Candidate mechanisms |
| --- | --- | --- |
| H1 Reading: How might we make complete exam content easy to understand across screen sizes? | FR-02,03,09; NFR-01,02 | R1 context-first metadata; R2 source-first metadata; R3 preserve stimulus grouping and local wide-content overflow. |
| H2 Answering: How might we help learners make and revise a choice confidently before committing? | FR-04–06; NFR-03 | A1 inline local Answer; A2 separate local action band; A3 contextual scissors with visible restore, keyboard and touch access. |
| H3 Continuity: How might we help learners keep their place across exams, pages and screen sizes? | FR-01,09–12; NFR-04 | N1 compact exam entry; N2 stacked entry for long names; N3 bounded pages and dock/overlay without losing state. |
| H4 Trust: How might we make outcomes understandable and trustworthy, even with incomplete source data? | FR-07,08,13–15 | F1 inline result and Retry; F2 distinct local outcome/provenance block; F3 distinct exceptional statuses. |

## 03–04. Sketches and convergence

The four paired mechanism sketches are deliberately rough diagrams, not full-screen wireframes. Each alternative preserves the approved two-item vertical reading baseline, source order, exam identity, actual available counts, explicit correction, independent elimination and local Retry. Desktop/tablet/mobile adaptation is conceptual. Evaluate by qualitative design judgment only.

| Pair | Requirements / usability and clarity | Accessibility / continuity | Viability, complexity and risks | Recommendation |
| --- | --- | --- | --- | --- |
| S1: context-first vs source-first | Both can expose question number, ID, available classification, source, full text and media. Context-first makes identification prominent; source-first emphasizes trust. | Both must retain semantic reading order and avoid clipping; preserve associated stimulus, code, tables, figures, and long content. | Both plausible at sketch level. Source-first may make question scanning slower; actual wrapping and source fidelity untested. | R1 + R3; retain R2 as an alternative. |
| S2: inline Answer vs local action band | Both use explicit valid selection and reversible scissors. Inline is close to the alternatives; band offers stronger action grouping. | Keyboard/touch/focus, elimination clearing selected option, no auto-selection on restore, submitted lock and retry remain required. | Both plausible. Band adds visual weight; inline may be harder to find in long items. Verify discovery and focus. | A1 + A3; A2 remains viable. |
| S3: compact vs stacked exam entry | Both display name, year, role and actual count. Compact improves scanning; stacked offers more room for long labels. | Both retain accessible selection, independent focus, long labels and dock/overlay continuity. Explicit close removes track; one reopen control. | Compact needs wrapping/overflow handling; stacked needs more vertical room. Do not introduce extra destinations or fake progress. | N1 + N3; adapt N2 for long labels. |
| S4: inline feedback vs local result block | Both distinguish verified correct/incorrect, ungraded and annulled; source/revision and explanation only when available. | Text/icon rather than color only; no incorrect status for missing/ambiguous key; Retry clears only current item, other questions unaffected. | Inline saves vertical space but could compress provenance; block handles lengthy feedback but increases scroll. Unsupported/missing media remains readable; invalid fixtures retain valid state. | F1 + F3, with F2 where content needs room. |

No comparative scores or empirical feasibility results. Previously rejected single-question and parallel-column concepts conflict with the accepted default or consolidated layout direction. They remain historical evidence, not current candidates.

## 05. Decision and handoff

Recommend the consolidated reading list: compact exam navigation, context-first question hierarchy, complete source content, contextual scissors, local explicit Answer, clear result/provenance and Retry, bounded pagination, adaptive dock/drawer. This is a direction, not component, pixel, brand, animation or final routing approval.

| Open hypothesis | Later verification |
| --- | --- |
| Full content and shared stimuli remain readable across widths. | #172 wireframes; #164 authorized source comparison and rich content/reflow. |
| Scissors and Answer are discoverable by mouse, keyboard and touch without accidental grading. | #171 flows; #174/#175 states and motion; #164 interaction/accessibility. |
| Learners understand verified, missing and annulled outcomes and local Retry. | #171 flows, #172 wireframes; #164 state/feedback scenarios. |
| Page/exam/resize and sidebar changes preserve in-session state. | #170 IA and #171 flows; #164 continuity checks. |

Detailed IA, complete flows, screen inventory, exact layouts, components, visual identity, motion, prototype and testing belong to their responsible stages. No new dependency or implementation. Owner approval of this direction is required before #170 and merge/closure.

## Methodology and evidence

Reviewed 2026-12-07. The five-area format is the owner's lightweight project convention, not a universal method or a completed team Design Sprint.

- [NN/g UX Ideation](https://www.nngroup.com/articles/ux-ideation/): generate and record alternatives before evaluation; [How Might We](https://www.nngroup.com/articles/how-might-we-questions/): outcome-oriented, non-leading prompts.
- [Design Council Framework for Innovation](https://www.designcouncil.org.uk/resources/framework-for-innovation): divergence/convergence and iterative Develop/Deliver.
- Google Design Sprint Kit: [Sketch](https://designsprintkit.withgoogle.com/methodology/phase3-sketch), [Crazy 8s](https://designsprintkit.withgoogle.com/methodology/phase3-sketch/crazy-8s), [Solution Sketch](https://designsprintkit.withgoogle.com/methodology/phase3-sketch/solution-sketch). Official URLs opened but rendered no extractable text; the indexed content from those same official URLs provided the method descriptions. Crazy 8s is optional; the three-frame example is method-specific, not a mandatory project deliverable. No timed workshop or vote took place.
- [IDEO Design Thinking](https://designthinking.ideo.com/): human-centered, flexible and iterative; balance desirability, feasibility and viability.
- [Exams Archive historical design activities](https://github.com/ianmaciel7/exams-app-archive/blob/main/docs/references/ui-ux-research-sources/ux-design-activities-2026-11-25.md), adaptive-workspace-design skill; Specialist UI/UX product-ideation-board and fidelity-non-regression skills. Historical product references: [Foundation index](../../1-research/README.md), QConcursos, ExamTopics, H5P, Capacities and Readwise; detailed source/rights limitations are in the previous record. No claim of live interactions or new user research.
- Reusable workflow updated in Specialist UI/UX v1.12.15 and [.serena memory](../../../.serena/memories/ideation-workflow.md).

## Review and preservation

Prior board had excessive repeated full-screen specimens, state studies, artificially precise dimensions and duplicate notes. One-item and parallel-item alternatives reopened settled choices. The current board separates the four challenges, twelve candidate/supporting mechanisms, four paired sketches, qualitative evaluation, and handoff. Previous detailed board (775 elements), decisions and every existing evidence image remain accessible at immutable commit [5692d37d](https://github.com/ianmaciel7/exams-app/tree/5692d37d9026f74459069728c79da028cce14d89/artifacts/v0.1.0/03-ideation) and [previous decision record](https://github.com/ianmaciel7/exams-app/blob/5692d37d9026f74459069728c79da028cce14d89/artifacts/v0.1.0/03-ideation.md). The active artifact identity and path are unchanged; no prior evidence files deleted.

[Before](evidence/ideation-before-simplification.png) · [After](evidence/ideation-after-simplification.png). Native checker and rendered inspection are structural/visual evidence only. No user testing, responsive runtime, accessibility conformance, animation, or prototype acceptance asserted. Approval pending.

Final native review: 131 active elements (previously 775); checker returned zero findings. The 3840 × 2160 before and after captures were inspected; final overview at 87% viewer zoom shows all five areas, no apparent unexpected overlaps or truncation. Mobile sketch explicitly depicts the sidebar as an overlay, not a dock. Visual inspection is not a runtime responsiveness or accessibility test.

## Sketch legibility refinement — 2026-12-07

At the owner's request, reorganized the four paired studies into two columns and two rows, giving each alternative a wider native editable excerpt, larger labels and adjacent rationale. Expanded conceptual representations of reading hierarchy, local answer placement, exam navigation and feedback without introducing full wireframes, exact product viewport requirements or final component specifications. The five areas, approved scope and previous evidence remain intact. Native checker: zero findings, 160 active elements. The 4K overview and detailed crop were visually inspected; fit-to-board zoom reduces the overall scale, so inspect the sketches independently. [Overview](evidence/ideation-larger-sketches.png) · [Sketch detail](evidence/ideation-larger-sketches-detail.png). No runtime or usability validation claimed.
