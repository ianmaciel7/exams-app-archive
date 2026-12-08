# Question

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


One question in the continuous list. No individual cards.

- Block padding 24px 0 (20px narrow) with a 1px divider.
- Identity: number h2 16/24 600 and stable ID (mono), gap 12px, wraps. Classification 13/20; Ano/Banca/Órgão/Cargo 12/18. Show what exists; never invent a missing value.
- Statement 16/26, max 74ch (15/24 narrow). Support material stays in flow, in source order.
- Table 100% up to 82ch, 8px cells, 13px, local horizontal scroll if needed. Code 13px/1.6, 12px padding, wraps; never execute it or inject raw HTML.
- Images keep source order and need a text description (no image specimen here).

Preview: `components/Question/preview.html`.
