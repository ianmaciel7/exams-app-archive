# Questionnaire

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Present structured questions and collect responses.

Draft catalog entry (#174), not approved. References, names only: https://ui.shadcn.com/docs/components/base/questionnaire (2026-12-07). Acceptance criteria are targets, not test results.

## Responsibility

`ui.questionnaire`: Present structured questions and collect responses.

## Anatomy

Progress text, one question with options, back/next, summary.

## Variants

multi-step, single page.

## Sizes

Follows RadioGroup and Button.

## States

Demonstrated: default, invalid, done. Not applicable: hover: owned by controls.

## Tokens and themes

--accent, --line. Light and dark specimens are in the preview.

## Accessibility

Each step is a fieldset; step change announced.

## Keyboard and touch

Native radios; Enter on buttons.

## Responsive

Single column.

## Motion and reduced motion

None. Nothing to remove under reduced motion.

## Usage

Collecting structured preferences. Exam questions use the domain Question.

## Acceptance criteria

Cannot advance unanswered; answers survive going back.

Preview: `components/Questionnaire/preview.html`.
