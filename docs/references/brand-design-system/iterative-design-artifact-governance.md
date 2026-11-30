# Iterative UX artifact and motion governance

Research date: 2026-11-30. Public source synthesis; proposed project conventions are not universal standards.

- Design Council: https://www.designcouncil.org.uk/resources/framework-for-innovation — divergence and convergence; numbering is navigation, not a waterfall.
- GOV.UK: https://www.gov.uk/service-manual/design/making-prototypes — prototypes and user research throughout delivery, including beta/live.
- DfE: https://dfedigital.blog.gov.uk/2024/09/11/mastering-design-iterations-the-power-of-documentation/ — preserve iteration screenshots, rationale and findings.
- Dan Brown, Communicating Design: https://www.oreilly.com/library/view/communicating-design-developing/9780131385399/ — useful communication deliverables.
- Brad Frost, Atomic Design: https://atomicdesign.bradfrost.com/chapter-5/ — living pattern library and maintenance.
- Wheeler and Meyerson, Designing Brand Identity 6e: https://www.wiley.com/en-us/designing-brand-identity-a-comprehensive-guide-to-the-world-of-brands-and-branding-6th-edition-p-9781119984818 — research, strategy, design, governance.
- Tidwell et al., Designing Interfaces 3e: https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/ — interaction patterns and mobile constraints.
- Erika Hall, Just Enough Research: https://abookapart.com/products/just-enough-research.html — proportionate research.
- Apple HIG motion: https://developer.apple.com/design/human-interface-guidelines/motion — purposeful motion and platform accessibility guidance, not web conformance.
- WCAG 2.2: https://www.w3.org/TR/WCAG22/ and https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions — SC 2.3.3 is AAA; reduced motion is a useful additional product requirement, not an AA mandate. Test applicable AA criteria independently.
- Open Artifact: https://openartifact.net/docs/artifact-types/ and https://openartifact.net/docs/types/motion/ and https://openartifact.net/docs/types/design-system/ — design-system supports brand book and component previews, motion is time-based film, not functional interaction validation. Verify pinned runtime support. Installed design-system copies may become stale: https://openartifact.net/docs/skills/design/.

## Synthesis

Separate normative standards from vendor guidance and local conventions. Keep design artifacts scoped by release when historical preservation is the goal. Research references can be shared with immutable Git references. Document approvals, state coverage and rationale with owning artifacts. Keep content design, accessibility, responsive design and QA transversal; use live component previews rather than a redundant playground when sufficient. Distinguish motion tokens, temporal specimens and interactive interruption/reversal tests. Test prototypes early; do not require all fidelity levels for all future changes. Separate structural, visual, functional, accessibility and user-validation evidence. Keep snapshot manifests and changes reproducible; do not claim user tests without participants. Avoid duplicate editable copies and drift; use bounded review passes. No claim that the cited sources mandate a directory layout. Publisher previews and public chapters, not full paywalled books. Index integration pending.

## Follow-up: native artifact selection and stage responsibility (2026-11-30)

- https://openartifact.net/types/ and https://openartifact.net/docs/types/page/ explicitly distinguish editable visual canvases from free custom interactive tools; use `design` for visual work and clickable prototypes and `page` only for custom behavior not served by another type. A dedicated Pages collection is a local organizational convention, not a standard UX stage.
- https://openartifact.net/docs/types/whiteboard/ reserves whiteboard for spatial exploration and diagrams, not pixel-exact screens; https://openartifact.net/docs/types/design/ supports detailed artboards. Preserve previously accepted native boards rather than forcing format migration.
- https://openartifact.net/docs/types/sheets/ supports editable tabular inventories and state matrices; https://openartifact.net/docs/types/data/ supports derived visual analysis; reports should not invent observed metrics.
- https://www.nngroup.com/articles/ux-deliverables-glossary/ distinguishes deliverables by purpose; https://www.oreilly.com/library/view/communicating-design-developing/9780131385399/ covers deliverables and maintenance strategies independent of methodology.
- https://www.smashingmagazine.com/design-systems-book/ describes interface inventories and evolving shared patterns; https://atomicdesign.bradfrost.com/chapter-4/ supports integrating component work with product design rather than waiting until wireframes end. https://atomicdesign.bradfrost.com/chapter-2/ clarifies that component hierarchy is not a linear process.
- https://www.designtokens.org/technical-reports/ provides community-group interchange reports, not mandatory Open Artifact storage schema. Use an explicit conversion when interchanging tokens.

Proposed convention: classify stage, purpose, canonical source, dependencies, output and acceptance evidence independently. Use all native types where they genuinely fit, not as a quota. Markdown is a concise Git-readable index/rationale or generated projection, not a second editable specification. Distinguish archived reference revision and artifact revision; the current release manifest must not attempt to contain its own final Git commit hash (self-reference). Use the final tag or external release record instead. Record missing evidence, deferred states and unresolved decisions; approval and structural validity are separate. Prototype and test iteratively. No exact numbered filesystem hierarchy is mandated by any source.
