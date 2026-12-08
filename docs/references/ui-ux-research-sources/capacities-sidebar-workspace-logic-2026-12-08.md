# Capacities 1.74.3 — semantic workspace and sidebar logic study

Date: 2026-12-08. Evidence: local installed Electron ASAR, SHA-256 5fbf1d0ab509263500b961a45093382c9f2c30ebb5b5f349a6080c0a7a558388; build suffix 34355. Read-only inspection of selected minified executable functions, reactive state, event bindings, and validation branches. This advances the prior lexical inventory; it is not a reconstruction of the source tree, a full semantic audit of all 513 JavaScript files, or a runtime interaction test. No original source text, personal content, assets, or secrets reproduced. Identifiers below are evidence locators, not implementation instructions.

## 1. Sidebar architecture and terminology

The desktop Sidebar is represented by SpaceOverview in SpaceLayout; SpaceHeader provides separate chrome. SyncStatus contains SpaceSection, SpaceSectionItem, WorkspaceSection, WorkspaceSectionItem, WorkspaceSectionMenu, ObjectsSection, ObjectsSectionItem, CollectionSectionItem, SpaceOverviewMobile, MobileSpaceSection/Item, MobileSpaceOverviewNavRow and MobileSpaceOverviewTopChrome. The filename SyncStatus is a bundle grouping, not proof that these are synchronization components. SpacesMenu emits selection, creation and blur events. A prior live Calendar capture confirms grouping: workspace identity, create/search, primary destinations, pinned objects, object types, utilities, help/resources and bottom account/settings/theme controls. Exact hierarchy is contextual to space, device, permission and features.

## 2. Visibility and adaptive state

- storing34355: the desktop overview open state is derived from a per-space optional closed preference; absent means open, explicit true means closed. Toggle writes the opposite state for the active eligible space. This is a preference model, not a global Boolean shared across spaces.
- Phone path: open-state derives from the active dashboard section being overview. Toggle changes between overview and calendar routes. Separate mobile section/item expansion maps exist in the preferences schema. Do not model this as the desktop Sidebar simply becoming a narrower rail.
- A separate mobile shell renders its own mode controls with selected-tab semantics, top chrome and mobile nav rows. The source has distinct phone/tablet checks; do not infer a universal CSS breakpoint.
- SpaceLayout shows separate overview-toggle controls conditional on open state, icon plus tooltip and shortcut reference, width/opacity transitions and pointer-event gating when hidden. The code references a global sidebar shortcut; actual bound keys and hover/peek behavior of the left Sidebar remain unverified. A tab/entity hover preview is not a Sidebar peek.

## 3. Sidebar sizing and lifecycle

- Preference schema accepts rem values for overview width. Default 18rem; desktop/tablet resize handler clamps to 14–24rem, double-click resets to 14rem. At 16 CSS px/rem these are 288, 224–384 and 224 px respectively; actual root font and computed bounds are unmeasured.
- Desktop uses mouse-down/movement and cleanup at mouse-up, pointer-up or window blur; tablet handle uses pointer capture and pointer move/up/cancel, plus double-click reset. Cancel/blur paths end resizing; restoration to the starting width is not demonstrated by these handlers.
- Desktop grip is thin, hover-revealed, with active-state feedback and a 500ms opacity transition declaration; separate tablet hit area and grip. This is static style evidence, not measured timing or target size.
- Right supporting panel width is separate, percentage preference default/reset 45%, clamped by inspected drag handler to 10–90%. Other layout constraints may apply. Calendar sidebar has a separate default 26rem; property sidebars have per-context width defaults of 19rem. Do not transfer these numerical choices into Exams App automatically.

## 4. Section state, pinning, permissions and ordering

- Workspace sections store references (IDs) rather than copy objects. The store exposes pinned IDs, resolved components, unresolved IDs, section state, computed label/icon, eligibility, toggle, removal and replacement operations. Sidebar pin, dashboard/type pin, tab pin and entity peek are distinct concepts.
- Eligibility rejects failed objects, types lacking pin capability and templates; editing permissions gate relevant drop/actions. Pin toggles membership of the selected section; removing a reference does not delete the underlying object.
- Manual vs alphabetical ordering: alphabetical path resolves names using locale-aware numeric/case-insensitive comparison. Sorted sections suppress normal reordering/acceptance in inspected guards; phone reorder has a separate explicit mode. Exams App #182 currently proposes switching to manual on drag; this is a deliberate difference to validate, not a requirement to change.
- Cross-section drag checks target identity, permission, eligibility and existing membership. Workspace section accepts eligible entities, data-view entries, sidepanel entries and tabs as external drop sources. Existing workspace-section origin is ignored by the external-drop path to avoid double handling; allowed external IDs append to existing order.
- A selection picker excludes IDs already pinned and unsupported structure IDs. Update path deduplicates incoming IDs and keeps unresolved/error references while rebuilding the order; this avoids discarding missing references during a reorder. Non-manual view resolves/sorts eligible items with separate handling for unresolved items.
- Menus distinguish single pinned section (pin/unpin) from multiple sections (section submenu / remove from originating section). Templates and unsupported types affect visibility. The display layer checks active location, item expansion and section edit mode. Navigation changes or closing overview exits phone reorder mode.
- Section expansion state spans distinct workspace sections, object section and basic structure/database groups; phone has device-specific maps. Do not infer actual storage sync protocol from the reactive schema.

## 5. Navigation and tab identity

- Calendar/task Sidebar bindings: ordinary click requests ordinary navigation, Shift-click explicitly requests sidepanel, Ctrl/Meta-click requests new tab. Calendar double click passes a distinct force/reset flag; its exact downstream behavior is not established. These bindings are proven for the inspected destinations, not every Sidebar row.
- Navigation target distinguishes entity ID vs dashboard section/subsection; history entry has ID, target, page/peek presentation, nested peek IDs, view, scroll and opened time. Tab has separate stable ID, dates, entry list/cursor, pinned/persistent flags and per-tab sidepanel state.
- Normal history can push; breadcrumb origin requests replacement; repeated equivalent target/presentation/data-view merges context into current entry; replace truncates forward history, reset replaces the stack. Cursor clamped and invalid entries removed on parse. A history trimming function retains latest 20 when exceeding 30 entries. This is a code-level policy, not a performance recommendation.
- A different page target with active pinned tab and multi-tab support is detected for separate navigation, except reset. Closing pinned tab is blocked with feedback. Tab component supports secondary pin action always visible when pinned; generic hover preview defaults to 200ms and is disabled during drag, active tab or explicit opt-out. Double-click close is configurable; do not apply to all tabs without checking callers.

## 6. Supporting panes and toolbar adaptation

- Active tab owns supporting-panel entries, hidden state and layout; panel visibility toggle does not inherently delete its entries. When an entry is removed and the operation indicates panel closure, entries may clear and panel hide. Existing/new entry activation and contextual commands branch by entry type.
- Sidepanel entry types include graph, related content, calendar, search/explore, AI and local queries; panel content can use multiple stacked areas. Right panel is therefore not always a second generic document tab strip.
- A drag-reveal reducer opens a hidden eligible sidepanel when dragged item reaches its reveal zone; leaving the panel during that transient reveal hides it again, and end clears temporary reveal state. Source uses a geometry threshold/guard. Exact physical activation region requires runtime confirmation. This is distinct from ordinary hover peek.
- Panel chrome has roles for panel/window/editor/preview/media, plus registered actions/slots. Responsive composable measures left/center/right top and bottom slots, excludes floating overlays from normal geometry, checks crowding and collisions, uses priority sorting, compaction, hiding, collapse to tabs/menu and progressive overflow stages.
- Uses ResizeObserver + MutationObserver, 16ms scheduling followed by animation frame, cleanup on disposal. Stage transitions use default 24px hysteresis before restoring prior density; another helper detects rapid oscillation and chooses a preferred outcome. This is a confirmed anti-jitter design mechanism, not a universal numeric design rule.

## 7. Other subsystems and limits

Previous installed-build inventory maps editor/media, graph/calendar, query, AI, offline/sync, import/export, settings and mobile. The present semantic pass concentrates on navigation/workspace functions across SpaceLayout, SpaceLayoutMobile, SyncStatus, storing, tweetEntity, usePanelChromeResponsive, usePanelChrome, SpacesMenu and useNavigation. The latter is a small re-export related to navigating away from deleted entities, not the complete routing implementation. Further semantic review of document editing, PDF, graph, AI, synchronization, backend and native mobile is not claimed.

## 8. Implications for Exams App (proposed tests, no scope change)

- #179: verify per-space preferred vs effective visibility, resize reset policy, cancel/blur distinction and separately sized supporting panes; do not import 14–24rem or 10–90% as approved dimensions.
- #180: compare typed target, per-tab history, repeated destination merge, pinned-tab navigation, modifier route and bounded-history behavior; retain existing project identity policies.
- #181: test hysteresis/anti-jitter at width boundary, measuring actual available chrome and excluding floating menus; preserve active tab/focus.
- #182: validate pin eligibility, duplicate and unresolved reference handling, section-specific removal, permission-aware drop, manual/sorted rules and explicit phone reorder. Keep existing manual-on-drag requirement unless owner approves a change.
- #183: distinguish workspace data references, per-space UI preferences, device-specific ephemeral UI, per-tab navigation and contextual panel state; do not adopt Capacities persistence infrastructure.
- #184: separately validate desktop/tablet/phone; record actual interaction traces for toggle, resize, drag reveal, pin, reorder, modifiers and hover. No numeric duration or visual parity claim without matching runtime evidence.
- Current v0.1.0 remains a focused read-only learning prototype. Advanced workspace behavior belongs to the later milestones; use this report as evidence, not a new release specification.
