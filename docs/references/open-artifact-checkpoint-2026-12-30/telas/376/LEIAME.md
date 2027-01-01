# Capturas do PR #376 — Tarefas no painel Dev

## Commits
- **Antes** (`wt-before`): `c3d323b0`
- **Depois** (`wt-after`): `56076fdf`

## Ambiente de captura
- Artefato de exemplo: `page/dev-panel` aberto no Shell local (`http://127.0.0.1:<porta>/a/<id>`), painel **Dev** aberto pela barra superior, aba **Andamento**.
- Uma cópia temporária de `test-artifacts/page/dev-panel` foi usada com diretórios temporários de daemon, sem alterar os repositórios.
- Viewports: desktop `1440×900` (`deviceScaleFactor: 2`) e mobile `390×844` (`deviceScaleFactor: 2`).
- Temas: claro (`light`) e escuro (`dark`), via `prefers-color-scheme` no Playwright (Chromium).

## Arquivos
- `antes-andamento-light.png` / `depois-andamento-light.png` — aba **Andamento**, desktop, tema claro.
- `antes-andamento-dark.png` / `depois-andamento-dark.png` — aba **Andamento**, desktop, tema escuro.
- `antes-andamento-mobile-light.png` / `depois-andamento-mobile-light.png` — aba **Andamento**, mobile (`390×844`), tema claro.
- `antes-andamento-mobile-dark.png` / `depois-andamento-mobile-dark.png` — aba **Andamento**, mobile (`390×844`), tema escuro.
- `depois-andamento-t2-aberta-light.png` / `depois-andamento-t2-aberta-dark.png` — tarefa **T-2** expandida (histórico, campo de comentário e botões **Comentar** / **Concluir**), desktop, temas claro e escuro.
- `depois-andamento-t1-historico-light.png` / `depois-andamento-t1-historico-dark.png` — seção **Feitas (1)** expandida com **T-1** aberta exibindo o histórico completo de uma tarefa concluída e o botão **Reabrir**, desktop, temas claro e escuro.

## O que não foi capturado
- Não há par `antes-` para `t2-aberta` e `t1-historico` porque a funcionalidade de tarefas ainda não existe em `c3d323b0`.
- As capturas mostram o estado inicial do exemplo sem executar ações de escrita (criar tarefa, comentar, concluir ou reabrir) nem testar o site hospedado.
