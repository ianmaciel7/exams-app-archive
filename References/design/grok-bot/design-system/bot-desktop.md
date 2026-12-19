# Design system observado — aplicativo Grok Bot desktop

Fontes: [Grok Bot Best Practices](https://learn.grok.com/learn/article/grok-bot-best-practices), [Meet Grok Bot](https://learn.grok.com/learn/course/introduction-to-grok-bot/meet-grok-bot/meet-grok-bot?page=1), [changelog Desktop](https://grok.com/product/bot/changelog), [Aparência](https://docs.grok.com/grok-bot/settings-and-notifications). Consulta em 19/12/2026. **Amostras oficiais de desktop**, não captura da máquina do Ian. Os PNGs não informam versão, escala, fonte ou tokens do app. O changelog lista alterações para Desktop 1.13.1+, não comprova o build das capturas.

## Cores e aparência
Nas seis capturas claras, o app usa superfícies brancas/quase brancas, item selecionado em cinza suave, ação principal escura, ação secundária cinza e status de negação em vermelho. Os avatares usam cor própria para distinguir agentes. O app documenta Sistema, Claro e Escuro e duas opções de destaque para mensagens/cards 1:1: cor do Bot (padrão) ou preto. Os valores do tema escuro foram medidos em uma captura pública de terceiro, em separado abaixo. O [estudo oficial](https://grok.com/news/designing-grok-bot#their-computer-not-yours) informa ícone roxo para atividade do computador; o HEX dessa função não foi confirmado.

### Amostras medidas nas imagens
| Papel observado | HEX | PNG, pixel (x,y) |
|---|---|---|
| Fundo de Settings | `#FCFCFC` | Permissões, (570,43) |
| Lista de regras | `#FFFFFF` | Permissões, (560,260) |
| Seleção da sidebar | `#EAEAEA` | Permissões, (120,101); repetido em 17 de 25 vizinhos na amostra |
| Add rule sob o ponteiro | `#363636` | Permissões, (794,632); não prova um token de hover isolado |
| Cartão de aprovação | `#FFFFFF` | Aprovação, (300,47) |
| Ação Allow | `#1B1B1B` | Aprovação, (477,217) |
| Texto de Terminal Denied | `#CD2834` | Sidebar + menu, (476,33); valor mais frequente entre os pixels vermelhos selecionados do texto |
| Ação Not now | `#F3F3F3` | Aprovação, (430,225); área também apresenta `#F2F2F2` |

As coordenadas têm origem no canto superior esquerdo. São pixels de PNG, não tokens de CSS. Veja [paleta estruturada](bot-desktop.palette.json).

## Estados e fontes visuais
| Superfície | Estado e detalhe observados | Evidência oficial |
|---|---|---|
| Sidebar e menu de contexto | Tile selecionado cinza, menu claro redondo, ícone + texto e divisores | [560 × 360](https://media.thoughtindustries.com/thoughtindustries/image/upload/v1/course-uploads/42a39400-2a4d-4832-9f8f-d98f7eeb4b5b/e9zlg1euoix9-gb-bp-img-01-78c953fca493.png) |
| Sidebar, botão + e menu | Item Browse Team Bots destacado; estado Terminal negado em vermelho | [560 × 280](https://media.thoughtindustries.com/thoughtindustries/image/upload/v1/course-uploads/42a39400-2a4d-4832-9f8f-d98f7eeb4b5b/szx1gjw0cpf4-gb-bp-img-10-2327f887fbe2.png) |
| Settings / permissões | Item ativo, badge Team Managed, Auto-review, lista de regras, input e ações Add rule/Cancel | [900 × 701](https://media.thoughtindustries.com/thoughtindustries/image/upload/v1/course-uploads/42a39400-2a4d-4832-9f8f-d98f7eeb4b5b/qesxwnl1og93-gb-bp-img-07-57ee9ce0ae4e.png) |
| Conectar apps | Busca em pílula; filtro All selecionado escuro; grid e botões Connect neutros | [900 × 701](https://media.thoughtindustries.com/thoughtindustries/image/upload/v1/course-uploads/42a39400-2a4d-4832-9f8f-d98f7eeb4b5b/mhn6blscr75q-intro-gb-v3-L01-img-01-4ebdab3e132a.png) |
| Painel de detalhes | Activity selecionada, Library alternativa, avatar, computador Asleep e selects Voice/Language | [360 × 600](https://media.thoughtindustries.com/thoughtindustries/image/upload/v1/course-uploads/42a39400-2a4d-4832-9f8f-d98f7eeb4b5b/x41v01v8ir8l-intro-gb-v3-L01-img-03-42e607dd9029.png) |
| Cartão de aprovação | Contorno discreto; trecho de código com fundo claro; Allow escuro e Not now cinza | [542 × 272](https://media.thoughtindustries.com/thoughtindustries/image/upload/v1/course-uploads/42a39400-2a4d-4832-9f8f-d98f7eeb4b5b/we6fypidkvog-01-meet-grok-bot-img-06-ebcce3c8e5ec.png) |

## Movimento: produto versus demonstração
A documentação descreve hover do avatar para ver atividade, painel lateral fixo que abre sem sair da conversa e controle em tela cheia. O artigo público demonstra seis estados animados de avatar e foi exercitado no navegador. Nenhuma dessas fontes estabelece duração, rigidez ou amplitude de animação do app Windows. O [guia experimental](https://grok.com/guides/bot/designing-grok-bot-with-grok-bot) apresenta conceitos de macOS, não parâmetros do build atual.

**Para o Exams App (inferido):** testar seleção com fundo neutro suave e cor reservada para identificar estados importantes. No painel lateral, manter o conteúdo principal visível e entrar em tela cheia só quando o usuário solicitar. Não use os tokens do [site de produto](bot-site.md) para preencher os campos ainda desconhecidos do app.

Não confunda o vermelho do texto de negação com o vermelho vivo da [demonstração de avatares](bot-avatar.palette.json). O segundo identifica um personagem, não um erro. O [manual de aparência](https://docs.grok.com/grok-bot/settings-and-notifications#appearance) explica que a cor do Bot pode ser aplicada a mensagens e cards 1:1, mas não publica a tabela completa de valores.

## Amostras do tema escuro

[Paleta escura e coordenadas](bot-desktop-dark.palette.json): sidebar `#111111`, tela de conversa `#070707`, superfície de mensagem `#262626`, painel inferior da sidebar `#181818`, fundo do aviso `#261B1C`. São pixels planos do PNG de um usuário em um fórum público, sem versão confirmada. O [changelog oficial](https://grok.com/product/bot/changelog) confirma o tema escuro e o [filme de lançamento](https://grok.com/news/introducing-grok-bot) mostra uma janela escura, mas não fornecem HEX. O filme é filmagem com tratamento de cor, não foi usado para a medição. Não inferimos cores de texto, hover ou borda a partir do PNG.
