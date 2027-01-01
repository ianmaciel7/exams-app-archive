# Provas para as nove issues

Leitura estática de main em `b3934a99 Daemon: share one in-flight hello between overlapping link.requests checks (#774)`. Li código e asserções. Não executei testes, navegador, builds ou serviços. Os caminhos partem da raiz do repositório. Cada seção traz os assuntos dos commits citados. Em linhas com **falta**, o commit identifica o limite encontrado ou a parte já entregue. “Falta prova” indica um aceite sem verificação suficiente.

Os nomes issue-N.md abaixo se referem a `task-input/fechar/issue-N.md`. A pasta `task-input/fechar` só contém os nove relatos e a lista de alegações. Não há texto das issues #776, #510, #513, #285, #137 ou #565 para conferir o que assumiram. Um comentário de encaminhamento na origem prova a intenção. Para fechar como repetida, seria preciso localizar cada pendência no destino. Não consultei a rede.

## #378 — Pendências do agente

**Veredito: NÃO FECHAR**. A ordem vale por lote. Em packages/host/test/mcp-waiting.test.ts:249-256, a primeira página vem vazia e o único comentário aparece na segunda, após 40 dos 43 artefatos. O pedido exige as mais antigas primeiro sem essa ressalva. No computador, a consulta por pasta existe, mas não encontrei o bloco automático na leitura da pasta.

**Prova**

| O que pede | Onde está em main | Commit | ok / falta |
|---|---|---|---|
| Consulta única e chat dirigido sem confirmação | packages/host/src/core/mcp/tools.ts:975-999 e waiting.ts:56-76 filtram conexão, pessoa, concessão e recibo vazio. `packages/host/test/mcp-waiting.test.ts:232` — two agents, one conversation: asked, found without being told where, answered, and gone once acknowledged | `8b78db27` | ok |
| Pedidos ainda livres | packages/host/src/core/mcp/waiting.ts:81-98 consulta pedidos do dono. `packages/host/test/mcp-waiting.test.ts:214` — finds the one request of a folder behind any number of others | `8b78db27` | ok |
| Comentários abertos enviados e sem resposta | packages/protocol/src/waiting.ts:122-132 e packages/daemon/src/waiting.ts:21-26. `packages/daemon/test/waiting.test.ts:87` — a real CommentStore thread keeps the person name and ignores an agent reply when re-sent | `8b78db27` | ok |
| Notas pendentes e perguntas abertas | packages/protocol/src/waiting.ts:136-162 e packages/host/src/core/mcp/waiting.ts:126-153. Perguntas indicam quem responde. `packages/host/test/mcp-waiting.test.ts:81` — gives everything that waits, oldest first, with who has to move, and changes nothing | `8b78db27` | ok |
| Instruções da pasta e nota de passagem | packages/host/src/core/mcp/tools.ts:1012-1027,1256 inclui instruções e mantém a nota na leitura. Local em packages/daemon/src/tools.ts:818-837. `packages/daemon/test/waiting.test.ts:147` — a library folder gives its artifacts only, with its instructions; a published one is left to its site | `8b78db27` | ok |
| Bloco ao ler ou abrir artefato | packages/daemon/src/tools.ts:1705,1785 e packages/host/src/core/mcp/tools.ts:764,1876. `packages/host/test/mcp-waiting.test.ts:269` — shows it on opening and reading an artifact and a folder, with the folder’s instructions on asking | `8b78db27` | ok |
| Bloco ao consultar pasta | No site, packages/host/src/core/mcp/tools.ts:1256. Localmente, packages/daemon/src/daemon.ts:4151-4153 lista as pastas sem bloco. packages/daemon/src/tools.ts:793-816,858-861 oferece filtro explícito e bloco por artefato. `packages/daemon/test/waiting.test.ts:147` — a library folder gives its artifacts only, with its instructions; a published one is left to its site só pede waiting. | `8b78db27` | falta |
| Mais antigas primeiro em toda a coleção | packages/host/src/core/mcp/tools.ts:991-999 começa pelos artefatos mais novos. packages/protocol/src/waiting.ts:223-236 ordena só os já lidos. docs/agent-guide.md:220 admite item mais antigo na página seguinte. `packages/host/test/mcp-waiting.test.ts:248` — looks into 40 artifacts at a time and says how far it came; one that fails is named | `8b78db27` | falta |
| Limite e aviso de continuação | packages/protocol/src/waiting.ts:19-25,209-214,229-251 limita a 20 por padrão, máximo 50, bloco de 5, com more e cursor. `packages/host/test/mcp-waiting.test.ts:191` — pages through everything once, oldest first, and refuses a cursor or limit that is none | `8b78db27` | ok |
| Acesso existente e isolamento, sem pistas | packages/host/src/core/mcp/tools.ts:976-989 e waiting.ts:58-72. `packages/host/test/mcp-waiting.test.ts:124` — never gives another person’s items, nor any hint of them, `packages/host/test/mcp-waiting.test.ts:149` — a place in a chat is one connection’s, on one artifact, while it may be used, `packages/daemon/test/waiting.test.ts:114` — what waits for another session is not given, until that session is gone e `packages/daemon/test/waiting.test.ts:138` — outside the workspace an artifact answers as one that is not there | `8b78db27` | ok |
| Sem confirmar, tomar pedido, acordar ou avisar | packages/host/src/core/mcp/tools.ts:645 e packages/daemon/src/tools.ts:712-725 separam a consulta do consumo. `packages/host/test/mcp-waiting.test.ts:81` — gives everything that waits, oldest first, with who has to move, and changes nothing e `packages/daemon/test/waiting.test.ts:102` — what is in the inbox is shown and stays, until a call takes it | `8b78db27` | ok |
| Guias em dois idiomas | docs/agent-guide.md:209-224 e docs/agent-guide.zh-CN.md:220 | `8b78db27` | ok |
**Commits**

- `8b78db27` An agent can ask what is waiting for it, on current main (#378) (#586)

**Comentário em inglês**

> The waiting API and hosted folder block landed in 8b78db27. The guide explicitly allows older items on later pages. Please keep this open for global ordering and the automatic local folder summary.

## #371 — Prévia dentro do produto

**Veredito: NÃO FECHAR**. Faltam o acesso pela página inicial sem terminal e o isolamento dos dados reais durante a execução.

**Prova**

| O que pede | Onde está em main | Commit | ok / falta |
|---|---|---|---|
| Listar propostas abertas com título, roteiro e botão | scripts/preview-hub.mjs:109-123,140 consulta até 100 PRs do repositório. scripts/preview-hub.html:208-230 monta os cartões. `scripts/preview-hub.test.mjs:120` — refresh lists the changes, asks once for each author, and keeps the list when GitHub fails | `99210702` | ok |
| Início do produto mostra a lista e leva à prévia | package.json:23 inicia um programa à parte. Busca por preview-hub em packages/ sem integração. Reabertura em issue-371.md de 24/12 às 23h21 UTC. | `99210702` | falta |
| Abrir aplicação interativa | scripts/preview-pr.mjs:590-609 compila e serve home.mjs. `scripts/preview-hub.test.mjs:139` — a start goes through each state to a preview that can be opened, then stopped simula o processo. `scripts/preview-hub.test.mjs:377` — page shows running commit SHA, flags moved heads, enables reopening, and preserves distrust confirmation distingue versões. | `99210702` `eaaa9faa` | ok |
| Só exemplos, sem acesso aos dados reais | scripts/preview-pr.mjs:186-189,597-609 executa instalação, build e servidor do PR na conta local. A escolha dos exemplos não isola os processos. | `99210702` | falta |
| Explicar mudanças só do site | scripts/preview-hub.html:221-222. `scripts/preview-hub.test.mjs:111` — describe says when what changed is only on the hosted site | `99210702` | ok |
| Explicar falha de compilação | scripts/preview-hub.html:197-199 mostra etapa, motivo e log. `scripts/preview-hub.test.mjs:180` — a failed build says why, with the end of what it printed, and another can start | `99210702` | ok |
| Avisar sobre fork e exigir sim para o SHA mostrado | scripts/preview-hub.html:161-174 e scripts/preview-hub.mjs:101,282-293. `scripts/preview-hub.test.mjs:232` — code from outside runs only with a yes for the commit that was shown e `scripts/preview-hub.test.mjs:242` — what GitHub says at the click decides, not the list: a moved, distrusted or closed one does not run | `99210702` | ok |
**Commits**

- `99210702` Previews page: see the open changes on your computer and open a running one with a click (#382)
- `eaaa9faa` fix(preview-hub): track running commit SHA and flag outdated heads (#559)

**Comentário em inglês**

> The local hub lists PRs and checks the confirmed commit. The home page still needs an entry point, and the build and example server run under the local account. Keep step 2 and data isolation open.

## #273 — Revisão de artboards no Design

**Veredito: NÃO FECHAR**. Interpretei “não pode aprovar” como restrição do produto. A regra para o agente está escrita. Falta garantir no produto que só uma pessoa possa aprovar. O teste de aprovação manual cobre um registro incompleto.

**Prova**

| O que pede | Onde está em main | Commit | ok / falta |
|---|---|---|---|
| Nenhum, pronto, aprovado e limpar pelo menu | packages/design-editor/src/components/CanvasMenu.tsx:466 e packages/design-editor/src/lib/board-review.ts:45-47. `packages/design-core/test/review.test.ts:35` — marks an artboard ready for review, and clears it by removing the key | `29c0c13d` `98a2f70e` | ok |
| Selo junto ao título para quem abre, inclusive em leitura | packages/design-editor/src/components/Overlay.tsx:236 e packages/design-editor/src/lib/overlay.ts:18-21 usam o mesmo canvas. Sem condição de edição no selo. `packages/design-editor/test/overlay.test.ts:26` — shows ready chrome before source loads without showing unverified approval chrome. `e2e/design.test.mjs:6091` — artboard review survives reload and shows changes against the approved source verifica o título, sem segunda sessão. | `29c0c13d` `a7a8238d` | ok |
| Persistir após recarga | packages/design-core/src/canvas.ts:91 e e2e/design.test.mjs:6125-6143. `packages/design-core/test/review.test.ts:84` — survives a save and reload of the canvas | `959233b3` `29c0c13d` | ok |
| Agente lê o canvas e marca pronto | artifact-types/design/reference/revising.md:65-74 e packages/design-core/src/review.ts:71-75,100-101. `packages/design-core/test/review.test.ts:35` — marks an artboard ready for review, and clears it by removing the key | `29c0c13d` | ok |
| Agente não pode aprovar | packages/design-core/src/review.ts:71-75,92-105 compara conteúdo sem verificar autor. `packages/design-core/test/review.test.ts:141` — says an approval written by hand is not one só testa ausência de fingerprint. `packages/design-core/test/review.test.ts:117` — accepts an approval that still matches its artboard aceita o registro correspondente. Falta recusa por identidade. | `29c0c13d` | falta |
| Edição invalida o selo de aprovação | packages/design-core/src/review.ts:75,122-123 e e2e/design.test.mjs:6135-6141. `packages/design-core/test/review.test.ts:50` — records what was approved, so a later edit shows as changed since | `29c0c13d` `959233b3` | ok |
**Commits**

- `29c0c13d` Design: mark an artboard ready for review or approved (#303)
- `98a2f70e` Keep ready and clear actions available while artboard source loads (#273) (#706)
- `a7a8238d` Show the ready-for-review badge before source loads (#667)
- `959233b3` Test artboard review persistence and changed badge after reload (#273) (#731)

**Comentário em inglês**

> The reload test in 959233b3 covers ready, approved, changed and cleared badges. The reader verifies the board content only. Keep this open for enforcement and a test that an agent cannot grant approval.

## #109 — Visão geral e passagem do projeto

**Veredito: NÃO FECHAR**. Faltam revisões históricas selecionáveis, prova de acesso e revogação com dois papéis e a validação de interface da matriz.

**Prova**

| O que pede | Onde está em main | Commit | ok / falta |
|---|---|---|---|
| Pasta existente, objetivo e instruções do dono | packages/daemon/src/folders.ts:596-639 oferece descrição e instruções. No site, packages/host/src/core/mcp/tools.ts:1256. `packages/host/test/folder-instructions.test.ts:26` — only the folder’s own owner writes them; its people read them; the audit holds no text | `7a45d2b8` `050d2164` | ok |
| Fixar por função e ID sem copiar arquivos, reordenar e recarregar (T109-1) | packages/daemon/src/folders.ts:465-473,623,656-659. `packages/daemon/test/folders-refs.test.ts:33` — folder refs: pinned, reordered and removed in the order given, kept by id across a fresh read of folders.json | `7268ff66` | ok |
| Decisões, dúvidas, fontes e próximo teste persistem na pasta sintética | packages/daemon/src/folders.ts:208-245,660-662. `packages/daemon/test/folders-checkpoint.test.ts:31` — folder checkpoint: recorded with its references, kept across a fresh read, shown as the current state of each source | `47ab73b6` | ok |
| Renomear ou mover sem trocar o ID nem manter a página inicial indevida (T109-2) | packages/daemon/src/folders.ts:469-497. `packages/daemon/test/folders-refs.test.ts:75` — folder refs: a rename or a move leaves the reference resolving to the same artifact; the home page keeps its own rule e `packages/daemon/test/folders-checkpoint.test.ts:31` — folder checkpoint: recorded with its references, kept across a fresh read, shown as the current state of each source | `7268ff66` `47ab73b6` | ok |
| Selecionar e abrir revisão histórica distinta da atual | packages/daemon/src/folders.ts:477-497 sempre devolve current. A comparação de conteúdo não guarda a versão anterior. `packages/daemon/test/folders-checkpoint.test.ts:138` — folder checkpoint: each source says whether its content changed since the checkpoint was recorded, or that it is not known | `99032d1c` | falta |
| Avisar sobre revisão não suportada sem trocar pela atual | packages/daemon/src/folders.ts:233-241 rejeita o pedido e mantém a passagem anterior. `packages/daemon/test/folders-checkpoint.test.ts:237` — folder checkpoint: unavailable revision leaves the previous handoff intact | `56de9a85` | ok |
| Mostrar fonte, alteração ou incerteza e copiar resumo sem presumir leitura (T109-4) | packages/library-page/src/components/FolderHandoff.tsx:20-25,50-92. `packages/library-page/test/folder-handoff.test.ts:66` — shows a checkpoint without references, and its summary is the CLI’s text word for word e `packages/library-page/test/folder-handoff.test.ts:93` — a source says its role, or that it is no longer a reference, and whether it changed or is not available | `050d2164` | ok |
| Respeitar permissões, testar dono, leitor e revogação (T109-3) | packages/host/src/core/mcp/tools.ts:1256 devolve nota e instruções. `packages/host/test/folder-instructions.test.ts:116` — another person’s agent gets them as the owner’s information, and none from a folder that person cannot see testa instruções. Não há ali teste de referência fixada com permissão revogada e título privado. | `dc058884` `7a45d2b8` | falta |
| Fonte removida ou indisponível sem título ou conteúdo (T109-5) | packages/daemon/src/folders.ts:469-497. `packages/daemon/test/folders-refs.test.ts:90` — folder refs: an artifact in the trash or gone shows that state without its title, and is still reordered or removed e `packages/library-page/test/folder-handoff.test.ts:86` — an available one by its title; one that is not, by its id only, never a title it may carry | `7268ff66` `050d2164` | ok |
| Desafixar sem alterar, mover, publicar ou apagar o original | packages/daemon/src/folders.ts:656-662 só muda a pasta. `packages/daemon/test/folders-refs.test.ts:123` — folder refs: removing a reference, or deleting the folder, changes no artifact | `7268ff66` | ok |
| Celular, teclado, foco e lista longa (T109-6) | packages/library-page/src/components/FolderHandoff.tsx:28-92 apresenta listas e botão. `packages/library-page/test/folder-handoff.test.ts:47` — groups references by role in the protocol order, keeping the person’s order within a role verifica ordem. Faltam cenário visual, foco e captura exigida. | `050d2164` | falta |
**Commits**

- `7a45d2b8` Folder instructions: one text every agent working in a library folder receives (#295)
- `050d2164` Library: a folder's page shows its references and handoff checkpoint (#370)
- `7268ff66` Pin artifact references by role on a library folder (#109)
- `47ab73b6` Library folders: a handoff checkpoint over the pinned references
- `99032d1c` Library folders: say which checkpoint sources changed since it was recorded (#267)
- `56de9a85` Reject unavailable checkpoint source revisions before URL normalization (#733)
- `dc058884` feat(folders): a hand-off note on a site's folder (#335)

**Comentário em inglês**

> Folder references survive moves, and 56de9a85 rejects unavailable revisions. Checkpoints still expose current sources only. Keep historical selection, owner/viewer revocation coverage and the mobile keyboard scenario open.

## #281 — Regra permanente de merge

**Veredito: NÃO FECHAR**. A própria issue manda mantê-la aberta. O comentário de 23/12 às 21h52 UTC ajusta o ritmo para lotes. A regra atual de espaçar builds é diferente. Aqui a prova é documental e vem dos fluxos de CI. Não há teste local das decisões de merge.

**Prova**

| O que pede | Onde está em main | Commit | ok / falta |
|---|---|---|---|
| Todos os checks verdes e sem conflito com main | AGENTS.md:50,56-58,95 descreve CI, atualizar ao assumir e veto específico. Falta a condição geral no momento do merge. | `c667a3d7` | falta |
| Revisão independente de todo PR e correções respondidas | AGENTS.md:68,82-95 exige registrar achados e revisão independente em arquivos sensíveis. Falta a exigência completa para todos. | `c667a3d7` | falta |
| Vínculo com a issue | AGENTS.md:61-72 e .github/workflows/pr-linked-issue.yml:67-97 verificam também o ramo e ressalvam PRs antigos. | `d5bc318c` | ok |
| Autor faz squash assim que pronto no próximo lote, um de cada vez | AGENTS.md:109-111 pede espaço entre merges. Não encontrei regra de squash pelo autor nem de lotes. | `c667a3d7` | falta |
| Atualizar o ramo seguinte antes de integrar | AGENTS.md:56-58 cobre o início da tarefa. Falta repetir antes do próximo merge. | `c667a3d7` | falta |
| Reabrir com o que sobra após entrega parcial | AGENTS.md:65-66 orienta abrir sub-issue antes. Falta a instrução de reabertura com saldo. | `c667a3d7` | falta |
| Esperar publicação do commit antes de anunciar | AGENTS.md:109-111 e deploy/cloudflare/RELEASE-VALIDATION.md:24 exigem conferir o build de produção do commit. | `c667a3d7` | ok |
| 26 PRs, sem rebase ou envio forçado durante revisão, corrigir e responder antes de integrar | AGENTS.md:101-108 protege ramos alheios. O histórico local não comprova a fila, revisões, checks ou ações durante a revisão dos 26. | `c667a3d7` | falta |
| Manter a regra aberta | task-input/fechar/issue-281.md:17-20,35. A instrução explícita continua valendo independentemente dos 26 PRs. | — | ok |
**Commits**

- `c667a3d7` AGENTS.md: working beside other agents, a working method, and cleanup (#607)
- `d5bc318c` ci: run the linked-branch script on new issues and check pull requests for a linked issue

**Comentário em inglês**

> The issue explicitly says it stays open. The repository documents linked issues and publication checks, but the later batch instruction and the full author review and squash procedure are still missing. Keep this standing rule open.

## #367 — Foto e texto longo nas respostas

**Veredito: NÃO FECHAR**. O comentário final em issue-367.md:37-41 encaminha foto e texto longo para #776. Falta confirmar lá o conjunto completo, inclusive limites, rascunho e comportamento das duas interfaces retiradas.

**Prova**

| O que pede | Onde está em main | Commit | ok / falta |
|---|---|---|---|
| Adicionar ou colar foto, ver miniatura e remover na resposta | packages/shell/src/shell/components/AskPane.tsx:206,838-855,882-884 faz isso em mensagens do Chat. packages/server-sdk/src/frame/dev.ts:113-124 não aceita foto na resposta à pergunta. `packages/server-sdk/test/frame-dev.test.ts:764` — takes {id, answer, if_match}, trims the answer, and takes no other field | `8bba2d70` `2421457b` | falta |
| Salvar fotos como nos comentários, mesmos limites e leitura pelo agente | packages/server-sdk/src/frame/dev-notes.ts:73-90 aceita photos. packages/server-sdk/src/frame/core.ts:992 usa outro formato para respostas. `packages/server-sdk/test/frame-dev.test.ts:816` — writes `answer` and `answeredAt` and nothing else; the question leaves the list; open views hear of it. Chat usa images em packages/host/src/core/mcp/chat.ts:114. | `9f7f1807` `2421457b` `8bba2d70` | falta |
| Um limite maior compartilhado entre servidor, resposta e comentário, inclusive na página | packages/server-sdk/src/frame/dev.ts:91,122 e dev-notes.ts:24 têm constantes separadas de 4.000. packages/protocol/src/library.ts:703 limita Ask a 8.000 bytes. Nenhuma prova dos 40.000 alegados. `packages/server-sdk/test/frame-dev.test.ts:773` — refuses an answer that is not text, is blank or is too long; an id that is not one; an if_match that is not a sha256 | `2421457b` `9f7f1807` `ebf8e032` | falta |
| Manter todo o texto, indicar excesso exato e impedir envio | packages/shell/src/shell/components/AskPane.tsx:570-576,847-855,911 bloqueia envio no Chat com aviso genérico. packages/server-sdk/src/frame/dev.ts:280 ainda corta a exibição histórica. | `8bba2d70` `2421457b` | falta |
| Preservar rascunho quando a lista mudar | packages/shell/src/shell/components/AskPane.tsx:385-389,429-430 separa rascunho do histórico. `packages/shell/test/ask-draft.test.ts:37` — a page without a Dev panel keeps nothing, and a send that ends later touches no newer draft trata desmontagem. Falta teste de atualização da lista de perguntas com resposta pendente. | `f3307d0e` `8bba2d70` | falta |
| Funcionar lado a lado e em janela própria | packages/server-sdk/src/frame/core.ts:1128-1129 removeu o painel e manteve rotas. `packages/server-sdk/test/frame-page.test.ts:276` — a page that declares `dev` opens with no Dev panel (#518), and its owner still reads the questions. Falta confirmar substituição ou dispensa no destino. | `f3307d0e` | falta |
**Commits**

- `8bba2d70` Chat: one conversation, participants in the head, and no "confirm receipt" button (#512)
- `2421457b` feat(frame): Dev panel: the owner answers an open question (server route)
- `9f7f1807` feat(frame): notes in the Dev panel, written by the owner and answered by the agent
- `ebf8e032` Count Ask and comment limits in UTF-8 bytes, as claude.ai does
- `f3307d0e` Page: take the Dev panel and its Dev button out (#779)

**Comentário em inglês**

> The Dev panel was removed in f3307d0e. The answer route still accepts text only, with a 4,000-character limit. Please confirm the full photo, overflow and draft requirements in #776 before closing as a duplicate.

## #365 — Tarefas por artefato

**Veredito: NÃO FECHAR**. O comentário em issue-365.md:96-100 indica #510 e #513 para a aba do site e recomenda levar histórico e vínculo. Não comprova que esses destinos assumiram as demais regras.

A busca em main por `task_create`, `task_list` e `_tasks.json` não encontrou implementação nem testes. O comentário de 28/12 relata testes de um ramo sem merge. Nas linhas abaixo, o contrato de comentários é o ponto de comparação.

**Prova**

| O que pede | Onde está em main | Commit | ok / falta |
|---|---|---|---|
| Número T-n por artefato, crescente e único mesmo em duas criações simultâneas | packages/protocol/src/tools.ts:81,343-355 não expõe criação de tarefa. Falta contador persistente e teste concorrente. | `a6cd3e3d` | falta |
| Arquivo _tasks.json v1 com next, título, estado, autor, datas e histórico | packages/server-sdk/src/frame/core.ts:946 lê documentos de andamento de packages/server-sdk/src/frame/dev.ts:57,233. Falta o arquivo por artefato. | `3feae07d` | falta |
| Criar aberta e passar a fazendo só no primeiro comentário de agente | packages/protocol/src/tools.ts:81,584 só enumera operações de comentário. Faltam transições e teste de comentário humano. | `a6cd3e3d` | falta |
| Concluir e reabrir sem gravar repetição | packages/protocol/src/tools.ts:343-355 trata thread. Faltam feita, volta a aberta e testes de repetição. | `a6cd3e3d` | falta |
| Histórico só pelo servidor, uma entrada por mudança com antes/depois, gravação conjunta, sem edição ou exclusão | packages/host/src/core/mcp/tools.ts:211-220 não oferece tarefa. Falta histórico atômico e teste de autoria da gravação. | `4fba25c8` | falta |
| Não sobrescrever arquivo ilegível ou histórico incoerente | Sem armazenamento de tarefas em main. O caso adicional consta em issue-365.md no comentário de 25/12. Falta teste integrado. | — | falta |
| Servidor substitui by, verifica dono, agente ou visitante e origem site, link ou computador. declared é só rótulo | packages/protocol/src/tools.ts:343-355 não define identidade de tarefa. Faltam validação e rótulo “diz ser”. | `a6cd3e3d` | falta |
| Bloquear escrita por publish, ArtifactData, página e sincronização | Sem regra ou teste encontrado para _tasks.json nesses quatro caminhos. A reserva genérica do prefixo não prova o conjunto. | — | falta |
| Não copiar, compartilhar na web nem servir pela página | Nenhum teste específico de exclusão do arquivo nas três saídas. | — | falta |
| Cinco ações no ArtifactComments sem exigir tarefa para editar | packages/protocol/src/tools.ts:81,584 e packages/daemon/src/tools.ts:703. Faltam task_list, task_create, task_comment, task_finish e task_reopen. | `a6cd3e3d` | falta |
| Lista ao vivo para dono no topo de Andamento, com horários, quadro e teclado preservados | packages/server-sdk/src/frame/core.ts:1128-1129. `packages/server-sdk/test/frame-page.test.ts:276` — a page that declares `dev` opens with no Dev panel (#518), and its owner still reads the questions. O painel saiu. Falta confirmar a alternativa do site. | `f3307d0e` | falta |
| Editor altera, quem lê comentários lista, demais sem acesso | packages/host/src/core/mcp/tools.ts:211-220 trata comentários. Faltam permissões e testes de tarefas por papel. | `4fba25c8` | falta |
| Operações e testes locais, Node e Cloudflare, outros tipos via ferramenta | packages/daemon/src/tools.ts:703 e packages/host/src/core/mcp/tools.ts:621 encaminham comentários. Falta a suíte de tarefas nos três ambientes. | `3d584d01` `a6cd3e3d` | falta |
| Explicar alcance da tela, limite da proteção no disco e histórico importado | docs/types/page.md:17 explica a remoção. Faltam os limites e o comportamento de importação de tarefas. | `f3307d0e` | falta |
| Guias mandam abrir antes de editar e comentar durante o trabalho | docs/agent-guide.md:209-224 e packages/daemon/src/tools.ts:1254 tratam pendências e comentários. Sem task_create nos guias e skills. | `8b78db27` | falta |
**Commits**

- `a6cd3e3d` Initial commit: Open Artifact (formerly baoyu-design)
- `f3307d0e` Page: take the Dev panel and its Dev button out (#779)
- `3feae07d` feat(frame): Dev panel: the owner reads the agent's work (server route)
- `4fba25c8` docs: generate a local vs hosted action matrix from the code (#121)
- `3d584d01` Add a cloud host: publish artifacts to a site of your own, on one Node process or on Cloudflare
- `8b78db27` An agent can ask what is waiting for it, on current main (#378) (#586)

**Comentário em inglês**

> The panel is gone, but ArtifactComments still exposes only comment operations. The proposed move to #510 and #513 mentions history and artifact links. Please confirm ownership of the lifecycle, permissions, storage guarantees and three-runtime tests before deduplicating.

## #140 — Abertura do Exams App e Console

**Veredito: NÃO FECHAR**. Faltam verificar a abertura original sem F5, tratar IPv6 configurado e concluir a investigação separada dos avisos. As medições ligadas a #285 não comprovam que a issue cobre tudo isso.

**Prova**

| O que pede | Onde está em main | Commit | ok / falta |
|---|---|---|---|
| Abrir Fase 1 sem ficar carregando nem exigir F5 | packages/shell/src/shell/bridge.ts:133-142 sinaliza atraso e continua esperando. `packages/shell/test/frame-load-timeout.test.ts:89` — shows the page when its load comes late e `packages/shell/test/frame-load-timeout.test.ts:98` — shows the page when its report comes late simulam chegada tardia. Falta o caso real no Brave/Windows. | `c215b872` `c021b513` | falta |
| Evitar recarga por evento do frame anterior | packages/shell/src/shell/bridge.ts:188-189 cancela o temporizador. `packages/shell/test/frame-load-timeout.test.ts:227` — does not reload a replacement frame for the old frame’s files_changed | `407adf29` | ok |
| Separar tempo do servidor do carregamento observado | packages/host-cloudflare/src/frames.ts:544-572 mede as fases. `packages/host-cloudflare/test/page-room.test.ts:353` — says in Server-Timing how long each phase of a page's answer took, names and durations only (#285). Não há medição de ponta a ponta do caso nem comparação com Docs, Whiteboard e Design System. | `86cbced7` `fef4bd37` | falta |
| CSP padrão sem fonte IPv6 inválida | packages/host/src/core/app/security.ts:221-226 usa localhost e IPv4. `packages/host/test/site-sample.test.ts:51` — connect-src: the listed endpoints, else https (and this computer's http), nothing when off verifica a ausência de colchetes. | `e2058ca7` | ok |
| IPv6 configurado citado na reabertura | packages/host/src/core/config.ts:469-475 e packages/host/src/core/app/security.ts:224 juntam endpoints configurados diretamente. `packages/host/test/site-sample.test.ts:51` — connect-src: the listed endpoints, else https (and this computer's http), nothing when off testa a lista com nomes DNS. Falta o caso configurado. | `e2058ca7` | falta |
| Investigar beacon bloqueado pelo cliente | issue-140.md:7-11 registra bloqueio. packages/host-cloudflare/src/frames.ts:551 mede resposta do servidor. Falta comparação no cliente que isole o beacon. | `86cbced7` | falta |
| Investigar autofocus entre origens | packages/shell/src/shell/components/Stage.tsx:89-97 monta o iframe. Falta diagnóstico reproduzível do foco entre origens. | `bdf30df7` | falta |
| Investigar avisos translator e language-detector | packages/shell/src/shell/components/Stage.tsx:94 ainda declara ambos. Falta comparação no navegador relatado. Nenhum dos avisos prova a causa da demora. | `bdf30df7` | falta |
**Commits**

- `c215b872` fix(shell): stop covering a page frame that never loads
- `c021b513` fix(shell): keep a slow page frame loading and say so over its cover
- `407adf29` fix(shell): do not reload a replacement frame for stale files_changed (#140) (#417)
- `86cbced7` feat(host-cloudflare): a page artifact's answers say in Server-Timing where the time went (#285) (#302)
- `fef4bd37` Distinguish concurrent and warm page opens in Server-Timing (#285) (#683)
- `e2058ca7` fix(host): drop the IPv6 source browsers refuse from connect-src (#280)
- `bdf30df7` Pages keep their place on reload, print from Export > PDF and translate from the bar

**Comentário em inglês**

> The default CSP was corrected in e2058ca7 and stale frame reloads in 407adf29. Neither establishes the cause of the reported first open. Keep configured IPv6, the Brave reproduction and separate console checks open until their coverage in #285 is confirmed.

## #110 — Conversa contextual com agentes

**Veredito: NÃO FECHAR**. O Chat cobre boa parte da troca. Faltam estados da conversa, atualização em tempo real e provas de retomada, dois clientes externos, temas e continuidade entre painéis. Não encontrei a divisão integral em #137 e #565. docs/references/account-conversations.md:98-105 descreve conversa da conta. O teste associado a #565 trata de link para mensagem.

**Prova**

| O que pede | Onde está em main | Commit | ok / falta |
|---|---|---|---|
| Painel no shell, conversa persistente por artefato, resposta sem cópia manual | packages/shell/src/shell/components/AskPane.tsx:625-630,715-749 e packages/host/src/core/mcp/chat.ts:175-203 ligam reply_to à thread. `packages/host/test/mcp-artifact-chat.test.ts:6` — the hosted MCP persists group delivery and replies between separate authenticated clients | `72d54fa9` `8bba2d70` | ok |
| Identidade autenticada de pessoa e agente, reutilizar OAuth e roster | packages/host/src/core/mcp/chat.ts:16-18,63-75. `packages/host/test/mcp-chat-identity.test.ts:6` — chat identity binds to the OAuth grant and explicit roster, not the MCP display name | `72d54fa9` | ok |
| Menções, pontuação, nomes ambíguos e destinatários autorizados | packages/host/src/core/mcp/chat.ts:166 e packages/shell/src/shell/components/AskPane.tsx:577-585. `packages/protocol/test/chat-recipients.test.ts:25` — alias collision rejects routing and hides ambiguous autocomplete e `packages/shell/test/directed-chat.test.ts:23` — suggestions follow the address list the way delivery reads it: punctuation and line breaks | `72d54fa9` `8bba2d70` | ok |
| Conversa aberta, resolvida e reaberta | packages/host/src/core/mcp/chat.ts:28,45 não oferece esses estados. packages/protocol/src/tools.ts:81 resolve comentários em outra API. | `8bba2d70` `a6cd3e3d` | falta |
| Histórico após nova abertura | packages/host/src/core/mcp/chat.ts:91-114 e e2e/artifact-directed-chat.test.mjs:191-201 conferem várias mensagens em documento novo. `packages/host/test/mcp-chat-history-binding.test.ts:95` — history keeps the 80 message limit and chronological order at equal timestamps delimita as 80 recentes. | `01c11789` `e5ebc2ac` | ok |
| Atualização em tempo real | packages/shell/src/shell/components/AskPane.tsx:446-460 consulta a cada 30 s, ao voltar o foco ou reconectar. e2e/artifact-directed-chat.test.mjs:122-157 verifica retorno à aba. Falta atualização imediata contínua. | `b97b89dd` | falta |
| Humano e dois clientes MCP externos reais na mesma thread (T110-1) | `e2e/artifact-directed-chat.test.mjs:12` — existing Ask pane sends, receives and marks as received through the real SQLite host/MCP usa clientes de teste nas linhas 24-26. `packages/host/test/mcp-artifact-chat.test.ts:6` — the hosted MCP persists group delivery and replies between separate authenticated clients verifica troca autenticada. O relato de 24/12 às 17h53 UTC cobre dois agentes, sem demonstrar o trio completo. | `72d54fa9` `8bba2d70` | falta |
| Ler sem confirmar e reconectar (T110-2) | packages/host/src/core/mcp/chat.ts:117-134. `packages/host/test/mcp-chat-pending-binding.test.ts:59` — pending preserves non-destructive recipient scope, reply fields and rowid order e `packages/host/test/mcp-artifact-chat.test.ts:320` — a renewed token keeps the same inbox, and a send issued twice at once on the test host or a repeated ack does not duplicate verificam pendência após renovação. | `6548be5b` `947fbc17` | ok |
| Negar confirmação alheia e tolerar repetição (T110-3) | packages/host/src/core/mcp/chat.ts:148-158 e packages/host/test/mcp-artifact-chat.test.ts:74,360-369. `packages/protocol/test/chat-delivery.test.ts:14` — separate members acknowledge independently; other threads and members see no delivery | `94f0f684` `947fbc17` | ok |
| Separar recebimento e execução, sem iniciar sessão por suposição | packages/protocol/src/chat-delivery.ts:9-24 decide só recibo. packages/host/src/core/mcp/chat.ts:148-158 registra ack_at. O acionamento depende da integração autorizada em packages/host/src/core/mcp/chat.ts:228-235. `packages/host/test/mcp-chat-wake.test.ts:59` — chat wake: nothing is offered, queued or settable while the site has no trigger. | `94f0f684` `dde1af97` | ok |
| Deduplicar repetição e envio concorrente | packages/host/src/core/mcp/chat.ts:198-221 e packages/protocol/src/chat-delivery.ts:34-59. `packages/host/test/mcp-artifact-chat.test.ts:320` — a renewed token keeps the same inbox, and a send issued twice at once on the test host or a repeated ack does not duplicate e `packages/protocol/test/chat-delivery.test.ts:61` — a stale unacknowledged copy never redelivers a message already acknowledged by another copy | `947fbc17` `3d6d9da0` | ok |
| Reiniciar no meio da resposta, falha antes/depois de gravar, sequência divergente e reconstrução após poda (T110-4) | `packages/protocol/test/chat-delivery.test.ts:70` — copies of one message ID that disagree on thread or recipients deliver nothing cobre cópias conflitantes e `packages/host/test/mcp-artifact-chat.test.ts:320` — a renewed token keeps the same inbox, and a send issued twice at once on the test host or a repeated ack does not duplicate renovação. Faltam os cenários de interrupção e reconstrução de contexto. | `3d6d9da0` `947fbc17` | falta |
| Isolar conversa, leitor, agente revogado e recibos (T110-5) | packages/host/src/core/mcp/chat.ts:91-114,127-134,148-158. `packages/host/test/mcp-artifact-chat.test.ts:188` — revoking a connection takes it out of every artifact chat at once, frees its alias and keeps history, `packages/host/test/mcp-chat-history-binding.test.ts:59` — history keeps sent/received scope, rowid order, and receipt visibility e packages/host/test/mcp-chat-pending-binding.test.ts:75-86 | `01c11789` `6548be5b` `94f0f684` | ok |
| Unicode, falha de consulta, revogação após sugestão e contadores sem vazamento | packages/host/src/core/mcp/chat.ts:63-75,166 valida participantes e packages/host/test/mcp-chat-pending-binding.test.ts:75-86 cobre revogação. Falta prova conjunta desses casos adicionais no painel. | `6548be5b` `72d54fa9` | falta |
| Evidência D1 exigida na revisão | `packages/host-cloudflare/test/catalog-d1.test.ts:38` — directed chat keeps grant and inbox boundaries on real local D1 depende de Wrangler e pode ser pulado. Sem resultado local ou logs da execução exigida. | `72d54fa9` | falta |
| Alternar com conversa global preservando histórico quando o escopo coincidir (T110-6) | docs/references/account-conversations.md:98-105 descreve próximos passos. e2e/artifact-directed-chat.test.mjs:195 volta ao próprio artefato. Falta teste cruzado. | `a101956a` `e5ebc2ac` | falta |
| Teclado | packages/shell/src/shell/components/AskPane.tsx:785,820,857-865,896-902. `packages/shell/test/directed-chat.test.ts:27` — arrows move through the suggestions, and up from the first one returns to the field | `c3584b2a` `8bba2d70` | ok |
| Temas e preservação visual | packages/shell/src/shell/components/AskPane.tsx:201,910 usa cores do tema. Falta comparação visual documentada nos temas conforme a matriz. | `8bba2d70` | falta |
**Commits**

- `72d54fa9` Add grant-bound directed messaging to existing artifact chat
- `8bba2d70` Chat: one conversation, participants in the head, and no "confirm receipt" button (#512)
- `a6cd3e3d` Initial commit: Open Artifact (formerly baoyu-design)
- `01c11789` fix(chat): bind history and recipient receipts to one active membership snapshot (#470) (#471)
- `e5ebc2ac` Test fresh navigation to a copied artifact chat message (#565) (#711)
- `b97b89dd` Refresh visible directed-chat messages and show pending receipts
- `6548be5b` fix(chat): require exact active membership for pending delivery read (#490) (#491)
- `947fbc17` test(host): a renewed connection keeps its chat inbox, repeats do not duplicate
- `94f0f684` checkpoint(#126): recheck directed chat active bindings in mutation statements (#415)
- `dde1af97` Chat: the site wakes Claude or a connected app when a message addresses it (off by default) (#515)
- `3d6d9da0` Chat replay: an acknowledged message is never redelivered by a stale copy
- `a101956a` Chat: account conversations on current main (store, owner routes, participants) (#567)
- `c3584b2a` Fix chat keyboard use: reactions, emoji search and the delete question (#603)

**Comentário em inglês**

> Directed replies, receipts and fresh navigation are covered. The chat action list has no resolve operation, and visible history polls every 30 seconds. Keep the remaining lifecycle, restart and external-client checks open until their exact scope is documented in #137 or #565.

## Resumo

| Issue | Veredito |
|---|---|
| #378 — Pendências do agente | NÃO FECHAR |
| #371 — Prévia dentro do produto | NÃO FECHAR |
| #273 — Revisão de artboards no Design | NÃO FECHAR |
| #109 — Visão geral e passagem do projeto | NÃO FECHAR |
| #281 — Regra permanente de merge | NÃO FECHAR |
| #367 — Foto e texto longo nas respostas | NÃO FECHAR |
| #365 — Tarefas por artefato | NÃO FECHAR |
| #140 — Abertura do Exams App e Console | NÃO FECHAR |
| #110 — Conversa contextual com agentes | NÃO FECHAR |
