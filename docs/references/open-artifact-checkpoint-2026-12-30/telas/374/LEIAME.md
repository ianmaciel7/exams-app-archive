# Capturas antes/depois — PR #374

Painel Dev (`page/dev-panel`, aba **Para você**): fotos na resposta e texto longo sem cortar.

## Commits

- **Antes** (`wt-before`): `c3d323b0`
- **Depois** (`wt-after`): `2ba76a3a`

## Telas capturadas

Todos os arquivos usam `deviceScaleFactor: 2`.

| Arquivo (`antes-` / `depois-`) | Viewport | Tema | O que mostra |
| --- | --- | --- | --- |
| `foto-claro.png` | 1440×900 | Claro | Imagem colada (evento `paste`) no campo de resposta em **Para você**. Antes: sem botão **Adicionar foto** nem prévia. Depois: prévia com **Remover** e botão **Adicionar foto**. |
| `foto-escuro.png` | 1440×900 | Escuro | O mesmo estado no tema escuro. |
| `texto-longo-claro.png` | 1440×900 | Claro | Texto de 41.234 caracteres inserido via `execCommand('insertText')`, rolado até o fim. Antes: cortado em 4.000 caracteres (`[0064]`), sem aviso. Depois: texto inteiro (`[0655]`), borda de erro, **Enviar** desativado e aviso (`São 41.234 caracteres, e cabem 40.000: tire 1.234.`). |
| `texto-longo-escuro.png` | 1440×900 | Escuro | O mesmo estado no tema escuro. |
| `janela-claro.png` | 1440×900 | Claro | Painel aberto por **Abrir em outra janela**, com imagem colada no campo de resposta. |
| `mobile-claro.png` | 390×844 | Claro | Painel em tela estreita (`data-narrow`), com imagem colada no campo de resposta. |

## Não capturado

- **Envio efetivo da resposta e leitura de `answerPhotos` / `_blobs/<id>`**: evitado para não alterar os arquivos do exemplo `page/dev-panel`.
- **Estado "Não enviado"** (pergunta removida da lista enquanto a resposta é escrita): exigiria mutação concorrente no banco do artefato.
- **Foto dentro da aba Plano**: o exemplo `page/dev-panel` não traz perguntas abertas na aba **Plano**.
- **Comentário longo (> 4.000 caracteres) no balão da página e quebra de linha de texto sem espaços**: não capturados neste conjunto para manter o foco no fluxo principal de **Como ver**.
- **Área de transferência real do sistema operacional**: o teste usa `ClipboardEvent('paste')` sintético com um PNG gerado em memória.
