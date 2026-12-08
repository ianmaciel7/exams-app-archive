# AnswerOption

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Single-choice alternative with the contextual elimination control (scissors).

- Row min-height 44px, 2px between rows; letter 30px radius 6px; text 15/24; columns 30px / 1fr / 18px, gap 12px, padding 7px 8px. Narrow: letter 28px, 14/22, gap 8px, no side padding.
- A native radio inside a `label`, grouped in a `fieldset`. Selecting never corrects; clicking the selected option again keeps it.
- Scissors: separate 36px column left of the row (44px and always visible on touch), 16px glyph, fades in 120ms on row hover or focus-within, `aria-pressed`, label "Eliminar/Restaurar alternativa X".
- Eliminating does not select; it clears a selected option and blocks selection. Restoring does not reselect.
- After Responder the rows and scissors lock until Refazer (the scissors column stays reserved, no layout shift).
- Results always carry text and icon, not only colour. Ungraded and annulled items keep the neutral selected look with "Sua resposta": never reuse the correct or incorrect style.
- An option eliminated before submitting stays struck through with its scissors visible (disabled).
- The blades rotate around the pivot on cut and reverse on restore; no motion under reduced motion. Final choreography belongs to #175.
- Hover and focus specimens are forced with helper classes for display.

Preview: `components/AnswerOption/preview.html`.
