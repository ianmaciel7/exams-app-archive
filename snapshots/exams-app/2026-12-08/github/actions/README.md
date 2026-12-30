# Supplementary restoration inventory — 2026-12-08

This supplements (does not replace) the December 8 restoration release and snapshot.

- [workflow-runs.json](workflow-runs.json): all 347 runs returned by the source Actions API, with run IDs, status, conclusions, dates and original head SHAs. No log bodies or signed URLs are published.
- The owner-only [private recovery repository](https://github.com/ianmaciel7/exams-foundation-private-backup/tree/main/recovery/exams-app/2026-12-08/actions) contains the first six recovered job logs and a batch manifest. The lines matching credential patterns were redacted. Remaining job logs are not yet verified or archived.
- [Restoration release](https://github.com/ianmaciel7/exams-app-archive/releases/tag/exams-app-2026-12-08-restoration): sanitized Git bundle and supplementary metadata/artifact ZIP. Its published verification is not an independent validation performed by this supplement.

## Remaining gaps

- GitHub Projects V2 boards, field values, and board history (no authorized Projects V2 read API in this session).
- Remaining workflow job logs, all rerun attempts, inaccessible or expired artifacts, attachments and external linked bytes.
- Independently download, verify checksums and restore the Git bundle; compare source refs using its commit/ref mapping.
- Index the new snapshot and restoration bundle in archive search and test retrieval of issues, PRs, milestones, and source paths.
- Untracked and local-only files are outside the remote inventory. Restricted files must remain in the private recovery repository.

Do not delete the source repository or claim full restoration readiness based on this inventory.
