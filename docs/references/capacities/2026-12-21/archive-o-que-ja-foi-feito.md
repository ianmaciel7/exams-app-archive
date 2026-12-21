# Exams Archive — o que já foi feito

> Cópia pública revisada: dados individuais, identificadores privados e menções pessoais removidos ou generalizados. Mantidos os conceitos, regras e proveniência técnica.

Levantamento de 21/12/2026, só leitura histórica, para a Fase 1. Não é pedido para copiar código ou visual antigo.

## As 10 lições mais úteis para a sidebar

1. Separar navegação global, área principal e contexto; a sidebar não deve executar a tarefa principal.
2. Organizar Concursos em árvore, com relações e contadores reais, sem confundir hierarquia de domínio com atalhos pessoais.
3. Fixados é uma lista ordenada de referências ao mesmo objeto (não cópias), com desafixar separado de excluir.
4. Tipos de objeto têm identidade, contador, ação de criar e menu por tipo; não são apenas links estáticos.
5. Novo e Buscar têm propósitos distintos: Novo seleciona o tipo, Buscar recupera objetos existentes.
6. Ações de linha aparecem no hover e no foco; em toque não podem depender de hover. ⋯ e botão direito devem oferecer comandos equivalentes.
7. Recolher, revelar temporariamente (peek) e redimensionar são estados diferentes; preservar largura e oferecer teclado/reset do divisor.
8. Arrastar reordena no nível correto; soltar em Fixados fixa; mudança de seção deve preservar identidade. Ordenação A–Z bloqueia reordenação manual.
9. Renomear inline, confirmação/cancelamento, lixeira, restauração e desfazer precisam ser ações reais, não menus decorativos.
10. Registrar regras em um contrato de estados e testar com teclado, toque, claro/escuro e reload antes de reinventar o visual.

## Método e contagem

MCP Exams Archive disponível via túnel; não apareceu ferramenta separada exams-archive-history. O índice retornou local-index-snapshot (SHA256 d2acb548fd0e7f721d440cec57c03b2544b514ca55d69544f9c729eee92bcbb8), com exams-app 45 commits, exams-app-antigo-2 1051, exams-app-old 780, além de notes-app old-* e outros. GitHub autorizado usado para guia do repositório ianmaciel7/exams-app-archive no commit exato. Nenhum teste foi executado, nenhuma captura foi aberta. Datas de commits e de documento são identificadas separadamente. 'Aberto' significa conteúdo recebido via archive_read/GitHub, não mero resultado; código de teste é contrato histórico, não prova de execução ou aprovação humana. Cada achado é uma regra distinta (vários podem vir do mesmo arquivo); duplicatas de commits/mesmo blob não são contadas.

| Tema | Achados por leitura |
|---|---:|
| 1. Sidebar | 10 |
| 2. Abas e painel lateral | 5 |
| 3. Busca e paleta | 4 |
| 4. Questões e tentativa | 6 |
| 5. Entidades e modelo | 4 |
| 6. Decisões e rejeições do responsável pelo produto | 5 |
| Total | 34 |

## A. Conteúdo aberto e lido

A origem de cada regra está indicada pelo ID da fonte; o catálogo abaixo traz repositório, SHA completo, caminho, data e tipo para cada ID. As referências a branches no documento são relatos dos autores, não leitura direta dessas branches nesta rodada.

### 1. Sidebar

- **1.1 Estrutura e seções** [S1,S2]. Regra: O protótipo reúne Concursos (concurso → edição → cargo), Leituras por estágio, Tipos de objeto, Fixados e seções personalizadas. A linha Adicionar seção surge no hover. Fase 1: Manter uma árvore informacional coerente e não fazer cada seção virar página inventada.
- **1.2 Fixados** [S1,S2]. Regra: IDs em lista ordenada, resolução pelo índice de objetos; fixar/desafixar afeta essa lista, não o objeto original. Fase 1: Usar referência canônica, evitar cópias e permitir reordenar.
- **1.3 Tipos e Novo** [S1,S2]. Regra: O tipo tem ícone, nome, total, filhos e ação criar; Novo abre filtro de tipos. O estúdio completo ficou apenas como placeholder. Fase 1: Manter tipos e objetos distintos e não prometer criação completa sem implementação.
- **1.4 Menus de contexto** [S1,S2]. Regra: Menu do tipo inclui criar, modelo, fixar, configurar, importar; item oferece renomear, fixar/desafixar, duplicar e lixeira; F2 ou duplo clique inicia edição. Fase 1: Mesma semântica no ⋯ e botão direito, com Enter/Esc na edição.
- **1.5 Hover e teclado** [S2]. Regra: Ações substituem o contador no hover/foco/menu aberto; cabeçalhos revelam ações; há foco de árvore e setas. Fase 1: Não esconder comandos de quem usa teclado; contador não é posição.
- **1.6 Recolher e resize** [S1,S2]. Regra: Off-canvas 0, zona de borda com peek 300 ms para abrir e 150 ms para fechar; resize 160–360, padrão 240, passo 16, Home/End e duplo clique. Fase 1: Modelar largura e estado independentes; valores são históricos, não regra atual aprovada.
- **1.7 Arrastar** [S1,S2]. Regra: Reordena mesmo array; soltar sobre Fixados adiciona ID, A–Z impede drag; seção personalizada cria um registro com novo ID e nome/tipo. Fase 1: A intenção era atalho, mas o código cria novo ID: corrigir semântica na Fase 1 para referenciar o original e testar destino vazio.
- **1.8 Lixeira** [S1,S2]. Regra: Excluir remove item e pins associados, preserva posição/parent para restaurar e mostra Desfazer; toast no código dura 5000 ms. Fase 1: Testar restauração do objeto e vínculos; não assumir que pins voltam. Não usar duração como padrão universal.
- **1.9 Leituras e filtros** [T1]. Regra: Teste verifica Todos, Caixa de entrada, Ler depois, Prioritários e Arquivados, Visões filtradas, aria-current e isolamento por espaço. Fase 1: Se Leituras entrar, usar estado real de triagem e consulta salva, sem duplicar itens.
- **1.10 Gerações recuperadas** [S3,S4]. Regra: Old-5 tinha ações e estúdio, old-10 mecânica de coluna, old-11 estados; antigo-2 organiza domínio. A comparação documenta perda de ícones, menus e árvore em versão posterior. Fase 1: Não confundir versão mais nova com versão mais rica; escolher comportamento por evidência específica.

### 2. Abas e painel lateral

- **2.1 Comportamento de abas principais** [S6]. Regra: Clique normal substitui a aba ativa; Ctrl/Cmd+clique cria nova instância. Inventário cita 82–200 px, lista de overflow com busca, preview, fixação, arraste e teclado. Fase 1: Preservar ID e histórico de cada aba; decidir explicitamente exceção para aba fixada.
- **2.2 Persistência e fechamento** [S6]. Regra: Old-10 registra até oito abas válidas, fechamento ativa a que tomou o lugar ou a última; old-5 não restaura aba fechada e URL reflete abas. Fase 1: Testar reload e fechar ativa, fechar última, links diretos; limite de oito não é decisão atual.
- **2.3 Painel contextual** [T2]. Regra: Primeira ferramenta substitui Explorar limpo; repetição foca a aba existente. Contextos fixados distintos usam chave tipo + referência + espaço. Fase 1: Distinguir seguir contexto de fixar objeto; não duplicar ferramenta idêntica.
- **2.4 Fechar, overflow e recuperação** [T2]. Regra: Fechar última restaura Explorar e permite desfazer; persistência inválida restaura fallback; overflow pesquisável, ResizeObserver, empilhar via menu; referência ausente é indisponível. Fase 1: Recuperação sem painel vazio ou contexto falso; buscar abas pelo nome completo.
- **2.5 Semântica e regiões** [T3,D2]. Regra: Testes separam rótulo role=tab e botões de fechar/fixar; workspace doc relata painel Explorar, Gráfico, Backlinks, Relacionados e IA. Fase 1: Não aninhar botões dentro de tabs; testar foco real e limitar ferramentas ao escopo aprovado.

### 3. Busca e paleta

- **3.1 Novo versus paleta** [S6]. Regra: Menu Novo separado, tipos com submenu, busca sem acento, recentes visíveis, confirmação por teclado e fallback criar página pelo texto. Fase 1: Não confundir criar e encontrar; recentes e resultados devem vir do mesmo índice.
- **3.2 Atalho central** [T4]. Regra: Registry executa comando uma vez, Ctrl+K no Windows e Cmd+K no mac, bloqueia em input, IME e modal; dicas derivadas do registro. Fase 1: Um único dono para teclado; tooltip e comportamento precisam coincidir.
- **3.3 Navegação por teclado** [T4]. Regra: Alt+setas controla histórico, alternar abas usa Alt+Shift+setas, preservando Ctrl/Mod+Tab para navegador/SO. Fase 1: Evitar interceptar atalhos reservados e testar foco/retorno.
- **3.4 Busca do protótipo** [S2]. Regra: openSearch abre diálogo com campo Buscar no space e listbox, separado do Novo e do seletor de espaços. Fase 1: Manter escopo claro; não afirmar ranking, recentes por dia ou @ sem evidência.

### 4. Questões e tentativa

- **4.1 Questão como página própria** [D1]. Regra: Documento relata 70 questões DATAPREV 2026, filtros por banca/ano/disciplina/concurso, abrir questão, responder e ver gabarito; cartão compartilhado com revisão. Fase 1: Reutilizar um componente e não misturar lista/registro de resposta.
- **4.2 Selecionar não envia** [T5]. Regra: Teste exige botão Responder inicialmente desabilitado; clique só muda seleção pendente, Enter confirma e gabarito só aparece após corrigir. Fase 1: Preservar seleção pendente, confirmação explícita e tentativa independente.
- **4.3 Tesoura e texto associado** [T5]. Regra: Controle separado e acessível, reversível, persistente; excluir desmarca pendência correspondente. Texto associado recolhível apenas quando fonte separada existe, metadados compactos após conteúdo. Fase 1: Não esconder enunciado nem alterar tentativa já confirmada; manter controles distintos.
- **4.4 Pedagogia e feedback** [T6]. Regra: Cinco abas: Gabarito Comentado, Estatísticas, Cadernos, Anotações, Fontes & Edital; resposta não confirmada esconde gabarito e comentário; prova em andamento sem módulo. Fase 1: Separar estudar, fazer prova e revisar depois.
- **4.5 Alternativa do candidato e gabarito** [T6,D4]. Regra: Teste distingue q.gabarito de registros pessoais a/ok/t, conta cada letra, cria links individuais #/resposta/ e usa só histórico real; domínio Resposta tem questão, simulado, data, alternativa, resultado. Fase 1: Na página de tentativa mostrar alternativa marcada e gabarito oficial como campos diferentes, mais resultado/data. A tela histórica completa não foi localizada/aberta, portanto esta é proposta sustentada pelo contrato, não implementação visual confirmada.
- **4.6 Simulado e histórico** [D3]. Regra: Configuração, cronômetro, navegador, resultado e envio de erradas ao caderno existiam; histórico e refazer estavam pendentes, sem teste de cálculo de nota relatado. Fase 1: Manter resultado vinculado à tentativa, distinguir modo prova/estudo, testar duas tentativas e cálculo.

### 5. Entidades e modelo

- **5.1 13 tipos declarados** [D4]. Regra: Concurso(orgão); Órgão; Banca; Edição(concurso, ano, banca); Cargo(edição); Arquivo(formato); Documento(classe, categoria, edição, cargo); PDF(páginas); Questão(disciplina, ano, banca, órgão, edição, cargo); Caderno; Disciplina; Simulado(edição, cargo, ano); Resposta(questão, simulado, data, alternativa, resultado). Fase 1: Comparar com Fase 1 sem impor nomenclatura: Edital e Prova não são tipos independentes nessa tabela histórica; validar evolução atual.
- **5.2 Relações e herança** [D4]. Regra: Órgão promove Concurso; Concurso tem Edições; Banca organiza Edição; Edição oferece Cargos; Arquivo → Documento → PDF; Resposta liga Questão e Simulado. Caderno → Questão é inferência declarada. Fase 1: Manter relações canônicas e backlinks derivados, não duplicar associação nem assumir cardinalidade inferida.
- **5.3 Página de tipo reutilizável** [T7]. Regra: Visão geral/Tudo e seis layouts galeria, lista, tabela, board, mural e embed; filtros/ordem/coleção persistidos por espaço/tipo; coleção guarda referências reais. Fase 1: Fase 1 pode começar por estrutura única de lista/tabela/cartão; fallback honesto sem dados falsos.
- **5.4 Fonte canônica do domínio** [D5]. Regra: Documento distingue ER e tabela de tipos (TYPES), estados de simulado, ADR e issue aberta; não duplicar status em Markdown. Fase 1: Manter lista de propriedades e regras em fonte canônica única, decisão versionada e teste.

### 6. Decisões e rejeições do responsável pelo produto

- **6.1 Rejeição explícita** [S5,S6]. Regra: Documento registra pedido de responsável pelo produto de 23/11: 'ficou horrível, apague e tente de novo recuperando coisas das branches antigas'; paleta papel quente e alternativas B/C foram apagadas. Fase 1: Não reaplicar paleta rejeitada nem reinventar shell; conservar comportamento e comparar estados.
- **6.2 Perda de identidade** [S3]. Regra: Comparação aponta decisão anterior sem ícone por linha e títulos de 14 px; julga que isso apagou identidade dos objetos. Plano revisado propõe ícone neutro por linha/chip por tipo, mas aguarda aprovação. Fase 1: Não tratar conclusão do autor como aprovação do responsável pelo produto. O visual seguinte (S5) escolheu monocromático.
- **6.3 Decisões sem perguntar** [S1]. Regra: Popovers fixos na janela, tooltip em ícone, ações visíveis no toque, bloqueio de drag em alfabética; Explorar/Calendário/Tarefas, sincronização, estúdio completo e rail ficaram de fora. Fase 1: Separar regra proposta de decisão ratificada; não adicionar backend/agenda por nostalgia.
- **6.4 Vocabulário e versões conflitantes** [S5,S6]. Regra: S5 registra space/espaço, não workspace; flashcard como tipo de questão; S1 usa chip colorido e default 240, S5 monocromático e 288. S6 lista 240 no old-10/288 old-5. Fase 1: Não arbitrar silenciosamente: aplicar a rev. atual; preservar divergências como histórico, buscar aprovação para novas decisões.
- **6.5 Guia de escolha (não aprovação)** [G]. Regra: Guia 27/11 propõe selecionar topologia, semântica de regiões e comportamento responsivo por tarefa; preservar rota, foco, seleção e trabalho; testar alternativas sem inventar pontuação. Fase 1: Escolher shell por fluxo de estudo, não por imitação; não vender pesquisa geral como regra do responsável pelo produto.

## Catálogo das fontes abertas (proveniência por achado)

- **S1** — exams-app; commit `f729fa7ecb227b3bb42592f6c2c6ed23db4fc9f0`; `docs/Documentos/01-planejamento/revisao/sidebar-prototipo/decisoes.md`; 23/11/2026 (data do teste no documento); documento aberto integralmente.
- **S2** — exams-app; commit `f729fa7ecb227b3bb42592f6c2c6ed23db4fc9f0`; `docs/Documentos/01-planejamento/revisao/sidebar-prototipo/prototipo-sidebar.html`; 23/11/2026, commit datado pelo índice FTS; código aberto, caracteres 0–59999 de 62402.
- **S3** — exams-app; commit `2dd0922f7094f8c7f305fbb733bfa4dd7cc518f7`; `docs/Documentos/01-planejamento/revisao/sidebar-comparacao-2026-11-23.md`; 23/11/2026; documento aberto integralmente.
- **S4** — exams-app; commit `2dd0922f7094f8c7f305fbb733bfa4dd7cc518f7`; `docs/context/memoria/sidebar-referencias-repos.md`; 23/11/2026; documento aberto integralmente.
- **S5** — exams-app; commit `c624a908c51776f86fab8fade7e1da9748ffb06a`; `docs/Documentos/01-planejamento/revisao/app-shell/decisoes.md`; 23/11/2026 (data declarada no documento); documento aberto integralmente.
- **S6** — exams-app; commit `dfc277cd98239c92d2a6b9f6dea44393b15a626b`; `docs/Documentos/01-planejamento/revisao/app-shell/inventario.md`; 23/11/2026 (contexto declarado no documento); documento aberto integralmente.
- **G** — ianmaciel7/exams-app-archive; commit `8ac1a42f7f179514d85174e7772453e11c3324a2`; `docs/references/ui-ux-research-sources/app-shell-selection-guide-2026-11-27.md`; 27/11/2026 (commit); documento aberto no GitHub no SHA exato.
- **T1** — exams-app-antigo-2; commit `940b196948b96e9082f8a6284bd76691d1ca4b76`; `tests/reader-sidebar-nav.test.mjs`; 17/11/2026 14:28:06 −03:00 (commit indexado); código de teste aberto integralmente; não executado.
- **T2** — exams-app-antigo-2; commit `940b196948b96e9082f8a6284bd76691d1ca4b76`; `tests/right-panel-tabs.test.mjs`; 17/11/2026 14:28:06 −03:00 (commit indexado); código de teste aberto integralmente; não executado.
- **T3** — exams-app-antigo-2; commit `940b196948b96e9082f8a6284bd76691d1ca4b76`; `tests/tabs-semantic-a11y.test.mjs`; 17/11/2026 14:28:06 −03:00 (commit indexado); código de teste aberto integralmente; não executado.
- **T4** — exams-app-antigo-2; commit `940b196948b96e9082f8a6284bd76691d1ca4b76`; `tests/workspace-command-router.test.mjs`; 17/11/2026 14:28:06 −03:00 (commit indexado); código de teste aberto integralmente; não executado.
- **T5** — exams-app-antigo-2; commit `940b196948b96e9082f8a6284bd76691d1ca4b76`; `tests/question-confirm.test.mjs`; 17/11/2026 14:28:06 −03:00 (commit indexado); código de teste aberto integralmente; não executado.
- **T6** — exams-app-antigo-2; commit `940b196948b96e9082f8a6284bd76691d1ca4b76`; `tests/question-pedagogy.test.mjs`; 17/11/2026 14:28:06 −03:00 (commit indexado); código de teste aberto integralmente; não executado.
- **T7** — exams-app-antigo-2; commit `940b196948b96e9082f8a6284bd76691d1ca4b76`; `tests/type-workspace.test.mjs`; 17/11/2026 14:28:06 −03:00 (commit indexado); código de teste aberto integralmente; não executado.
- **D1** — exams-app-antigo-2; commit `940b196948b96e9082f8a6284bd76691d1ca4b76`; `prototype/questoes.md`; 17/11/2026 14:28:06 −03:00 (commit indexado); documento aberto integralmente.
- **D2** — exams-app-antigo-2; commit `940b196948b96e9082f8a6284bd76691d1ca4b76`; `prototype/workspace.md`; 17/11/2026 14:28:06 −03:00 (commit indexado); documento aberto integralmente.
- **D3** — exams-app-antigo-2; commit `940b196948b96e9082f8a6284bd76691d1ca4b76`; `prototype/simulados.md`; 17/11/2026 14:28:06 −03:00 (commit indexado); documento aberto integralmente.
- **D4** — exams-app-antigo-2; commit `940b196948b96e9082f8a6284bd76691d1ca4b76`; `prototype/dominio.md`; 17/11/2026 14:28:06 −03:00 (commit indexado); documento aberto integralmente.
- **D5** — exams-app-antigo-2; commit `940b196948b96e9082f8a6284bd76691d1ca4b76`; `prototype/modelos.md`; 17/11/2026 14:28:06 −03:00 (commit indexado); documento aberto integralmente.

## B. Somente busca: pistas NÃO confirmadas (não entram na contagem A)

Cada item abaixo é metadado/snippet retornado, não arquivo aberto. Data não retornada fica explicitamente desconhecida; quando o resultado foi só commit, não há caminho e não atribuo regra de implementação.

- Sidebar — exams-app, `b67c7c1e36e09676192382112590a203a2113cbc`, `docs/Documentos/02-referencias/capacities/imagens/recuperadas/capacities_live_collapsed_sidebar.png` e `docs/Documentos/01-planejamento/revisao/sidebar-prototipo/capturas/d-light-2-menu-tipo.png`; captura indexada, commit 23/11/2026 13:47:19 −03:00 (data desse SHA veio do FTS). Nome sugere colapso/menu de tipo, pixels não vistos. Aprender: recuperar bytes e conferir estado antes de usar medidas.
- Sidebar — exams-app-antigo-2, `f0eb11583da99b65538e096868b3950cf0b2c7b5`; caminho/data não retornados; commit #49 cujo título registra trocar rail 56px por colapso 0px e adicionar resize. Aprender: investigar motivação; não afirmar que é a decisão atual.
- Sidebar — exams-app-antigo-2, `dbdddaf67932238ec99e1a92f8380a5c5a999dc3`; só commit #138/#143, caminho/data não retornados; título registra switcher pesquisável com ordem persistente. Aprender: consultar implementação quando necessário.
- Abas — exams-app-antigo-2, `a2c8dab09113ad17d1265cd055167361a899c0a0`; somente commit #207, caminho/data não retornados; título registra Shift+Click abre aba contextual do painel. Aprender: testar modificadores, não extrapolar Alt+Shift ou clique do meio.
- Busca — exams-app-antigo-2, `02ce166abe1c550dc54b8a79101cc89c9f5b243e`; somente commit #139, caminho/data não retornados; título aponta restaurar foco após busca de atalho. Aprender: testar retorno ao gatilho visível.
- Questões/tentativas — exams-app-antigo-2, `7fb7bc88bd57f1a3b809349d740012503f71b96e`, `prototypes/BOARD.md`, 17/11/2026 10:46:38 −03:00; snippet documenta Resposta: questão, simulado opcional, alternativa marcada, acertou, data. Aprender: alternativa marcada não é gabarito; preservar vínculo opcional sem assumir tela existente.
- Questões/tentativas — exams-app-antigo-2, `179118fc5c895af5db2916819f2871d0691101b2`; só commit #76, caminho/data não retornados; título indica restaurar respostas confirmadas sem sobrescrever tentativas. Aprender: recuperação idempotente, validar por teste antes de portar.
- Entidades — exams-app, `2dd0922f7094f8c7f305fbb733bfa4dd7cc518f7`, `docs/Documentos/04-repos-antigos/exams-app-antigo-2/prototype/board-mestre.json`, 23/11/2026 11:12:54Z; snippet menciona entidades/relações e herança Arquivo → Documento → PDF. Aprender: procurar conteúdo de cada entidade se necessário; modelo D4 já é aberto.
- Decisões — exams-app-antigo-2, `fa3d586cc698450e486dd907adeb97c5eb2d701d` e `467737ebcd2840b6bd9ebfae8fafbf8f3ebb173b`; só títulos de commits revertendo modelos de Novo #84, caminhos/datas não retornados. Aprender: revert não prova rejeição do responsável pelo produto nem motivo; verificar PR e linha temporal antes de afirmar.
- GitHub ianmaciel7/exams-app-archive, issue #106 (26/11/2026, aberta), resultado de busca sidebar, sem SHA/caminho de arquivo: https://github.com/ianmaciel7/exams-app-archive/issues/106. Relata problemas de recuperação e nomes de screenshots enganosos; regra proposta é não inferir pixels por nomes. #142 (27/11/2026) trata geometria ExamTopics, pesquisa pendente, não aprovação de shell. https://github.com/ianmaciel7/exams-app-archive/issues/142.

## C. Limites / consultas com falha / questões em aberto

- archive_content_search falhou com 'McpServerError: MCP server is not initialized; send initialize and notifications/initialized before operational requests' para exams-app: sidebar, app-shell, gabarito, decisões; exams-app-antigo-2: search, side-panel. archive_search exams-app-antigo-2 attempt falhou inicialmente com a mesma mensagem, depois funcionou. archive_read tests/right-panel-tabs.test.mjs falhou inicialmente, depois retornou conteúdo completo. Não houve 429 observado nesta rodada. Não reconfigurei o MCP.
- archive_search com query vazia em exams-product-domain-indexes-2026-12-19 retornou Invalid query or repository; consulta concurso nesse repo retornou vazia. archive_search exams-app tentativa e minhas provas retornaram vazio; archive_content_search antigo-2 'Minhas provas' AND 'sidebar' sem resultados, 'Minhas provas' isolada retornou relatórios QConcursos, não implementação. Portanto **Minhas provas** como seção própria não foi comprovada; não concluir ausência no histórico inteiro. 'respostaPage' também retornou vazio. A página específica de tentativa com alternativa marcada e gabarito lado a lado segue não confirmada visualmente. 
- Sem comprovação direta de aprovação individual do responsável pelo produto para a maioria das regras, apenas a rejeição documentada do shell anterior e o registro de que alternativas foram apagadas. S1 declara decisões unilaterais; S3 contém perguntas/planos ainda aguardando aprovação. Não transformar isso em requisitos ratificados. Não li o código atual da Fase 1 nem os dados pessoais/candidatos; as lições são para comparar com Spec atual, não uma afirmação de lacuna atual.
- Nenhuma captura foi inspecionada. O relatório histórico S3 relata ter visto capturas e rodado antigo-2; isso não é execução nossa. Os casos de teste históricos foram lidos, não rodados. Para completar, localizar histórico específico de Minhas provas, página Resposta/Tentativa, alterações de gabarito e registros de aprovação/rejeição, e recuperar pixels se necessário.

## D. Próximo uso (sem alterar nada nesta tarefa)

1. Comparar cada regra com Intent/Spec/Plan vigente, escolher o que já está aprovado e registrar exceções explícitas. 2. Dar IDs de critérios e testes para níveis/persistência, foco, sobreposição, aba/painel, busca e tentativa. 3. Fazer prova de navegação sobre dados sintéticos, sem alterar respostas. 4. Só depois revisar visual; não copiar bundle histórico.
