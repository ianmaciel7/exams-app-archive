---
name: mcp-first
description: Mandatory first routing step for historical Exams Archive searches, including CI/CD, Firebase, workflows, source, commits, components, screenshots and graph. Prefer real connected MCP tools; explicitly report local-only or unavailable transports.
---

# Exams Archive — MCP first

## Required routing

1. Discover the actual callable tools in the current client. For historical metadata prefer `archive_search`, `archive_stats`, `archive_images` from `exams-archive-history`. For the canonical archive checkout, `search`, `stats`, `images`, `graph`, `context` and reviewed component/research tools may be available from `exams-archive`. Use only advertised schemas, not invented names.
2. When a connected MCP tool covers the request, call it directly before GitHub, shell, SQLite or CLI. Reuse returned repository, SHA and path; prefer narrow queries, `repo`, `kind`, and 10–20 results. For old CI/CD and Firebase, query independently for `firebase deploy`, `app hosting`, `workflow`, and `ci` in relevant historical repositories. Exact paths or source bytes require a separate supported retrieval step.
3. If the current client has no direct MCP binding, but an authorized local executor is available, use a real stdio MCP client (`initialize`, `tools/list`, `tools/call`) to invoke the local server. Do not silently replace the MCP call with direct SQL. State explicitly that this is an MCP call through the executor rather than a native browser tool. If the server is unavailable or returns an error, report the blocker before falling back to read-only GitHub/CLI; never claim MCP success based on CLI output alone.
4. Verify `ok`, result ID, index snapshot identifier, checksum, and coverage on the packaged history server. Its `sha256-sqlite` fingerprint identifies the actual local SQLite snapshot, not the release's compressed checksum or a proof that every historical source blob was recovered. Cite repository, exact SHA, path and coverage; distinguish metadata, recovered bytes and actual execution evidence. The canonical server has its own result contract: check the real response and never fabricate missing fields.
5. **Mandatory visual route:** for any UI/UX comparison, fidelity, visual reference, component/interaction audit or reconstruction, load `../visual-comparison-gate/SKILL.md` and `../ui-fidelity/SKILL.md`. Discover image retrieval capabilities, actually recover and view original pixels and the target render; collect all relevant accessible evidence. Metadata-only success does not satisfy the visual gate. Follow authorized fallbacks when a tool cannot return pixels; mark material blockers explicitly. Do not treat a schematic, image list, or document as a completed visual comparison.

## Private server and registration

The package includes `scripts/archive_history_mcp.py` (three historical metadata tools and two December snapshot retrieval tools) and a stdio smoke test. It reuses `scripts/archive_query.py` and the existing user-owned index; it does not create a second index or accept arbitrary SQL, file paths, shell commands or write operations. Use the isolated v1 Python SDK via `uv run --no-project --with 'mcp>=1.9,<2' --with 'Pillow>=12,<14' python scripts/test_archive_history_mcp.py`. MCP 2.x is incompatible with the old FastMCP import. No global SDK downgrade is required. Index location may be configured locally by the owner with `EXAMS_ARCHIVE_INDEX`; never accept it as a tool argument. `references/mcp.local.example.json` is a configuration template, not an automatically installed binding. For full canonical capabilities, use `scripts/archive_mcp.py` from a reviewed archive checkout and the documented dependencies.

For browser ChatGPT, use the official Secure MCP Tunnel with the stdio server, configured in the owner's authorized environment, then add a custom MCP server in ChatGPT Plugins and verify discovery in a new chat. The plugin's existing skills-only installation is not itself a remote MCP connection. Do not invent a tunnel ID, registered App ID or public URL. Only bind an actual registered MCP connection after authorization and discovery. Preserve existing app bindings and private sharing; do not make the archive or index public. An approved desktop-only package is a distinct deployment path, not a workaround for browser access.

Official references: https://developers.openai.com/plugins/deploy/connect-chatgpt ; https://developers.openai.com/api/docs/guides/secure-mcp-tunnels ; https://developers.openai.com/plugins/build/plugins .


## December 2026 recovery route (0.8.38)
The legacy FTS5 index is not proof of December coverage. Prefer real MCP archive_recent_status and archive_recent_record for December issues, PRs, timeline events, workflow inventory, local ref/commit inventory, Project 6 and issue fields. Use a record number and next_offset to page text. ZIP members are checked against the release asset SHA-256. For exact Git blobs use the original Git bundle plus the incremental bundle, checking prerequisite objects and commit/path. Fall back to connected GitHub reads of the same fixed sources if MCP is not registered. Distinguish missing CI logs, local ignored files, external attachments and metadata from recovered bytes. Do not publish credentials or private queries.

## CLI fallback (0.8.43)
Load `../archive-cli/SKILL.md` for the unified CLI when requested explicitly or when the relevant MCP is unavailable. In particular `recent status` and `recent record` reuse the same December recovery implementation. Public research and concept commands reuse canonical core modules. Do not label CLI or connected GitHub results as native MCP responses.
