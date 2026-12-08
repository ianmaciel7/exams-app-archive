The question card is the core of the app: one exam question with its answer control and actions. Container is `surface-raised` with a hairline border, 16px radius and 32px padding (20px and 12px radius below 480px). Header: "Question 12 of 60" in caption, a type Badge in `surface-cream-strong`, a topic Badge, and a flag button. Statement in the serif legend, an instruction line in `muted` that states what the control expects, then the answer control for the type. Footer: secondary "Flag for review" and primary "Check answer".

**Type.** `type` is a required property with eight values. Only the first two existed in the old app, as the `modalidade` field (`exams-app-antigo-2`, `prototype/exam-app-0.1.1__index.html`); the rest come from the ExamTopics and QConcursos analyses in the same repo and are modelled here so the component does not need reworking when certification data arrives.

| `type` | Control | Origin |
| --- | --- | --- |
| `single-choice` | Radio rows, one answer | `modalidade: "Múltipla escolha"`, the default and the inferred value |
| `true-false` | Two radio rows, True and False | `modalidade: "Certo/Errado"`, inferred from two options; matters for CESPE/Cebraspe |
| `multiple-response` | Checkbox rows, instruction says how many | `analise-examtopics.md:69`, `examtopics-auditoria-2026-11-17.md:49` |
| `matching` | One stem per row with a Select | `analise-examtopics.md:69` |
| `ordering` | Numbered list, up/down buttons, drag optional | `analise-examtopics.md:93` |
| `drag-and-drop` | Item bank plus labelled drop zones | `analise-examtopics.md:93`; `REUSE-MAP.md:39` points at `@dnd-kit` in notes-app-old-11 |
| `hotspot` | Selectable regions over a diagram | `analise-examtopics.md:93` |
| `open-ended` | Textarea with a character count, self-graded | `comparacao-prototipo-dev.md:25` |

**Context is not type.** Support text (`textoAssociado`/`textoBase` in the old model, "texto associado" at QConcursos, Case Study at ExamTopics) is a separate dimension: any type can carry it. It renders as a `details` block above the statement, open by default, with an amber left rule. `examtopics-auditoria-2026-11-17.md:49` asks for exactly this separation, so filters and scoring stay independent of layout. Flashcards stay the separate `Flashcard` component; PBQs are out until the format is confirmed.

**States.** Unanswered, answered (selection shown, not graded), correct, incorrect, partially correct, flagged for review, and answer key. `partially-correct` only exists for `multiple-response`, `matching`, `ordering`, `drag-and-drop` and `hotspot`; it reports "1 of 2 right" and marks each row as Correct, Not an answer or Missed. `open-ended` has no correct or incorrect: it shows the model answer and two self-grading buttons. Flagged turns the flag button `warning-soft` with `aria-pressed="true"`. Row states: default, hover (`surface-soft`), focus (2px coral outline), selected (`surface-cream-strong` fill, 2px `ink` border), correct (`success-soft`), incorrect (`error-soft`), disabled after submission. Feedback is always text plus icon, never color alone.

**Accessibility.** One `fieldset` per question with the statement as `legend` and the instruction line referenced by it. Native radios, checkboxes, selects and textarea; form-control edges use `border-strong` for 3:1. `ordering` and `drag-and-drop` never depend on a pointer: every item has keyboard move buttons with names like "Move Collection up", and drag-and-drop also exposes a Select fallback per item, as React Aria's drag-and-drop guidance requires. `hotspot` always renders the equivalent option list under the diagram, so no answer depends on seeing the image. After checking, a polite live region announces the result and, for a move, the item's new position; the explanation panel receives focus on request.

**Responsiveness.** The card is single-column at every width. Matching pairs, drop zones and the hotspot diagram wrap to one column below 480px; option rows stay 48px minimum.

**Consumer provides** the type, statement, instruction, optional support text, the items or options, the correct answer (or model answer) and the explanation.
