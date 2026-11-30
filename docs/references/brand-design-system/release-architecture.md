# Reusable brand and design systems versus release artifacts

Research date: 2026-11-30. Public research; architectural proposals are not approved product decisions.

## Evidence

- IBM distinguishes its Brand Center and Design Language from Carbon, its downstream digital system: https://www.ibm.com/design/language/help/faq/ and https://www.carbondesignsystem.com/building-blocks/foundations/content
- Carbon maintains a separate release lifecycle for reusable packages: https://github.com/carbon-design-system/carbon/blob/main/docs/release.md and https://github.com/carbon-design-system/carbon/blob/main/docs/release-schedule.md (also retrieved via Context7 `/carbon-design-system/carbon`).
- Kolibri documents pinning product release branches to tagged system versions: https://design-system.learningequality.org/release-process/
- Brad Frost discusses library-wide versus independent component versioning and trade-offs: https://bradfrost.com/blog/post/design-system-versioning-single-library-or-individual-components/
- Open Artifact supports brand books and reusable tokens/assets in `design-system`; `design` installs a copy which can be explicitly synchronized: https://openartifact.net/docs/types/design-system/ and https://openartifact.net/docs/skills/design/

## Proposed architecture for a small initial product

Keep canonical brand and product design systems in shared project directories within the same repository and Git lifecycle. Keep release-specific wireframes, mockups, tests and decision records inside releases. Pin accepted source revisions (commit SHA or immutable tag) and document installed artifact snapshots and deliberate upgrades. Start with one combined design-system if two distinct canonical systems would duplicate tokens; separate brand book and UI system when ownership or lifecycle demands it. Exploration and strategy can be grouped as product-wide work or scoped to the initial release. Do not infer that any external system mandates a particular directory layout or separate repository. No additional publishing pipeline or independent package releases are necessary for an initial product.

## Retrieval limitations

Context7 did not identify the correct Open Artifact library; official Open Artifact website used instead. Claude Gateway contained no imported project snapshots and did not provide independent model inference. Not yet integrated into the public research index.
