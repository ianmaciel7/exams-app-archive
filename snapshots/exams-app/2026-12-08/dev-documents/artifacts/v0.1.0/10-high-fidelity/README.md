# 10 High-Fidelity - Learning Workspace v0.1.0

> **Current revision: v0.1.0-workspace-2026-12-08 — reconciled for #360/#361/#362 (owner review pending).** High-Fidelity boards below are regenerated directly from `11-interactive-prototype`; rendered screen/state coverage for Home, Pinned/custom sections, Settings, Profile/Shortcuts modal, Basic Tabs, and Focus Mode is also verified in `11-interactive-prototype` and captured in `12-validation/evidence/v0.1.0-workspace-2026-12-08/` alongside native `10-high-fidelity-native.png` (`0` conformance findings).

Status: approved for v0.1.0 on 2026-12-08 (see the [approval ledger](../12-validation/README.md#stage-approval-ledger--v010-309)); **regenerated from the Interactive Prototype on 2026-12-08 (#362)** after the owner found the boards out of step with it. The earlier hand-drawn boards (old sidebar, card-style scroll area, no relation chips, no display toolbar) are superseded.

**Consistency rule (owner, 2026-12-08):** Design System, High-Fidelity, Interactive Prototype and docs never diverge; a change in one stage propagates to the others in the same work. Mechanically: [`scripts/build-from-prototype.mjs`](scripts/build-from-prototype.mjs) drives `11-interactive-prototype` (`?data=synthetic`) and writes the serialized prototype DOM directly as `<x-dc>` markup into each `project/*.dc.html` board; `project/proto/css` and `project/proto/fonts` are byte copies of the prototype's while `project/ds/examsds/` stays a clean mirror of `08-design-system`. `node scripts/check-stage-consistency.mjs` (CI) fails when the prototype, Design System tokens/Sidebar, or these copies differ. After changing `11-interactive-prototype/`, rerun the build script and commit its output.

Artifact: [10-high-fidelity/](./) (native Open Artifact `design`; local view `http://127.0.0.1:4800/a/art_0mxdimc8ra722ee7062587923`).

Historical inputs: [Define 0.3](../02-define/spec.md), milestone 1 page layout, #176, and the then-draft wireframes and Design System. The Design System is installed as a copy in `10-high-fidelity/project/ds/examsds/`; the stage paths are now present in this checkout.

These are static mockups, not an integrated application. UI copy is Portuguese. All exam names, counts, questions, keys, explanations and the figure are synthetic.

## Artboards (40)

Desktop 1280x800, mobile 390x844, tablet 768x1024; D03 is 960x432. Each artboard (including `Main.dc.html` for D01) contains its own generated `<x-dc>` markup.

| State | Light desktop | Light mobile | Dark | Requirements |
| --- | --- | --- | --- | --- |
| Default, shared stimulus | D01 | M01 (drawer closed) | D01, M01 | FR-01 to 04, 06, 11 |
| Sidebar closed, long role | D02 | M02 | D02, M02 | FR-11; AC-11 |
| Overlay drawer, entry states | D03 (960x432) | M03 | D03, M03 | FR-11, 12; BR-08 |
| Selected and eliminated | D04 | M04 | D04, M04 | FR-04 to 06 |
| Correct | D05 | M05 | D05, M05 | FR-06 to 08 |
| Incorrect, explanation open | D06 | M06 | D06, M06 | FR-07, 08 |
| Annulled | D07a | M07a | - | FR-07; AC-07 |
| Ungraded, no verified key | D07b | M07b | - | FR-07; AC-07 |
| Unsupported format, wide table, missing figure | D08 | M08 | - | FR-03, 13, 14; AC-13 |
| Loading, error, empty | D09 | M09 | - | FR-12, 13, 15 |
| Page end, pagination | D10 | M10 | - | FR-09, 10; AC-09 |
| Long content, figure, code | D11, D11b | M11, M11b | - | FR-03; #197 QT09 |
| Tablet: default (drawer closed), drawer open | T01, T02 | - | - | FR-11; BR-08 |

## Coverage

FR-01 to FR-09 and FR-11 to FR-15 are represented visually. FR-10 (restoring page, answers and reading position across exams) is **not represented**: static frames cannot show it. For FR-05, FR-06, FR-08, FR-09 and FR-15 only the resulting states or messages are drawn.

## Interaction specification

- Sidebar 1.2.0 ([component](../08-design-system/project/components/Sidebar/README.md)): 264px docked from 1024px with a 56px icon rail when collapsed; below 1024px an overlay drawer, closed by default, opened from the topbar. Boards: `closed` = collapsed rail (desktop) or closed drawer (mobile); `drawer` = open drawer (mobile, 960x432, tablet T02).
- Selecting never corrects; `Responder` needs a valid selection; the response is locked until `Refazer`.
- Scissors: eliminate and restore without selecting; an eliminated option stays struck with its scissors visible, also after answering. Timing and the blade gesture belong to Motion Design (#175).
- Keyboard, focus, `Esc`/backdrop, tooltip and reduced-motion rules follow the Design System and Define; they are not demonstrated here.

## Deviations

- Folder is `10-high-fidelity/` (2026-12-07 stage order); the #176 body says `11-high-fidelity/` and the milestone says `9-high-fidelity/`.
- Synthetic exam names (as in the wireframes) instead of the pilot names used in milestone examples.
- The milestone text about a 56px rail and a drawer closing on selection is superseded by later owner decisions and BR-08.
- Closed-sidebar workspace inset is 8px (Design System) where the milestone says 12px; heading weight 600 instead of 650.
- Added outside the Design System, from its tokens only: shared-stimulus block, figure specimen, theme button in the sidebar (`btn-ghost`, text only).
- Local CSS in `Main.dc.html`: touch sizing for mobile and tablet frames (static frames cannot match `pointer: coarse`) and `color-scheme: dark` for dark scrollbars. Both are candidates to move into the Design System.
- All page numbers are listed (they wrap on mobile); the wireframes used an ellipsis, which the Design System does not design.
- Beyond the wireframe list: D07 split into D07a and D07b; added D11, D11b, M11, M11b, T02 and the twelve dark variants.

## Verification

- Native `check`: 0 problems.
- Visual review in the viewer's full-window mode, static only. Every artboard was viewed at least once, and those changed by the last content edits (D07a/b, M07a/b, D08, D11, D11b, M11, M11b and the four dark closed/drawer boards) were viewed after them. The other boards were not all viewed again after the final shared edits.
- Not performed: WCAG contrast measurement of the screens (the Design System token script covers token pairs only), keyboard, screen reader, touch device, 200% zoom, 1023/1024 and 559/560 boundaries, DOM measurements.

## Limitations and open items for #176

- The Design System record in `project/canvas.json` holds a machine-local absolute path to its worktree.
- Boards are static DOM snapshots: hover, focus, pressed, animation and the scissors blade gesture are not shown (see the prototype and Motion Design).
- The loading and error states of the prototype are not snapshotted; D09/M09 show the empty exam. Dark variants exist for the same boards as before only.
- No dark variants for annulled, ungraded, unsupported, system, pagination, media or tablet states.
- The desktop scissors tooltip (D04) covers part of the next option's letter.
- On short viewports (D03) the drawer scrolls and the theme button can fall below the fold with more exams.
- No study of the external UI references listed in #176 was performed or recorded in this deliverable.
- No DOM evidence of toggle count, zero track or overflow at 390x844, 960x432 and 1280x800, as #176 requires before approval.
- The #176 checklist (link the artifact, record approval) is not done: nothing was written to GitHub.

## Color update (2026-12-07)

Brand "Corte" (round 6, #375; decided by Claude, pending Ian's review) replaces the Answer sheet symbol and the earlier accent: accent `#1D56E8` / `#6E9BFF`, hover `#1747C2` / `#8AAEFF`, soft `#EBF1FF`. Neutrals, primary action, typography and result colors are unchanged.
