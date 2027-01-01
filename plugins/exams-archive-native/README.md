# Exams Archive — pacote único multiagente (v0.8.44)

Fonte canônica do plugin privado para **ChatGPT, Codex, Claude Code e Antigravity**: `plugins/exams-archive-native/` na branch `main` deste repositório. Nenhum backup histórico é publicado no pacote.

## Conteúdo
- `skills/archive-cli`: roteamento CLI, fallback independente do PC e carregamento seletivo de skills.
- `skills/mcp-first`: roteamento obrigatório para ferramentas MCP reais, fallback explícito e verificação de proveniência.
- `scripts/archive_history_mcp.py`: servidor stdio histórico read-only empacotado, com `archive_search`, `archive_stats`, `archive_images`, `archive_recent_status` e `archive_recent_record`.
- `skills/archive-research`: GitHub conectado e localização de histórico.
- `skills/archive-search` + `scripts/archive_query.py`: FTS5 autenticado no ambiente local (Python stdlib e `gh`).
- `skills/ui-fidelity`: recuperação de protótipos, capturas e componentes originais.
- `skills/visual-comparison-gate`: gate obrigatório de inspeção de pixels originais e do alvo em toda comparação visual.
- `skills/ui-motion`: transições e microinterações com evidência por SHA.
- `skills/sync-bridge`: fluxo GitHub → publicação de releases, com divergência explícita.

## Instalação
- **Codex**: `codex plugin marketplace add ianmaciel7/exams-app-archive`, depois instalar `exams-archive-native` no marketplace privado.
- **Claude Code**: `claude plugin marketplace add ianmaciel7/exams-app-archive` e `claude plugin install exams-archive-native@exams-archive-private`.
- **Antigravity**: após clone do repositório canônico, `agy plugin validate plugins/exams-archive-native` e `agy plugin install ./plugins/exams-archive-native`. Para distribuição direta por URL, verificar suporte da versão do cliente a subdiretórios de repositório.
- **ChatGPT pessoal**: release privada atualizada via Plugin Creator com arquivos da fonte canônica; sync automática GitHub → publicação depende de workspace elegível e **não está habilitada** pela existência deste repositório. Para ferramentas MCP no navegador, conecte o servidor privado via Secure MCP Tunnel e registre-o em ChatGPT Plugins; a instalação das skills não cria uma conexão MCP remota.

O script `archive_query.py` preserva compatibilidade com o legado e acrescenta rotas de conteúdo e vetores; para pesquisa local execute `python scripts/archive_query.py sync` dentro da pasta do plugin e então prefira o MCP real. O exemplo `references/mcp.local.example.json` deve ser adaptado pelo cliente stdio; não instala o servidor automaticamente. Smoke test: `uv run --no-project --with 'mcp>=1.9,<2' python scripts/test_archive_history_mcp.py`. O SDK v2 não suporta o import FastMCP legado. Consulte `skills/mcp-first/SKILL.md` para detalhes.

O plugin histórico em `plugins/exams-archive/` foi preservado para recuperação/rollback, mas saiu do marketplace ativo. Ele não é removido automaticamente. Veja `docs/PLUGIN-SYNC.md`.

## Segurança
O repositório foi tornado público em 24/11/2026. Verifique a visibilidade antes de usar Actions; nunca escrever consultas, resultados, índices, bundles, tokens ou imagens privadas em branches/Pages públicas. Toda alteração no pacote entra por GitHub, com CI e review; publicação ChatGPT é uma etapa explícita, não webhook.

## Componentes e capturas (0.7.0)
A skill `component-explorer` orienta árvore de arquivos, grafo, Pages, `llms.txt`, renderização React revisada, captura Playwright e catálogo SQLite. Leia `docs/COMPONENT-EXPLORER.md` no repositório para a CLI `components` e o MCP stdio canônico. Os comandos novos precisam do checkout canônico e dependências; não são ferramentas MCP remotas instaladas automaticamente no ChatGPT.

## Sincronização de conhecimento UI/UX

- `skills/sync-ux-knowledge`: comando explícito "mande tudo memoria,plugin,github"; consolida uma única delta e sincroniza Especialista em UI/UX, arquivo GitHub, referência privada da Biblioteca e memória do ChatGPT quando suportada. Verifica os quatro destinos de forma independente; não promete gravação automática na memória.


## December 2026 recovery route (0.8.39)
The legacy FTS5 index is not proof of December coverage. Prefer real MCP archive_recent_status and archive_recent_record for December issues, PRs, timeline events, workflow inventory, local ref/commit inventory, Project 6 and issue fields. Use a record number and next_offset to page text. If the GitHub CLI cannot read the archived public records, the packaged fixed-commit manifest permits a bounded HTTPS fallback for public December sources only. ZIP assets must match both the manifest size and SHA-256 before extraction. Private or authenticated archives still require authorized access. For exact Git blobs use the original Git bundle plus the incremental bundle, checking prerequisite objects and commit/path. Fall back to connected GitHub reads of the same fixed sources if MCP is not registered. Distinguish missing CI logs, local ignored files, external attachments and metadata from recovered bytes. Do not publish credentials or private queries.


## Historical retrieval 0.8.41

The read-only MCP exposes metadata, context, typed graph, exact Git tree/text,
snapshot recovery, lexical content search, structural AST and local dense vectors.
Attempt 01 is a checksum-verified recovered snapshot, not complete Git history.
All query tools use existing owner-side indexes; no legacy source is executed.
The CLI supports `archive_query.py content search QUERY --repo REPO` and
`archive_query.py vectors search QUERY --repo REPO --hybrid`.
Dense search requires a completed local sidecar and cached pinned multilingual
model. Install sentence-transformers 5.7.0 in an isolated runtime, build with
`archive_query.py vectors ingest --download-model`, then search offline.
The historical SQLite remains authoritative for provenance and stays read-only.
Embeddings, lexical expansion, graph edges and AST symbols are distinct evidence.
Plugin publication, local stdio tests, tunnel discovery and direct ChatGPT calls
are separate acceptance gates. Preserve existing OAuth and private audience.

### Local MCP and CLI parity

Run `python scripts/archive_query.py mcp list` to discover the actual server tool schemas, or `python scripts/archive_query.py mcp call archive_stats --args '{}'` to invoke an advertised tool. Use the same isolated Python environment as the MCP server (MCP SDK 1.x); no cloud migration or duplicate catalog is required. For component previews set `EXAMS_ARCHIVE_ROOT` to the canonical checkout. The local neural model may require a cold-start warmup; verify vector metadata and do not report an empty context or timeout as success.

## Unified CLI (0.8.43)
From the canonical checkout run `python plugins/exams-archive-native/scripts/archive_query.py --help`. Direct commands: `recent status`, `recent record issue --number 362`, `research search QUERY`, `research audit`, `concept resolve QUERY`, `concept context ID QUERY --snapshot SNAPSHOT`. They need only the Python standard library: recent records reuse the packaged recovery module without the legacy SQLite; research and concept commands require the canonical core scripts and catalogs. Components export PNG rather than returning an MCP image. The CLI does not provide native remote MCP connectivity or publish private indexes.

## Pacote unificado (0.8.44)
Une a release ChatGPT 0.8.43 (skill `visual-comparison-gate`, passo visual obrigatório em `mcp-first` e gate em `visual-evidence-discovery`) com o `main` canônico: worker semântico persistente e prioridade dos módulos empacotados (#175) e rotas CLI `recent`, `research` e `concept` (#172). A publicação e a instalação em cada cliente continuam etapas verificadas à parte.

## Public research MCP (candidate; separate from historical index)

`research_search` / `research_audit` in the canonical read-only history server use explicit approved public catalogs and in-memory FTS5. They need a current canonical checkout and fail closed if catalogs are missing or fail provenance verification. They never read or refresh `historical-content.sqlite`, and their catalog fingerprint is not a historical checksum. There is no client-controlled path or SQL. Direct registered MCP discovery and real readback are a separate deployment/authorization gate; this source change does not install, update or activate any existing tunnel. A canonical checkout may validate using `python scripts/research_index.py "skills lifecycle" --product ClickUp --kind pattern`.

## Paginação de metadados de imagens históricas

A listagem permanece somente de metadados: não carrega descrições privadas nem conteúdo da imagem. O total conta ocorrências indexadas (o mesmo blob em repositórios, caminhos ou estados distintos pode aparecer mais de uma vez), não imagens únicas. A ordem é determinística para um índice estável; contagem e linhas de cada página vêm do mesmo snapshot de leitura. Se o índice mudar entre páginas, reinicie a paginação.

```bash
python scripts/archive_query.py images --limit 50 --offset 50 --with-total
```

O MCP histórico `archive_images` aceita `offset` e devolve `page.total` e `page.next_offset`. O adaptador local MCP `images` aceita `offset` e `include_total`. Os MCPs mantêm até 50 linhas por chamada e a CLI até 100. Sem a opção de total, a CLI e o adaptador local mantêm a lista de metadados anterior. Descrições e importação ficam fora deste recorte, para revisão de privacidade separada e opção explícita.
