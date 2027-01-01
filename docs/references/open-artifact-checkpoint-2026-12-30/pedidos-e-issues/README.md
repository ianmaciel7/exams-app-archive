# Open Artifact: conteúdo dos pedidos e issues abertos em 30/12/2026

**English summary for agents:** full text of every pull request (14) and issue (71) of
https://github.com/ianmaciel7/open-artifact that was open, and so not in `main`, on 2026-12-30 23:15 UTC. One
Markdown file each, with the description, every comment and review, and for pull requests the changed files and the
complete diff beside it. Read from the public GitHub API; nothing was closed, merged or commented there. Part of the
[checkpoint of 2026-12-30](../README.md).

Pedido do dono (voz, 30/12/2026): guardar também o que está nas issues e nos pedidos de mudança, para não se perder,
só do que ainda não entrou na `main`. O que já entrou está no histórico do git, no commit fixado na
[página de entrada](../README.md).

## Como achar

- Pelo número: `pedidos/NUMERO.md` ou `issues/NUMERO.md`.
- Por palavra: `grep -ril "palavra" docs/references/open-artifact-checkpoint-2026-12-30/pedidos-e-issues`.
- O código de um pedido: `pedidos/NUMERO.diff` (aplicar com `git apply` sobre a base dita no `.md`), ou
  `git fetch origin pull/NUMERO/head` no open-artifact.
- Imagens coladas nos textos continuam como links para o GitHub; não foram copiadas.

## Pedidos de mudança (14)

| Pedido | Título | Autor | Arquivos | + / − | Comentários | Revisões | Diff |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [791](pedidos/791.md) | Fix the release audit (ws, glob) and bring in four ready patches | ianmaciel7 | 8 | +250 −9 | 2 | 1 | [diff](pedidos/791.diff) |
| [789](pedidos/789.md) | Chat: the agent's open questions show in the Chat pane and are answered there | ianmaciel7 | 26 | +2551 −113 | 4 | 10 | [diff](pedidos/789.diff) |
| [786](pedidos/786.md) | feat(chat): make the mention name optional | ianmaciel7 | 10 | +696 −101 | 2 | 0 | [diff](pedidos/786.diff) |
| [772](pedidos/772.md) | Test newer Design System ZIPs through library upload, reload and archive export | ianmaciel7 | 1 | +56 −1 | 4 | 0 | [diff](pedidos/772.diff) |
| [770](pedidos/770.md) | Fix single boolean literal props in Design System previews | ianmaciel7 | 2 | +35 −1 | 4 | 0 | [diff](pedidos/770.diff) |
| [768](pedidos/768.md) | Test local font fidelity in Design offline HTML export | ianmaciel7 | 1 | +55 −0 | 4 | 0 | [diff](pedidos/768.diff) |
| [766](pedidos/766.md) | Test Slides look identity and palette persistence with two installed systems | ianmaciel7 | 1 | +94 −0 | 4 | 0 | [diff](pedidos/766.diff) |
| [674](pedidos/674.md) | Runtime: persist a conservative local switch-attempt reservation (policy proposal) (rascunho) | ianmaciel7 | 6 | +260 −4 | 4 | 0 | [diff](pedidos/674.diff) |
| [601](pedidos/601.md) | fix(library-page): guard rename and renameFolder against stale responses | ianmaciel7 | 2 | +806 −12 | 11 | 1 | [diff](pedidos/601.diff) |
| [513](pedidos/513.md) | Tasks kept by the site, and the ArtifactTasks tool for agents | ianmaciel7 | 47 | +2970 −19 | 17 | 5 | [diff](pedidos/513.diff) |
| [377](pedidos/377.md) | Chat: take the Dev panel's shape | ianmaciel7 | 18 | +1323 −170 | 18 | 2 | [diff](pedidos/377.diff) |
| [376](pedidos/376.md) | Tarefas: an artifact's own tasks, with a history only the server writes (first slice) | ianmaciel7 | 62 | +2374 −145 | 16 | 6 | [diff](pedidos/376.diff) |
| [375](pedidos/375.md) | Release gate: read markers the workflows leave, so GitHub's 403 no longer stops a release | ianmaciel7 | 11 | +579 −122 | 13 | 2 | [diff](pedidos/375.diff) |
| [374](pedidos/374.md) | Dev panel: pictures in an answer, and long text is never cut | ianmaciel7 | 18 | +979 −154 | 17 | 0 | [diff](pedidos/374.diff) |

## Issues (71)

| Issue | Título | Etiquetas | Comentários |
| --- | --- | --- | --- |
| [790](issues/790.md) | Release dependency audit fails: ws advisory GHSA-rx28-c24h-x234 through wrangler | bug, priority:P0, dependencies | 1 |
| [787](issues/787.md) | ArtifactData set: a repeated write is refused without the current version | bug, priority:P0 | 1 |
| [785](issues/785.md) | Chat mention name should be optional when enabling chat or adding a participant | priority:P1 | 0 |
| [777](issues/777.md) | Type page: no way to remove a delisted (unpublished) type once no artifact uses it | bug, priority:P2 | 1 |
| [776](issues/776.md) | Chat: the agent's open questions show in the Chat pane and are answered there (Dev panel, step B) | priority:P1 | 3 |
| [771](issues/771.md) | Verify newer Design System ZIPs open read-only and survive reload and export | nenhuma | 2 |
| [769](issues/769.md) | Design System · Respect single boolean literal props in Try props | nenhuma | 1 |
| [767](issues/767.md) | Design: verify local font metrics in one-file HTML offline | nenhuma | 1 |
| [765](issues/765.md) | Slides: exercise two installed looks with independent palettes through reload (T69-4) | nenhuma | 1 |
| [672](issues/672.md) | Runtime: persist a conservative local switch-attempt reservation | priority:P2 | 2 |
| [599](issues/599.md) | Chat: accessibility review findings (keyboard, screen reader, contrast, touch) | priority:P1 | 4 |
| [578](issues/578.md) | Discussion: keeping project tasks in tune with GitHub issues and pull requests | priority:P3 | 2 |
| [565](issues/565.md) | Artifact chat: images, reactions, edit, delete, pin and task from a message | priority:P1 | 3 |
| [518](issues/518.md) | Page: take the Dev panel apart into Comments, a bottom bar, Chat and Tasks | priority:P1 | 3 |
| [510](issues/510.md) | Tarefas tab on the home page: tasks kept by the site, for the owner and every agent | priority:P1 | 2 |
| [503](issues/503.md) | Chat: marcar um agente com @ deve acordá-lo na hora, nos dois sentidos | priority:P1 | 8 |
| [502](issues/502.md) | Hosted site: Durable Object requests exceed the plan's included quota (linked folders ask every 30 seconds) | priority:P0 | 18 |
| [393](issues/393.md) | [P0] CI/CD: build once no GitHub Actions e publicação do pacote validado na Cloudflare | enhancement, priority:P0 | 12 |
| [389](issues/389.md) | [P0][URGENTE] Edição incremental de artefatos, preview imediato e feedback visual no alvo | enhancement, urgent, priority:P0 | 33 |
| [378](issues/378.md) | An agent can ask what is waiting for it, and sees it when it opens an artifact or a pasta | priority:P1 | 4 |
| [372](issues/372.md) | Preview on the computer screen: switch what it shows from the owner's phone | priority:P2 | 3 |
| [371](issues/371.md) | Proposed changes: open a running preview of each one inside Open Artifact, and use it | priority:P2 | 6 |
| [368](issues/368.md) | Chat: take the Dev panel's shape (head, width, cards, field, empty state) | priority:P2 | 6 |
| [367](issues/367.md) | Dev panel: an answer cannot carry a picture, and long pasted text is cut without a word | priority:P2 | 5 |
| [365](issues/365.md) | Tasks on an artifact: open, comment, finish and list, with a history the server writes | priority:P1 | 5 |
| [364](issues/364.md) | Production release: the step that reads the GitHub checks gave up with HTTP 403 and nothing was activated | priority:P1 | 6 |
| [285](issues/285.md) | Hosted page: a small new page takes 10 to 50 seconds to show | priority:P1 | 10 |
| [273](issues/273.md) | Nobody can mark an artboard or artifact as ready for review or approved | priority:P1 | 12 |
| [240](issues/240.md) | fix(navigation): preservar comportamento nativo de links e abertura multi-guia | priority:P1 | 14 |
| [239](issues/239.md) | feat(navigation): Open in new tab nos menus de pastas e artefatos | priority:P2 | 13 |
| [140](issues/140.md) | Demora ao abrir Exams App e mensagens recorrentes no Console | priority:P1 | 15 |
| [139](issues/139.md) | [P1] Unified File & Asset Management System — arquivos, referências e contexto seletivo | priority:P1 | 23 |
| [138](issues/138.md) | [P0] Regra permanente — preservar aparência dos artefatos existentes e paridade visual Claude | priority:P0 | 14 |
| [137](issues/137.md) | [P1] Global Chat & Multi-Agent Collaboration — conversas, filas e delegação | enhancement, priority:P1 | 16 |
| [136](issues/136.md) | [P0] Multi-Agent Concurrency Control, Context Persistence & Conflict Resolution | enhancement, priority:P0 | 19 |
| [135](issues/135.md) | [Epic] Claude Artifacts — matriz de paridade de capacidades e evidências visuais | enhancement, priority:P1 | 18 |
| [134](issues/134.md) | [Epic] Project Workspace & Multi-Agent Orchestration — Claude Projects parity and open collaboration | enhancement, priority:P1 | 21 |
| [127](issues/127.md) | Diagnóstico de agentes: registrar dificuldades por execução e ação | enhancement, priority:P1 | 29 |
| [126](issues/126.md) | Permissões globais de agentes para artefatos atuais e futuros | enhancement, urgent, priority:P0 | 19 |
| [121](issues/121.md) | [P0] Open Artifacts — alinhar MCP, CLI, skills e editor para agentes | urgent, priority:P0 | 34 |
| [119](issues/119.md) | Chat: escolher @menções no texto sem exigir «Nome da menção» no cadastro | priority:P1 | 25 |
| [118](issues/118.md) | Tornar comentários ancorados para agentes obrigatórios em todos os tipos de artefato | priority:P1 | 35 |
| [114](issues/114.md) | No-Build UI Engineering 2026: bibliotecas HTML/JS modernas e homologação em uma página | priority:P2 | 22 |
| [112](issues/112.md) | feat: MCP/CLI/Skills — colaboração de agentes e criação de issues a partir de notas | priority:P1 | 24 |
| [110](issues/110.md) | feat: Ask Agent — discussões compartilhadas entre humanos e agentes MCP | priority:P1 | 26 |
| [109](issues/109.md) | Add a Project overview with pinned artifact references and a handoff checkpoint | priority:P1 | 35 |
| [94](issues/94.md) | fix(performance): reduzir latência de carregamento inicial de artefatos e previews | priority:P2 | 24 |
| [92](issues/92.md) | [Bug][P1] Sincronizar renomeação de artefatos e pastas em todas as superfícies | priority:P1 | 28 |
| [88](issues/88.md) | Accept private chat attachments for native artifact package import | priority:P1 | 21 |
| [73](issues/73.md) | [P1][Design System] Compartilhamento e permissões oficiais | priority:P1 | 18 |
| [72](issues/72.md) | [P1][Design System] Verificação de conformidade pelo Claude | priority:P1 | 21 |
| [71](issues/71.md) | [P1][Design System] Componentes em designs e protótipos; tokens em decks | priority:P1 | 29 |
| [70](issues/70.md) | [P1][Design System] Build autorizado de componentes React | priority:P1 | 19 |
| [69](issues/69.md) | [P2][Design System] Seleção de múltiplos Design Systems | priority:P2 | 28 |
| [68](issues/68.md) | [P1][Design System] Validação de fluxos oficiais de importação e exportação | priority:P1 | 23 |
| [67](issues/67.md) | [P2][Design System] Guia e notas de uso oficiais | priority:P2 | 20 |
| [64](issues/64.md) | [P1][Design System] Criação e migração oficial de Design Systems | priority:P1 | 22 |
| [63](issues/63.md) | [P2][Design System] Assets, exportação e edição por chat | priority:P2 | 27 |
| [62](issues/62.md) | [P1][Design System] Arquivos de referência e contexto seletivo | priority:P1 | 27 |
| [61](issues/61.md) | [P1][Design System] Edição direta, salvamento e undo | priority:P1 | 22 |
| [60](issues/60.md) | [P1][Design System] Gerenciamento e seleção de Design Systems | priority:P1 | 26 |
| [59](issues/59.md) | [P1][Design System] Catálogo e navegação oficial | priority:P1 | 26 |
| [58](issues/58.md) | [P1][Design System] Editor oficial de tokens e temas | priority:P1 | 25 |
| [57](issues/57.md) | [P1][Design System] Sincronização de código e atualização sob demanda | priority:P1 | 26 |
| [56](issues/56.md) | [P1][Design System] Componentes React reais e previews | priority:P1 | 23 |
| [55](issues/55.md) | [P1][Design System] Auditoria de paridade oficial Claude | priority:P1 | 17 |
| [34](issues/34.md) | feat(fonts): reliable font import, licensing, fallback and export fidelity | priority:P1 | 24 |
| [33](issues/33.md) | feat(fonts): shared font registry and consistent font picker across artifact editors | priority:P1 | 25 |
| [32](issues/32.md) | refactor(ui): unify typography tokens across artifact editors | priority:P2 | 20 |
| [31](issues/31.md) | audit(typography): inventory native Claude and Open Artifacts editor fonts | priority:P1 | 18 |
| [30](issues/30.md) | feat(whiteboard): native Pages with Design canvas parity | priority:P2 | 23 |
