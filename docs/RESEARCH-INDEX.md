# Unified public research index

This explicit, offline FTS5 projection indexes the general and workspace pattern catalogs, official source registers, the new visual library and Grok Bot media manifest. Source IDs resolve against the corresponding catalog. Each result contains its catalog path, SHA-256, original record and links. No private sources or bundles are read. Records are namespaced; a repeated pattern from separate sources is not silently merged.

```bash
python scripts/research_index.py --coverage
python scripts/research_index.py 'side panel' --kind pattern
python scripts/research_index.py 'vídeo' --kind visual
python scripts/research_index.py 'shared layout' --db .cache/public-research.sqlite
```

Rebuilds from source on every invocation; persisted databases are derived and should stay out of Git. Lexical search with limited PT/EN alias expansion is not semantic/vector search. No claim of historical context-pack or multi-agent runtime integration; those remain tracked in #45, #64, #65 and #70. Tests exercise ingestion, source resolution and queries. This is a first public research projection, not a replacement for the authenticated historical index.

## Incremental reconciliation, filters and provenance

```bash
python scripts/research_index.py --audit
python scripts/research_index.py --graph
python scripts/research_index.py sortable --product dnd-kit --availability archived-blob-verified
```

A persisted database now reconciles added, changed and removed records. The public CLI filters by product, source URL, availability, confidence and date range before ranking/limit. The optional local MCP adapter exposes research_search and research_audit. The graph contains only explicit catalog-to-source URL citations; it does not imply equivalence, historical decisions, verified links or actual UI behavior. Audit counts distinguish modality, declared availability and unknown product, with query hit counts rather than invented recall. These are partial deliveries for #64, #65, #67, #72, #74 and #75; no private corpus is ingested and no agent runtime is asserted.

## ClickUp product research

The explicitly approved ClickUp pattern projection links the shared source register and retains original batch pointers, review status and proposed QA. It is a set of product-specific observations rather than a universal pattern taxonomy or verified live UI.

```bash
python scripts/research_index.py sidebar --product ClickUp --kind pattern
python scripts/research_index.py "filter draft" --product ClickUp --kind pattern
python scripts/research_index.py ClickUp --product ClickUp --kind source
```

## MCP and skills reference — ClickUp / Linear (2026-12-26)

Sanitized connector discovery and official documentation; [reference](references/ui-ux-research-sources/clickup-linear-mcp-skills-2026-12-26.md). Not a live UI or mutation test.

```bash
python scripts/research_index.py "skills lifecycle" --product ClickUp --kind pattern
python scripts/research_index.py "entity-filtering guide" --product Linear --kind pattern
```

## Complete ClickUp / Linear catalogue and documentary visuals (2026-12-26)

[Reference](references/ui-ux-research-sources/clickup-linear-catalog-visuals-2026-12-26.md) combines connector discovery and static publisher media. Retrieval of metadata is not proof of live behavior; images are link-only.

```bash
python scripts/research_index.py "Unified API operators" --product ClickUp --kind pattern
python scripts/research_index.py "Advanced filter example" --product Linear --kind visual
```

## Open Artifact research index (2026-12-26)

[One line per subject](references/open-artifact-research-index-2026-12-26.md) for the notes collected for the Open Artifact project: agent tools and parity (Figma MCP tool by tool, CLI/MCP/skills/API), tasks, projects and agents at work. Prose notes only; they add no records to the FTS5 projection.

## Claude, ClickUp and Linear public references (2026-12-30)

[Comparative note](references/ui-ux-research-sources/claude-clickup-linear-public-references-2026-12-30.md) and 14 registered link-only source records use the existing FTS5 source projection. Examples: `Open Claude UI`, `Open ClickUp`, `Itsaplan`, `FlowSpace`, `Linear Sync Engine`. These retrieve sources, not runtime validation or proprietary code.

## Agent work and quota observability (2026-12-30)

[Source catalog](references/ui-ux-research-sources/agent-work-reference-catalog-2026-12-30.md) adds 32 link-only FTS5 records; examples: `QualityLayer`, `Software Factory`, `QuotaGem`, `ClaudeBar`. Documentary evidence only, not operational setup or runtime validation.

## Complementary research coverage (2026-12-30)

[Remaining reference gaps](references/ui-ux-research-sources/open-artifact-remaining-reference-gaps-2026-12-30.md): 27 distinct candidate records. Examples: `Plane`, `AFFiNE`, `Penpot`, `Univer`, `Langfuse`, `Ragas`, `MCP Inspector`. Documentary references, not verified product behavior.

## AI design studios (2026-12-30)

[Public design workflow references](references/ui-ux-research-sources/ai-design-studio-public-references-2026-12-30.md) add eight distinct source records. Examples: `Ghost Studio`, `Design Jarvis`, `Design Studio`, `Superdesign`. Documentary only; no runtime claims.

## Figma-related public editor references (2026-12-30)

[Figma-related editor reference note](references/ui-ux-research-sources/figma-public-editor-references-2026-12-30.md) includes 15 distinct link-only records: `OpenPencil`, `Grida`, `Made by Evan`, `FigPro`, `Canvo`. Documentary only, not runtime or internal protocol reproduction.
