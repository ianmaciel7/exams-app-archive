# Grok Bot-style character (reference only)

The round "dot" character with two slanted eyes was a visual reference created by Ian from the Grok Bot. **It is not part of the real product.** On 2026-12-03 it was moved out of the Design System, the prototype and the Motion artifact. It is kept here so its reusable parts (icons, animations, loaders, empty states) are not lost. Exam identity in the product is `ExamMark`.

Do not import anything from this folder into `artifacts/`. If a piece is adopted later, port it into the Design System with Ian's approval, using Design System components and tokens.

| Path | What it is |
| --- | --- |
| `motion-principles.md` | The reusable motion knowledge: random desynchronized blink, springs, squash and stretch, gaze limits, performance, reduced motion, shape morph through one shared path |
| `character.js` | Framework-free procedural engine (`window.ExamsCharacter`): seeded PRNG, weighted action bag, 120Hz springs, IntersectionObserver pause, reduced motion |
| `react-component.js` | The former React wrapper (`AnimatedCharacter`), the five shapes (`dot`, `blob`, `drop`, `cloud`, `square`) with eye positions, and the pointer look-at helper |
| `components/AnimatedCharacter`, `AnimatedBrand`, `ShapeMorph` | Former Design System components: READMEs, typings, interactive previews |
| `api/` | Former generated API docs of those components |
| `motion-film/` | The former Motion System film artifact (20s, 60fps), built around this character; its token, spring and microinteraction scenes can be rebuilt with real product elements |

Not committed here: the `References/design/grok-bot/*.png` screenshots (they stay in the project References folder).

Tokens that stay in the Design System because they are general motion tokens: `--ex-dur-morph`, `--ex-ease-spring`, `.ex-pop`, `.ex-bob`.
