# FeedbackStatus

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Textual result or condition of one question. Always icon + title + text, with `role="status"`.

| Variant | Meaning | Rules |
| --- | --- | --- |
| correct / incorrect | Verified key matched or not | Shown only after Responder; name the key origin and revision |
| annulled | Source annulled the item | Never marks a correct option; Refazer allowed |
| ungraded | No verified key | Never shown as incorrect |
| unsupported | Interaction type not supported | Keep source content; no answer controls or result |
| unavailable | Item or media missing or invalid | Say what is missing; other questions stay usable |

Matrix-derived keys must be labelled as such. In the integrated prototype the live region must exist before the text is inserted.

Preview: `components/FeedbackStatus/preview.html`.
