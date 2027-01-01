---
name: animated-character-identity
description: Use for animated character identity, minimal mascots, expressive eyes, avatar and agent presence, animated brandmarks, Grok Bot design references, SVG motion, and learning-companion personality. Applies to logo and branding exploration as well as real state-driven UI.
---

# Animated character identity and presence

Read `references/grok-bot-case-study.md` for the documented design process, sources, limits and transferable lessons. This is a design method, not a mandate to make every product a mascot or an AI agent.

**Reference scope gate:** If the user cites Grok Bot for color, shape, curvature or finish only, do not create a character or face. Route logo-only requests to `../logo-craft/SKILL.md`; preserve the distinct optional Animated Character. Apply only the explicitly requested attributes.

1. Start with the product's actual purpose, audience, current scope, personality, and why the character should exist. Separate static brandmark, optional mascot, functional avatar/status indicator, and app icon. Do not promise unimplemented AI or analytics. If a prior round was rejected, recover why; do not rename the same shapes or decorate a generic icon.
2. Explore original primitives and silhouettes before polished boards: build a recognizable visual grammar from a distinctive shape, asymmetry, spacing, negative space and optical weight. Minimal eyes can be enough; don't default to a humanoid robot, book with limbs, generic gradients, emoji, or the reference brand's geometry. Explore expressive gaze, blink, squint and body deformation independently of the silhouette. Compare alternatives by concept and actual size, not quantity.
3. Draw or implement original vector studies, static and animated, in monochrome before judging color. Compare 16/24/32 px and larger avatars, light/dark, bare symbol and app-icon containment; inspect the actual raster/viewport. Separate wordmark and accessible label. A character must remain recognizable at rest; decorative effects cannot be its only distinguishing feature.
4. Define expression and motion grammar with an explicit contract: state, trigger, intention, shape/eye parameters, transitions, interruption, cancellation, timing/easing, and static reduced-motion equivalent. Use SVG/CSS/WAAPI or an appropriate vector runtime; springs and path interpolation are options, not established requirements or proof of Grok's engine. Tune via executable previews with side-by-side captures, not just sprite boards. Preserve state continuity and limit idle motion in reading workspaces.
5. For a functional agent avatar, map expression to real status only (idle, thinking, working, waiting, blocked, done are reference examples). For study products, map only implemented events, e.g. selection, answer pending, correct, incorrect, retry; preserve text/status and safe recovery. A purely decorative companion must not imply agent activity or success. No animation may delay feedback, steal focus, or be essential to understand state.
6. Validate recognition and category confusion, silhouette differences, small-size legibility, theme contrast, motion continuity under rapid changes, reduced motion, keyboard/touch, and user comprehension; mark untested cases. Aesthetic review, actual runtime QA, user acceptance and trademark clearance are separate. Never claim trademark uniqueness without a search and appropriate review.
7. Deliver original assets, motion/state specifications, static fallbacks, source revision and review limitations. Preserve approved application UI and stage; no logo or palette changes in active product without authorization.

For Exams App, verify `dev` and PRODUCT.md before claiming current scope, consult `../ui-motion/SKILL.md` and `../ui-fidelity/SKILL.md` when reproducing historical motion or capturing actual previews. Route general branding to the UX specialist through the shared canonical note; no autonomous cross-plugin RPC.
