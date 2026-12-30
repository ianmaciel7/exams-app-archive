# Capturas — Issue #775 (Barra inferior em Page: Comment e Edit element)

Capturas de tela geradas com Playwright (Chromium, servidor local em `127.0.0.1`) abrindo uma página do tipo interno `page` sem a capacidade `dev` declarada, dentro do Shell padrão.

## Arquivos capturados

| Arquivo | Estado | Tema | Viewport | Descrição |
| --- | --- | --- | --- | --- |
| `antes-light-1440.png` | Antes (`main`) | Claro (`light`) | 1440×900 | Página `page` no Shell sem barra inferior. |
| `depois-light-1440.png` | Depois | Claro (`light`) | 1440×900 | Página `page` com a barra inferior flutuante centralizada (**Comment** e **Edit element**). |
| `antes-dark-1440.png` | Antes (`main`) | Escuro (`dark`) | 1440×900 | Página `page` no tema escuro sem barra inferior. |
| `depois-dark-1440.png` | Depois | Escuro (`dark`) | 1440×900 | Página `page` no tema escuro com a barra inferior flutuante (**Comment** e **Edit element**). |
| `antes-light-390.png` | Antes (`main`) | Claro (`light`) | 390×844 | Layout estreito (390 px) sem barra inferior. |
| `depois-light-390.png` | Depois | Claro (`light`) | 390×844 | Layout estreito (390 px) com a barra inferior centralizada, sem quebra nem estouro horizontal. |
| `antes-dark-390.png` | Antes (`main`) | Escuro (`dark`) | 390×844 | Layout estreito (390 px) no tema escuro sem barra inferior. |
| `depois-dark-390.png` | Depois | Escuro (`dark`) | 390×844 | Layout estreito (390 px) no tema escuro com a barra inferior centralizada. |

## Verificação interativa

Na versão **Depois** (sem `dev`), também foi verificado ao vivo no Chromium:
- **Comment** ativa o modo normal de comentários da página para escolher um lugar (`aria-pressed="true"`) e abre o compositor ao clicar no elemento; clicar novamente desativa o modo.
- **Edit element** ativa a seleção local de elemento (`#devPointBar` posicionada acima de `#page-bar`, sem sobreposição), abre o diálogo existente **Prévia de edição** (`draft-element-preview.ts`) ao escolher um elemento com `data-oa-edit-id`, aplica a edição somente na prévia isolada sem alterar o documento original e fecha corretamente ao descartar.

## O que não foi capturado

- Estados hospedados/somente leitura/restritos/snapshot (nos quais **Edit element** e/ou a barra inteira ficam ocultos) foram cobertos pelos testes unitários em vez de capturas individuais.
- O painel Dev não foi alterado nesta etapa e não teve capturas dedicadas.
