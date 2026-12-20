# Sidebar: oito referências para o Exams App

20/12/2026. **M** = medido em execução nesta rodada; **C** = código/CSS declarado e relido, não medição do aplicativo rodando; **P** = amostra de pixels registrada em captura oficial; **D** = documentado pelo fabricante; **E** = estimativa/derivação explicitada; **—** = não verificado. Valores em px são CSS px, exceto quando indicado. A unidade de comparação é a sidebar principal de desktop, não o menu de marketing, o painel de propriedades ou uma aba no conteúdo.

### ChatGPT web
| Campo | Resultado |
|---|---|
| Geometria e fonte | **M**, [ChatGPT web anônimo](https://chatgpt.com/) em 1363 × 936, DPR 1: painel **260 px** expandido / **56 px** recolhido. Linha **New chat: 36 px**, padding **10 px/lado**, recuo externo da lista **6 px**, gap **6 px**, SVG **20 × 20 px**, fonte de sistema **14 px / 400**, entrelinha **20 px**, raio **10 px**. |
| Fundo / hover / ativo | **M**, claro: **#FCFCFC / #E8E8E8 / —**. Escuro: **#000000 / #414141A6 / —**. O hover escuro é `rgba(65,65,65,.65)`; resulta em cerca de **#2A2A2A** sobre preto (**E**, composição). Não havia conversa selecionada na sessão anônima. |
| Seções, criar, rodapé e motion | **M**: New chat no topo, CTA de login embaixo na sessão anônima; títulos de seção do histórico e conta autenticada **—**. O recolhimento deixa um trilho de ícones. Animação declarada de largura **220 ms**, `cubic-bezier(.2,.8,.2,1)`; não é cronometragem de ponta a ponta. |

### Gemini web
| Campo | Resultado |
|---|---|
| Geometria/fonte e cores | Largura, linha, padding, gap, ícone, fonte/peso, raio e HEX fundo/hover/ativo em claro e escuro: **—**. [A rota do app](https://gemini.google.com/app) abriu login, não a sidebar do produto. |
| Seções, criar, rodapé e motion | **D**: menu no topo mostra o painel; Recent traz conversas fixadas; botão de opções aparece na interação com a linha. O Google descreve [Neural Expressive](https://blog.google/innovation-and-ai/products/gemini-app/next-evolution-gemini-app/) com movimento, mas não publica o tempo de recolher. Estilo dos cabeçalhos, posição exata de novo item/conta e curva: **—**. [Ajuda Gemini](https://support.google.com/gemini/answer/13666746). |

### Claude.ai
| Campo | Resultado |
|---|---|
| Geometria/fonte e cores | Largura, linha, padding, gap, ícone, fonte/peso, raio e HEX fundo/hover/ativo em claro e escuro: **—**. [Claude.ai](https://claude.ai/) apresentou login; não usei fontes da tela de entrada como tokens do app. |
| Seções, criar, rodapé e motion | **D**, [layout novo do Claude](https://support.claude.com/en/articles/18694317-get-started-with-the-new-look-in-claude): New chat e Create logo abaixo, seções/pins configuráveis, organização salva na conta. Estilo métrico dos cabeçalhos, rodapé, recolhimento medido e tempos: **—**. |

### Capacities desktop
| Campo | Resultado |
|---|---|
| Geometria/fonte e cores | **C**, [estudo de Windows 1.74.3 / build 34355](https://github.com/ianmaciel7/exams-app-archive/blob/main/docs/references/ui-ux-research-sources/capacities-sidebar-workspace-logic-2026-12-08.md): padrão **18 rem**; ajuste **14–24 rem**; duplo clique no divisor volta a **14 rem**. **E**: **288 px**, **224–384 px**, **224 px** se a raiz for 16 px. Linha, padding, gap, ícone, fonte/peso, raio e HEX fundo/hover/ativo nos dois temas: **—**. Não confundir a lista de propriedades com a sidebar. |
| Seções, criar, rodapé e motion | **D**, [documentação](https://docs.capacities.io/reference/user-interface): seletor de espaço/criação e busca no alto, grupos de navegação/objetos, ajuda e lixeira embaixo; estilo numérico dos cabeçalhos **—**. **C**: controles de abrir/fechar e transições de largura/opacidade; **500 ms** é a opacidade **da alça de resize**, não o tempo de recolher. Duração/easing do painel **—**. |

### Anytype desktop
| Campo | Resultado |
|---|---|
| Geometria e fonte | **C**, [constantes da barra esquerda](https://github.com/anyproto/anytype-ts/blob/a18a7e6de03581d73693aa635e3d54bfae46764d/src/json/size.ts): padrão **284 px**, faixa declarada **72–480 px**, limiar minimal **160 px**. [Linha da árvore](https://github.com/anyproto/anytype-ts/blob/a18a7e6de03581d73693aa635e3d54bfae46764d/src/scss/widget/tree.scss): **28 px** de altura, padding **4 px/lado** (início **8 px** na variante seção), gap flex **2 px**, ícone de objeto com base **20 px** e margem direita **6 px**, raio **6 px** no highlight. [Fonte global](https://github.com/anyproto/anytype-ts/blob/a18a7e6de03581d73693aa635e3d54bfae46764d/src/scss/common.scss) Inter **14 px**; peso computado da linha **—**. |
| Fundo / hover / ativo | **C**: wrapper claro **#FFFFFF**, escuro **#171717**. Na árvore, hover/ativo compartilham o overlay: claro **#0000000D** (preto a 5%); escuro **#FFFFFF0D** (branco a 5%). **E**: sobre os fundos acima, aproximadamente **#F2F2F2 / #232323**. [Tokens claros](https://github.com/anyproto/anytype-ts/blob/a18a7e6de03581d73693aa635e3d54bfae46764d/src/scss/_vars.scss) · [tokens escuros](https://github.com/anyproto/anytype-ts/blob/a18a7e6de03581d73693aa635e3d54bfae46764d/src/scss/theme/dark/common.scss). |
| Seções, criar, rodapé e motion | **C**: [cabeçalho de widgets](https://github.com/anyproto/anytype-ts/blob/a18a7e6de03581d73693aa635e3d54bfae46764d/src/scss/component/sidebar/page/widget.scss): **12 px / 500**, botão de adicionar à seção de **12 px**, ações em hover/ativo; rodapé/conta **—**. [Sidebar](https://github.com/anyproto/anytype-ts/blob/a18a7e6de03581d73693aa635e3d54bfae46764d/src/scss/component/sidebar/common.scss): **200 ms**, `cubic-bezier(.2,0,0,1)`; hover da árvore **150 ms**, `cubic-bezier(.22,1,.36,1)` na opacidade ([mixins](https://github.com/anyproto/anytype-ts/blob/a18a7e6de03581d73693aa635e3d54bfae46764d/src/scss/_mixins.scss)). Não medi o binário rodando. |

### Obsidian desktop
| Campo | Resultado |
|---|---|
| Geometria/fonte e cores | **—** para números e HEX de ambos os temas. A [documentação de CSS](https://docs.obsidian.md/css/navigation) confirma tokens separados de fonte/peso, padding, hover, ativo e selecionado, mas não fixa os valores do tema que o usuário está usando. |
| Seções, criar, rodapé e motion | **D**: [File Explorer](https://obsidian.md/help/plugins/file-explorer) tem botões de nova nota e pasta no topo, ícones Lucide identificados pela documentação, pastas recolhíveis e opção de revelar a nota ativa. Estilo medido do cabeçalho, conta/rodapé, geometria de recolhimento da barra e tempo: **—**. |

### Notion web
| Campo | Resultado |
|---|---|
| Geometria/fonte e cores | **—** para sidebar do workspace. [A página pública verificada](https://notion.notion.site/Getting-started-with-Projects-Tasks-Sprints-b9bc1775be334046a46c38149362a978) não renderiza a sidebar autenticada; métricas das abas da página não servem de substituto. |
| Seções, criar, rodapé e motion | **D**, [guia da sidebar](https://www.notion.com/help/navigate-with-the-sidebar): Teamspaces, Shared e Private recolhíveis; criação pelo menu de novo item ou por seção; Library, Help e Bin na parte inferior do Home. Estilo métrico do cabeçalho, conta, largura recolhida e tempo de animação: **—**. |

### Linear
| Campo | Resultado |
|---|---|
| Geometria/fonte e cores | Largura, linha, padding, gap, ícone, fonte/peso e raio **—**. **P histórico**: **#0F1011** no fundo lateral de uma imagem escura do [artigo oficial sobre StyleX](https://linear.app/now/styling-linear-for-the-future-stylex), registrado no [benchmark §7](https://github.com/ianmaciel7/exams-app-archive/blob/60789637a3e688f004458042857dd87f390f78cf/docs/references/ui-ux-research-sources/exams-app-design-system-benchmark-2026-12-19.md). Isso não fixa o escuro padrão. Hover/ativo e os três HEX do claro: **—**. Linear documenta que recalcula tokens a partir do tema e estado. |
| Seções, criar, rodapé e motion | **D**: [Workspace/seções personalizáveis](https://linear.app/changelog/2024-12-18-personalized-sidebar) e [times agrupados](https://linear.app/docs/teams). [Recolhe por `[` ou pela borda](https://linear.app/changelog/unpublished-collapsible-sidebar); topo para reabrir. Estilo medido dos cabeçalhos, posição atual exata de novo item/conta e duração/easing: **—**. |

**O que dá para testar no Exams App sem inventar paridade:** usar 36 px como comparação para a linha de navegação global (ChatGPT) e 28 px como comparação para uma árvore mais densa (Anytype). São duas superfícies diferentes, não um padrão universal. Validar seleção, área clicável e legibilidade nos dois temas antes de adotar.
