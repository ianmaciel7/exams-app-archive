# Verificação da Área 5 — Design System, fontes, tipografia e editores

Revisão auditada: `main` em `b3934a99` (somente leitura, sem rodar builds nem usar rede).

## Resumo

| Issue | Título (curto) | Critérios ok / total | Veredito |
| --- | --- | --- | --- |
| #30 | Whiteboard: Pages nativas com paridade do Design | 0 / 6 | ABERTA |
| #31 | Auditoria de tipografia dos editores (Claude e OA) | 2 / 3 | QUASE |
| #32 | Unificar tokens de tipografia do chrome nos editores | 1 / 4 | ABERTA |
| #33 | Registro compartilhado e seletor de fontes nos editores | 0 / 4 | ABERTA |
| #34 | Importação, licença, fallback e fidelidade de fontes na exportação | 1 / 4 | ABERTA |
| #55 | (em verificação) | — | — |
| #56 | (em verificação) | — | — |
| #57 | (em verificação) | — | — |
| #58 | (em verificação) | — | — |
| #59 | (em verificação) | — | — |
| #60 | (em verificação) | — | — |
| #61 | (em verificação) | — | — |
| #62 | (em verificação) | — | — |
| #63 | (em verificação) | — | — |
| #64 | (em verificação) | — | — |
| #67 | (em verificação) | — | — |
| #68 | (em verificação) | — | — |
| #69 | (em verificação) | — | — |
| #70 | (em verificação) | — | — |
| #71 | (em verificação) | — | — |
| #72 | (em verificação) | — | — |
| #73 | (em verificação) | — | — |
| #118 | (em verificação) | — | — |
| #135 | (em verificação) | — | — |

---

## #30 — Whiteboard: Pages nativas com paridade do Design

**Veredito:** ABERTA (0 / 6 critérios concluídos). Hoje existe apenas um modo experimental opt-in (`VITE_WHITEBOARD_PAGE_PREVIEW=1` + `?open_artifacts_page_preview=1`) com um `<select>` simples e formulário limitado para editar notas; no Whiteboard normal, `pageId` dos elementos nem é aceito/persistido (`experimentalPageMembership = false`).

| Critério | Onde está na `main` (`arquivo:linha`) | Teste | ok / falta |
| --- | --- | --- | --- |
| Criar 2+ páginas, alternar entre elas e não misturar elementos e Sections | Só no preview experimental: `packages/whiteboard-core/src/pages.ts:50-168`, `packages/whiteboard-core/src/codec.ts:152-177,242-245`, `packages/whiteboard-core/src/normalize.ts:492-510`, `packages/whiteboard-editor/src/services/page-preview.ts:7-39`, `packages/whiteboard-editor/src/App.tsx:125,172-214`. No modo normal `experimentalPageMembership = false` ignora `pageId`; `createPreviewPage` (`packages/whiteboard-editor/src/services/page-preview-edit.ts:81-97`) falha em board legado sem `board/pages`. | `packages/whiteboard-core/test/pages.test.ts` (`'element page ids are not accepted or persisted yet'`, `'page projection preserves order...'`), `e2e/whiteboard-page-preview.test.mjs` (pulado sem flag) | falta |
| Renomear, reordenar, excluir e desfazer páginas; preservar após recarregar | Renomear e reordenar só existem no preview (`packages/whiteboard-core/src/pages.ts:56-91`, `packages/whiteboard-editor/src/services/page-preview-edit.ts:34-78`). Não existe exclusão de página (nem confirmação para página com conteúdo) nem undo/redo de operações de página. | `packages/whiteboard-core/test/pages.test.ts` (rename/reorder), `e2e/whiteboard-page-preview.test.mjs` (sem delete nem undo) | falta |
| Abrir página direto por link; validar links antigos, comentários e colaboração | Query `open_artifacts_page` só funciona no preview (`packages/whiteboard-editor/src/services/page-preview.ts:14-35`). `ReadOnlyPagePreview` desativa colaboração e comentários (`packages/whiteboard-editor/src/App.tsx:171`); não há deep link nem validação de links antigos/comentários no editor normal. | `e2e/whiteboard-page-preview.test.mjs:33-98` (só deep link do preview) | falta |
| Mover conteúdo entre páginas preservando relações válidas e permitindo desfazer | Ausente. `packages/whiteboard-core/src/pages.ts:109` só oculta setas entre páginas; não há operação para mover elementos/Sections entre páginas nem desfazer. | — | falta |
| Paridade visual com Pages do Design (capturas lado a lado, claro/escuro, hover/seleção/foco, teclado, responsividade) | Ausente. O preview usa `<select>` e formulários crus (`packages/whiteboard-editor/src/App.tsx:198-214`), sem reutilizar a UI/tokens de Pages do Design e sem capturas comparativas. | — | falta |
| Testes de schema, persistência, concorrência, compatibilidade retroativa e exportação; docs MCP/CLI atualizadas | Parcial: check/schema (`packages/whiteboard-core/src/check.ts:398-440`), codec/sync experimental (`packages/whiteboard-core/src/sync/live-board.ts:70-135`), export JSON da página só no preview (`packages/whiteboard-editor/src/services/page-preview-export.ts:1-30`). Docs ainda dizem para não mexer em `db/board/pages.json` (`docs/types/whiteboard.md:64`, `docs/types/whiteboard.zh-CN.md:64`, `artifact-types/whiteboard/SKILL.md:181-182`); sem operações MCP/CLI nem export nativo (PNG/SVG/conjunto). | `packages/whiteboard-core/test/pages.test.ts`, `packages/whiteboard-core/test/check-pages.test.ts`, `packages/whiteboard-core/test/sync.test.ts` (`'experimental live page membership'`), `packages/whiteboard-editor/test/page-preview-gate.test.ts`, `e2e/whiteboard-page-preview.test.mjs` | falta |

**O que falta (tarefas pequenas):**
- Habilitar `pageId` por padrão no codec/normalização e adicionar operações puras de criar em board legado, excluir página (com política para conteúdo), mover elementos/Sections entre páginas e undo/redo de páginas em `packages/whiteboard-core/src/pages.ts`, `packages/whiteboard-core/src/normalize.ts`, `packages/whiteboard-core/src/codec.ts` e `packages/whiteboard-core/src/history.ts`; testar em `packages/whiteboard-core/test/pages.test.ts` e `packages/whiteboard-core/test/sync.test.ts`.
- Substituir o preview `<select>` pela barra/painel nativo de Pages reutilizando o padrão visual e de teclado do Design, com confirmação ao excluir página ocupada, deep links, câmera por página e colaboração/comentários ativos em `packages/whiteboard-editor/src/App.tsx`, `packages/whiteboard-editor/src/services/page-preview*.ts`, `packages/whiteboard-editor/src/services/sync.ts` e `packages/whiteboard-editor/src/services/session.ts`; testar com E2E em `e2e/whiteboard-page-preview.test.mjs` (sem flag experimental) e capturas lado a lado claro/escuro com Design.
- Adicionar suporte de exportação por página e conjunto (PNG/SVG/JSON) e operações MCP/CLI para páginas no Whiteboard em `packages/whiteboard-editor/src/export/`, `packages/type-server/src/whiteboard*` e atualizar `artifact-types/whiteboard/SKILL.md`, `artifact-types/whiteboard/reference/elements.md`, `docs/types/whiteboard.md` e `docs/types/whiteboard.zh-CN.md`; testar em `packages/type-server/test/whiteboard.test.ts` e `e2e/whiteboard-page-preview.test.mjs`.

---

## #31 — Auditoria de tipografia dos editores (Claude e OA)

**Veredito:** QUASE (2 / 3 critérios concluídos). A matriz estática, o gerador de CSS compilado de todas as 10 superfícies e a lista priorizada de correções estão prontos e testados; falta a verificação em navegador real com os editores montados (CSS computado, fontes efetivamente renderizadas, claro/escuro, zoom 100%/200% e capturas comparativas).

| Critério | Onde está na `main` (`arquivo:linha`) | Teste | ok / falta |
| --- | --- | --- | --- |
| Matriz com evidência reproduzível para cada editor e documentação de lacunas | `docs/references/editor-typography-audit.md:1-130` (matriz por editor linhas 18-32, tabela gerada de CSS compilado linhas 106-119, lacunas explícitas para Claude e `--font-mono`) e gerador `scripts/editor-typography.mjs:1-227`. | `scripts/editor-typography.test.mjs` (`'the chrome typography table in the audit matches the compiled stylesheets'`, `'every page references a local font file for the face its chrome asks for first'`, `'reads each page body size, line height and tracking from the compiled stylesheet'`, `'distinguishes declared families from faces with a local file URL'`) | ok |
| Capturas comparativas dos estados equivalentes (quando acessíveis) e valores CSS verificados em execução | Apenas fixtures sintéticas de stylesheet (sem montar editores) e 1 smoke test do editor Data (`docs/references/editor-typography-audit.md:64-71`, `e2e/data.test.mjs`). As mudanças de 2026-12-23 no próprio documento dizem `no browser run of this change, so there is no rendered-font report and no before/after screenshots` (`docs/references/editor-typography-audit.md:88,97,102`). | `e2e/data.test.mjs` (cobre apenas 1 controle do Data) | falta |
| Proposta de correções priorizada sem alterar a identidade visual do Open Artifacts | `docs/references/editor-typography-audit.md:34-40` ("Priorities and intentional exceptions", 4 prioridades mantendo identidade e exceções intencionais). | — (documento de auditoria) | ok |

**O que falta (tarefas pequenas):**
- Rodar auditoria em navegador real nos editores montados (Design, Whiteboard, Docs, Slides, Sheets, Motion, Data, Design System, Shell) coletando CSS computado + fonte efetiva renderizada (CDP `CSS.getPlatformFontsForNode`) em claro/escuro e zoom 100%/200%, registrar resultados e capturas sanitizadas em `docs/references/editor-typography-audit.md` (e marcar estados oficiais do Claude como não verificados caso o dono não forneça sessão autenticada); validar com script/E2E de smoke tipográfico.

---

## #32 — Unificar tokens de tipografia do chrome nos editores

**Veredito:** ABERTA (1 / 4 critérios concluídos). O `--font-sans` com `Inter Variable`, o `--font-weight-control: 435` e a separação chrome/conteúdo de Sheets e Whiteboard entraram com testes estáticos de CSS, mas ainda faltam tokens semânticos de tamanho/line-height/tracking/densidade, comparação visual antes/depois e testes de regressão de zoom, teclado e idiomas nos editores.

| Critério | Onde está na `main` (`arquivo:linha`) | Teste | ok / falta |
| --- | --- | --- | --- |
| Inventário de overrides e justificativas, sem duplicações desnecessárias | `packages/ui/src/theme.css:15-21` define apenas `--font-sans`, `--font-sans-roboto`, `--font-mono` e `--font-weight-control: 435`. Não consolida tokens semânticos de tamanho, line-height, tracking e densidade para toolbars, menus, dialogs, inspectors e sidebars; overrides locais continuam espalhados nos editores. | `scripts/editor-typography.test.mjs` (só body e `font-control`), `packages/design-editor/test/section-theme.test.ts` | falta |
| Comparação visual antes/depois em todos os editores, estados e temas suportados | Ausente. O próprio `docs/references/editor-typography-audit.md:88,97,102` registra que não houve execução em navegador nem capturas antes/depois para as trocas de chrome em Sheets, Whiteboard e Shell. | `e2e/data.test.mjs` (apenas Data) | falta |
| Testes de regressão tipográfica, zoom, teclado e idiomas; documentação dos tokens | Apenas testes de compilação CSS em `scripts/editor-typography.test.mjs` e 1 teste de Data em `e2e/data.test.mjs`. Faltam testes de zoom (200%), teclado e idiomas (PT-BR/CJK/emoji) nos demais editores e documentação dedicada dos tokens de UI. | `scripts/editor-typography.test.mjs` (estático), `e2e/data.test.mjs` (só Data) | falta |
| Sem alteração automática de fontes escolhidas pelo usuário | Separação explícita de chrome e conteúdo: `packages/sheets-editor/src/styles/theme.css` (`--ui-font-cells`), `packages/whiteboard-editor/src/styles.css` (`--wb-face`), `packages/docs-editor/src/styles.css` (`--doc-sans`). | `scripts/editor-typography.test.mjs` (`'keeps Sheets cells, records and charts in the stack they were measured in'`, `'keeps the Whiteboard board in the stack its exporter measures with'`) | ok |

**O que falta (tarefas pequenas):**
- Definir tokens semânticos compartilhados de tamanho, line-height, tracking e densidade do chrome em `packages/ui/src/theme.css` e aplicá-los a menus, toolbars, inspectors e sidebars preservando exceções documentadas (Sheets, Design `--font-mono`, conteúdo autoral); testar compilação em `scripts/editor-typography.test.mjs` e documentar os tokens em `docs/references/editor-typography-audit.md`.
- Adicionar testes E2E de regressão tipográfica (claro/escuro, zoom 200%, teclado, PT-BR/CJK/emoji e garantia em runtime de que trocar tema/zoom não altera fonte autoral em Docs e demais editores) em `e2e/` e registrar capturas antes/depois em `docs/references/editor-typography-audit.md`.

---

## #33 — Registro compartilhado e seletor de fontes nos editores

**Veredito:** ABERTA (0 / 4 critérios concluídos). O núcleo em `packages/ui/src/fonts.ts` e `packages/ui/src/font-picker.tsx` evoluiu bem (busca Unicode, identidade literal de família, retry de catálogo e preview por documento), mas o `FontPicker` continua ligado **apenas** ao Design System; os outros editores mantêm listas próprias, o Whiteboard não permite escolher fonte, e o serviço de fontes do Design System ainda limita a 12 famílias por chamada com `Set` global.

| Critério | Onde está na `main` (`arquivo:linha`) | Teste | ok / falta |
| --- | --- | --- | --- |
| Selecionar e persistir famílias/pesos válidos nos editores aplicáveis, com preview fiel e sem perda de conteúdo | `packages/ui/src/fonts.ts:1-463` e `packages/ui/src/font-picker.tsx:1-492` implementam registro e seletor, mas só `packages/design-system-editor/src/views/Typography.tsx:150,222,266,354` usa `FontPicker`. Design (`packages/design-editor/src/components/PropertiesPanel.tsx:693-694`), Docs, Slides, Motion, Sheets e Data não usam o seletor compartilhado. Além disso, `packages/design-system-editor/src/services/fonts.ts:21,37` ainda usa `looked` global e `.slice(0, 12)` sem fila, e `googleFontStylesheetUrl` (`packages/ui/src/fonts.ts:238-246`) omite itálico indisponível sem avisar fallback. | `packages/ui/test/fonts.test.ts`, `packages/ui/test/fonts-preview.test.ts`, `packages/design-system-editor/test/hosted-fonts.test.ts` | falta |
| Whiteboard oferece personalização tipográfica sem quebrar geometria, medição ou exportação | Ausente. `packages/whiteboard-core/src/fonts.ts` e `packages/whiteboard-core/src/schema.ts` mantêm stack fixa; não há campo de fonte por elemento nem seletor no editor. | — | falta |
| Docs e Slides reutilizam catálogo compartilhado quando tecnicamente suportado; indicar limitações de render/export | Ausente. Docs (`packages/docs-editor/src/page/font-lists.ts:1-56`) usa lista própria de 6 fontes de dispositivo; Slides (`packages/slides-editor/src/lib/fonts.ts:34-66`) mantém lista fixa de 7 web-safe + 17 Google Fonts (só importa `ensureFontStylesheet` e `normalizeFontName`). `FontPicker` não indica limitações de render/export. | — | falta |
| Testes de busca, seleção, persistência, fallback, temas, teclado e regressão visual | Existem apenas testes unitários sem DOM real para `fonts.ts` e `services/fonts.ts`. Faltam testes de componente/browser para `FontPicker` (teclado, seleção, temas, regressão visual), fila >12 fontes no DS e persistência entre editores. | `packages/ui/test/fonts.test.ts`, `packages/ui/test/fonts-preview.test.ts`, `packages/design-system-editor/test/hosted-fonts.test.ts` (unitários) | falta |

**O que falta (tarefas pequenas):**
- Remover o limite silencioso de 12 famílias e o `Set looked` global em `packages/design-system-editor/src/services/fonts.ts` (usar fila/escopo por sistema); testar com >12 famílias e troca de DS em `packages/design-system-editor/test/hosted-fonts.test.ts`.
- Indicar fallback explícito de peso/itálico e limitações de disponibilidade/exportação em `packages/ui/src/fonts.ts` e `packages/ui/src/font-picker.tsx`; adicionar testes unitários em `packages/ui/test/fonts.test.ts` e testes de teclado/seleção/tema em browser.
- Integrar `FontPicker` e o registro compartilhado em Design (`packages/design-editor/src/components/PropertiesPanel.tsx`), Slides (`packages/slides-editor/src/lib/fonts.ts`), Docs (`packages/docs-editor/src/page/font-lists.ts`), Motion (`packages/motion-core/src/fonts/`) e avaliar Sheets/Data conforme capacidade real; testar seleção e persistência por editor.
- Adicionar personalização de fonte com medição consistente no Whiteboard (`packages/whiteboard-core/src/schema.ts`, `packages/whiteboard-core/src/fonts.ts`, `packages/whiteboard-editor/src/`); testar geometria, persistência e exportação em `packages/whiteboard-core/test/` e `packages/whiteboard-editor/test/`.

---

## #34 — Importação, licença, fallback e fidelidade de fontes na exportação

**Veredito:** ABERTA (1 / 4 critérios concluídos). A validação de arquivos de fonte (TTF/OTF/TTC/WOFF 1.0 comprimido), a confirmação de licença WOFF2 ligada ao SHA-256 (decisão do dono de 24/12), os testes de rede/cache/arquivos inválidos e a documentação estão prontos; faltam a comparação entre preview e exportação nos vários formatos suportados, testes integrados em navegador (PT-BR, pesos/itálicos, offline) e prova de preservação após reload e compartilhamento hospedado.

| Critério | Onde está na `main` (`arquivo:linha`) | Teste | ok / falta |
| --- | --- | --- | --- |
| Testes com fonte de sistema, Google Font, fonte personalizada licenciada, pesos/itálicos e caracteres PT-BR | Implementação de parsing/licença/embedding existe em `packages/export-kit/src/font-file.ts:102-158`, `packages/export-kit/src/font-subset.ts:192-265`, `packages/export-kit/src/fonts.ts:95-120`, `packages/design-editor/src/lib/export-fonts.ts:32-156`, `packages/slides-editor/src/services/export/font-embedding.ts`. Porém, não há teste em navegador/E2E na `main` validando renderização e exportação fiel de fonte de sistema + Google Font + fonte licenciada com pesos/itálicos e glifos PT-BR (o teste de HTML offline do Design ainda está em PR rascunho #768). | `packages/export-kit/test/fonts.test.ts`, `packages/export-kit/test/font-file.test.ts`, `packages/export-kit/test/woff-embedding.test.ts`, `packages/design-system-editor/test/font-import.test.ts`, `packages/slides-editor/test/font-embedding.test.ts` (somente unitários) | falta |
| Comparar preview e exports suportados; sinalizar fallback e restrições do formato | Avisos existem em Design HTML (`packages/design-editor/src/lib/export-fonts.ts:39-47`), Slides PPTX (`packages/slides-editor/src/services/export/font-embedding.ts`) e `export-kit` (`skipped` em `packages/export-kit/src/font-embed.ts:62,369`). Falta comparação sistemática preview vs export (PDF, PNG, HTML, PPTX, DOCX, XLSX, GIF/MP4) e sinalização explícita de fallback/restrições nos demais exportadores (Docs, Data, Sheets, Whiteboard). | `packages/design-editor/test/export-fonts.test.ts`, `packages/slides-editor/test/font-embedding.test.ts` (parcial) | falta |
| Preservar fontes e referências após reload, compartilhamento autorizado e exportação; sem regressão | Persistência local no DS (`packages/design-system-editor/src/services/edit.ts:380-436`, `packages/design-system-core/src/check.ts:195-228`). Falta validação ponta a ponta (incluindo deploy hospedado/Cloudflare) de reload, compartilhamento autorizado e exportação offline em editores consumidores. | `packages/type-server/test/ds-font-license.test.ts` (somente `check` local) | falta |
| Auditoria de licenças, testes de falhas de rede, cache e arquivos inválidos; documentação atualizada | Validação OS/2 `fsType` em SFNT/TTC/WOFF 1.0 e confirmação WOFF2 por SHA-256 em `packages/export-kit/src/font-file.ts:102-158`, `packages/export-kit/src/font-subset.ts:192-265`, `packages/design-system-editor/src/lib/font-import.ts:154-194`, `packages/design-system-core/src/check.ts:195-228`, `packages/design-editor/src/lib/export-fonts.ts:94-95`. Docs sincronizadas em `docs/types/design-system.md:53`, `docs/types/design-system.zh-CN.md:52`, `artifact-types/design-system/SKILL.md:160`, `artifact-types/design-system/reference/format.md:126`. | `packages/export-kit/test/font-file.test.ts`, `packages/export-kit/test/woff-embedding.test.ts`, `packages/design-system-editor/test/font-import.test.ts`, `packages/design-system-core/test/font-license.test.ts`, `packages/type-server/test/ds-font-license.test.ts`, `packages/design-editor/test/export-fonts.test.ts` (timeout/stalled/404/cache/fsType), `packages/slides-editor/test/font-embedding.test.ts` (`fetchRetrying`, `slow`, `fetch`, `licence`, `budget`) | ok |

**O que falta (tarefas pequenas):**
- Adicionar testes E2E em navegador comparando preview e exportação offline (HTML, PNG, PDF, PPTX, DOCX) com fonte de sistema, Google Font, fonte personalizada licenciada, pesos/itálicos e caracteres PT-BR (`Ação, João, órgão`) em `e2e/` (integrando o fluxo de Design HTML offline e cobrindo Docs/Slides/Design).
- Expor avisos claros de fallback e restrições de incorporação nos exportadores que ainda não sinalizam (Docs DOCX/PDF, Data HTML/PDF, Sheets XLSX, Whiteboard PNG) em `packages/docs-editor/src/`, `packages/data-editor/src/export/`, `packages/sheets-editor/src/` e `packages/whiteboard-editor/src/export/`; testar cada formato em seus respectivos testes de exportação.
- Adicionar teste integrado de preservação de fontes e referências do Design System após reload, compartilhamento autorizado (host local e Cloudflare) e exportação em `e2e/cloudflare-host.test.mjs` ou nova suíte `e2e/design-system-fonts.test.mjs`.
