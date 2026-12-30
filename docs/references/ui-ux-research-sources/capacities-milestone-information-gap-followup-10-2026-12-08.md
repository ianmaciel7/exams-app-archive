# Capacities code study — interaction infrastructure and sidebar invariants (follow-up 10)

2026-12-08. Installed build 1.74.3 / 34355; remote Exams App dev baseline d129a7f595ede284cdc69003bfc1e991703fb6a2. This pass deliberately uses static analysis only, without interacting with the Capacities UI or accessing workspace content. Locators identify distributed modules; no proprietary implementation text, user data, or assets reproduced. Local Exams App checkout was already dirty (scripts/README.md and two untracked artifact-map scripts); preserve those changes and do not merge into that checkout.

## Rubric status

Original bounded checklist remains 55/60 (91.7%), five items outstanding (8.3%). Additional findings below expand the evidence, not the denominator. No runtime validation, feature implementation or owner approval claimed.

## 1. Edge scrolling during drag

Locator: dragEdgeScroll34355.js.
- Resolve the visible portion of the scroll container against the viewport; reject empty geometry or pointer outside effective bounds. Boundary extension near the viewport edge accounts for a small tolerance (8 CSS px in this helper).
- Default edge zone 56 CSS px, capped at one third of the visible axis length. Suppress activation if effective zone is below 8px. Direction is top/bottom, intensity grows toward the edge; pointer outside the actual container can still activate when inside its extended valid boundary.
- Scroll host selection prefers a scrollable page-content element; otherwise evaluates overflow-y descendants with meaningful additional scroll extent and chooses a large eligible host, falling back to the passed element. This helper calculates direction and ratio, not a guaranteed scroll speed or animation loop.
- Project tests: nested scroll hosts, clipped panel, short height, pointer out of bounds, drag cancellation, resize while dragging; choose project thresholds independently.

## 2. Temporary sidepanel reveal

Locator: SpaceLayout34355.js, reveal geometry predicate and reducer, global dragover/dragend listeners.
- Desktop reveal region is within the final 8 CSS px of window width and below the first 80 CSS px of vertical position. Guard conditions exclude mobile and require an eligible hidden panel and accepted drop type. Different checks exist for tabs, sidepanel entries and entities.
- Temporary reveal becomes active on valid movement into the zone; movement left of the panel hides it again. End inside the panel clears temporary marker without forcing hide; ending left hides it. End with zero coordinate pair is treated specially, avoiding a false left-of-panel conclusion. Existing open panel is not handled as a newly revealed one.
- This is drag-triggered reveal, not ordinary pointer hover. No claim about physical hit target or exact runtime ergonomics. Project tests should distinguish user-opened from transient-opened, invalid payload, aborted drag, drop inside/outside, and ensure no unintended preference mutation.

## 3. Sidebar section invariants

Locators: SyncStatus34355.js WorkspaceSectionMenu and storing34355.js workspace store.
- New section initialization uses a generated key on the ordinary creation path, initializes empty reference IDs, visible state, name and icon, then normalizes workspace order. Store guards on a fully loaded root space. The creation helper assigns the section contents, so callers must not mistake it for a safe metadata-only rename operation on an existing key.
- Deletion operates on the workspace section record, not entity records. Last-section guard is checked before confirmation and checked again in confirmation callback; store also checks deletion eligibility and normalizes order. Existing references in other sections and underlying entities must be distinguished from section membership.
- Menu choices include manual/alphabetical order, eligible add-existing and explicit reorder entry, with device-dependent visibility. Project tests: stale confirmation, last-section rejection, deletion without object loss, stable IDs, no accidental membership reset on rename, and order normalization after create/delete.

## 4. Shortcut, long-press and IME arbitration

Locators: shortcuts34355.js, imeEnter34355.js.
- Generic key listener matches key string/list/predicate and can suppress repeats when requested. Modifier tracking resets on window blur/focus; do not generalize repeat deduplication to every caller.
- Generic long-press helper records pointer origin/time and has default 500ms delay and 10px movement threshold, configurable per call. Movement beyond threshold clears pending timer. Pointerup/leave clears state, optional callback receives elapsed time, distance and whether long press fired. Listener disposal is exposed; explicit pointercancel/lost-capture handling is not shown in that particular helper. Do not infer those cases are supported or that sidebar rows use these exact defaults without tracing call sites.
- IME helper recognizes composing Enter, keyCode 229/Process and a 100ms post-composition guard. It tracks whether Enter was consumed during composition, intercepts keydown/keypress in capture phase, and has a beforeinput predicate for paragraph/line-break events. Native composition must not submit chat, confirm an answer or trigger a destructive shortcut. This is static evidence, not actual language-device testing.
- Project tests: repeat key, blur with held modifiers, IME confirmation vs intentional Enter, long press versus scroll/drag, cancellation and non-pointer alternative. Preserve native text selection and keyboard navigation.

## 5. Contextual menu routing and accessible controls

Locators: useContextMenu34355.js, menuDefinitions34355.js, Interactable34355.js, PanelChromeButton34355.js.
- Shared context menu listener attaches/detaches with lifecycle, finds nearest eligible context from annotated elements, differentiates entity, embedded entity and block, checks ignore/override markers and skips modified context-menu events. Native editing context can bypass custom routing. Entity capability and loaded parent gate menu; block context selects block and clears conflicting selection state. Menu closes on tablet drag start. Replacing current menu occurs after clearing old context and a render scheduling step.
- Menu definitions associate command labels, icons and shortcut identifiers; availability can be determined by callers. Shared visual interactable renders focusable divs in some variants with configurable tabindex; chrome button delegates visual/tooltip props. The inspected modules do not establish a native button/accessible-name/keyboard contract for every use. Attributes can be inherited elsewhere; no universal accessibility verdict. This corroborates need to test actual rendered controls rather than tooltip existence.
- Project tests: nested entity/block context, native text context, keyboard context menu, touch alternative, menu focus restoration, Escape, meaningful names and roles, disabled semantics, no hover-only essential actions.

## 6. Sync, offline and background activity presentation

Locators: storing34355.js sync-state composition, SyncStatus34355.js, OfflineBanner34355.js.
- Summary status prioritizes explicit sync state, then change-history/content/media error paths, then loading states, then export activity. Separate indicators track pending objects to sync/store, pending files, upload progress, export progress and storage-full state. Sync status UI uses interactive tooltip/details and optional action; offline banner states feature unavailable offline.
- Critical sync alarm can display a blocking recovery dialog with steps and guarded reload/reboot action. This is UI recovery presentation, not evidence of distributed consistency, safe replay, durable server persistence or production-ready conflict resolution.
- For current Exams App prototype use only relevant local fixture/loading/error states; no actual sync infrastructure, authentication or cloud service added. Future approved persistence contract can distinguish saving, pending, saved, error, offline, conflict and recovery, with authoritative completion.

## Issue crosswalk

#179: drag geometry and temporary reveal, cancellation boundaries.
#182: section create/delete/order invariants and context menus.
#183: separate persistent preferences, transient reveal/drag/menu state and background activity; no new infrastructure.
#184: keyboard/IME/accessibility and gesture acceptance; source evidence is not runtime certification.
#219: nested scroll, editing context menu and selection/IME arbitration.
#235: IME Enter guard and intentional send, avoid accidental actions.

Additional questions are evidence supplements, not approved requirements. Do not copy source, import exact numeric values as design tokens, modify release scope, or close issues. Five original outstanding items remain as described in follow-up 9.
