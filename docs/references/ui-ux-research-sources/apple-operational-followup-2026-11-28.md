# Apple operational quality — follow-up source and evidence audit (2026-11-28)

## Source provenance and coverage

[Revision and entrypoint inventory](apple-operational-source-pins-2026-11-28.json) records the 2026-11-28 reported commits for 20 public repositories and 355 skill entrypoints across four large collections. The 2026-11-28 report records inspection of 61 selected entrypoint bodies at their pinned revisions (including overlaps with the previous audit); remaining 294 entries were inventoried, not all read or evaluated. This is not an exhaustive review of nested documents or the entire Apple ecosystem.

Transferable refinements, already covered or cross-linked in the operational skills:

- Separate genuine platform facts from aesthetic preferences; Prisma intentionally disables opinionated design skills by default. Avoid importing native-only sizing and styling.
- Preserve state ownership and stable identity; route focus, performance, accessibility, visual design and architecture to distinct contracts. Swift Library demonstrates narrow task triggers and explicit non-goals.
- Inspect public API slices with a bounded context and completeness note; do not confuse API introspection with runtime proof. Prefer canonical token sources over hand-editing generated artifacts.
- Distinguish pixel/frame evidence from instrumented motion timing (MotionEyes); use real captures plus trace assertions when timing matters. Do not infer transitions from one image.
- Capture minimal, authorized scope; do not log secure fields, UI text, private pixels, or prompts; teardown observers, timers and streams. Preserve source/build/artifact provenance.
- Prefer measured React rendering changes, stable keys, scoped updates and list virtualization only when workload evidence justifies them. Do not mandate memoization or native framework architecture for web.

## Isolated browser acceptance demonstration

The historical 2026-11-28 report describes a deliberately minimal standalone HTML fixture (not Exams App, not a production design). It reports four Playwright assertions with Chromium 144.0.7559.96 at 1100, 700 and 390 CSS pixels of width, height 700. The report states that the markup was loaded in an isolated browser fixture. No external requests, actual backend, or user records.

| Scenario | Result |
|---|---|
| Narrow-wide resize: selected radio, focus and no horizontal page overflow | Pass |
| Overflow action menu: Escape closes and restores focus | Pass |
| Mobile navigation disclosure: open, keyboard focus, Escape and return focus | Pass |
| Simulated connection failure and retry: preserve selection, report success only after mock acknowledgement | Pass |

The historical report records desktop/mobile screenshots and a final ARIA snapshot: checked radio B, status Answer B saved, accessible button and Inspector names. Source and capture SHA-256:

- workspace-fixture.html: 15cae8353d080aa66dd386f7daabbca912bc427863d2b37e660d2df3dc82283e
- fixture-desktop.png: 6df6dc2a9a02be61c89c6c21c77bade4728dadb6b59eb8ab31721260a7174b08
- fixture-mobile.png: bbd6ef9104b3aa10e96a64b75358a4960ce91229aa5b5e39078ed87e123fa75a

The fixture and capture hashes above are historical reported evidence, not independently revalidated on 2026-12-30. No screenshot bytes or private workspace artifacts are included. A minimal disclosure is not a full modal drawer or a production UI. No independent usability test, full WCAG compliance, gesture testing, real server-side idempotency, native-client smoke test, model routing evaluation or token savings is asserted. Those require separate executable fixtures and access to actual clients. Static routing tests in tests/test_apple_operational_routing.py verify links, not LLM selection.

## CI and merge

The prior PR reported benchmark and vocabulary changes. The current documentation-only reconciliation intentionally excludes those changes, validators, manifests and synchronization state; it adds only the public catalog registration and focused tests. Historical results do not replace checks on this revision. No active Exams App code was modified.
