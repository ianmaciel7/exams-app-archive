# Divisão de trabalho — `ianmaciel7/open-artifact`

## 1. Totais

- **Issues abertas:** 74
- **Pull requests abertos:** 15
- **Total de itens abertos:** 89

---

## 2. Áreas

Cinco áreas que não dividem os mesmos arquivos nem os mesmos pacotes. Cada item aberto aparece uma única vez, aqui ou na seção 3. Dentro de cada área, a ordem é: **P0, P1, P2, P3 e sem prioridade**.

### Área 1 — Servidor, ferramentas de agentes e cota

**Caminhos próprios:** `packages/host/src/core/mcp/`, `packages/host/src/core/link/`, `packages/host/src/node/`, `packages/host-cloudflare/`, `packages/daemon/`, `packages/protocol/`, `skills/`, `plugins/`.

- **P0 · PR #784** — Testes de escrita recusada quando o acesso muda (T136-5) — conferir CI, revisar e fazer merge (fecha `#782`).
- **P0 · #782** — Testes de escrita recusada após mudança de acesso — fechar automaticamente no merge do `PR #784`.
- **P0 · #502** — Cota de Durable Objects excedida no site hospedado — cortar chamadas repetidas de pastas vinculadas e validar a queda com o dono.
- **P0 · #136** — Controle de concorrência e conflitos entre agentes — fechar cenários restantes de reserva e conflito após `PR #784` e `#787`.
- **P0 · #126** — Permissões globais de agentes na conta — criar perfis e escopos em Configurações com confirmação para ações destrutivas.
- **P0 · #121** — Alinhar MCP, CLI, skills e editor — fechar itens pendentes do checklist de paridade local e hospedada.
- **P1 · #285** — Página hospedada pequena leva 10 a 50 s para abrir — usar o `Server-Timing` já na `main` para medir em produção e corrigir a causa.
- **P1 · #139** — Sistema unificado de arquivos e assets — desenhar serviço único de upload, hash e referência sem duplicar fluxos.
- **P1 · #127** — Diagnóstico de agentes por execução e ação — registrar eventos estruturados de erro/tempo e montar painel com controles do dono.
- **P1 · #112** — Colaboração de agentes e criação de issue a partir de notas — implementar prévia sanitizada, confirmação e envio idempotente ao GitHub.
- **P1 · #88** — Anexos privados do chat para importar pacotes — confirmar o limite dos conectores externos e oferecer upload privado direto como saída.
- **P2 · #94** — Reduzir latência inicial de artefatos e previews — registrar linha de base em produção e tratar junto com `#285`.

### Área 2 — Chat entre dono e agentes

**Caminhos próprios:** `packages/shell/src/shell/` (`AskPane.tsx`, `directed-chat.ts`), `packages/host/src/core/app/chat-*`, `docs/integrating/artifact-chat*`, `e2e/artifact-directed-chat.test.mjs`.

- **P1 · PR #786** — Nome de menção opcional no chat — resolver o estado `blocked`, checar `packages/shell/src/lib/i18n.ts` e fazer merge (fecha `#785`).
- **P1 · #785** — Nome de menção opcional ao ativar chat ou incluir participante — fechar automaticamente no merge do `PR #786`.
- **P1 · #776** — Perguntas abertas do agente no painel de Chat — criar cards no topo do Chat com fotos, limite de 40.000 caracteres e capturas antes/depois para o dono.
- **P1 · #599** — Acessibilidade do painel de Chat — corrigir os itens que faltam após `#603` (foco oculto, divisores de dia, anúncio de sugestões, contraste e toque).
- **P1 · #565** — Chat de artefato com imagens, reações, edição, exclusão, fixar e tarefa — iniciar pela etapa 1 (imagens) combinando a migração de banco com o `PR #513`.
- **P1 · #137** — Chat geral e colaboração multiagente — expor o Chat Geral na navegação principal reusando a base de conversas da conta (`#567`).
- **P1 · #119** — Escolher `@menções` no texto sem exigir nome no cadastro — fazer o restante fora do `PR #786` (menção no meio da frase por ID e filtro Unicode).

### Área 3 — Biblioteca, pastas e tarefas

**Caminhos próprios:** `packages/library-page/`, `packages/shell/src/home/` (`SiteHome.tsx`, `TypePage.tsx`, `site-tasks.ts`), `packages/host/src/core/tasks/`, `packages/host/src/core/app/tasks.ts`, `e2e/host-tasks.test.mjs`, `e2e/library-folders.test.mjs`.

- **P1 · PR #513** — Tarefas guardadas pelo site e ferramenta `ArtifactTasks` — destravar o estado `blocked`, revisar com a Área 1 e fazer merge (fecha `#510`).
- **P1 · #510** — Aba Tarefas na página inicial — fechar automaticamente no merge do `PR #513`.
- **P1 · #240** — Comportamento nativo de links e abertura multi-guia — auditar superfícies restantes além de cards/linhas (`#300`) e testar teclado e outros navegadores.
- **P1 · #134** — Workspace de projetos e orquestração multiagente — inventariar o que já entrou (`#370`, `#575`, `PR #513`) e abrir subtarefas só para lacunas reais.
- **P1 · #92** — Sincronizar renomeação de artefatos e pastas em todas as superfícies — acompanhar o `PR #601` (do Dot) e fechar sincronização entre abas, busca e referências.
- **P2 · #777** — Remover tipo despublicado sem artefatos em uso — adicionar botão de remoção em `TypePage.tsx` ligando à rota `unpublishSiteType` com confirmação.
- **P2 · #239** — Ação "Open in new tab" nos menus de pastas e artefatos — cobrir as superfícies que faltam (busca, recentes, fixados e mobile) além do `PR #761`.

### Área 4 — Páginas e prévia ao vivo

**Caminhos próprios:** `packages/server-sdk/`, `artifact-types/page/`, `docs/types/page*`, `e2e/page-*.test.mjs`, `scripts/preview-pr.mjs`.

- **P0 · #389** — Edição incremental, prévia imediata e destaque visual no alvo — evoluir o fluxo incremental a partir da base já na `main` (`#404`, `#486`, `#489`, `#507`).
- **P1 · #518** — Desmontar o painel Dev em Comentários, barra inferior, Chat e Tarefas — acompanhar os passos que faltam (`PR #783`, `#776` e `PR #513`) após a remoção do painel em `#779`.
- **P2 · #372** — Trocar pelo celular a prévia exibida no computador — conectar sessões do dono pelo stream de eventos sobre a página de Previews (`#382`).
- **P2 · #114** — Bibliotecas HTML/JS sem build em Page e Design — continuar homologando bibliotecas candidatas além dos demos validados em `#577`.

### Área 5 — Design System, fontes e editores

**Caminhos próprios:** `packages/design-system-editor/`, `packages/design-system-core/`, `packages/design-editor/`, `packages/ui/`, `packages/export-kit/`, `packages/editor-kit/`, `packages/sheets-editor/`, `packages/motion-editor/`, `packages/data-editor/`, `packages/type-server/`.

- **P1 · #135** — Matriz de paridade de todos os tipos de artefato — completar tabela por tipo e evidências visuais sobre o que já entrou (`#188`, `#203`, `#445`).
- **P1 · #118** — Comentários ancorados obrigatórios em todos os tipos — verificar cobertura nos 10 tipos do catálogo e fechar adaptadores que faltam.
- **P1 · #73** — Design System: compartilhamento e permissões — revisar lacunas finais de paridade oficial após `#155`, `#169`, `#174`, `#226` e `#381`.
- **P1 · #72** — Design System: verificação de conformidade pelo agente — conferir diagnósticos restantes após `#168`, `#253` e `#432`.
- **P1 · #71** — Design System: componentes em designs e tokens em decks — conferir destaque e nome em Layers após `#99`, `#167` e `#220`.
- **P1 · #70** — Design System: build autorizado de componentes React — confirmar fluxo de consentimento e segurança após `#164`, `#212` e `#707`.
- **P1 · #68** — Design System: importação e exportação oficiais — revisar cobertura após `#166`, `#231`, `#405`, `#732` e `PR #772` (do Dot).
- **P1 · #64** — Design System: criação e migração oficial — validar fluxo final de "Finish setting up" e arquivos migrados após `#163`, `#215`, `#699` e `#753`.
- **P1 · #62** — Design System: arquivos de referência e contexto seletivo — validar regeneração de `api/`, `README.md` e `tokens.json` após `#102` e `#165`.
- **P1 · #61** — Design System: edição direta, salvamento e desfazer — verificar casos finais de auto-save e `Ctrl/Cmd+Z` após `#152`, `#222`, `#248` e `#668`.
- **P1 · #60** — Design System: gerenciamento e seleção — validar persistência por dispositivo, padrão e troca após `#159`, `#218`, `#632` e `#750`.
- **P1 · #59** — Design System: catálogo e navegação — validar atalhos de teclado e grupos após `#158`, `#214`, `#261`, `#715` e `#764`.
- **P1 · #58** — Design System: editor de tokens e temas — conferir validações finais de tokens e temas após `#157`, `#235`, `#256`, `#690` e `#695`.
- **P1 · #57** — Design System: sincronização de código sob demanda — validar preservação de notas e remoção de tokens após `#162`, `#230`, `#460` e `#723`.
- **P1 · #56** — Design System: componentes React reais e prévias — acompanhar `PR #770` (do Dot) e fechar variantes/tamanhos restantes após `#161`, `#224`, `#247`, `#419` e `#702`.
- **P1 · #55** — Design System: auditoria de paridade oficial — atualizar a matriz de evidências com os testes novos após `#173`, `#217`, `#241` e `#703`.
- **P1 · #34** — Fontes: importação, licença, fallback e exportação — acompanhar `PR #768` (do Dot) e validar formatos restantes após `#171`, `#229` e `#386`.
- **P1 · #33** — Fontes: registro compartilhado e seletor único — levar o seletor compartilhado aos editores que ainda usam lista própria após `#146`, `#193` e `#410`.
- **P1 · #31** — Auditoria de tipografia nos editores — confirmar se falta inspecionar editores nativos do Claude após a auditoria interna em `#694`.
- **P2 · #69** — Design System: múltiplos sistemas instalados — acompanhar `PR #766` (do Dot) e validar troca entre sistemas após `#160`, `#233` e `#517`.
- **P2 · #67** — Design System: guia e notas de uso — confirmar preservação das notas em edição direta e por chat após `#154`, `#221` e `#403`.
- **P2 · #63** — Design System: assets, exportação e edição por chat — fechar lacunas finais de assets e upload após `#153`, `#227`, `#402`, `#697` e `#748`.
- **P2 · #32** — Unificar tokens de tipografia da interface — fechar overrides restantes nos editores após `#175` e `#225`.
- **P2 · #30** — Whiteboard: páginas nativas no padrão do Design — fechar movimentação de elementos/seções entre páginas e links diretos após `#177` e `#681`.

### Pull requests que tocam o mesmo arquivo entre áreas (e itens à parte)

Entre os três PRs dentro das áreas (`PR #784`, `PR #786` e `PR #513`), **nenhum toca exatamente o mesmo arquivo**, mas `PR #786` (Área 2) e `PR #513` (Área 3) mexem em arquivos diferentes dentro dos mesmos pacotes (`packages/host` e `packages/shell`).

Quando incluímos os PRs que estão na seção 3 (`PR #783` em 3c e `PR #374`, `PR #375`, `PR #376`, `PR #377` em 3d), há colisões diretas nos mesmos arquivos:

- **`PR #783` (3c, Páginas) × `PR #786` (Área 2, Chat):** `packages/shell/src/lib/i18n.ts`.
- **`PR #783` (3c, Páginas) × `PR #513` (Área 3, Biblioteca e tarefas):** `packages/protocol/src/index.ts`, `e2e/README.md`.
- **`PR #376` (3d) × `PR #513` (Área 3):** `packages/protocol/src/index.ts`, `packages/host/src/core/mcp/tools.ts`, `packages/host/test/mcp-host-e2e.test.ts`, `docs/agent-guide.md`, `docs/agent-guide.zh-CN.md`, `docs/references/architecture.md`, `docs/references/mcp-action-matrix.md`, `skills/open-artifacts/SKILL.md`, `plugins/omp/skills/open-artifacts/SKILL.md`.
- **`PR #377` (3d) × `PR #786` (Área 2):** `packages/shell/src/lib/i18n.ts`, `packages/shell/src/shell/components/AskPane.tsx`.
- **`PR #375` (3d), `PR #376` (3d), `PR #377` (3d) × `PR #513` (Área 3):** `docs/references/architecture.md`.
- **`PR #374` (3d), `PR #376` (3d), `PR #377` (3d) × `PR #783` (3c):** `packages/server-sdk/src/frame/client/shell.css`, `packages/server-sdk/src/frame/client/shell.ts`, `packages/server-sdk/src/frame/client/comments-ui/main.tsx`, `packages/server-sdk/test/frame-inner-shell-dev.test.ts`, `packages/protocol/src/index.ts`, `packages/shell/src/lib/i18n.ts`, `artifact-types/page/SKILL.md`, `docs/types/page.md`, `docs/types/page.zh-CN.md`.
- **Entre PRs de 3d (`PR #374`, `PR #375`, `PR #376`, `PR #377`):** colidem entre si em `packages/server-sdk/src/frame/*`, `e2e/beside-dev-panel.test.mjs`, `scripts/build.mjs`, `docs/references/architecture.md` e `docs/references/build-test-release.md`.

---

## 3. À parte

### a. Já feito, só falta fechar

- **#378** — Agente perguntar o que espera por ele — **certo** — `8b78db27` (`An agent can ask what is waiting for it, on current main (#378) (#586)`).
- **#371** — Abrir prévia viva das mudanças propostas dentro do Open Artifact — **provável** — `99210702` (`Previews page: see the open changes on your computer and open a running one with a click (#382)`) e `eaaa9faa` (`fix(preview-hub): track running commit SHA and flag outdated heads (#559)`).
- **#273** — Marcar artboard como pronto para revisão ou aprovado — **provável** — `29c0c13d` (`Design: mark an artboard ready for review or approved (#303)`), `98a2f70e` (`Keep ready and clear actions available while artboard source loads (#273) (#706)`) e `959233b3` (`Test artboard review persistence and changed badge after reload (#273) (#731)`).
- **#109** — Visão geral de projeto com referências fixadas e checkpoint de handoff — **provável** — `925b354c` (`Merge pull request #180 from ianmaciel7/claude/109-project-overview`), `3e39d82e` (`Merge pull request #232 from ianmaciel7/claude/109-r2-handoff-checkpoint`), `7a45d2b8` (`Folder instructions: one text every agent working in a library folder receives (#295)`), `dc058884` (`feat(folders): a hand-off note on a site's folder (#335)`) e `050d2164` (`Library: a folder's page shows its references and handoff checkpoint (#370)`).
- **#281** — Regra permanente de fazer merge assim que o PR estiver pronto — **provável** — `c667a3d7` (`AGENTS.md: working beside other agents, a working method, and cleanup (#607)`) incorporou o método de trabalho e os 26 PRs `claude/*-r3-*` citados na issue não estão mais abertos.

### b. Repetidos

- **#367** — Foto na resposta e texto longo sem corte no painel Dev — absorvida após a remoção do painel Dev em `f3307d0e` (`#779`). **Fica: `#776`** (leva `answerPhotos`, limite de 40.000 caracteres e rascunho preservado para o Chat).
- **#365** — Tarefas na aba Andamento do painel Dev — a aba Andamento foi removida com o painel Dev em `f3307d0e` (`#779`) e redirecionada por `#518` para as tarefas do site. **Fica: `#510`**.
- **#140** — Demora ao abrir Exams App e avisos no Console — o erro de CSP foi corrigido em `e2058ca7` (`#280`) e os travamentos/recargas de frame em `#148`, `#195` e `#417`; a lentidão de abertura repete `#285`. **Fica: `#285`**.
- **#110** — Painel Ask Agent de conversas entre humano e agentes — o painel já virou o Chat na `main` (`e61e4733`, `#115`, `#183`, `#199`, `#512`); o trabalho seguinte está dividido nas issues atuais de chat. **Ficam: `#137` e `#565`**.

### c. Depende do dono

- **#138** — Regra permanente de preservar aparência e paridade visual — regra transversal; só o dono decide mantê-la aberta ou aprovar mudanças de base visual.
- **#393** — Build único no GitHub Actions e publicação na Cloudflare — a validação no GitHub (`#393`, `#394`) e a promoção manual (`#412`) já estão na `main`; ligar a publicação automática depende da conta Cloudflare, credenciais e decisão sobre a cota paga do Workers Paid.
- **#503** — Marcar agente com `@` deve acordá-lo nos dois sentidos — o código já está na `main` desligado por padrão (`dde1af97` `#515`, `#623`, `#634`); falta o dono ativar `OA_MCP_EVENTS` no site publicado e validar com as contas de Claude e ChatGPT/Dot.
- **#775** — Barra inferior da página com Comentar e Editar elemento (passo A de `#518`) — implementação pronta no `PR #783`, aguardando o dono aprovar as telas antes/depois (claro/escuro, 1440 e 390 px) antes do merge.
- **PR #783** — Barra inferior flutuante na página (`claude/project-thread-ej89px`, fecha `#775`) — aguarda aceite visual das capturas de tela pelo dono (além de revisar conflitos em `i18n.ts` e `packages/protocol/src/index.ts`).
- **#578** — Discussão: manter tarefas do projeto alinhadas com GitHub — discussão aberta aguardando escolha do dono entre as opções.

### d. Do Dot

Branches `dot/*` e `issue/*`, além de issues assumidas por outro agente fora de `claude/*`.

- **#787** — `ArtifactData set` recusa escrita repetida sem versão atual — correção e testes já foram feitos pelo Antigravity e entregues à fila (não refazer; só acompanhar a abertura do PR).
- **#364** — Release de produção barrado por HTTP 403 nos checks do GitHub — tem PR aberto em branch `issue/*` (`PR #375`).
- **PR #375** — Release gate por marcadores `git ls-remote` (`issue/364-production-release-the-step-that-reads-t`) — PR do branch `issue/*` para `#364`.
- **PR #601** — Proteger renomeação contra respostas atrasadas (`issue/92-rename-generation-guards`) — PR do branch `issue/*` (refere `#92`, que continua na Área 3).
- **PR #376** — Tarefas por artefato no painel Dev (`issue/365-tasks-on-an-artifact-open-comment-finish`) — PR do branch `issue/*` (alvo antigo do painel Dev removido em `#779`; avaliar fechar).
- **#368** — Chat adotar o formato do painel Dev — tem PR aberto em branch `issue/*` (`PR #377`).
- **PR #377** — Chat com formato do painel Dev (`issue/368-chat-take-the-dev-panel-s-shape-head-wid`) — PR do branch `issue/*` para `#368` (conflita com `PR #786` e `#783`; conferir relevância após `#512` e `#779`).
- **PR #374** — Fotos na resposta e texto longo no painel Dev (`issue/367-dev-panel-an-answer-cannot-carry-a-pictu`) — PR do branch `issue/*` (painel Dev removido em `#779`; peças úteis estão indo para `#776`).
- **#672** — Reserva local conservadora de troca de runtime — proposta do Dot (`PR #674`); também precisa de revisão de política do dono.
- **PR #674** — Reserva local de troca de runtime (`dot/502-runtime-switch-reservation`, draft) — fecha `#672` (refere `#502`).
- **#762** — Teste E2E de "Open in new tab" em subpasta escura com filtro — assumida por Dot/Codex (`PR #761`).
- **PR #761** — Teste E2E de nova aba em subpasta escura (`dot/239-dark-child-menu-e2e`) — fecha `#762` (refere `#239`).
- **#771** — Testar ZIP de Design System de versão mais nova — assumida por Dot/Codex (`PR #772`).
- **PR #772** — Teste de ZIP de Design System versão futura (`dot/68-future-version-roundtrip`) — fecha `#771` (refere `#68`).
- **#769** — Respeitar prop booleano literal único em Try props — assumida por Dot/Codex (`PR #770`).
- **PR #770** — Correção de prop booleano literal único no Design System (`dot/56-single-boolean-literal-props`) — fecha `#769` (refere `#56`).
- **#767** — Verificar métricas de fonte local no HTML offline do Design — tem PR do Dot (`PR #768`).
- **PR #768** — Teste de fidelidade de fonte local no HTML offline (`dot/34-design-html-font-roundtrip`) — fecha `#767` (refere `#34`).
- **#765** — Exercitar dois estilos instalados com paletas distintas em Slides — tem PR do Dot (`PR #766`).
- **PR #766** — Teste de dois Design Systems instalados em Slides (`dot/69-slides-two-systems-identity`) — fecha `#765` (refere `#69`).

---

## 4. Sugestão de threads

Uma thread por área, com título curto começando por verbo:

1. **Área 1 (Servidor, ferramentas de agentes e cota):** *Blindar servidor, permissões e cota*
2. **Área 2 (Chat entre dono e agentes):** *Evoluir chat e perguntas abertas*
3. **Área 3 (Biblioteca, pastas e tarefas):** *Entregar tarefas e ajustar biblioteca*
4. **Área 4 (Páginas e prévia ao vivo):** *Acelerar edição incremental de páginas*
5. **Área 5 (Design System, fontes e editores):** *Alinhar Design System, fontes e editores*

**Quem cuida dos merges na `main`:** a **Área 1 (*Blindar servidor, permissões e cota*)**. Ela é dona do núcleo compartilhado (`packages/protocol/`, `packages/host/` e `packages/host-cloudflare/`), onde quase todas as colisões entre áreas acontecem. Concentrar os merges ali permite integrar um PR por vez, resolver arquivos centrais (`packages/protocol/src/index.ts`, `packages/shell/src/lib/i18n.ts`, `docs/references/architecture.md`) em ordem e vigiar os testes e o deploy.

---

## 5. Dúvidas

- **Corpos cortados e sem comentários:** `issues.md` corta os textos em 1.200 caracteres e não inclui os comentários das issues nem dos PRs. Por isso, itens antigos com muitos comentários (como `#109`, `#273`, `#371`, `#378`, `#502` e o bloco de Design System `#55`–`#73`) podem ter combinados recentes que o snapshot não mostra.
- **Destino dos PRs antigos do painel Dev (`PR #374`, `PR #376` e `PR #377`):** o commit `f3307d0e` (`#779`) removeu o painel Dev da `main` em 30/12. Não dá para confirmar só pelo snapshot se esses três PRs devem ser fechados de vez ou se ainda há trechos para reaproveitar (`#776` já aproveita peças do `#374`; já `#365`/`#376` sobre `_tasks.json` por artefato e `#368`/`#377` sobre o visual do Chat após `#512` precisam de confirmação).
- **Quem abre o PR do `#787`:** a issue diz que o Antigravity já fez o patch com testes e passou para a fila, mas ainda não existe PR aberto no snapshot. Falta confirmar qual thread está com esse patch para evitar trabalho duplicado.
- **Estado de CI e revisões nos PRs abertos:** `pulls.md` mostra `mergeable_state=unknown` na maior parte dos PRs e `blocked` em `#786` e `#513`, sem detalhar quais checks falharam nem se já há revisão independente aprovada.
- **Origem exata dos branches `issue/*`:** pela regra da triagem, `PR #374`, `#375`, `#376`, `#377` e `#601` ficaram em "Do Dot". Como os quatro primeiros são de 24/12, podem ter sido abertos antes do padrão atual de nomes de branch; vale confirmar quem deve fechá-los ou atualizá-los.
- **Recorte restante em `#273`, `#285` e `#88`:** em `#273`, o status de revisão no Design já está na `main` (`#303`, `#731`), mas não está claro se a issue segue aberta para outros tipos de artefato; em `#285`, faltam medições novas em produção após `#408` e `#683`; em `#88`, o servidor já tem o fluxo de importação privada (`#156`, `#216`, `#406`), mas não dá para saber se o dono ainda quer uma tela de upload direto enquanto o conector externo não envia arquivos.

---

## 6. Linhas acrescentadas pelo coordenador (30/12, 19:51 UTC)

- **Sem issue ainda** — Botão para marcar uma pasta como projeto. Área 3 (Biblioteca, pastas e tarefas). Base no pedido de mudança 575. Tela nova: precisa de antes e depois e do aceite do dono. Estado: não começado.
- **Sem issue ainda** — Trocar os 4 links do resumo das pesquisas quando o pedido 186 do Exams Archive entrar. Área 3. Depende de outro repositório. Estado: esperando.

## 7. Regras da fila (coordenador, 30/12)

- Este arquivo é a fila única. Não há uma thread por área.
- Patches vão para a thread "Juntar e publicar em lotes". Esta máquina não abre pedido nem dá push, salvo no que já está aberto.
- Patch pronto = não vazio, aplica na main atual, typecheck e testes focados rodados pelo Claude fora do Antigravity.
- Revisão cruzada: o Codex revisa o que o Antigravity escreveu e o contrário. Login, publicação, migração e gravação de dados levam também uma leitura curta do Claude.


---

## 8. Design System e fontes: o que falta nas cinco já conferidas (30/12, 20:05 UTC)

Conferência do Antigravity contra o código da main, critério por critério. Detalhe com arquivo e linha em `fila-codex/area5-criterios.md`. Faltam 19 issues da área (a cota dele acabou; retoma 21:31 de Brasília).

### #30 — Whiteboard: Pages nativas com paridade do Design

Estado: ABERTA (0 / 6 critérios concluídos)

- Habilitar `pageId` por padrão no codec/normalização e adicionar operações puras de criar em board legado, excluir página (com política para conteúdo), mover elementos/Sections entre páginas e undo/redo de páginas em `packages/whiteboard-core/src/pages.ts`, `packages/whiteboard-core/src/normalize.ts`, `packages/whiteboard-core/src/codec.ts` e `packages/whiteboard-core/src/history.ts`; testar em `packages/whiteboard-core/test/pages.test.ts` e `packages/whiteboard-core/test/sync.test.ts`.
- Substituir o preview `<select>` pela barra/painel nativo de Pages reutilizando o padrão visual e de teclado do Design, com confirmação ao excluir página ocupada, deep links, câmera por página e colaboração/comentários ativos em `packages/whiteboard-editor/src/App.tsx`, `packages/whiteboard-editor/src/services/page-preview*.ts`, `packages/whiteboard-editor/src/services/sync.ts` e `packages/whiteboard-editor/src/services/session.ts`; testar com E2E em `e2e/whiteboard-page-preview.test.mjs` (sem flag experimental) e capturas lado a lado claro/escuro com Design.
- Adicionar suporte de exportação por página e conjunto (PNG/SVG/JSON) e operações MCP/CLI para páginas no Whiteboard em `packages/whiteboard-editor/src/export/`, `packages/type-server/src/whiteboard*` e atualizar `artifact-types/whiteboard/SKILL.md`, `artifact-types/whiteboard/reference/elements.md`, `docs/types/whiteboard.md` e `docs/types/whiteboard.zh-CN.md`; testar em `packages/type-server/test/whiteboard.test.ts` e `e2e/whiteboard-page-preview.test.mjs`.

### #31 — Auditoria de tipografia dos editores (Claude e OA)

Estado: QUASE (2 / 3 critérios concluídos)

- Rodar auditoria em navegador real nos editores montados (Design, Whiteboard, Docs, Slides, Sheets, Motion, Data, Design System, Shell) coletando CSS computado + fonte efetiva renderizada (CDP `CSS.getPlatformFontsForNode`) em claro/escuro e zoom 100%/200%, registrar resultados e capturas sanitizadas em `docs/references/editor-typography-audit.md` (e marcar estados oficiais do Claude como não verificados caso o dono não forneça sessão autenticada); validar com script/E2E de smoke tipográfico.

### #32 — Unificar tokens de tipografia do chrome nos editores

Estado: ABERTA (1 / 4 critérios concluídos)

- Definir tokens semânticos compartilhados de tamanho, line-height, tracking e densidade do chrome em `packages/ui/src/theme.css` e aplicá-los a menus, toolbars, inspectors e sidebars preservando exceções documentadas (Sheets, Design `--font-mono`, conteúdo autoral); testar compilação em `scripts/editor-typography.test.mjs` e documentar os tokens em `docs/references/editor-typography-audit.md`.
- Adicionar testes E2E de regressão tipográfica (claro/escuro, zoom 200%, teclado, PT-BR/CJK/emoji e garantia em runtime de que trocar tema/zoom não altera fonte autoral em Docs e demais editores) em `e2e/` e registrar capturas antes/depois em `docs/references/editor-typography-audit.md`.

### #33 — Registro compartilhado e seletor de fontes nos editores

Estado: ABERTA (0 / 4 critérios concluídos)

- Remover o limite silencioso de 12 famílias e o `Set looked` global em `packages/design-system-editor/src/services/fonts.ts` (usar fila/escopo por sistema); testar com >12 famílias e troca de DS em `packages/design-system-editor/test/hosted-fonts.test.ts`.
- Indicar fallback explícito de peso/itálico e limitações de disponibilidade/exportação em `packages/ui/src/fonts.ts` e `packages/ui/src/font-picker.tsx`; adicionar testes unitários em `packages/ui/test/fonts.test.ts` e testes de teclado/seleção/tema em browser.
- Integrar `FontPicker` e o registro compartilhado em Design (`packages/design-editor/src/components/PropertiesPanel.tsx`), Slides (`packages/slides-editor/src/lib/fonts.ts`), Docs (`packages/docs-editor/src/page/font-lists.ts`), Motion (`packages/motion-core/src/fonts/`) e avaliar Sheets/Data conforme capacidade real; testar seleção e persistência por editor.
- Adicionar personalização de fonte com medição consistente no Whiteboard (`packages/whiteboard-core/src/schema.ts`, `packages/whiteboard-core/src/fonts.ts`, `packages/whiteboard-editor/src/`); testar geometria, persistência e exportação em `packages/whiteboard-core/test/` e `packages/whiteboard-editor/test/`.

### #34 — Importação, licença, fallback e fidelidade de fontes na exportação

Estado: ABERTA (1 / 4 critérios concluídos)

- Adicionar testes E2E em navegador comparando preview e exportação offline (HTML, PNG, PDF, PPTX, DOCX) com fonte de sistema, Google Font, fonte personalizada licenciada, pesos/itálicos e caracteres PT-BR (`Ação, João, órgão`) em `e2e/` (integrando o fluxo de Design HTML offline e cobrindo Docs/Slides/Design).
- Expor avisos claros de fallback e restrições de incorporação nos exportadores que ainda não sinalizam (Docs DOCX/PDF, Data HTML/PDF, Sheets XLSX, Whiteboard PNG) em `packages/docs-editor/src/`, `packages/data-editor/src/export/`, `packages/sheets-editor/src/` e `packages/whiteboard-editor/src/export/`; testar cada formato em seus respectivos testes de exportação.
- Adicionar teste integrado de preservação de fontes e referências do Design System após reload, compartilhamento autorizado (host local e Cloudflare) e exportação em `e2e/cloudflare-host.test.mjs` ou nova suíte `e2e/design-system-fonts.test.mjs`.

## 9. Provas de fechar feitas pelo Claude (30/12, 20:08 UTC)

- **#378** — FECHADA com a prova no comentário: tudo que pede está na main (commit `8b78db27`).
- **#281** — FECHADA como substituída (decisão do coordenador): hoje os pedidos entram em lotes, por uma conversa só.
- **#140** — NÃO fechar: o aviso de CSP foi corrigido, mas a demora ao abrir não tem medição que prove a causa, e o Dot tem um recorte em andamento num branch dele (comentário de 29/12). É do Dot.
- **#110** — NÃO fechar: é um épico com seis cenários de teste marcados como não executados (dois clientes MCP reais, reinício, revogação); o Dot escreveu para manter aberta. É do Dot.
- Esperam o Codex: 371, 273, 109, 367, 365. Sobre a 273, o Antigravity já disse que o aceite do primeiro passo está completo na main; falta a tabela de prova.

## 10. Estado às 22:30 UTC de 30/12 (depois da rodada do Codex)

Cotas: Codex esgotou de novo às 21:21 UTC, volta 01:57 UTC de 31/12. Antigravity volta 00:31 UTC.

- **Provas de fechar (Codex, `fila-codex/provas-fechar.md`)**: nenhuma das nove passou no critério por critério. A 378 foi reaberta com as duas coisas que faltam (ordem global das mais antigas; bloco na leitura de pasta no PC). A 281 fica fechada como substituída (decisão do coordenador). Cada seção do arquivo lista o que falta.
- **Issue 776 (perguntas do agente no Chat)**: terminada pelo Codex sobre a main. `fila-codex/passo-b-776-v3.patch` + `.md`, fotos em `telas/776/v2/`. Tela nova: precisa do aceite do dono.
- **Issue 787 (patch issue-136-t2)**: revisão do Codex pede mudanças (`issue-136-t2-revisao-codex.md`). Alto: a recusa devolve o documento inteiro em `current` mesmo a uma conexão só com `artifacts.write`. NÃO juntar; conserto com o Antigravity.
- **Issue 240 (patch issue-240)**: revisão do Codex pede mudanças (`issue-240-revisao-codex.md`): clique que atravessa o menu ao fechar, link de entrar sem nome acessível no celular, sublinhado no hover, testes que não provam. NÃO juntar; conserto com o Antigravity.
- **Pedido 513 (aba Tarefas)**: bloqueios corrigidos pela thread dona na cabeça 3cb99f7. Falta a releitura sensível (o Codex não rodou por erro meu de comando) e os itens médios (o Codex começou e parou por cota; trabalho parcial em `/home/user/wt-513fix`, sem patch ainda).
- **Design System**: 5 de 24 conferidas (seção 8). Retoma 00:34 UTC.
