# PageLayout

Composition of ExamHeader, Question, AnswerOption and QuestionActions inside the scroll surface; not an extra component.

- Page up to 1056px, start aligned, padding 28px top / 40px bottom, inset clamp(16px, 4cqi, 48px).
- From a 560px container: header, statement, option letters and actions share one axis; the scissors sit in the reserved column to the left.
- Below 560px: padding 20px 16px 28px. Only the reading surface scrolls; the topbar stays outside.

See [Adaptive App-Shell and Reading-Page Patterns](../../../layout-patterns.md) (#323, draft pending owner review) for the full shell composition, scroll ownership, single reading alignment axis, and responsive verification matrix.
