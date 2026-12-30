# Capacities semantic gap audit — follow-up 5

2026-12-08. Installed build 1.74.3 / 34355; baseline Exams App dev a71014bfd102b0422c476ca09031f1a0efd93e4f. Read-only analysis of selected renderer and state controllers, using prior worker studies. No proprietary source or personal data reproduced, no runtime interaction verification. The original 60-question rubric is retained.

## Coverage and disposition
Prior 47 D / 6 C / 7 R. Five questions now have sufficient bounded semantic evidence (D). One candidate, durable graph camera restoration, is transferred to R: investigated but not established, requires runtime or other evidence. New total 52 D / 0 remaining uninvestigated C / 8 R = 86.7% documented, 13.3% outstanding. This measures the analyst-defined checklist, not exhaustive coverage or project implementation. Negative or partial evidence is expressly distinguished from a confirmed feature.

| Milestone | New D | R | D/total |
|---|---|---|---:|
| v0.2.0 Discovery | C07 | R08 | 7/8 |
| v3.0.0 Object-Based Workspace | C17 | R19,R20 | 18/20 |
| v3.1.0 Connected Knowledge | none | R08,C05 (reclassified) | 6/8 |
| v3.2.0 Reading & Research | none | R08 | 7/8 |
| v3.3.0 Knowledge Workspace | C01,C02,C04 | R08 | 7/8 |
| v5.0.0 AI-Native Workspace | none | R08 | 7/8 |

## v3.0.0 Workspace — C17
Locators: storing34355 space-open/startup destination resolution, AppSettingsMainPanel34355 space settings, SpacesMenu and SyncStatus (earlier passes).
- Space switcher uses stable space ID; known personal spaces are checked before navigation. Startup policy prefers a configured readable space, otherwise last opened readable space, otherwise first readable space. Per-space destination preferences support calendar, today, specific object and last opened page. Today opens calendar then navigates to today. Specific object is rejected if a resolved object is deleted or failed; unresolved object can still be routed for later resolution. Fallback chooses active tab or first tab, then current/history target, then dashboard default (overview on phone, calendar elsewhere).
- Opening updates route and then active/last-opened space preference. The general space settings name input updates the existing space object's title field, separately from its stable ID. Creation uses its own validation and initial setup flow; prior report covers visible-subset reorder and phone/tablet picker differences. Exact rename persistence acknowledgement, async race handling and full restoration fidelity remain runtime questions, not implied by title binding.
- Project test candidates: rename without replacing identity, switch A/B/A with distinct active destinations, invalid preferred target fallback, startup with unreadable space, phone versus desktop dashboard. Do not add space management to v0.1.0.

## v0.2.0 Discovery — C07
Locators: storing34355 command-palette and search composition, CommandPalette34355, worker-query-catalog.
- No input + no filters + no paste mode (and not external Readwise mode) gives recent suggestions; clearing nonempty query triggers refresh. Search loading is distinct from displayed suggestions/results. Empty state appears only when no results, not loading, not paste mode, and not external mode, after a 300ms delayed gate. Empty copy differs for recent, typed-query, and generic cases.
- Prior pass established independent result channels, query reset and stale-response protection. FTS catalog catches exceptions and returns an empty result list; frontend channel catches log failures and mark queried strings. Thus a global search failure is not uniformly distinguished from genuine no matches in inspected paths. External Readwise mode explicitly has separate error/loading/no-content messaging.
- This gap is answered with a confirmed limitation, not a claim that all error states are correctly surfaced. Exams App should distinguish loading, no matches, failed request and retry, without copying the reference limitation.

## v3.1.0 Graph — C05 reclassified
Locators: GraphView34355 renderer camera/teardown/cache and storing34355 graph customization preference schema.
- Camera translation and scale are mutable renderer-instance fields. Pan/pinch/zoom set them and mark user adjustment; fit-to-bounds is suppressed after manual adjustment in relevant resize paths. Renderer is destroyed on teardown.
- Stored per-space graph customization includes include/exclude type IDs and visibility toggles (completed tasks, dates, large nodes, indirect links, tag networks). The inspected schema does not include camera translation/scale.
- In-memory graph cache stores nodes/edges with finite coordinates for eligible large graphs, keyed by space and customization, expiring after two minutes. It does not contain camera translation or scale. Export viewport produces an image, not durable camera state.
- No durable camera read/write path was established. Absence in these inspected paths does not prove absence from all modules. To resolve, run close/reopen, space switch, reload and restart cases with zoom/pan offsets, or locate additional authoritative code. Keep project-owned viewport restoration behavior independent. Do not present this as a confirmed feature.

## v3.3.0 Knowledge — C01, C02, C04
Locators: storing34355 block selection/mutation controller; QueryDataView34355 cross-block selection and RenderBlockDragAndDrop; dState34355; earlier EditorPanel inspection.
- C01: block identity is scoped by owning entity ID + block ID, with editing-context ID separating rendered appearances, including embedded entities. Tree flattening follows block properties, records entity/context, and visits nested embeds. Insert resolves collection and index, generates a new block, then updates selection. Delete resolves actual parent collection and index, handles grid-column removal/collapse, preserves a valid empty document by inserting text block when required, treats table cell clearing differently from deletion, and removes relationship references via separate operations. Group/ungroup moves selected existing blocks into/out of container without relying on display row indices; move takes ordered selection and snapshots dependencies, removes from old collection and inserts into target, invokes undo on failure in inspected path, then restores selection. This is not full transactionality or every block-type invariant.
- C02: cross-block selection records scope and flattened range with start/end offsets. Entering cross-block selection clears single-text/block selection; collapsing switches to scoped text cursor or block selection. Selection walks subtree boundaries so selecting a parent does not duplicate descendants. Copy builds a range-specific block set; deletion captures undo snapshot, deletes fully covered middle subtrees, edits boundaries, updates removed links, restores caret and focuses matching editable context with bounded frame retries. Permission/editability and device checks gate paths. No claim of universal cross-document or IME correctness.
- C04: drag state is distinct from selection and drop target; start creates move intent, tracks block identity; shared cleanup clears dragged/hover target state and re-enables selection. Targets have above/below/indent/side/inside semantics, with permission and selected-block/self-target guards; inside linked object requires editable target with blocks support. Drop routes single block versus ordered multi-selection to mutation controller. Invalid target ends drag without move; desktop dragend invokes cleanup; touch/pointer paths are separate, and selected blocks must be editable and not table cells/shape hosts for inspected multi-drag path. Move failure path can invoke undo. This answers bounded drop/cancel design, not every touch interruption, Escape, or lost-capture case; those require runtime verification.
- Project acceptance: stable block and editing context, no duplicate descendant moves, protected/invalid target no mutation, clear feedback and cleanup after cancellation, preserve undo and caret, no data loss when crossing documents or nested containers. Keep scope in knowledge milestone.

## Eight outstanding questions
1. Discovery: exam-specific taxonomy/selection rules (project decision).
2. Workspace: actual left Sidebar hover/peek and transition behavior.
3. Workspace: measured motion/focus/keyboard/touch geometry.
4. Graph: representative performance/accessibility.
5. Graph: durable camera restoration (reclassified from C05).
6. Reading: PDF fidelity, annotation alignment and accessibility on representative documents.
7. Knowledge: project templates/board scope and runtime editing/accessibility.
8. AI: simulated AI contract and runtime acceptance.

All six previously remaining code candidates were investigated; five documented, one unverified and reclassified. Further semantic research may expand this rubric; Agentic Workspace remains separate. No issue closed, approved scope or production implementation changed.
