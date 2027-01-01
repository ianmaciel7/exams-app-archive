# Sidebar: mapeamento dos repositórios e proposta única

Levantado em 23/11/2026 lendo o código de todas as branches relevantes dos repositórios de referência. Referências externas de aparência: Capacities, ChatGPT e Claude. Nada aqui copia interface: o que se reaproveita é comportamento e estrutura.

## 1. O que cada repositório e branch tem

### notes-app (o mais rico; 17 branches, 11 com sidebar)

| Branch | O que a sidebar é | Funcionalidades próprias |
| --- | --- | --- |
| `old-1` | não tem | — |
| `old-2` | só especificação e auditoria | `.agents/rules/capacities-sidebar-parity.md` e `docs/references/CAPACITIES_SIDEBAR_AUDIT_2026-08-15.md`: o contrato medido do Capacities (geometria, tokens, hover, foco, ativo, menu de overflow, fixados, seções personalizadas) |
| `old-3` | primeira sidebar Capacities (`capacities-sidebar.tsx`) | fixados, colapsar, tooltips, rail, primeiros sinais de lixeira e tipos |
| `old-4` | sidebar Capacities madura | **tipos de objeto** (265 menções), fixados com armazenamento próprio (`workspace-sidebar-pinned-storage.ts`), **lixeira**, arrastar e reordenar, ordenação manual/alfabética por seção, explorar, calendário, tarefas, importar/exportar, evidências medidas em `artifacts/reference-evidence/` |
| `old-5` | **a mais completa** | tudo do `old-4` mais: `app-sidebar-sortable-dnd.tsx` (dnd-kit, ponteiro com distância 5 e sensor de teclado), `app-sidebar-object-type-studio.tsx` (criar e editar tipo de objeto, ícone e tom), `app-sidebar-floating-nav.tsx` (linhas utilitárias e rodapé), `app-sidebar-primary-actions.tsx` (ações primárias **Novo, Buscar, Explorar, Calendário, Tarefas** com atalhos e dicas), menu de contexto por linha com ~12 comandos, coleções por tipo, recentes, seções personalizadas, trilha de navegação (`sidebar-navigation-trace.ts`) |
| `old-6`, `old-8`, `old-9` | só o scaffold shadcn | — |
| `old-7` | `space-sidebar.tsx` enxuta | colapsar, tooltips, rail |
| `old-10` | **a melhor em mecânica da coluna** (`space-frame.tsx`, `domain/sidebar.ts`) | peek com 300 ms para abrir e 150 ms para fechar, resize por arraste e por teclado, limites 160–360 com padrão 240 e passo 16, persistência em cookie (`sidebar_state`, `sidebar_width`, 7 dias), atalho `[`, gaveta mobile com foco |
| `old-11` | **a mais limpa e a mais recente** | `space-shell-sidebar.tsx` com `SidebarHeader`/`Content`/`Footer`, space switcher com criar space, `sidebar-user-menu.tsx` (avatar, tema, configurações, sair), navegação com **skeleton, vazio e erro com `role="alert"`**, diálogos de criar space e configurações |
| `dev`, `main`, `stag` | só o scaffold shadcn | — |

### exams-app-antigo-2 (`dev`) — o protótipo que mais se parece com o produto

`prototype/exam-app-0.1.1__index.html`, 9 253 linhas, sidebar inteira em HTML e JS:

- coluna 284 px, limites 224–384, resize com `role="separator"` e **duplo clique volta ao padrão**, `Ctrl+B`, off-canvas, gaveta mobile de 300 px ou 86 vw;
- topo: space switcher em popover com **busca, ordenação estável e alça de arraste acessível** (issue #138);
- ações primárias: botão **Novo** com menu (`Ctrl+Alt+N`) ao lado do botão de busca (`Ctrl+K`);
- navegação: Fixados → documentos por grupo → **Concursos** como árvore (concurso → edição → cargo) → **Leituras** com triagem por estágio → **Tipos de objeto** como árvore, com ocultar e adicionar tipo → **seções personalizadas** → linha "adicionar seção" que só aparece no hover da sidebar;
- cabeçalho de seção: contador, menu de ações (ordenar manual ou alfabética) e botão "+";
- linhas: ícone, contador, menu "mais", arraste com indicador antes/depois, menu de contexto;
- rodapé: linhas utilitárias **Grafo**, **Lixeira** e **Ajuda** (submenu colapsável) e barra horizontal de ícones (conta, sincronização, configurações, tema, atalhos);
- `env(safe-area-inset-*)` em todos os paddings; estado das seções salvo por space.

### shadcn-template e shadcn-firebase-template (`main`)

`src/components/ui/sidebar.tsx`, o primitivo canônico. Dá o vocabulário: `SidebarProvider` com cookie e `Ctrl+B`, `Sidebar` com `collapsible` em `offcanvas`, `icon` ou `none`, `SidebarRail`, `SidebarInset`, `SidebarInput`, `SidebarHeader/Content/Footer/Separator`, `SidebarGroup(+Label, Action, Content)`, `SidebarMenu(+Item, Button, Action, Badge, Skeleton, Sub, SubItem, SubButton)`, tooltip à direita só quando recolhida, larguras 16rem, 18rem no mobile e 3rem na trilha de ícones.

### exams-app-old (`dev`) e exams-app (`main`)

Sem sidebar. O `exams-app-old` só tem documentação e skills; o `exams-app` é o repositório novo, ainda vazio.

## 2. A melhor solução para cada parte

| Parte | De onde vem | Por quê |
| --- | --- | --- |
| Vocabulário de componentes e slots | shadcn-template | é o padrão, já conhecido e acessível por construção |
| Mecânica da coluna (colapsar, peek, resize, persistência) | notes-app `old-10` | é a única com peek medido e resize por teclado |
| Duplo clique no divisor para voltar ao padrão | protótipo | custa nada e resolve o resize perdido |
| Estrutura da navegação do domínio | protótipo | Concursos em árvore e Leituras com triagem são do nosso produto, não do Capacities |
| Seções (contador, menu, "+", ordenação, personalizadas) | `old-5` e protótipo | `old-5` tem a semântica, o protótipo tem a forma |
| Arrastar e reordenar | `old-5` | dnd-kit com sensor de teclado é a única versão acessível |
| Menu de contexto e menu "mais" da linha | `old-5` | lista de comandos já validada contra a referência |
| Tipos de objeto | `old-5` (object type studio) | criar e editar tipo, com ícone e tom |
| Lixeira e Grafo como linhas utilitárias | protótipo | ficam no rodapé, fora da navegação de conteúdo |
| Rodapé e menu do usuário | `old-11` + protótipo | `old-11` tem o menu com tema e sair, o protótipo tem a barra de ícones |
| Estados de carregando, vazio e erro | `old-11` | o único que trata os três |
| Space switcher | protótipo (#138) + `old-5` | busca, reordenação por arraste e por teclado, criar, renomear, excluir |
| Aparência | Capacities para densidade e hierarquia; ChatGPT e Claude para a sobriedade do rodapé e do switcher | combina com a linguagem que já adotamos (sem ícone por linha, seções em título, 14 px) |

## 3. Proposta única

Uma sidebar, cinco faixas, de cima para baixo.

**1. Cabeçalho.** Space switcher (ícone, nome, popover com busca, lista reordenável por arraste e por `Alt` + setas, criar, renomear, excluir) e botão de recolher à direita.

**2. Ações primárias.** Botão **Novo** com menu (`Ctrl+Alt+N`) e botão de busca (`Ctrl+K`). Abaixo, o campo de filtro da própria barra, que filtra as linhas e ignora seções recolhidas enquanto há texto. `Explorar`, `Calendário` e `Tarefas` do `old-5` ficam **fora** desta faixa (ver dúvidas).

**3. Navegação (rola).** Seções, nesta ordem: Fixados, Estudo, Leituras, Concursos (árvore concurso → edição → cargo), Tipos de objeto (árvore), seções personalizadas e a linha "adicionar seção" no hover. Cada cabeçalho tem contador, menu (ordenar manual ou alfabética, renomear, recolher todas, remover) e "+". Cada linha tem contador em badge, ações no hover ou foco (fixar, mais), menu de contexto com os mesmos comandos, arraste com indicador antes/depois e reordenação por `Alt` + setas. Subníveis com fio vertical à esquerda. Estados de carregando, vazio e erro.

**4. Rodapé fixo.** Linhas utilitárias: Grafo, Lixeira, Configurações e Ajuda (submenu colapsável). Depois a linha do usuário (avatar, nome, menu com conta, configurações, tema e sair).

**5. Barra de ícones.** Conta, configurações, tema e atalhos, com tooltip à direita.

**Transversal.** Colapsar off-canvas com persistência por dispositivo; peek flutuante com 300/150 ms, que nunca fixa; resize 160–360, padrão 240, passo 16, duplo clique restaura; rail clicável na borda; `Ctrl+B` e `[`; `Esc` fecha menu, peek ou gaveta; gaveta modal no mobile; tooltip só em texto truncado e em botão só de ícone; `env(safe-area-inset-*)`; estado de seções e ordenação salvos por space; `prefers-reduced-motion` desliga transições.

## 4. Dúvidas antes de fechar

1. **Explorar, Calendário e Tarefas** (`old-5`) entram? São bons, mas presumem agenda e tarefas que o produto ainda não tem.
2. **Trilha de ícones** como modo recolhido (o `collapsible="icon"` do shadcn) em vez de off-canvas? A auditoria do `old-2` avisa que prejudica a descoberta; eu manteria off-canvas com peek.
3. **Status de sincronização** no rodapé: depende de backend que ainda não existe.
4. **Grafo**: fica como linha utilitária no rodapé, ou fora da sidebar?
