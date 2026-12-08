# 13 Release — Learning Workspace v0.1.0

The first cumulative Learning Workspace prototype was published as a GitHub prerelease on 2026-12-07. It was delivered as a native Open Artifact Page for personal use. [GitHub prerelease](https://github.com/ianmaciel7/exams-app/releases/tag/v0.1.0) · [Milestone #1](https://github.com/ianmaciel7/exams-app/milestone/1)

| Release evidence | Reference |
| --- | --- |
| Tag | `v0.1.0` |
| Tagged commit | [`02d2b340cb4f8db6e0657fb32c621ff44a8e0a16`](https://github.com/ianmaciel7/exams-app/commit/02d2b340cb4f8db6e0657fb32c621ff44a8e0a16) |
| Prototype at the tag | [Interactive Prototype](https://github.com/ianmaciel7/exams-app/tree/v0.1.0/artifacts/v0.1.0/11-interactive-prototype) |
| Validation at the tag | [Historical validation record](https://github.com/ianmaciel7/exams-app/blob/v0.1.0/artifacts/v0.1.0/12-validation.md) |
| Owner approval | [PR #274](https://github.com/ianmaciel7/exams-app/pull/274) records the owner's 2026-12-07 approval to close Milestone #1 with the listed prototype limitations. |

## What shipped

- A collapsible sidebar for selecting pre-registered exams and a continuous question list showing exam metadata, question text, alternatives and supporting material.
- Single-choice selection, reversible alternative elimination, immediate correction and feedback, expandable explanations when available, and retry per question.
- Bounded pagination that preserves session state across exam and page changes, resize, and light or dark theme selection.

The prerelease shipped without a backend, authentication, or production infrastructure. Its tracked data is synthetic. Real exam PDFs and derived fixtures stay private and local.

## Accepted limitations

Physical touch hardware, real screen readers, Firefox and Safari, and item-by-item visual comparison of all 130 real PDF questions were deferred at release. The tagged record documents what was verified when v0.1.0 shipped. Later remediation is recorded in [Validation](../12-validation/README.md).

Release tracking is recorded in [#169](https://github.com/ianmaciel7/exams-app/issues/169) and [#165](https://github.com/ianmaciel7/exams-app/issues/165).
