# Capacities — propriedades de objeto (cabeçalho)

Evidência coletada em 19/12/2026, sem login, conta, máquina ou dados do Ian. O recorte é a lista de propriedades dentro da página, não a sidebar global, tabela de banco, seletor de propriedades ou card de busca. Captura pública não identifica build/DPR/zoom. Os HEX abaixo são amostras de pixels observados, não valores CSS declarados. Texto e ícones têm antialiasing; os valores são amostras do traço, não tokens garantidos.

## Fontes visuais públicas

- [1. Book e Person com propriedades no cabeçalho — PNG original, 2000 × 1257](https://docs.capacities.io/_ipx/_/reference/media/object-property/book-and-author-side-by-side.png), na [documentação Object Properties](https://docs.capacities.io/reference/object-properties).
- [2. Trip com data, entidade, localização e label — JPEG original, 2940 × 1846](https://docs.capacities.io/_ipx/_/reference/media/user-interface/left-sidebar.jpeg), na [documentação User interface](https://docs.capacities.io/reference/user-interface). Serve para confirmar anatomia; não usei o JPEG para os HEX principais.
- [3. Edição de data com ações da célula — PNG, 2942 × 1850](https://docs.capacities.io/_ipx/_/reference/media/date-picker.png), na [documentação Properties](https://docs.capacities.io/reference/properties). É estado aberto de edição, não prova de hover.
- [4. Project e propriedades deslocadas à esquerda em Focus — PNG, 2000 × 1257](https://docs.capacities.io/_ipx/_/reference/media/user-interface/focus-mode.png). Confirma vazio em outro layout, não usado para os HEX do cabeçalho.
- [5. Atomic Note com Index card — PNG, 2000 × 1257](https://docs.capacities.io/_ipx/_/reference/media/layout-index-card.png), na [documentação Page layouts](https://docs.capacities.io/reference/page-layouts). A documentação diz que esse layout admite recolher propriedades e miniatura. Isso não estabelece controle universal no cabeçalho padrão nem a geometria do botão.

Os links preservam as imagens originais. O esquema abaixo é uma ilustração própria dos valores observados, sem pixels de terceiros.

![Amostras claras e escuras do Capacities](capacities-properties-palette.png)

## Claro: valores do PNG 1, com reprodução

Coordenadas (x,y) partem do canto superior esquerdo. Limiar do contorno do ícone: max(R,G,B) < 145, na região do glifo Authors. Um corte diferente pode mudar a borda de tinta.

| Elemento | Observado / medido | Amostra no PNG 1 |
|---|---|---|
| Fundo aberto | Superfície sem preenchimento de linha perceptível | `#FFFFFF` em (808,346) |
| Ícone ao lado do rótulo | Sim, glifo outline de pessoa em Authors; **13 × 12 pixels de tinta** na captura; caixa CSS não medida | Traço `#636365` em (406,358); bbox [404,354,417,366) |
| Texto principal do rótulo | Traço escuro, sem fundo próprio | `#2C2C2F` em (438,364), amostra repetida; não é cor CSS |
| Chip de entidade | Cápsula quase branca, ícone traz a cor do tipo, texto escuro; é diferente do chip azul Category | Fundo `#FBFAF9` em (785,353); ícone fundo `#DEFCFF` em (647,355); traço texto `#101014` em (782,356) |
| Chip de classificação | Category usa fundo azul claro; não confundir com entidade | `#DBEAFE` em (1546,340) |
| Vazio | Aparece literalmente **Empty**, à esquerda na coluna de valor, cinza e sem chip; várias linhas de Person | Traço em `#7B7675` em (1555,387) |
| Divisores | Horizontais entre linhas e vertical entre rótulos e valores | Horizontal `#F1F0F0` em (855,382); vertical `#EDEDEC` em (634,342) |
| Hover de linha e de entidade | Sem par público antes/depois verificado. A data no PNG 3 mostra ações pequenas na borda direita quando o editor está aberto; não atribuir ao hover | **Não medido** |
| Recolher / mostrar mais | Documentado no layout Index card. Settings pode usar Hidden, Hide When Empty ou Always Show; são opções de visibilidade, não medida do botão. Cabeçalho padrão não comprovou um Show more universal | **Documentado**, visual e hitbox não medidos |

## Escuro: referência histórica e limites

[PNG original release 54 (2942 × 1850)](https://capacities.io/releases/release-54/dark-mode.png). O objeto Question tem tags no cabeçalho, mas não exibe uma grade de linhas. Pela [release 57](https://capacities.io/whats-new/release-57), o tema antigo passou a se chamar **Dark Dimmed**, e outro tema **Dark** tornou-se padrão. Não use estas amostras como o novo Dark nem como prova de chips de entidade no escuro.

| Elemento visível | HEX | Pixel (x,y) |
|---|---|---|
| Fundo do objeto | `#232326` | (1079,562) |
| Canvas externo | `#1A1A1D` | (1576,476) |
| Traço do título | `#FFFFFF` | (237,372) |
| Traço muted do rótulo Tags | `#A6A2A1` | (531,493) |
| Fundo tag violeta | `#424074` | (180,500); 42 px de faixa interior na coluna da amostra, não altura CSS |
| Texto tag violeta | `#EFF2FE` | (190,500) |
| Fundo tag verde | `#315139` | (458,489) |
| Divisor do painel Graph, não da lista | `#3F3F42` | (2650,161) |

Não confirmados no escuro: chip de **entidade** na grade, Empty, ícone próprio dos rótulos de propriedade, divisores da lista e hover. O Show more que aparece no rodapé da captura é do grafo, não do cabeçalho. Não apliquei propostas ao Exams App.

## Hipótese de implementação, não medida

O ponto de partida estático informado pelo Ian é grid `minmax(8em, 28%) 1fr`, gap `.6em 1em`, padding `.5em 0`, divisor 1 px, rótulo muted peso 400 e `.95em`, chip raio `.475em`, padding `.1em .5em`. Não reclassificar esses números como medidas de captura. Se houver um piloto, reservar ícone outline com cor do rótulo, manter Empty legível sem chip e separar hover de linha, hover de entidade e foco por teclado. Medir os três em viewport e zoom conhecidos é o próximo passo.
