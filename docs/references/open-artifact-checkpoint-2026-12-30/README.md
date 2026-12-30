# Open Artifact: cópia de segurança de 30/12/2026

**English summary for agents:** recovery checkpoint of https://github.com/ianmaciel7/open-artifact (public fork of
`openartifactsai/open-artifacts`, Apache-2.0) taken on 2026-12-30 22:55 UTC, before a restart of the interface work.
It pins the `main` commit, every open pull request head, every branch head, the unmerged patches, the screens, the
design decisions and what went wrong. The database is **not** here: this repository is public. Only its shape (table
names, row counts, size) is recorded, in [banco.md](banco.md).

Pedido do dono (voz, 30/12/2026): guardar tudo antes de consertar, e ser fácil de achar. Nada foi apagado, nenhum
pedido ou issue foi fechado, e o site continuou no ar.

## Ache rápido

| Quero… | Vá para |
| --- | --- |
| Voltar o código ao estado deste dia | [Como recuperar](#como-recuperar) |
| Ver o que estava aberto e não entrou | [Pedidos abertos](#pedidos-de-mudança-abertos) e [listas/](listas/) |
| Ler o texto, os comentários, as revisões e o diff de cada pedido e issue aberto | [pedidos-e-issues/](pedidos-e-issues/README.md) |
| Trabalho que não chegou ao GitHub | [patches/](patches/) (comece por [patches/guardado-2026-12-30/LEIA.txt](patches/guardado-2026-12-30/LEIA.txt)) |
| Ver as telas (antes e depois) | [telas/](telas/) |
| Saber o que ficou ruim e por quê | [O que ficou ruim](#o-que-ficou-ruim-e-por-quê) |
| Saber o que foi decidido | [Decisões](#decisões-do-dono) |
| Banco de dados e arquivos dos artefatos | [banco.md](banco.md) |

## Por assunto

| Assunto | Código na `main` fixada | Telas e patches aqui | Pedidos e issues |
| --- | --- | --- | --- |
| Chat (conversa com agentes) | [AskPane.tsx](https://github.com/ianmaciel7/open-artifact/blob/76af9d0cab7c0c2bbe01780e62a4fb748b90a041/packages/shell/src/shell/components/AskPane.tsx), [servidor: chat.ts](https://github.com/ianmaciel7/open-artifact/blob/76af9d0cab7c0c2bbe01780e62a4fb748b90a041/packages/host/src/core/app/chat.ts), [ferramenta do agente](https://github.com/ianmaciel7/open-artifact/blob/76af9d0cab7c0c2bbe01780e62a4fb748b90a041/packages/host/src/core/mcp/chat.ts) | [telas/chat-novo](telas/chat-novo), [telas/acessibilidade-chat](telas/acessibilidade-chat), [telas/119](telas/119), [telas/776](telas/776), [patches/passo-b-776-v3.patch](patches/passo-b-776-v3.patch) | pedidos 789, 786, 377; issues 119, 503 |
| Comentários | [matriz de colaboração](https://github.com/ianmaciel7/open-artifact/blob/76af9d0cab7c0c2bbe01780e62a4fb748b90a041/docs/references/collaboration-matrix.md), um painel por editor (`packages/*-editor`) | [telas/desenho-novo](telas/desenho-novo) | issue 135 |
| Tarefas | só no pedido 513 (não está na `main`) | [telas/513](telas/513), [telas/tarefas](telas/tarefas), [telas/376](telas/376), [patches/tarefas-patches](patches/tarefas-patches), [patches/guardado-2026-12-30](patches/guardado-2026-12-30) (wt-513fix, wt-tasks) | pedidos 513, 376 |
| Projetos e pastas | [projects.ts](https://github.com/ianmaciel7/open-artifact/blob/76af9d0cab7c0c2bbe01780e62a4fb748b90a041/packages/host/src/core/app/projects.ts), [folders.ts](https://github.com/ianmaciel7/open-artifact/blob/76af9d0cab7c0c2bbe01780e62a4fb748b90a041/packages/host/src/core/app/folders.ts), [página inicial](https://github.com/ianmaciel7/open-artifact/tree/76af9d0cab7c0c2bbe01780e62a4fb748b90a041/packages/library-page) | [telas/desenho-novo](telas/desenho-novo), [telas/issue-240](telas/issue-240) | issue 240 |
| Painel Dev (retirado em 30/12, pedido 779) | fora da `main` | [telas/painel-dev](telas/painel-dev), [telas/374](telas/374), [telas/775](telas/775) | pedidos 374, 376, 377 (não entram); issue 518 |
| Servidor, login, segurança | [packages/host](https://github.com/ianmaciel7/open-artifact/tree/76af9d0cab7c0c2bbe01780e62a4fb748b90a041/packages/host), [packages/host-cloudflare](https://github.com/ianmaciel7/open-artifact/tree/76af9d0cab7c0c2bbe01780e62a4fb748b90a041/packages/host-cloudflare), [arquitetura](https://github.com/ianmaciel7/open-artifact/blob/76af9d0cab7c0c2bbe01780e62a4fb748b90a041/docs/references/architecture.md) | [patches/issue-136-t2.patch](patches/issue-136-t2.patch), [patches/issue-136-t5.patch](patches/issue-136-t5.patch) | pedido 791; issues 136, 121, 393, 389, 126 |
| Publicação (Cloudflare) | [deploy/cloudflare](https://github.com/ianmaciel7/open-artifact/tree/76af9d0cab7c0c2bbe01780e62a4fb748b90a041/deploy/cloudflare) | [patches/montagem-780.patch](patches/montagem-780.patch), [patches/diagnostico-montagem-f2edf6bc.md](patches/diagnostico-montagem-f2edf6bc.md) | pedido 375; issues 354, 610, 780, 790 |
| Como o trabalho foi dividido entre agentes | | [patches/divisao.md](patches/divisao.md), [patches/provas-fechar.md](patches/provas-fechar.md) | |

## Ponto fixo

- Repositório: https://github.com/ianmaciel7/open-artifact (fork de `openartifactsai/open-artifacts`, Apache-2.0).
- `main` em 30/12/2026 22:44 UTC: [`76af9d0cab7c0c2bbe01780e62a4fb748b90a041`](https://github.com/ianmaciel7/open-artifact/commit/76af9d0cab7c0c2bbe01780e62a4fb748b90a041) (1.672 commits).
- Último commit publicado no site: o do pedido 783 (20:14 UTC). O `76af9d0cab7c0c2bbe01780e62a4fb748b90a041` (pedido 784, só testes) não publicou, porque
  a auditoria de dependências falhava (issue 790, conserto no pedido 791).
- 14 pedidos abertos, 71 issues abertas, 462 branches. Listas completas, com o commit de cada um, em [listas/](listas/).

## Como recuperar

```bash
git clone https://github.com/ianmaciel7/open-artifact && cd open-artifact
git checkout 76af9d0cab7c0c2bbe01780e62a4fb748b90a041                      # a main deste dia
git fetch origin pull/513/head && git checkout FETCH_HEAD   # um pedido aberto (troque o número)
git apply --check ../patches/NOME.patch   # um patch daqui; a base de cada um está no LEIA.txt ou no .md ao lado
```

O GitHub guarda `refs/pull/N/head` mesmo se o branch for apagado. Se o repositório inteiro sumir, existe um pacote
do git com todos os 462 branches (63 MB, sha256 `42a83c44a15c6d2a2c9e50d288ce76378ec1bc6af24b534c648cbd098c50bd1f`)
nos arquivos privados do projeto do dono (`copia-seguranca/open-artifact-2026-12-30.bundle`); não está neste
repositório por causa do tamanho. Usar: `git clone open-artifact-2026-12-30.bundle`.

## Pedidos de mudança abertos

| Pedido | Título | Branch | Commit |
| --- | --- | --- | --- |
| [791](https://github.com/ianmaciel7/open-artifact/pull/791) | Fix the release audit (ws, glob) and bring in four ready patches | `claude/project-thread-2fisyo` | [`86d6ccfec3`](https://github.com/ianmaciel7/open-artifact/commit/86d6ccfec3f29ff7dff82968892d4ae4e5aecf1c) |
| [789](https://github.com/ianmaciel7/open-artifact/pull/789) | Chat: the agent's open questions show in the Chat pane and are answered there | `claude/project-thread-sm9lzo` | [`41693cbf16`](https://github.com/ianmaciel7/open-artifact/commit/41693cbf16af52599c83fee3e143b3e32d423b6c) |
| [786](https://github.com/ianmaciel7/open-artifact/pull/786) | feat(chat): make the mention name optional | `claude/project-thread-eeqcmu` | [`d58bcd6630`](https://github.com/ianmaciel7/open-artifact/commit/d58bcd66305127b81bae5e18a5369b3cc53175ff) |
| [772](https://github.com/ianmaciel7/open-artifact/pull/772) | Test newer Design System ZIPs through library upload, reload and archive export | `dot/68-future-version-roundtrip` | [`824fcf3125`](https://github.com/ianmaciel7/open-artifact/commit/824fcf3125cd167718f9073d13976952a49bf475) |
| [770](https://github.com/ianmaciel7/open-artifact/pull/770) | Fix single boolean literal props in Design System previews | `dot/56-single-boolean-literal-props` | [`3de750c9fd`](https://github.com/ianmaciel7/open-artifact/commit/3de750c9fdef16e957d444af8cff03c74f8f5312) |
| [768](https://github.com/ianmaciel7/open-artifact/pull/768) | Test local font fidelity in Design offline HTML export | `dot/34-design-html-font-roundtrip` | [`4c2e7d498f`](https://github.com/ianmaciel7/open-artifact/commit/4c2e7d498f6a5d530b76f94e92ec3b773bf53de9) |
| [766](https://github.com/ianmaciel7/open-artifact/pull/766) | Test Slides look identity and palette persistence with two installed systems | `dot/69-slides-two-systems-identity` | [`125c422be9`](https://github.com/ianmaciel7/open-artifact/commit/125c422be9d4e49cb3fe27f79baa08fd5cba4a5f) |
| [674](https://github.com/ianmaciel7/open-artifact/pull/674) | Runtime: persist a conservative local switch-attempt reservation (policy proposal) | `dot/502-runtime-switch-reservation` | [`65fbc855b6`](https://github.com/ianmaciel7/open-artifact/commit/65fbc855b61902710fc5686dece0b0c1e93024d9) |
| [601](https://github.com/ianmaciel7/open-artifact/pull/601) | fix(library-page): guard rename and renameFolder against stale responses | `issue/92-rename-generation-guards` | [`e63f0111b3`](https://github.com/ianmaciel7/open-artifact/commit/e63f0111b330bc782da6ae0a5fc2b9b95b7c4e19) |
| [513](https://github.com/ianmaciel7/open-artifact/pull/513) | Tasks kept by the site, and the ArtifactTasks tool for agents | `claude/project-thread-47mivl` | [`3cb99f7d4a`](https://github.com/ianmaciel7/open-artifact/commit/3cb99f7d4a1f19bdc9fbbf9b47755c5f6148a1d6) |
| [377](https://github.com/ianmaciel7/open-artifact/pull/377) | Chat: take the Dev panel's shape | `issue/368-chat-take-the-dev-panel-s-shape-head-wid` | [`9c3cbd80a6`](https://github.com/ianmaciel7/open-artifact/commit/9c3cbd80a69f32df02a777230553e7eddf3c8025) |
| [376](https://github.com/ianmaciel7/open-artifact/pull/376) | Tarefas: an artifact's own tasks, with a history only the server writes (first slice) | `issue/365-tasks-on-an-artifact-open-comment-finish` | [`56076fdf3a`](https://github.com/ianmaciel7/open-artifact/commit/56076fdf3a412eaadd86a326a098795341d09b36) |
| [375](https://github.com/ianmaciel7/open-artifact/pull/375) | Release gate: read markers the workflows leave, so GitHub's 403 no longer stops a release | `issue/364-production-release-the-step-that-reads-t` | [`dd02cf8a2d`](https://github.com/ianmaciel7/open-artifact/commit/dd02cf8a2d7e71e1ca9279f450e1910b7811606c) |
| [374](https://github.com/ianmaciel7/open-artifact/pull/374) | Dev panel: pictures in an answer, and long text is never cut | `issue/367-dev-panel-an-answer-cannot-carry-a-pictu` | [`2ba76a3a8e`](https://github.com/ianmaciel7/open-artifact/commit/2ba76a3a8ee221f46df87c03a112cac3d134be57) |

Estado de cada um no dia: 791 conserta a auditoria e leva os testes do 766, 768, 770 e 772; 786 esperava leitura;
789 e 513 foram segurados para o dono reavaliar a tela; 601 e 375 têm defeito apontado em revisão; 374, 376 e 377
aumentam o painel Dev, que o dono mandou retirar; 674 é proposta em rascunho.

## O que ficou ruim e por quê

Avaliação de 30/12/2026, vista no site publicado e medida no git. O dono disse que "quebrou tudo de novo" e que chat,
comentários, tarefas, projetos e arquivos "não foram bem planejados" e ficaram "muito distintos" do Claude.

- **Quatro lugares para falar com o agente no mesmo documento:** a caixa "Ask Agent to write or edit here" (do projeto
  original), o botão "Ask" na barra de baixo, o painel Chat e os comentários. Chat e comentários abrem dois painéis
  lado a lado.
- **O Chat mostra detalhe técnico:** o nome da conexão no título, "Offline", e frase em português numa tela em inglês.
- **Início e pasta só mostram arquivos:** não há tarefas, projeto nem conversa da pasta. A tabela `projects` existe
  no servidor, vazia e sem tela.
- **Cresceu por partes, sem desenho do todo:** desde a base de 08/12 foram 783 commits, 1.326 arquivos e +115 mil
  linhas (testes +60 mil, servidor +18,7 mil, tela +9,3 mil). O `AskPane.tsx` foi de 347 para 946 linhas em 16
  mudanças, cada uma de um pedido diferente.
- **Vários agentes juntando ao mesmo tempo:** lotes de 10 a 18 pedidos entraram seguidos, sem leitura de fora; um lote
  quebrou um teste da `main` e travou a publicação. A publicação também falhou por tempo e por uma corrida na
  Cloudflare (issues 610 e 780).
- **Painel Dev:** construído e depois retirado a pedido do dono (pedido 779); três pedidos ainda o aumentavam.
- Não conferido: o site no celular e a tela real do Claude para comparar.

Conclusão dada ao dono no dia: o servidor (login, segurança, arquivos) funciona; o problema é a tela.

## Decisões do dono

- 30/12, 19h45 (São Paulo): parar e planejar antes de codar; ver o desenho antes de qualquer código.
- 30/12, 19h55: guardar tudo aqui e tentar do zero, com o Claude como base. O primeiro passo combinado é um desenho de
  quem contém o quê (usuário, agente, projeto, pasta, arquivo).
- 30/12: painel Dev "nem deveria mais existir". Só tipos nativos de artefato por enquanto.
- 26/12: não quer mudança radical da interface; secundário só no hover, no celular tudo por toque; tarefas em dois
  níveis (todas as pastas e só as do projeto); reaproveitar o que já existe antes de criar.
- Desenhos parados, nunca viraram código: [telas/desenho-novo](telas/desenho-novo) (v1 mostrada e recusada; v2 não
  mostrada) e [telas/tela-unica](telas/tela-unica).

## O que não está aqui

- Dados do banco e arquivos dos artefatos (documentos, conversas, acessos): ver [banco.md](banco.md).
- Segredos, a lista privada de falhas de segurança, e qualquer dado pessoal.
- Imagens de produtos de terceiros. Todas as telas daqui são do próprio Open Artifact, tiradas com dados de exemplo.

Fontes: API do GitHub e git em 30/12/2026 22:55 a 23:05 UTC; conector da Cloudflare (só leitura); notas do projeto.
