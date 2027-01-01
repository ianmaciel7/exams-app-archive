# Capturas da issue #119 — Participantes do chat sem exigir «Nome da menção»

Comparação visual **antes** (`before`: revisão base intocada do `main`, sem a correção, com `AskPane.tsx` e `chat-roster.ts` idênticos ao `main` anterior a esta alteração) e **depois** (`after`: código atualizado), em temas **claro** (`light`) e **escuro** (`dark`), nas larguras **1440 px** (`1440×900`) e **390 px** (`390×844`), geradas com Playwright sobre servidor local em `127.0.0.1` e host SQLite/MCP real com dados sintéticos.

## Cenário 1 — Ativação do chat (`*-enable-*`)

Pessoa proprietária com nome sem letras ASCII (`陈伟`) abrindo **Participantes do chat** antes de ativar as menções:

- **Antes (`before-enable-{light,dark}-{1440,390}.png`)**: o campo «Seu nome nas menções» fica vazio e o botão «Ativar menções neste artefato» fica **desabilitado**, impedindo ativar o chat sem digitar manualmente um alias ASCII.
- **Depois (`after-enable-{light,dark}-{1440,390}.png`)**: o campo «Your mention name (optional)» sugere `owner`, pode ficar em branco sem bloquear o envio, e o botão «Enable mentions in this artifact» já fica **habilitado** imediatamente (strings vindas do catálogo i18n do Shell em inglês e chinês).

## Cenário 2 — Cadastro de agentes e colisão de nomes (`*-participants-*`)

Chat ativo com duas conexões `Claude` já na conversa (`@Claude` e `@Claude2`) e três conexões pendentes em **Add agent**: duas conexões `Claude` adicionais (conectadas em horários distintos) e uma conexão sem letras ASCII (`助手`):

- **Antes (`before-participants-{light,dark}-{1440,390}.png`)**:
  - A conexão `助手` aparece com o campo `@` vazio e o botão «Adicionar» **desabilitado**.
  - As duas conexões `Claude` aparecem indistinguíveis e sugerem `@Claude` (já em uso, retornando conflito 409 ao clicar).
  - Na linha do tempo, as mensagens dos dois `Claude` mostram o mesmo cabeçalho `Claude`.
- **Depois (`after-participants-{light,dark}-{1440,390}.png`)**:
  - A conexão `助手` sugere `@agent` (opcional) e o botão «Add» fica **habilitado** mesmo se o campo for limpo.
  - As duas conexões `Claude` mostram seus horários de conexão para distinção visual e sugerem aliases livres `@Claude3` e `@Claude4` (e `aria-label` distintos no botão e no campo), preservando os aliases existentes `@Claude` e `@Claude2`.
  - Na linha do tempo, os remetentes com nome visível colidente exibem `Claude (@Claude)` e `Claude (@Claude2)` com iniciais limpas (`C`) e entrega vinculada à identidade autenticada (grant OAuth) de cada conexão.

## Arquivos

- `before-enable-light-1440.png`, `after-enable-light-1440.png`
- `before-enable-dark-1440.png`, `after-enable-dark-1440.png`
- `before-enable-light-390.png`, `after-enable-light-390.png`
- `before-enable-dark-390.png`, `after-enable-dark-390.png`
- `before-participants-light-1440.png`, `after-participants-light-1440.png`
- `before-participants-dark-1440.png`, `after-participants-dark-1440.png`
- `before-participants-light-390.png`, `after-participants-light-390.png`
- `before-participants-dark-390.png`, `after-participants-dark-390.png`
