# UX principles applied to the Learning Workspace

Scope: v0.1.0 Design System specimens and the question flow in [PR #304](https://github.com/ianmaciel7/exams-app/pull/304). The benchmark evidence lives in [1-research](../../1-research) and in the prototype README. Use Grok Bot for neutral surface hierarchy, Capacities for object/page and retractable navigation, Linear for density and prioritization, and QConcursos/ExamTopics for question structure. These are references, not sources of requirements or skins to copy.

All 30 concepts in the [Laws of UX catalog](https://lawsofux.com/) are considered below. They are heuristics, not standards or promises about behavior. Keyboard and focus behavior is assessed separately against the [WAI-ARIA dialog pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/); names, contrast and reflow are measured against relevant [WCAG 2.2 requirements](https://www.w3.org/TR/WCAG22/). A passing automated scan cannot certify the entire artifact.

| Principle | Applied decision or reason not to change the UI | Evidence or next criterion |
| --- | --- | --- |
| Aesthetic-Usability Effect | Keep a quiet hierarchy, consistent surfaces and restrained accents; do not confuse polish with usability. | Compare screenshots and separately observe completion/errors in an uncoached question session. |
| Choice Overload | Surface chosen exam, current question, available answers and immediate actions; preserve every original answer choice. | Check that extra controls are not promoted above the question. |
| Chunking | Group exam metadata, stem, alternatives, answer action, explanation and pager in reading order. | Inspect DOM reading order and narrow visual layout. |
| Cognitive Bias | Do not preselect an answer or reveal correctness when an option is chosen; avoid leading usability prompts. | Test selection without correction; use neutral tasks in a manual study. |
| Cognitive Load | Reuse the same component grammar in both themes; collapse navigation without adding a second toggle. | Check first-question task without instruction. |
| Doherty Threshold | Give immediate local state feedback. Do not invent progress or declare a universal latency target. | Assert state changes during input; measure latency independently with real workloads. |
| Fitts's Law | Keep frequently used controls close to their content; retain the 44 CSS px touch scissors target from the current prototype. | Measure target rectangles and test actual touch devices separately. |
| Flow | Allow one question at a time; make submission and explanation intentional. No timers or compulsion added. | Observe uninterrupted question-to-question navigation. |
| Goal-Gradient Effect | Use literal question position and total. Do not represent visited questions as completed. | Confirm last-page counter and navigation bounds with known fixture counts. |
| Hick's Law | Keep one clear next action; do not reduce necessary answer choices. | Watch for competing actions in the unanswered state. |
| Jakob's Law | Preserve familiar breadcrumb, sidebar disclosure, pagination, keyboard activation and Escape. | Exercise tab order, Enter, Escape and focus return. |
| Common Region | Distinguish navigation, reading and modal surfaces without outlining each block. | Compare light/dark narrow and wide captures. |
| Proximity | Keep alternative text with its letter and elimination action; place explanation beside the result it describes. | Check long text wraps without disconnecting the controls. |
| Prägnanz | Prefer a single reading axis and a visible label when an icon alone is ambiguous. | Confirm accessible names for icon-only controls. |
| Similarity | Use the same geometry and semantic roles for equivalent controls; pair result color with text and icon. | Compare answer states across themes without relying on hue. |
| Uniform Connectedness | Use explicit visual relationships for an option and its elimination or feedback; omit decorative connectors. | Trace outcome to the current question after navigation. |
| Mental Model | Structure as exam → question → answer → feedback; distinguish select from submit. | Confirm with a user walkthrough rather than assuming the model is universal. |
| Miller's Law | Keep breadcrumb, current question and grouped choices visible; do not enforce a seven-item rule. | Exercise long titles and alternative sets without remembering hidden context. |
| Occam's Razor | Reuse native disclosure and dialog mechanics instead of adding competing navigation frameworks. | Verify native dialog keyboard behavior and preserve the existing domain contract. |
| Paradox of the Active User | Let the user try a question without reading instructions; keep option elimination reversible. | Select, eliminate and restore; restoration cannot silently resubmit. |
| Pareto Principle | Fix measured high-impact failures first: inaccessible controls, modal escape, contrast and mobile reflow. | Compare audit results; do not treat 80/20 as a measured ratio. |
| Parkinson's Law | Remove duplicate navigation and unnecessary steps. No artificial time limit for learning. | Count steps from open exam to first answer. Timed simulation is out of scope. |
| Peak-End Rule | Keep feedback readable and provide an obvious way onward; do not invent a completion screen. | Check correct, incorrect and last-question states; validate real recall separately. |
| Postel's Law | Preserve reading of legitimate original question content; keep internal answer and selection invariants strict. No external input contract changed. | Import/parser tolerance is outside this prototype; do not weaken validation. |
| Selective Attention | Emphasize one question and one main action; keep result status available without color alone. | Scan initial and revealed states, including at 320 CSS px. |
| Serial Position Effect | Preserve official question and answer order; avoid reordering to exploit recall. | Compare real fixture ordering when approved data is available. |
| Tesler's Law | Put modal, focus and responsive complexity in shared components, not in user instructions. | Interact through the component public controls using keyboard and touch. |
| Von Restorff Effect | Reserve the strongest emphasis for the current task action and the result, not badges or decoration. | Check primary versus secondary actions in both themes. |
| Working Memory | Show location and answer context through navigation and feedback; prefer recognition over recall. | Return to a previously visited question and inspect the visible state. |
| Zeigarnik Effect | Support honest pending/resumption states where persisted; no guilt copy, fake streaks, or invented persistence. | Real interruption/resumption across reloads requires a separate persistence test. |

## Usability cross-check

Use [Jakob Nielsen's ten heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) as a complementary checklist, not as a score.

| Heuristic | Applied or pending |
| --- | --- |
| System status | Current question and result stay explicit; no simulation of progress. |
| Match to the real world | Keep exam names, years and the source sequence. Verify real content separately. |
| Control and freedom | Escape dismisses the modal; elimination can be undone before correction. |
| Consistency and standards | Shared navigation and controls; Base UI or native dialog for familiar keyboard behavior. |
| Error prevention | Disable only the action that is unavailable; keep enabling controls readable and usable. |
| Recognition rather than recall | Keep the exam breadcrumb, current position and labels visible or programmatically available. |
| Flexibility and efficiency | Support keyboard and pointer without requiring a shortcut; real touch validation still pending. |
| Minimalism | Keep task content foregrounded and visual decoration secondary. |
| Error recognition and recovery | Separate a failed/stale state from an incorrect answer; test recovery when a real loading source exists. |
| Help and documentation | Label controls at their point of use. Avoid extra onboarding until usability testing shows a need. |
