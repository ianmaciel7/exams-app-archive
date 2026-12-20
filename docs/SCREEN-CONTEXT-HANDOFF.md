# Screen-oriented context packs: handoff and acceptance

Status: proposal for the Exams Archive documentation, 2026-12-20. No application changes. This public document contains the retrieval contract, not internal app rules, decisions, backups, screenshots or private artifact links.

## Entry points

Use [Concept-organized knowledge](CONCEPT-KNOWLEDGE.md), `config/knowledge-concepts.json` and the existing context linker and authenticated recovery tools. A screen context pack is a bounded projection over those sources, not another index or a dump of private artifacts.

| Requested alias | Existing concept to reuse / mapping to review |
| --- | --- |
| `app-shell-sidebar`, sidebar, barra lateral principal | `ui.navigation.sidebar`; do not substitute a right panel |
| `workspace-tabs`, abas, pin tab | `ui.navigation.tabs`; distinguish pinned tabs from saved navigation items |
| `right-panel`, painel direito, side peek | `ui.navigation.side-panel`; distinguish content, inspector and navigation state |
| `question-screen`, tela de questão | Resolve under a verified question/assessment concept; do not infer a taxonomy ID from filenames |
| `object-page`, página de objeto | Resolve under a verified object/detail concept; distinguish an object from its collection views |

These mappings are candidates for the authenticated pack, not evidence that the current connector already returns it.

## Response contract

1. `rules`: ID, scope, source date/revision, state (current, frozen, proposal, conflicting, or superseded), and `superseded_by` when known. Latest explicit owner approval wins only for the same scope; a newer proposal, test or visual reference does not override it. An unresolved conflict retains both alternatives.
2. `attempts`: stable reference, coverage, what worked, what was rejected, and approval evidence for that exact revision if available. Equal bytes and independently approved experience are separate claims. A three-way artifact comparison requires exact digests from all three sides, recorded at the same checkpoint.
3. `visual_evidence`: surface, width, theme, state, date and provenance, linked to approval when it exists. A filename/index hit cannot stand in for viewed pixels. Measure user-visible states against the same platform; keep outside-product references distinct from approved app captures.
4. `references`: public official sources plus authorized private artifact references resolved by stable ID. Retrieval must omit private content, titles and URLs from public output; an inaccessible reference can be generically identified as restricted. Keep source revision, tabs or anchors where supported, permissions, and validation state.
5. `gaps`: what is missing, whether the failure occurred at search, exact ref/path resolution, blob recovery or visual review, and whether a later check is warranted. Tool success and artifact access are checked independently.

For an external spec, the private handoff may store an export manifest with artifact ID, tab, content revision, exported-at, digest and applicable scope. Make stale detection compare those fields; an index can say “export unavailable” rather than relying on a stale local filename. Do not put the export in this public repository.

## Acceptance before announcing discovery

- One bilingual query per screen returns rules, the most useful evidenced attempt and approved captures when they exist, or explicit missing fields. Verify sidebar vs right panel and pin tab vs saved items.
- A search for Material Design locates the corresponding authorized Design System reference if configured. In an anonymous/public response the private artifact reference must not be disclosed; link official public documentation instead.
- For QuestionCard, recover a README by exact source repository, commit and path; distinguish an index hit with no bytes from Git object retrieval and from a gateway-rate-limit response. Use the known authorized recovery path without retry loops. If not recoverable, keep the failure explicit.
- Preserve approval and scope classifications across refresh; a proposal must not turn current just because a new index or local export was built.
- Check qualification on a fresh client, records with a missing visual match, and a wrong/private source. Do not claim implementation until the exact connector can return the records and citations.

## Visual delivery acceptance

A component lookup should distinguish `embedded-image` (decoded renderable MCP image bytes), `authorized-link` (media link only), `metadata-only`, and `unavailable`. For an approved screenshot fixture, verify the receiving client actually displays the image in context alongside source revision, theme, dimensions and state. Search metadata, a URL, thumbnail search hit or text description is not visual delivery. Use the existing `component_screenshots` / `component_screenshot_image` server actions when exposed; do not add an unauthorized public image proxy. The currently advertised connector may have different capabilities; probe its tool inventory before promising pixels. The archive's public visual manifest can link to original Moodle and Anki examples without redistributing the screenshots or confusing them with approved app captures.
