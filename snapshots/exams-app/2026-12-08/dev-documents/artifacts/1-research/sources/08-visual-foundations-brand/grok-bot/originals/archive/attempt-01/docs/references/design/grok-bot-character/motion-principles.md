# Grok Bot-style character: motion principles (reference)

> Reference only (moved out of the Design System on 2026-12-03). The round dot character with two slanted eyes was a visual reference created by Ian, inspired by the Grok Bot. It is not part of the product. This file keeps the motion knowledge so it can be reused for icons, loaders, empty states and micro-animations. Code: `character.js`, `react-component.js`, `components/`.

## What is worth reusing

- **Random, desynchronized idle.** Nothing loops on a fixed rhythm: each instance draws its own wait (0.9 to 4.8s) and a weighted action from a shuffle bag (blink 5, glance 4, expression 2, bob 2, tilt 1, hop 1) with a seeded PRNG (mulberry32), never repeating the previous action. First action after a random 0 to 3s phase.
- **Blink recipe.** 260ms, eyes fully closed at 45%, ease-in-out both ways, scaleY to 10%, 14% double blinks (second 120ms later). Hide gaze/expression changes inside the closed moment.
- **Springs at a fixed 120Hz step** (semi-implicit Euler) for gaze, squash, tilt, hop, eye openness: gaze k180 c20, squash k260 c12, tilt k120 c10, hop k200 c11, eyes k220 c22.
- **Squash and stretch** conserves volume (scale 1+s, 1-s).
- **Pointer gaze** limited to 2.5px (1.4px compact under 48px), eased with tanh; random glances suppressed 1.8s after the last pointer move.
- **Performance:** one shared rAF loop; IntersectionObserver pauses off-screen items; stop on hidden tab or when idle.
- **Reduced motion:** static rest pose, no loop, reacts live to `prefers-reduced-motion`.
- **Shapes:** `dot`, `blob`, `drop`, `cloud`, `square` share one four-segment path, so any shape morphs into any other (see below). Eyes are two white slanted ellipses (rx 2.8, ry 4, rotate -12). No mouths, no limbs.
- Tokens that were tied to it and stay in the DS as general motion tokens: `--ex-dur-morph` (480ms), `--ex-ease-spring`, `.ex-pop`, `.ex-bob`.

## Original spec: animated brand identity

The standard exam avatar is a simple round character (a "dot") in one vivid color, with two slanted white eyes. It is always alive and always gentle:

| Behavior | Effect | Timing |
| --- | --- | --- |
| Idle | Random actions drawn per avatar (see Random behavior); no fixed loop | 0.9 to 4.8s between actions |
| Blink | Eyes squash to 10% height, at random moments (14% double blink) | 260ms (canonical) |
| Look | Eyes move up to 2.5px toward the pointer (`ExamsUI.lookAt()`) | 120ms |
| Hover | Scale 1.1 and tilt −5° | 380ms, spring |
| Click or select | Squash and stretch, or pop on selection | 380ms |
| Thinking | Eyes narrow, bob speeds up | state class |
| Happy | Eyes become happy arcs, repeated squash | state class |

**Random behavior.** Nothing loops on a fixed rhythm. Each avatar runs its own scheduler: after a random wait (0.9 to 4.8s, scaled by personality) it draws one action at random from a weighted pool, so avatars never move in sync and the pattern is never readable. Actions: blink (260ms), double blink, glance in a random direction (0.5 to 1.5s), tilt (4 to 12°), hop with squash (3 to 9px), wiggle, a rare quick spin, slow bob, widen eyes, squint. While the pointer is moving, the avatar follows its personality's gaze rule instead of glancing at random. With reduced motion nothing runs.

**Personalities.** A personality is only a bias on the random draw and on the gaze rule. Each exam avatar has its own temperament, so no two characters behave alike. The same character keeps its temperament everywhere it appears (sidebar, header, cards).

| Personality | Gaze | Favors in the random pool | Wait scale | Hover |
| --- | --- | --- | --- | --- |
| Curious (e.g. DATAPREV, violet) | Follows the pointer, up to 2.6px | Glances, widening eyes, blinks | ×1 | Eyes widen (scaleY 1.18), tilt −5° |
| Shy (e.g. PPSA, green) | Looks away from the pointer, up to 1.7px | Blinks and double blinks, squints, tilts | ×1.1 | Eyes squint to 50%, shrinks to 0.94 |
| Playful (orange) | Follows with a springy lag, up to 2.9px | Hops, wiggles, the rare spin | ×0.65 (busier) | Wiggle (−14°, +10°, −4°), 600ms |
| Sleepy | Looks down, slightly toward the pointer, 1.8px | Slow blinks, squints, slow bobs | ×1.5 (calmer) | Wakes up: eyes open, pop |

### Procedural character engine (single source of truth)

`artifacts/design-system/project/character.js` is the single source of truth for the framework-free procedural engine (`window.ExamsCharacter`), synchronized to the embedded copy in `components/bundle.js` (`ExamsUI.createCharacter`) and the portable copy in `artifacts/prototype/canvas/`. No third-party assets, recipes, or code are used.

| Aspect | Rule |
| --- | --- |
| Randomness | One small PRNG (mulberry32) per avatar, seeded from the avatar's name, so each character is different but reproducible |
| Initial phase | The first action waits a random 0 to 3s, so a list of avatars never starts in sync |
| Action queue | A weighted shuffle bag (blink 5, glance 4, expression 2, bob 2, tilt 1, hop 1) is shuffled with the PRNG, drained one action at a time, never repeats the previous action, then refilled. Wait between actions: 0.9 to 4.8s |
| Blink | 260ms; the eyes are fully closed at 45%; ease-in-out both ways. About 14% of blinks are double blinks (second blink 120ms later) |
| Through the blink | 40% of gaze changes and half of expression changes are applied at the closed moment of a blink, so the change is hidden |
| Gaze and expression | Gaze target and expression (neutral, wide, squint, happy, sleepy) change at random intervals and return to neutral after 1 to 2.5s |
| Springs | Semi-implicit Euler at a fixed 120Hz step for gaze, squash, tilt, hop and eye openness |
| Squash and stretch | Click or hop injects velocity into a spring; the body scales (1 + s, 1 − s) so volume feels conserved |
| Pointer | Gaze points toward the pointer, limited to 2.5px (1.4px in compact), eased with tanh and a spring; random glances are suppressed for 1.8s after the last pointer move |
| Compact mode | Under 48px: no tilt, hop, expressions or double blink; smaller gaze reach |
| Performance | One shared loop for all characters; IntersectionObserver pauses off-screen characters; the loop stops on a hidden tab and when nothing is active |
| Reduced motion | Static rest pose, no loop, no pointer listener work; reacts live to the system setting |

```js
const c = ExamsCharacter.create(svgEl, { seed: 'DATAPREV 2026' }); // svg built like .ex-av
c.squash(); c.setExpression('happy'); c.setStatic(true); c.destroy();
```

Characters never gain mouths or limbs, and no third-party mascot is copied. Alternate silhouettes (`blob`, `drop`, `cloud`, `square`) remain available. This is an exploration of the direction, not an approved identity.

```js
// Pointer-follow eyes for every .ex-av on the page.
const stop = ExamsUI.lookAt(document);  // call stop() to detach
```


## Original spec: shape morphing

All avatar shapes use the same path structure (one start point and four cubic segments), so any shape interpolates into any other by tweening the 26 numbers. Eyes stay in place and scale up by about 8% mid-morph.

```js
function morph(el, from, to, ms = 480, ease = t => 1 - Math.pow(1 - t, 3)) {
  const t0 = performance.now();
  (function frame(now) {
    const t = Math.min(1, (now - t0) / ms), e = ease(t);
    const a = from.map((v, i) => v + (to[i] - v) * e);
    let d = `M${a[0]} ${a[1]}`; for (let i = 2; i < a.length; i += 6) d += `C${a.slice(i, i + 6).join(' ')}`;
    el.setAttribute('d', d + 'Z'); if (t < 1) requestAnimationFrame(frame);
  })(t0);
}
```

