# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

The primary user is the owner, studying for Brazilian public-service exams. Personal use is the confirmed scope; other audiences are not approved.

## Product Purpose

Study complete, source-faithful questions without repeatedly switching between exam PDFs and answer keys. A question has its own stable identity and provenance; the workspace preserves context during reading, answering and navigation.

## Operating Context

Native Open Artifact Pages, desktop and mobile web; repository mirrors support review and reproducibility. UI copy remains Portuguese (Brazil); project-authored documentation and issues are English. Local authorized exam data is read-only. Distributable previews must use explicitly synthetic data unless redistribution rights are verified.

## Capabilities and Constraints

- The current release is v0.1.0 Learning Workspace, milestone #1. Its approved functional contract is [Define #158](artifacts/v0.1.0/02-define/spec.md), FR-01 through FR-15 and BR-01 through BR-09.
- Select a preloaded exam, read full questions in source order, select and reversibly eliminate alternatives, explicitly submit, see verified correction/key or honest ungraded status, retry and navigate two complete questions per page. Preserve per-exam page, scroll and per-question session state.
- Sidebar starts open; dock where space allows and use an overlay on narrow viewports. Closed track is absent, no icon rail. Only explicit dismissal changes preference. Breadcrumb is contextual, not invented navigation.
- No production framework, backend, database, auth, payment, CRUD/import UI, search, filters, mock exams, timer, scores, SRS, notes, collections, tabs, inspector or AI in v0.1.0. Later milestones own those features. Do not infer production readiness.
- Source identity, question revision and key revision are distinct. Never fabricate classification, official counts, keys or commentary; retain source formatting and media. Do not reveal correctness on selection.

## Brand Commitments

Exams is the product name. The owner requested Grok Bot-inspired neutral surfaces, expressive but purposeful icon motion and a clean, precise study interface; use the design references without copying proprietary assets. Final logo, palette, type and design-stage approval remain gated by #308, #300 and #309. Do not reinterpret reference aesthetics as approved tokens.

## Evidence on Hand

- [Approved functional baseline](artifacts/v0.1.0/02-define/spec.md), with local pilot source audit and constraints.
- DATAPREV 2026 CNS003 Type 1 (70 items) and PPSA 2025 Desenvolvimento de Sistemas public matrix (60 items); actual availability and key status come from the verified fixture, not hardcoded counts. #276 owns verified runtime data.
- [Current design token source](artifacts/v0.1.0/08-design-system/project/tokens.json); [native Page mirror](artifacts/v0.1.0/11-interactive-prototype/); #312 owns mirror synchronization.
- [Shared research](artifacts/1-research/): external and historical evidence, not requirements.

## Product Principles

- Reading and learning before chrome or decoration.
- Source fidelity and honest uncertainty before attractive placeholders.
- Explicit, reversible actions and uninterrupted study context.
- Reuse cumulative approved contracts; evolve only the current milestone.
- Review evidence and owner approval separately from implementation.

## Accessibility & Inclusion

Applicable WCAG 2.2 AA checks (NFR-03), semantic keyboard and touch controls, visible focus, meaningful non-color feedback, responsive reflow, reduced motion and accessible recovery. No conformance claim without evidence.
