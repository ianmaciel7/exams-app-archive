# Capacities benchmark — measured desktop motion and adaptive shell (follow-up 9)

2026-12-08. Installed Capacities 1.74.3 / 34355, Windows desktop. Exams App dev baseline 3bebba539750d545f622c07d9286d4a2ff0d7446. Local read-only inspection and non-destructive UI navigation, resize and focus. Previous handoff verified 14/14 issue markers. No domain object edited/created/deleted; no private captures committed.

## Original research rubric

55/60 = 91.7% remains documented; 5/60 = 8.3% remains outstanding. Workspace R20 has materially stronger partial evidence but combines motion, keyboard/focus, assistive technology, physical touch, reduced motion and integrated shell validation. Do not mark it complete. App Shell 19/20; discovery 8/8 (Define draft pending review); graph, reading, knowledge and AI each 7/8. Later release implementations still absent in inspected checkout. Prior executed v0.1.0 checks are 28/28 state and 80/80 synthetic-browser checks, not later release validation.

## Runtime desktop motion

Calendar route, dark theme, captured window 1936×1048 physical pixels. Initial main content left fill x=296; closed x=17. In-memory Win32 PrintWindow sampling at y=700, identify sustained matching fill color, recording start/end of each capture interval from click dispatch. No per-frame instrumentation, no computed CSS capture. First attempted low-level keyboard event injection did not trigger the shortcut: all samples remained x=296; excluded from successful timing measurements. Previous SendKeys shortcut test remains valid. Then two successful pointer close/open cycles were run.

| Trial | Direction | First capture interval showing final coordinate (ms from click dispatch) | Final coordinate |
|---|---|---:|---:|
| 1 | Close | 369–397 | 17 |
| 1 | Open | 341–370 | 296 |
| 2 | Close | 339–371 | 17 |
| 2 | Open | 355–385 | 296 |

Representative intermediate trial 1 close: capture intervals 16–53:296, 74–108:285, 121–152:234, 167–191:135, 213–241:72, 260–290:38, 308–345:21, 369–397:17. Trial 1 open: 8–37:17, 62–94:27, 109–136:113, 155–185:178, 201–228:241, 247–277:275, 294–323:291, 341–370:296. Other trials show intermediate movement and repeated stable final samples. First settled observation occurs within about 340–400ms after click; this includes input handling, sampling overhead and capture uncertainty. It is NOT measured CSS transition duration/easing, FPS or input latency. Source declaration of 300ms for certain controls and right pane is distinct. Original open state and cursor restored.

## Desktop adaptive geometry

Preserved original window placement; restored from maximized, resized to each requested physical window width at 800px height and captured after 650ms. All requested sizes achieved.

| Window | Left sidebar | Calendar supporting pane | Main toolbar / content |
|---|---|---|---|
| 1280×800 | Docked, visible | Visible | Date mode compacted to dropdown; sidebar scroll region and bottom controls visible |
| 1024×800 | Docked, visible | Not visible | Date modes shown as segmented controls again, because main content gained width |
| 800×800 | Docked, visible | Not visible | Date mode compacted; heading metadata wraps |
| 640×800 | Docked, visible | Not visible | Heading wraps; right-side toolbar/tab content appears clipped or truncated, a visible limitation to investigate |

Main surface began approximately x=295 in these screenshots. These are sampled window sizes, not exact breakpoint values, CSS viewport widths or continuous-resize validation. Right supporting pane visibility can change separately from user-preferred left sidebar. Toolbar density is nonmonotonic with whole-window size due to pane removal: compare actual available main width at 1280 versus 1024. No conclusion about phone/tablet drawer, actual touch or keyboard accessibility from desktop resize. Original window placement restored (showCmd=3, maximized).

## Accessibility probe

Native Windows UI Automation returned 208 descendant nodes at 640×800 (10 panes, 5 buttons, 1 document, 129 groups, 62 text nodes, 1 hyperlink). A later probe at restored window found 365 descendants, 68 keyboard-focusable. This supersedes the earlier limited 13-node snapshot only for these sessions, not every app state. Focus began in a document, Tab twice and Shift+Tab twice moved among focusable groups within the Capacities process. Several groups returned an empty accessible Name; others had names withheld in the log for privacy. The reverse sequence ended on a group, not the initial Document; exact focus restoration and logical item order not established. No screen reader, focus-visible contrast, complete keyboard workflow, physical touch or reduced-motion setting test executed. UIA tree names/roles alone do not certify WCAG or prove a specific accessibility defect.

## Project application and acceptance

- #179/#181: independently calculate left preference/effective state, supporting pane availability and toolbar density from actual pane width, not global window label. Test thresholds both ways and verify toolbar can expand after adjacent panel hides.
- #182: desktop benchmark keeps left pane docked down to sampled 640px; project-specific dock/drawer policy remains authoritative. Do not reproduce central clipping or adopt inferred breakpoint.
- #184: measure end-to-end and CSS motion separately; test actual frame timing, interrupted/reversed transition, reduced motion, focus order/restoration, non-hover alternative, physical touch and assistive technology. Include narrow-wide-narrow with preserved IDs, selection and panel preferences; reject inaccessible essential controls or clipping. UIA evidence is partial, not an accessibility pass.
- Graph representative 30/300/1000-node performance, PDF fidelity, knowledge template/board and AI contract/acceptance remain blocked on representative fixtures, target implementations and/or owner review as described in follow-ups 7–8. No new graph, PDF, editor or AI runtime claims. No scope change or issue closure.
