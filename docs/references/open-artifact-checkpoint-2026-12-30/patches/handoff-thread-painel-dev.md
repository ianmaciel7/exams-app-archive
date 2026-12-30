# Handoff da thread "Melhorar chat, Compartilhar e painel Dev" (30/12/2026, 16:55 Bahia)

Para quem assume a barra (pedido 783), as perguntas no Chat (issue 776) e o código morto do painel Dev. Plano geral: issue 518.

## Pedido 783 (barra inferior, fecha a 775)
- Branch `claude/project-thread-ej89px`, head `cf8d06dd`. Todos os testes verdes, sem conflito, sem parte sensível.
- Código do Antigravity (patch `passo-a-775-v2.patch`). Conferido por mim: typecheck, 626 testes, `npm run e2e -- --only page-bottom-bar` 7 de 7.
- Não conferido por mim: ponte `OA_DRAFT_SHELL_E2E=1`, rótulos em chinês na tela, teclado, reduced motion (só o relato do Antigravity).
- Revisão do Codex não rodou (limite de uso). Três avisos do CodeQL no e2e são falso positivo, já respondidos.
- Tela nova: o Ian recebeu as fotos (16:35 Bahia) e não respondeu. O botão de recolher é novo.
- Muda também, e está dito no pedido: o frame passa a seguir o tema que o Shell informa em `chrome_hello` (antes só o do sistema).
- Na issue 775 há dois comentários de handoff meus (8230828247 e 8232027825). A regra pede um só: editar o mais novo e apagar o outro.
- Parei de receber os eventos do 783; quem assumir se inscreve.

## Issue 776 (perguntas do agente no Chat)
- Nada escrito por mim. O Antigravity escrevia sobre a main antiga; precisa refazer sobre a main atual.
- Dados ficam onde estão: coleção `duvidas` no banco da página, rotas `api/frame/dev/*` e `mayDev` em `packages/server-sdk/src/frame/core.ts` continuam vivas.
- Desde o 779 o dono não tem tela para responder `duvidas`. O 776 é o que devolve isso.
- Chat dirigido só existe no site (boot.cloud + dono); prévia local não mostra. Ver `e2e/artifact-directed-chat.test.mjs`.
- Não adotar os cartões do rascunho 377 do Dot (o Ian aceitou o chat atual em 25/12). Escolha minha, não dele.
- Na documentação, não escrever chamadas do chat como `{action: "..."}`: `packages/protocol/test/tool-examples.test.ts` falha.
- Pendência real: o artefato "Exams App · Fase 1" (`art_0mxun9wnjf66b77885c3af463`) tem 3 perguntas abertas (`duvidas/tema-escuro-tons`, `tema-cor-incomoda`, `ainda-ruim-parte`). Mandei ao Ian na thread; sem resposta. Se ele responder, gravar `answer` com ArtifactData.

## Código morto do painel Dev (último passo da 518)
- O 779 só parou de anunciar `dev` na sessão. Ficou morto de propósito:
  - painel em `packages/server-sdk/src/frame/client/shell.ts` (funções `dev*`, `notes*`, `layoutDev`, `--dock-right`) e CSS `.dev-*` em `shell.css`;
  - `frame/dev.ts`, `frame/dev-notes.ts` (conferir o que as rotas ainda usam antes de apagar);
  - `DevButton` em `packages/shell/src/shell/components/TopBar.tsx`, `report.dev` em `bridge.ts`/`model.ts`, textos no i18n;
  - `packages/server-sdk/test/frame-inner-shell-dev.test.ts` (o 783 já trocou parte dele).
- Cuidado: a seleção de elemento da prévia (barra do 783) reusa `notes.on`, `setNoting`, `tellNotes` e `devPointBar`. Não apagar junto.
- Só apagar depois do 776 e de Andamento/Plano irem para Tarefas (pedido 513, espera o Ian ver a tela). As coleções `dev_notes`, `andamento`, `meta/leitura` não são migradas; nada é apagado do banco.
- Exemplo `test-artifacts/page/dev-panel/` ainda declara `dev`; serve para provar que é ignorado.

## Ferramentas úteis na nuvem
- e2e: `E2E_CHROME` apontando para um script que chama `/opt/pw-browsers/chromium-1243/chrome-linux64/chrome --no-sandbox`.
- Branch já juntado por squash e force-push barrado: `git merge -s ours` do remoto e push normal.
- Texto da skill é gerado: mexeu em `packages/protocol/src/prompt.ts`, rodar `node scripts/build-skill.mjs`.
