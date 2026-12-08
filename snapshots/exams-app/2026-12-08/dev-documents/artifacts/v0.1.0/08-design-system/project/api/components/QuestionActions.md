# QuestionActions

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Responder, Refazer and the explanation disclosure, on one axis below the options.

- Wrap, gap 8px 16px (4px 12px narrow); min-height 40px (44px touch), padding 8px 16px, radius 6px.
- Primary: Responder, enabled only with a valid selection; block duplicate submission.
- Secondary: Refazer, clears this question's answer and eliminations only and returns focus to a useful control.
- Ghost: explanation toggle, only when an explanation exists.
- When disabled, keep the visible guidance text; do not rely on a tooltip.

Preview: `components/QuestionActions/preview.html`.
