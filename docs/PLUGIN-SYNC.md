# Exams Archive — GitHub as canonical source, four clients

**Canonical path:** `plugins/exams-archive-native/` (`main`).
**Consumers:** ChatGPT Personal Plugin Creator, Codex repository marketplace, Claude Code private Git marketplace, Google Antigravity local/Git installation.

## Update protocol

1. Each agent reads GitHub `main` and its own installed version before editing.
2. Propose changes to the canonical plugin folder using a branch/PR. CI checks manifests, skills, marketplaces, Python syntax and legacy FTS5 regression tests.
3. Merge only when checks pass. Plugins installed on machines require marketplace refresh or reinstall/update; git commits do not instantly update local plugin caches.
4. For ChatGPT personal plugin, publish an overlay ZIP through Plugin Creator with `expected_release_id`. Compare contents against GitHub file-by-file, then update `.sync-state.json` with the returned release ID. If publication fails, do not claim the clients are synchronized.
5. For ChatGPT → GitHub improvements, create a PR *first* from the plugin changes, to prevent two independent sources and version conflicts. Reconcile against `main` before publishing again.
6. Keep `plugins/exams-archive/` as a read-only legacy fallback until consumers are confirmed migrated; never alter backup bundles/releases or `archive-search-queries` during plugin synchronization.
7. Avoid force pushes, overwriting diverged files or publishing source/assets outside the private repo.

## Validation

CI only runs portable static and CLI regression tests. It does not verify runtime installation inside ChatGPT, Claude Code, Codex or Antigravity. Manual smoke tests:

```bash
codex plugin marketplace add ianmaciel7/exams-app-archive
codex plugin marketplace upgrade exams-archive-private
claude plugin marketplace add ianmaciel7/exams-app-archive
claude plugin install exams-archive-native@exams-archive-private
claude plugin validate ./plugins/exams-archive-native
agy plugin validate ./plugins/exams-archive-native
agy plugin install ./plugins/exams-archive-native
```

No authentication token should ever be embedded in a file or printed to logs. `gh auth login` is needed only for the local/private FTS5 release, not in ChatGPT.

**Known limitation:** ChatGPT Personal Plugin Creator cannot be assumed to receive a GitHub webhook or scheduled redeploy automatically. Github-managed plugin sync is available only in supported workspace configurations.

## Central recovery routing (December 2026)

The repository is the single canonical archive; the old Notes query queue is unavailable and must not be used. The packaged stdio MCP provides historical metadata and pinned December record recovery, including a bounded public-only HTTPS fallback when GitHub CLI authentication fails. The canonical checkout supplies broader graph, source-content, public research and component tools; these are distinct coverage layers, not one complete content index. Private search requires authorized access and a restored index. Never send private queries to public branches, Actions, Pages or releases. Preserve encrypted originals; no new public backup material is authorized by plugin synchronization.

Release 0.8.39 was integrated by PR #166. Installed local copies and ChatGPT account publication must be verified separately; never infer remote MCP registration from installed skills.

### Verified deployment on 2026-12-09

The 0.8.39 source at commit `2464ed37cf75efe77a5f79dd3aa7aeae12c9af40` was published to the private ChatGPT plugin using the CI-built artifact and verified after publication: 49 exact file hashes, three UTF-8 files equivalent after CRLF-to-LF normalization, zero missing or extra paths. Codex, Claude Code and Antigravity each matched all 52 canonical files byte-for-byte. The sync-state records the public-safe evidence. No private release ID, credentials or private queries are stored here. Local stdio smoke tests passed; a direct ChatGPT remote MCP connection is a separate, unverified deployment gate.
