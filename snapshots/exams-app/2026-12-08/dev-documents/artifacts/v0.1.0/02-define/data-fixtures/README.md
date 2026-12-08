# Read-only pilot data fixtures — v0.1.0

Issue #245 · Task ID m7ohkyrpv · Source-verified local fixture delivery. This is a preparation tool, not a visual importer, application dependency, database migration, production service or publication of examination content.

## Source contract

Consume accepted Foundation canonical SHA-256 inventory and the merged Define audit. The selected local documents are DATAPREV CNS003 Type 1 (70 questions, 5 options), definitive answer key page 12 (69 keys and question 58 annulled), and PPSA Desenvolvimento de Sistemas public matrix (60 questions, 4 options; 60 inline marks). The PPSA public matrix is not a candidate-specific answer key. All local sources are hash-checked before generation. No inferred keys, candidate records, taxonomy or official explanations.

The generator preserves source page references, ordered question/option IDs, extracted text candidates, source hashes, source-backed answer IDs and distinct evaluation status. Eight shared stimuli across both pilots have stable references. Original PDFs remain the authority for typography, images, tables, indentation, page transitions and all shared stimulus boundaries. Extracted PDF text may include running headers and misplaced source text; it is **not a faithful visual transcription**. Initial output is a private extraction candidate. The finalized bundle has separately reviewed sources, media and ordered content; public distribution is not authorized. Keep source pages available for visual review. Do not render an inline matrix mark before Answer; the generator separates this marker from candidate text. Unknown visual associations are not guessed.

## Schema v1 and identity

The bundle contains schema_version, dataset_kind, visual_status, sources, exams, stimuli, questions. Sources carry canonical path, hash, official entry URL, local path and rights status; exams carry stable IDs, source ID, role and expected item count; stimuli carry stable ID, source pages and ordered question numbers. Questions carry stable question ID, immutable content_revision, source ID/pages, candidate stem, stimulus references, single-choice interaction with separate stable ID/revision and option IDs/labels/text, evaluation with rule/status/key option/source/pages and key_revision. UUIDv5 uses a fixed project namespace and immutable selected exam variant, question number, primary interaction and source label. Do not reuse IDs for a genuinely different source item; a changed revision needs explicit reconciliation before use. Questions and attempts are separate; future attempts store question, interaction, option and key revisions, not mutable array indices. The finalized local bundle includes 21 source-derived media assets with hashes, stable IDs, page/crop references, Portuguese descriptions and ordered content blocks. Original source pages remain available for formatting evidence. No fixture can be treated as official solely because extraction succeeded.

Schema v1 is the only accepted production-of-fixtures format; no application runtime is implemented. Isolated synthetic schema v0 uses a legacy revision field, converted deterministically to content_revision. The explicit conversion rejects incompatible inputs and does not mutate originals or attempt identities. Additive fields require documented compatibility; rename requires deterministic conversion; incompatible changes require a new schema version, validation and explicit migration. Preserve unknown source data separately, fail rather than coerce unsupported interactions. No DB/seed infrastructure.

## Run locally

Requires Python, pypdf, pypdfium2 and Pillow for source inspection and local rendering. No application runtime dependency is introduced. From this directory:

```powershell
python -m unittest -v test_generate.py
python generate.py --source-root "C:\Users\ianma\Downloads\PPSA-2025-pacote-parcial\references-exams\exams" --out "$env:LOCALAPPDATA\ExamsApp\private-fixtures\pilot-v1.json"
```

The output must be outside the repository; the generator refuses overwrite. Use a new file for regeneration. No private question text, individual answer letters, local source paths or PDFs are committed. Synthetic tests are labeled synthetic and contain no exam content. Source rights remain unverified; personal local use only and no public distribution.

## Validation and remaining gate

Automated checks cover count/order, option labels, unique stable IDs, source references/pages, stimulus references, key integrity, unsupported schema/type, and isolated deterministic conversion preserving IDs. The private fixture generation verifies actual SHA-256 matches and 130 source question/answer structures. All 130 items were independently compared with a second PDF text engine, including 590 option labels/content and 130 answer-key statuses. All 38 exam pages and 21 media crops were visually inspected; 8 stimuli have verified source boundaries, and all media have reviewed source-derived placement and descriptions. The metadata-only source-verification.json records per-item results. Exact typography/layout and assistive-technology testing in the running prototype remain #164 acceptance gates; no runtime tests are claimed.

Related: [Define](../spec.md), [pilot audit](../pilot-structural-audit.json), #197, #160, #248, #164.


Generation and source verification: 130 questions, 590 alternatives, 8 shared stimuli, 21 source-derived images, 21 Portuguese descriptions, 728 ordered content targets and 13 synthetic tests. PPSA item 52 has four image alternatives recovered from page 16, with source-backed descriptions; no invented answer text. See generation-summary.json and source-verification.json.

## Reproduce the finalized local fixture

Use a fresh directory outside the repository. Generate the private source candidate first, then render the hash-verified PDF pages and attach the reviewed media. The local, manually authored description manifest is not versioned because it contains source-derived content. Use the reviewed manifest from the private fixture directory (or recreate and review it from the original sources). For example, from this directory:

```powershell
$private = "$env:LOCALAPPDATA\ExamsApp\private-fixtures"
python render_review_pages.py --bundle "$private\pilot-v1-source-verified.json" --out "$private\review-pages-new"
python attach_media.py --input "$private\pilot-v1-source-verified.json" --pages "$private\review-pages-new" --out "$private\pilot-v1-source-assets-new.json"
python finalize_review.py --source "$private\pilot-v1-source-assets-new.json" --descriptions "$private\media-descriptions-pt-br-v1.json" --out "$private\pilot-v1-final-new.json" --report source-verification.json
python verify_sources.py --bundle "$private\pilot-v1-final-new.json" --report "$private\independent-verification-new.json"
```

Current validated local bundle: `%LOCALAPPDATA%/ExamsApp/private-fixtures/pilot-v1-final-ordered.json`. Media paths are relative to its directory. The ordered blocks reference exact extracted source text line ranges and reviewed image IDs; they are not pre-rendered rich text. Do not display raw matrix PDFs to learners before Answer because the source contains answer labels. The renderer must preserve reading order and original semantics, and verify emphasis, code indentation, formula glyphs, and accessibility against the original sources. Source-derived descriptions are agent-authored, not official alt text; validate them with the rendered experience. Rights remain unverified; private personal use only. Git contains the generator, source references, tests and metadata, not the fixture question/answer text or cropped pixels.


## Migration evidence and supported versions

Source fixtures use schema v1. Only isolated synthetic legacy v0 is convertible, via the pure fixture_upgrade.py module; generate.py retains a compatibility entry point. Optional additive fields and opaque extensions are preserved. Unsupported versions, unknown executable interaction types, invalid source/key/media references and historical attempt revision mismatches are rejected without mutation. Conversion requires an inverse projection equal to the original fixture. v1 validation returns an independent copy; repeat and parallel calls converge without writing or reseeding. Historical attempts keep their IDs, source/content/interaction/key revisions, original option order, selected option, scoring rule and stored outcome. No production migration, persistent attempt implementation or regrading is introduced.

Run python -m unittest -v test_generate.py test_fixture_upgrade.py (32 tests). The synthetic example includes metadata-only media, source and historical attempt references. It does not simulate actual production storage or official question revisions. The independent real-source audit remains source-verification.json.
