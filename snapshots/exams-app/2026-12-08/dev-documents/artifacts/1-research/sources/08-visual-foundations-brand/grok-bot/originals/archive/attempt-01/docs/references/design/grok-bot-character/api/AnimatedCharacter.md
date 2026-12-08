# AnimatedCharacter

`const { AnimatedCharacter } = window.ExamsUI;`

~~~jsx
<ExamsUI.AnimatedCharacter />
~~~

~~~html
<x-import component-from-global-scope="ExamsUI.AnimatedCharacter"></x-import>
~~~

## Props

| Prop | Type | Default | Description |
|---|---|---|---|
| `color?` | `string` | `"#8b5cf6"` | Solid vivid token color fill. |
| `shape?` | `ExamShape` | `"dot"` | Silhouette shape. |
| `size?` | `number` |  | Size in px (defaults to 40px via .ex-av). |
| `seed?` | `string \| number` |  | Deterministic seed for procedural blink, gaze, and idle behavior. |
| `compact?` | `boolean` |  | Compact mode (under 48px: smaller gaze reach, no tilt/hop/expressions). |
| `static?` | `boolean` |  | Static pose for reduced motion. |
| `interactive?` | `boolean` |  | Trigger squash-and-stretch on click. |
| `className?` | `string` |  |  |
| `onClick?` | `() => void` |  |  |

## Notes


Flat procedural brand character (`ExamsUI.AnimatedCharacter`). `ExamsUI.Avatar` remains available as a compatibility alias. Use `ExamMark` to represent an exam.

## Rules

- **100% flat:** solid token fill + two slanted white eyes (`rx=2.8`, `ry=4`, `rotate(-12°)`). Never add gloss, gradients, drop shadows, outlines, mouths, or limbs.
- **Deterministic personality:** pass a stable `seed` (e.g. exam title) so the same exam keeps its temperament everywhere.
- **Compact mode:** sizes under `48px` automatically limit gaze reach and disable tilt, hop, expressions, and double blinks.

```jsx
const { AnimatedCharacter } = window.ExamsUI;
<AnimatedCharacter color="#8b5cf6" seed="DATAPREV 2026" size={56} interactive />
```

Preview: `components/AnimatedCharacter/preview.html`.
