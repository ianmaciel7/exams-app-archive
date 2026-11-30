# UX documentation and release-based design history

Research date: 2026-11-30. Public research, not approved product architecture. Publisher previews and public chapters were consulted, not full paywalled books.

## Sources and implications

- Dan Brown, Communicating Design (2nd ed.), publisher overview and chapter 8: https://www.oreilly.com/library/view/communicating-design-developing/9780131385399/ and https://www.oreilly.com/library/view/communicating-design-developing/9780131385399/ch08.html — deliverables capture decisions and facilitate communication; maintain them in context of the design process.
- Alla Kholmatova, Design Systems: https://www.smashingmagazine.com/design-systems-book/ — patterns and shared practices evolve with the product.
- Brad Frost, Atomic Design, chapters 1 and 5: https://atomicdesign.bradfrost.com/chapter-1/ and https://atomicdesign.bradfrost.com/chapter-5/ — brand and UI guidance complement each other; the system is maintained continuously; communicate changes and keep documentation useful.
- Design Systems Handbook: https://designbetter.com/books/design-systems-handbook — reusable systems, governance, maintenance and documentation.
- Alina Wheeler, Designing Brand Identity, sixth edition: https://www.wiley.com/en-us/shop/graphic-design/designing-brand-identity-a-comprehensive-guide-to-the-world-of-brands-and-branding-6th-edition-p-9781119984818 — research, strategy, execution and governance.
- Richard Caddick and Steve Cable, Communicating the User Experience: https://www.wiley.com/en-it/shop/general-end-user-computing/communicating-the-user-experience-a-practical-guide-for-creating-useful-ux-documentation-p-9781119972044 — useful documentation communicates the intended experience and implementation.
- Leah Buley and Joe Natoli, The User Experience Team of One, second edition: https://rosenfeldmedia.com/books/the-user-experience-team-of-one-second-edition/ — practical methods proportionate to small teams.
- UK Department for Education, documenting design iterations: https://dfedigital.blog.gov.uk/2024/09/11/mastering-design-iterations-the-power-of-documentation/ — screenshots, assumptions, research insights, changes and rationale across iterations.

## Proposed model for historical release preservation

Keep an editable current release and immutable completed snapshots, all under the release-oriented documentation tree if historical completeness is the priority. A release manifest records parent release, exact Git revision/tag, artifact paths/types, approval and validation status, and inherited/changed artifacts; avoid separate competing editable global copies. The current release is the canonical working source, with a project-level pointer/index rather than a second system. Use Git history and immutable tags for intermediate revisions, with decision logs for why alternatives were accepted/rejected and evidence linked to exact revisions. Preserve reproducible assets and rendering/runtime versions; use content-addressed references or deduplication for large unchanged files. Keep research distinct from approved specifications. Maintain research, brand, UX and UI workstreams with iterative dependencies, not a rigid waterfall. Record actual testing and pending gaps; do not fabricate approval. No cited book mandates this filesystem arrangement; it is a synthesis based on the historical preservation goal.

Index integration pending. No private content included.
