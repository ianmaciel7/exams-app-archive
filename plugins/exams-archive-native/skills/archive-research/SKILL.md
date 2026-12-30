---
name: archive-research
description: Use to research, verify, audit, search or recover historical Exam App/Notes App repositories, commits, Git bundles, screenshot paths, code and original UI sources. First follow mcp-first for actual MCP tools; use GitHub connected reads and local FTS5 only when necessary. Do not send private queries to public Actions. For a visual preview or sidebar/UI reconstruction also consult ui-fidelity.
---

# Exams Archive — pesquisa histórica

**Antes de qualquer consulta histórica, carregue `../mcp-first/SKILL.md`.** MCP real é a rota preferencial. Não confunda a instalação de skills com um servidor registrado no cliente; reporte e teste o transporte real. Para o navegador, use uma conexão MCP autorizada por Secure MCP Tunnel. Se houver somente executor local, use o cliente stdio real antes de SQL/CLI direta.

Fonte do **backup histórico**: repositório **público desde 24/11/2026** (confirme a visibilidade antes de escrever) `ianmaciel7/exams-app-archive`, branch `main`. Para fontes **atuais de protótipos**, consulte também `ianmaciel7/exams-app@dev` e os repos originais quando acessíveis, sem confundir com o backup.

## Roteamento: decidir antes de buscar

- **Salvar/sincronizar pesquisa UI/UX** ("mande tudo memoria,plugin,github" ou variantes): carregar `skills/sync-ux-knowledge/SKILL.md` antes de consultar novamente fontes ou modificar arquivos. O destino plugin é o Especialista em UI/UX; este plugin apenas orquestra.

- **Criação, reprodução ou preview de UI (sidebar, shell, layout, design, HTML, imagem de referência)**: leia a skill **`ui-fidelity`**, `visual-source-catalog.md`, `chat-preview-contract.md` e `source-map.md` **antes** de qualquer FTS5. Primeiro obtenha os arquivos e screenshots originais, não um índice genérico.
- **Auditoria de backup/restauração**: leia `README.md`, `docs/VERIFICATION-2026-11-23.md`, `docs/DELETE-READINESS.md` e `docs/EXTRACTION-GUIDE.md` conforme necessidade. Verifique o status presente; jamais conclua que o Notes privado está 100% restaurado só por histórico.
- **Busca histórica sem caminho conhecido**: MCP primeiro, conforme `mcp-first`; depois catálogo e relatórios centrais, consulta privada somente com executor autorizado (`references/private-fts5.md`).

- **Tarefas de UI/UX e IA aplicadas**: após identificar fonte e escopo, siga `../shared-ux-knowledge/SKILL.md`. Para shell, resize, painéis, documentos e gestos, leia `../adaptive-workspace-design/SKILL.md`; para demo, acessibilidade e provas de comportamento, `../runtime-ui-verification/SKILL.md`; para agentes, ferramentas, avaliação ou economia de contexto, `../agent-action-context-quality/SKILL.md`. Para acabamento visual, `../apple-hig-design-craft/SKILL.md`. Se for só recuperação histórica, não carregar módulos operacionais sem necessidade.

## Consulta com menor custo

1. Use MCP real conforme `mcp-first` para consultas que ele cobre; confirme disponibilidade e resultado. Para operações GitHub use `mcp__GitHub__get_repo` para confirmar acesso, privacidade e repositório.
2. Se arquivo/ref/caminho conhecido e MCP não recupera seus bytes, use `mcp__GitHub__fetch_file` **diretamente**, com `ref` explícita. Para listar pastas ou inspecionar árvore use `mcp__GitHub__fetch` GET de `https://api.github.com/repos/<owner>/<repo>/contents/<path>?ref=<branch>` (somente se a ferramenta oferecer esse endpoint).
3. Se o MCP não estiver acessível, reporte o bloqueio e use `reports/ARCHIVE-STATUS-2026-11-24.md`, `reports/FULL-INDEX.json`, `inventory/` e releases do Exams Archive. Siga `references/private-fts5.md` para cobertura e limites. Não use a fila antiga do Notes nem escreva consultas no repositório público.
4. Limite a 10–20 resultados, refine por repositório/termo/tipo e apresente origem, ref, SHA, caminho, tipo, release. Diferencie **registro indexado** de **bytes efetivamente recuperados**.
5. Para reconstruir UI, **não transforme** uma lista de arquivos/commits ou resumo em suposta réplica visual. Se houver HTML/CSS/TSX e capturas, são a fonte prioritária. A versão do chat precisa de verificação visual.

## Segurança

Não peça tokens, computador ligado nem clone local se uma conexão MCP ou GitHub já atende. Não faça escrita fora de consulta FTS5 e não modifique repositórios, branches, arquivos de backup, releases, artefatos ou configuração do app sem solicitação. Não execute código legado automaticamente, exponha conteúdo privado publicamente, faça merge da branch de buscas, nem exclua repositórios antigos. Se a execução FTS5 não retornar JSON `ok:true` com ID, `index_release` e `index_checksum` válidos, reporte falha.

Referências: `references/github-connected.md`, `references/private-fts5.md`; para UI usar `skills/ui-fidelity/SKILL.md`.

## Motion retrieval

The historical FTS5 indexes paths and commit subjects. The authenticated advanced index supports source-body lexical search when an authorized executor is available; use it for motion, with `skills/ui-motion/SKILL.md` and `docs/UI-MOTION-EVIDENCE.json` followed by original SHA verification.

## Componentes, grafo e capturas
Para árvore de arquivos, código, React interativo, screenshots, SQLite visual, CLI/MCP e site/llms.txt, carregue `skills/component-explorer/SKILL.md` antes de consultar ou renderizar. Leia `docs/COMPONENT-EXPLORER.md` e verifique as ferramentas realmente disponíveis.
