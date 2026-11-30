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
