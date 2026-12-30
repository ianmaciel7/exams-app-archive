# AnimatedCharacter

Flat procedural brand character (`ExamsUI.AnimatedCharacter`). `ExamsUI.Avatar` remains available as a compatibility alias. Use `ExamMark` to represent an exam.

## Rules

- **100% flat:** solid token fill + two slanted white eyes (`rx=2.8`, `ry=4`, `rotate(-12°)`). Never add gloss, gradients, drop shadows, outlines, mouths, or limbs.
- **Deterministic personality:** pass a stable `seed` (e.g. exam title) so the same exam keeps its temperament everywhere.
- **Compact mode:** sizes under `48px` automatically limit gaze reach and disable tilt, hop, expressions, and double blinks.

```jsx
const { AnimatedCharacter } = window.ExamsUI;
<AnimatedCharacter color="#8b5cf6" seed="DATAPREV 2026" size={56} interactive />
```
