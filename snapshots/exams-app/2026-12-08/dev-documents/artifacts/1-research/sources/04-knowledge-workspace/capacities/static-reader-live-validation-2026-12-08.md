# Capacities Static Reader — installed-build validation and supplemental learning research

2026-12-08. Exams App dev baseline 65700ec5ae714cb0c747fd2119c87ad1aa40997b. Static analysis only; no UI input, domain mutations, application code execution, private workspace data or network traffic. Independent research, not official Capacities documentation or approved product scope.

## Reader deployment and verification

Private Capacities Static Reader plugin 0.1.1: https://chatgpt.com/plugins/plugins_6b183327a68c8191bbe70b199b37a823. Installed the published package files under the authorized Windows user's LocalAppData/CapacitiesStaticReader/0.1.1. Node 22.19.0. Preserved the 0.1.0 directory. The initial 0.1.0 Windows test found a file-URL pathname portability defect (6/7 pass); 0.1.1 uses platform-safe fileURLToPath, fixes literal match counter object handling and adds installed-build smoke test. Linux synthetic 7/7 and Windows synthetic 7/7 pass. Actual package smoke verifies all four stdio tools (fingerprint, inventory, search, inspect), matching SHA and rejecting traversal. No native ChatGPT remote MCP connection has been established; authorized remote executor calls the local CLI/MCP. Direct remote registration needs a supported authorized connection and user confirmation. No listening port or public endpoint opened.

Installed Capacities package version 1.74.3, main electron-dist/electron/electron.js, ASAR 110040253 bytes, 1031 entries, SHA-256 5fbf1d0ab509263500b961a45093382c9f2c30ebb5b5f349a6080c0a7a558388. Live smoke found SpaceLayout34355.js at character offset 156067, entry SHA-256 e8800757a17efb36c5dc9e606855421fd26c9286f297450be476453a629b4498. Each lexical topic search scanned 558 eligible renderer text entries, skipped zero in dist/; this is not semantic review of 558 files. Focus terms matched 22 files, calendar/task 44, notification 65, status 5 (counts overlap, translation bundles included). Use exact offsets and hash, not filename alone.

## Original rubric and supplemental research

Original research checklist stays 55/60 documented (91.7%), 5 outstanding (8.3%). New topics extend prior scope; they do not close runtime gates or inflate that percentage. The six bounded static answers below are additional comparative evidence for earlier learning milestones, not proof of exam-specific scoring, study algorithms, or a new overall app coverage percentage.

### S01 — Focus-mode presentation state
Source: dist/storing34355.js, SHA-256 0f5823b13077d180d2652a8143cbcd3625e7d564513b42412b7a8e0421c85045, offsets 1757524/1757661 (entry/exit controller); SpaceLayout34355.js offset 70601 (island component).
Separate presentation states idle, entering, active and leaving; transition-generation identity and timer cleanup prevent stale delayed transition completion from overwriting a reversal. Reduced-motion condition bypasses delayed transitions. Enter/leave/completion have distinct optional synthesized sound cues. UI adapts hover-dependent controls for devices without hover; completion has a polite live status. Static controller delays 680ms entry, 960ms exit are not measured durations or approved tokens. Focus mode availability is gated by context and platform in command handler; do not infer all call sites.

### S02 — Deadline-based timer
Source: same store hash, offsets 212491/212619, 1757524.
Timer initialization records duration, remaining time and absolute deadline. Each tick recomputes remaining as nonnegative difference from current time, rather than subtracting an interval. Running controller refreshes every 200ms; visibility return recalculates; reaching zero changes state to completed and stops interval. Completion cue is triggered on running→completed; leaving focus clears timer. Presets 5/15/20/25/45/60 minutes, short test preset gated by development; fallback duration 20 minutes in inspected start controller. Presentation recognizes paused state, but actual pause/resume command semantics and persistence after process restart were not established in this pass.
For Assessment, separate authoritative session time from display update, use fixture/fake-clock tests for hidden tabs, delayed ticks, expiry and cleanup, and decide pause/reload/clock-change/final submission policy in Define. Do not adopt focus-mode cancellation or durations for an exam by default.

### S03 — Recurrence and calendar date resolution
Source: same store hash, offsets 1083206/1084214/1084668.
Distinguishes day versus time resolution, timezone conversion, due-date rule versus completion-relative schedule. Next due-date occurrence uses recurrence rule, original start, end date, exception remapping and already-logged occurrence set. Bounded iteration and invalid rules return no next occurrence rather than loop indefinitely. Date editing preserves existing recurrence/reminder context in relevant paths and can preserve time-of-day/duration when changing dates. This is task recurrence, not spaced repetition; timezone/DST runtime behavior not verified. Project-owned SRS scheduling and review algorithm still require independent evidence and approval.

### S04 — Occurrence ledger and catch-up
Source: same store hash, offset 1091722.
Occurrence actions distinguish complete, skip and excuse; records store scheduled date (with resolution), action date and typed action/status. Catch-up can target one or a bounded set through now/before today. Iteration guards prevent non-advancing dates and limit expansion. Next occurrence computed separately from ledger. Project analogy: immutable review-attempt identity, planned versus actual date, explicit reschedule/skip and duplicate protection. Do not conflate a missed review with an incorrect answer or silently alter learning history.

### S05 — Derived streaks
Source: same store hash, offsets 1093646/1093717.
Calculates current/best streak, total completions, skipped and missed from schedule/occurrence logs grouped by day with timezone-aware date keys. Completed advances streak; excused does not break it in inspected branch; skipped or missed due event resets it. Future/not-yet-due entries not counted missed. This is a task streak policy, not an approved Exams App definition. Test day boundary, absence of history, duplicate same-day events, skip/excuse semantics, denominator and accessible alternative. Preserve real exam metrics and provenance independently; no implementation added.

### S06 — Notifications and permission lifecycle
Source: dist/notification-devices34355.js SHA 904b7c20820b300e7b4487705fb1c63665f2cd291ec8a9006419661e81195d74 offsets 3898/4234; notifications-stack34355.js SHA 9a278c9bf29fa99c318a866f490d6a20ff94286d4753eca38cccdb24169aba38 offsets 2677/4778; notification-push34355.js SHA 8c3da223dca6462b4ca2c0101193cf53f5047f43413d0b8d94d83a0cbd55b3a4 offsets 1113/1266.
Permission adapter separates platform capability, check/request and opening settings; uses cache plus shared in-flight query and refresh on visibility return. Stack merges by notification ID and distinguishes unread/read/archived with separate timestamps; navigates using space/entity/block/property context if resolvable. Pending notification click waits for app readiness, attempts refresh once, then opens resolvable payload or drops. Local state updates and async reconciliation do not establish backend guarantees. In Exams App, this informs future optional reminder UI only; no push integration, OS permission requests or real notifications added to approved local prototype.

## Crosswalk and limits

#201 Daily Practice — focus/session state and occurrence identity, not new feature scope.
#204 Assessment — timer correctness and separation of clock/presentation.
#206 Agendado — date/occurrence, duplicate and catch-up test analogies; SRS algorithm remains independent.
#208 Learning Analytics — derived metrics from ledger; task streak policy not adopted.
#183 App Shell — distinguish transient timer/presentation from persisted UI and capability/error states; no sync or notification service.
#184 Validation — rapid reversal, reduced motion, completion feedback as candidate checks only if an approved focus/timer surface exists.

Still pending: original five composite runtime/project decision gates; native remote MCP connection; additional source-led investigation of daily-note/task dashboard construction, exact reminder occurrence recomputation, pause/resume/restart policy and broader sync conflict/recovery. No issue state, product scope or owner approval changed. No third-party code copied to either repo.
