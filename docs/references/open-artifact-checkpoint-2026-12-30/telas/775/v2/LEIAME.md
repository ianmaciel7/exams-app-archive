# Capturas v2 — Issue #775 (Barra inferior em Page após remoção do painel Dev)

Capturas de tela geradas com Playwright (Chromium, servidor local em `127.0.0.1`) abrindo páginas do tipo interno `page` dentro do Shell padrão, já alinhado ao `main` sem o painel Dev nem o botão Dev.

As capturas de "antes" permanecem no diretório pai (`../antes-*.png`).

## Arquivos capturados

| Arquivo | Cenário | Tema | Viewport | Descrição |
| --- | --- | --- | --- | --- |
| `depois-light-1440.png` | Página padrão (depois) | Claro (`light`) | 1440×900 | Barra inferior flutuante centralizada com **Comment**, **Edit element** e o botão de recolher (**Hide page tools**), sem botão Dev. |
| `depois-dark-1440.png` | Página padrão (depois) | Escuro (`dark`) | 1440×900 | Mesmo cenário no tema escuro. |
| `depois-light-390.png` | Página padrão (depois) | Claro (`light`) | 390×844 | Layout estreito (390 px): a barra tem 279 px de largura, centralizada, sem quebra de linha nem estouro horizontal. |
| `depois-dark-390.png` | Página padrão (depois) | Escuro (`dark`) | 390×844 | Layout estreito (390 px) no tema escuro. |
| `rodape-light-1440.png` | Página com botão fixo no rodapé | Claro (`light`) | 1440×900 | Após recolher a barra inferior para o canto inferior esquerdo (`^`), o botão fixo centralizado da página (**Confirm order**) fica descoberto e recebe o clique (`Button clicks: 1`). |
| `rodape-dark-1440.png` | Página com botão fixo no rodapé | Escuro (`dark`) | 1440×900 | Mesmo cenário de rodapé fixo no tema escuro. |
| `rodape-light-390.png` | Página com botão fixo no rodapé | Claro (`light`) | 390×844 | Layout estreito (390 px): o botão de expandir no canto inferior esquerdo não sobrepõe o botão fixo centralizado da página (`Button clicks: 1`). |
| `rodape-dark-390.png` | Página com botão fixo no rodapé | Escuro (`dark`) | 390×844 | Mesmo cenário estreito (390 px) no tema escuro. |

## Verificações adicionais executadas no navegador

- **Catálogo de strings (EN e zh-CN)**: verificado com `locale: 'en-US'` (**Comment**, **Edit element**, **Hide page tools**) e `locale: 'zh-CN'` (**评论**, **编辑元素**, **收起页面工具**, `aria-label="页面工具"`).
- **Sobreposição de botão fixo no rodapé**: comprovado no Chromium que, expandida, a barra sobrepõe o botão fixo centralizado; após recolher, o controle fica no canto inferior esquerdo (longe do centro e do canto inferior direito usado pelo lançador avulso de comentários), libera `--foot-bar` (`0px`), persiste em `sessionStorage` durante a sessão e permite clicar no botão da página sem bloqueio.
- **Teclado, foco e movimento reduzido**: `ArrowRight`, `Home` e `End` percorrem os botões da barra; recolher via `Enter` transfere o foco para o botão de expandir (`#pageBarExpand`) e expandir via `Enter` devolve o foco ao primeiro botão da barra (`#pageBarComment`); com `prefers-reduced-motion: reduce`, a duração de transição dos controles cai para `0.01ms`.
- **Prévia de edição de elemento**: verificada na suíte E2E `page-bottom-bar` (e pela ponte `draft-shell-e2e.test.ts`), abrindo **Edit element** direto da barra e bloqueando a ação nos 5 contextos negados (`hosted`, `hosted-origin`, `snapshot`, `viewer`, `restricted`).

## O que não foi capturado

- Estados hospedados/somente leitura/restritos/snapshot e o fluxo interativo do modal de prévia de edição não têm capturas individuais aqui, pois são cobertos pela suíte E2E `e2e/page-bottom-bar.test.mjs` e pelos testes unitários.
