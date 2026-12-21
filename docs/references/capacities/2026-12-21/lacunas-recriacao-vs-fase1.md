# Lacunas — recriação (A) × Fase 1 (B)

> Cópia pública revisada: dados individuais, identificadores privados e menções pessoais removidos ou generalizados. Mantidos os conceitos, regras e proveniência técnica.

21/12/2026 · Comparação estática em ambiente local. A = capacities-interactive-recreation; B = exams-app-amostra-visual-v1-20-12. Não executei os apps, não alterei código, dados ou configurações. Este é um levantamento de diferenças e não uma exigência de copiar a aparência do Capacities.

## 15 prioridades propostas (ordem de impacto para concursos)

1. Histórico independente por aba, voltar/avançar e recuperação de visita (3.1–3.2).
2. Painel lateral independente por aba para abrir edital, assunto e fontes ao lado da prova (4.1–4.2).
3. Modelos reutilizáveis de objetos e cadastro de tipos/campos para conteúdo pessoal (1.15–1.17).
4. Busca estendida por tipo, propriedades e conteúdo, além da paleta (7.1).
5. Visões lista/tabela/galeria (6.1).
6. Filtros e ordenação de listas (6.2–6.4).
7. Consultas dinâmicas salvas para revisão (6.6, 7.3).
8. Coleções manuais e organização por tipo (6.5, 2.4).
9. Criação de notas e materiais pessoais, propriedades editáveis sem alterar fontes oficiais (1.1, 1.16, 5.3).
10. Calendário de prazos, referências e data do estudo (8.1, 8.4).
11. Tarefas e notas diárias para planejamento e revisão (8.3, 8.6).
12. Overflow desktop de abas, preview e retorno à última usada (3.3–3.5).
13. Seções de sidebar configuráveis e mover fixados entre seções (2.2–2.3).
14. Backlinks/links de saída mais claros e editáveis no conteúdo pessoal (5.5–5.6).
15. Lixeira recuperável e exportação/importação de conteúdo pessoal (10.1–10.3).

A prioridade é recomendação, não aprovação do responsável pelo produto. Questão, Gabarito/versão, Documento/Retificação e etapa/prazo são prioridades de modelagem à parte; não são tipos de A nem entram na contagem A→B. Contagem: uma linha funcional ou tipo por lacuna, mesmo quando a mesma base técnica aparece em áreas diferentes. Parcial e não são contados; equivalências e propostas de domínio ficam fora. Não se trata de número de tarefas de implementação.

| Área | Não | Parcial | Total |
|---|---:|---:|---:|
| 1. Entidades, tipos e propriedades | 14 | 4 | 18 |
| 2. Sidebar | 3 | 6 | 9 |
| 3. Abas e histórico | 2 | 6 | 8 |
| 4. Painel lateral | 4 | 4 | 8 |
| 5. Página de objeto | 4 | 5 | 9 |
| 6. Página de tipo / lista | 7 | 1 | 8 |
| 7. Busca e paleta | 2 | 2 | 4 |
| 8. Calendário, tarefas, notas diárias | 6 | 1 | 7 |
| 9. Editor de blocos | 3 | 2 | 5 |
| 10. Lixeira, exportar/importar, configurações | 5 | 2 | 7 |
| 11. Celular | 2 | 1 | 3 |
| 12. Avisos, estados vazios, atalhos | 1 | 4 | 5 |
| **Total** | 53 | 38 | 91 |

## Método e fontes

- Li A/app.js (609 linhas), navigation-parity.js (30), workspace-refinement.js (37), index.html, style.css, content-parity.css, navigation-parity.css, shell-desktop.css, workspace-refinement.css, db/workspace/state.json (1 linha), CAPACITIES-FIDELITY-AUDIT.md (113), CAPACITIES-PARITY.md (24), navigation-evidence.md (9). O CSS style.css é compactado em uma linha.
- Li B/app.js (713), index.html (549), data/official-attempts.json (164), início e inventário de campos dos JSON de prova, mais os trechos de carregamento e transformação de B. Não fiz leitura integral dos milhares de linhas de enunciados: não era necessário para avaliar entidades e funcionalidades; referências a dados são campos/estrutura, não validação da íntegra das provas.
- Apoio: evidence/exams-slice1/capacities-logica-21-12.md (114). Atenção: nesse arquivo A significa Capacities instalado e B a recriação. Neste relatório A e B são os dois protótipos solicitados. Não atribuo recursos documentados do produto original à recriação sem evidência de código. Os três MD de A têm escopo histórico e algumas descrições ficaram atrás do código atual (por exemplo os painéis empilhados já aparecem em app.js:137–149).
- Referências são linhas físicas, contagem começa em 1; state.json nas tabelas = db/workspace/state.json:1. “Não” acompanhado de “não achei” significa ausência de implementação localizada no escopo inspecionado; “parcial” é equivalente incompleto ou comportamento diferente. “Sim” nas equivalências significa implementação localizada, não teste executado. Relevância é julgamento para concursos, não fato extraído.

## 1. Entidades, tipos e propriedades (18 lacunas)

| ID | O que A oferece | Evidência em A | B tem? | Evidência em B | Faz sentido para concursos? |
|---|---|---|---|---|---|
| 1.1 | Notas (note), sem campos específicos | app.js:6–10; state.json:1 | não | não achei tipo em app.js:54–66, 327 | sim — anotações e registro de erros. |
| 1.2 | Projetos (project): Status, Due date | app.js:9,11; state.json:1 | não | não achei em app.js:54–66 | talvez — plano de estudo por concurso, sem duplicar Concurso. |
| 1.3 | Pessoas (person): Organization, Email | app.js:9,13; state.json:1 | não | não achei em app.js:54–66 | não — cadastro de pessoas não é necessário ao estudo individual. |
| 1.4 | Livros (book): Author, Status | app.js:9,14; state.json:1 | não | não achei em app.js:54–66 | sim — bibliografia e material de estudo. |
| 1.5 | Reuniões (meeting): Date, People | app.js:9,15; state.json:1 | não | não achei em app.js:54–66 | não — agenda de estudo não exige reuniões. |
| 1.6 | Ideias (idea), sem campos específicos | app.js:6,16; state.json:1 | não | não achei em app.js:54–66 | talvez — ideias de revisão podem ser notas. |
| 1.7 | Imagens (image), tipo independente | app.js:6,9,357; state.json:1 | parcial | figuras vinculadas a questões, não objetos: app.js:88,99,469–472 | talvez — separar material de imagem quando houver reuso. |
| 1.8 | PDFs (pdf), tipo independente e preview | app.js:6,357; state.json:1 | não | não achei tipo/preview; edital é metadado em app.js:91 | sim — cadernos, edital e gabaritos como fontes. |
| 1.9 | Links web (web): URL | app.js:9,17,328; state.json:1 | parcial | Fonte textual da tentativa em app.js:105; não achei tipo URL | sim — ligar fontes oficiais ao objeto. |
| 1.10 | Arquivos (file), tipo independente | app.js:6,357,470; state.json:1 | não | não achei tipo em app.js:54–66 | sim — documentos oficiais anexados. |
| 1.11 | Tags (tag), tipo disponível e tags em objetos (strings) | app.js:6,8,327,478,514; state.json:1 | parcial | Assunto/Disciplina são entidades estruturadas: app.js:97–99; não achei tags livres | talvez — etiquetas pessoais não substituem classificação oficial. |
| 1.12 | Consultas (query), tipo disponível e registros separados de consulta | app.js:6,18,295–296,468,514; state.json:1 | não | não achei em app.js:54–66,533–535 | sim — listas dinâmicas para revisão. |
| 1.13 | AI Chats (chat), tipo disponível; assistente é sessão separada, não objeto persistido demonstrado | app.js:6,442–450; state.json:1 | não | não achei em app.js:54–66 | talvez — pesquisa assistida, fora do núcleo. |
| 1.14 | Modelo comum com body, tags, datas, espaço e deleted | app.js:7–9,19; state.json:1 | parcial | O tem id/type/name/props/rel, sem esses campos: app.js:74–77 | sim — metadados de conteúdos pessoais, sem alterar fonte oficial. |
| 1.15 | Cadastro de tipo, ícone, cor e campos configuráveis | app.js:439,466,514 | não | T e TYPES estáticos: app.js:54–66,327 | talvez — tipos de domínio curados primeiro; flexibilidade depois. |
| 1.16 | Criar objeto com tipo, título, data e modelo | app.js:459–460,514 | não | O nasce das fontes e tentativas oficiais: app.js:86–107 | sim — criar material próprio mantendo provas oficiais imutáveis. |
| 1.17 | Modelos de conteúdo por tipo | app.js:466,478,514; state.json:1 (templates vazio) | não | não achei em app.js:54–107,520–542 | sim — ficha de revisão e nota de erro. |
| 1.18 | Tarefas, coleções, consultas e notas diárias como registros separados (não somar aos 13 tipos) | app.js:18,358–369,435,514; state.json:1 | não | não achei em app.js:74–129 | sim — planejamento, agrupamento e estudo. |

### Inventário completo de B (11 tipos registrados)

Todos em app.js:54–66,327. Relações e propriedades realmente construídas em app.js:74–107; propriedades dinâmicas da prova são formatadas como texto. O tipo aparece mesmo que não tenha instância. B tem dois catálogos reais, não um CMS genérico.

| Tipo | Propriedades próprias e relações materializadas atualmente | Evidência B |
|---|---|---|
| Órgão | Nome, sem props/rel próprias; recebe backlinks | app.js:75–77,89–95,311 |
| Banca | Nome, sem props/rel próprias; recebe backlinks | app.js:75–77,89–95,311 |
| Concurso | Nome; Órgão, Banca, Ano | app.js:90 |
| Prova | Nome+caderno; Órgão, Banca, Concurso, Ano, Cargo, Edital, Caderno; propriedades oriundas do JSON; disciplinas derivadas de Q | app.js:94–99,313,615; data/dataprev-2026.json:27–69; data/ppsa-2025.json:28–107 |
| Caderno | Rótulo/código no título e Concurso; só caderno usado (ou primeiro) materializado | app.js:92–93; data/dataprev-2026.json:149–172; data/ppsa-2025.json:188–195 |
| Edital | Data, contagem Retificações; Concurso e Órgão | app.js:91; data/dataprev-2026.json:70–98; data/ppsa-2025.json:108–149 |
| Cargo | Nome, sem props/rel próprias | app.js:77,89,95 |
| Disciplina | Nome; questões/provas derivadas em Q; backlinks | app.js:97–99,312–313,539 |
| Assunto | Nome; Disciplina, questões/provas derivadas em Q | app.js:97–99,312,539 |
| Ano | Nome como string; backlinks de Concurso e Prova | app.js:77,89–95 |
| Tentativa | Origem, Data da prova, Caderno, Nota oficial, Classificação, Situação, Fonte (quando disponíveis); Prova | app.js:102–107; data/official-attempts.json:4 em diante |

Propriedades da Prova (rótulos encontrados por leitura/Select-String): DATAPREV: Data da prova (linha 30), Pontuação (40), Mínimo total (52), Zerar disciplina elimina (64). PPSA: Código do cargo (31), Data da prova (43), Vagas (53), Inscritos (64), Pontuação (75), Mínimo total (87), Mínimo por disciplina (98). Os campos genéricos de B são id/type/name/props/rel; Q contém t, as, tx, s, figs, a, ai, k, v (app.js:99); estado de resposta sel/cut/done (115–121). A tem os 13 tipos da tabela acima; state.json:1 confirma 13 definições, instâncias apenas de note/project/person/book/meeting/idea/web; 3 tarefas, 1 coleção, queries e templates vazios. Tipos image/pdf/file/tag/query/chat têm definição, não instância nesse snapshot; não confundir tipos com serviços. Tarefas e diário são registros separados.

### Possíveis entidades do domínio que faltam em B (propostas, não existentes como tais em A)

| Entidade proposta | B hoje (evidência) | Motivo / prioridade |
|---|---|---|
| Questão com identidade estável | parcial: Q por prova e índice, app.js:96–100,115–121; não é tipo O | sim — revisar a mesma questão em diferentes tentativas e cadernos sem duplicar |
| Gabarito e versão | parcial: k/v reduzidos ao índice/anulação, app.js:99; não achei entidade ou versão | sim — preliminar, definitivo/retificado, vigência e fonte |
| Documento oficial / retificação | parcial: edital com contador em app.js:91; data/dataprev-2026.json:77–98 e ppsa-2025.json:115–149 | sim — guardar cada documento, data e relação sem perder linhagem |
| Aplicação/etapa/prazo | parcial: data formatada app.js:79–95; não achei tipo | sim — separar prova, aplicação/reaplicação e datas de inscrição/recurso |
| Caderno alternativo/ordem | parcial: Caderno já existe, só um escolhido: app.js:92–93 | sim — materializar múltiplos cadernos sem duplicar questões |
| Matriz de prova / regra de pontuação por disciplina | parcial: propriedades da prova, disciplinas derivadas: app.js:94–99,313 | sim — separar peso oficial, mínimo e desempenho pessoal |
| Resposta/tentativa pessoal como entidade | parcial: tentativa oficial é O; estado pessoal sel/cut/done por prova, app.js:102–121 | sim — múltiplas tentativas, simulados e histórico de respostas |
| Texto-base / alternativa / figura como componentes identificáveis | parcial: TX/FIG/Q com referências, app.js:88,99,469–472 | talvez — normalizar quando compartilhados; não necessariamente tipos na sidebar |
| Material de estudo / fonte bibliográfica | não achei tipo em app.js:54–66; A oferece livro, links e anexos | sim — relacionar conteúdo à disciplina/assunto |
| Nota de erro / revisão | parcial: tela Erros derivada, app.js:310,528–532 | sim — explicar por que errou e reestudar sem alterar enunciado |
| Plano/sessão de estudo e tarefa | não achei tipo em app.js:54–66,129 | sim — planejamento separado do concurso oficial |

Não criar tipos duplicados para todo campo: cargo, órgão, banca, edital, ano, caderno e disciplina já existem. As cardinalidades e a identidade de questões/versões precisam de validação com os documentos oficiais antes da implementação. Propostas não entram nos totais.

## 2. Sidebar (9 lacunas)

| ID | O que A oferece | Evidência em A | B tem? | Evidência em B | Faz sentido para concursos? |
|---|---|---|---|---|---|
| 2.1 | Espaços criáveis e seletor com navegação por espaço | app.js:27,108–111,282,473,514 | parcial | menu de espaço só ajustes/tema/sobre: app.js:259–262 | talvez — separar preparação de concursos se necessário. |
| 2.2 | Seções próprias: adicionar, renomear, excluir | app.js:282,474,514 | parcial | seções fixas recolhíveis: app.js:326–335,354 | sim — organizar estudos sem categorias rígidas. |
| 2.3 | Fixados em várias seções, mover por arraste entre elas, fixar tipo | app.js:282,475,523–525 | parcial | uma lista Fixados, mover dentro e só objetos: app.js:331,336–344,358–375 | sim — organizar atalhos por concurso. |
| 2.4 | Árvore de tipo com coleções/consultas filhas e reordenação de tipos | app.js:253,282,523–525 | parcial | tipos planos e contagens, sem filhos: app.js:327–333 | sim — agrupar visualizações úteis. |
| 2.5 | Largura/sidebar por espaço e reset de largura em 224px | app.js:27,49–55,528–535,598; state.json:1 | parcial | 224–384, reset 256 e persistência global: app.js:116,127,241–250 | talvez — preservar o comportamento próprio se funcionar. |
| 2.6 | Atalho de criação de objeto na sidebar | app.js:282,459–460; workspace-refinement.js:11 | não | não achei em app.js:328–335 | sim — captura rápida de notas/material. |
| 2.7 | Shift+clique em rota abre painel | app.js:517 | não | clique só analisa Ctrl/Cmd: app.js:410–414 | sim — abrir edital/assunto ao lado da prova. |
| 2.8 | Grafo acessível na navegação, lixeira, calendário e tarefas | app.js:282,425–437; workspace-refinement.js:12–15 | não | não achei rotas em app.js:129,328–335 | sim — acesso aos módulos quando implementados. |
| 2.9 | Ajuda/recursos expansíveis e links | workspace-refinement.js:16,34 | parcial | Sobre e Configurações: app.js:259–262,661–662 | talvez — ajuda contextual do Exams, não links Capacities. |

## 3. Abas e histórico (8 lacunas)

| ID | O que A oferece | Evidência em A | B tem? | Evidência em B | Faz sentido para concursos? |
|---|---|---|---|---|---|
| 3.1 | Histórico por aba, voltar/avançar, descartar ramo futuro | app.js:26,257–279,283; workspace-refinement.js:19–20 | não | não achei histórico; troca v em app.js:396–409 e drawPage:543 | sim — recuperar percurso sem mudar tentativa. |
| 3.2 | Restaurar filtros, layout, data e scroll por visita e aba inclusive após reload | app.js:82–110,274–279,599–607 | parcial | página/questão/per por aba; scroll zera: app.js:116,396–409,543 | sim — continuar estudo exatamente no ponto. |
| 3.3 | Fechar ativa retorna para mais recentemente usada (MRU) | app.js:110,269,280 | parcial | ativa vizinha pelo índice: app.js:389–395 | sim — retorno previsível após consulta. |
| 3.4 | Overflow desktop medido, menu de ocultas com aba ativa sempre visível | navigation-parity.js:4–6,13–27; navigation-parity.css:2 | parcial | menu só compacto; desktop overflow:hidden: app.js:263–269; index.html:112–113,311,387 | sim — evita abas inacessíveis. |
| 3.5 | Prévia de aba inativa de objeto, título/tipo/trecho, 400ms | navigation-parity.js:4,7 | não | não achei em app.js:380–429 (tooltip não é preview) | sim — reconhecer conteúdo sem trocar aba. |
| 3.6 | Menu contextual de aba, incluindo abrir ao lado | app.js:518,170–174 | parcial | pin/fechar por botões e menu celular: app.js:385,416–423,263–269 | sim — ação contextual consistente. |
| 3.7 | Aba inicial vazia/home criada diretamente pelo + | app.js:26,472 (new-tab) | parcial | + abre paleta e só depois objeto: app.js:645–653 | talvez — decisão de fluxo, não copiar por copiar. |
| 3.8 | Reordenação de abas sem cerca por pin (A não força pins à frente) | app.js:525,283 | parcial | pin sort primeiro e drag dentro do grupo: app.js:381,448–451 | talvez — preferir regra explícita e previsível. |

## 4. Painel lateral (8 lacunas)

| ID | O que A oferece | Evidência em A | B tem? | Evidência em B | Faz sentido para concursos? |
|---|---|---|---|---|---|
| 4.1 | Estado por aba (visibilidade, rota, modo e scroll) | app.js:26–38,84–114,115–130 | parcial | pt e visibilidade global; render deriva da aba atual: app.js:116,596–623; index.html:131–132 | sim — manter referência ao trocar de prova. |
| 4.2 | Abrir objeto independente ao lado (Shift+clique e menu) | app.js:112,452,465,517 | não | inspector apenas do v ativo; chips navegam principal: app.js:410–414,596–617 | sim — estudar prova e edital/assunto juntos. |
| 4.3 | Abas próprias do painel; fechar entrada e duplo clique no título | app.js:112–113,252,452,598 | parcial | abas fixas Propriedades/Relacionamentos/Mapa, sem objetos: app.js:598–623 | sim — alternar referência sem perder questão. |
| 4.4 | Largura proporcional por espaço, ajuste com mouse/teclado, reset 45% | app.js:29–38,528–597,598; content-parity.css:164–165 | parcial | largura fixa 324px/overlay: index.html:15,131,342–345; não achei alça direita | sim — leitura simultânea de edital/documento. |
| 4.5 | Até três áreas (principal lateral + duas empilhadas), divisores verticais | app.js:137–149,212–245,452 | não | não achei em app.js:596–629 | talvez — útil desktop amplo; não necessário no MVP. |
| 4.6 | Arrastar aba principal para abrir ao lado / empilhar / trocar com principal | app.js:150–210,252,452,518 | não | drag só reordena abas: app.js:440–460 | talvez — primeiro habilitar ações de menu acessíveis. |
| 4.7 | Painel com Explore, Links, Connected objects e IA | app.js:452,472,443–450 | parcial | relações/propriedades/mapa sem objeto independente ou IA: app.js:596–617 | sim — explorar relações; IA opcional. |
| 4.8 | Trilho direito de ferramentas do workspace | workspace-refinement.js:21,34 | não | não achei trilho em index.html:460–479 | talvez — evitar distração; mapa tem prioridade. |

## 5. Página de objeto (9 lacunas)

| ID | O que A oferece | Evidência em A | B tem? | Evidência em B | Faz sentido para concursos? |
|---|---|---|---|---|---|
| 5.1 | Quatro layouts (Standard, Index card, Profile, Encyclopedia) por tipo; note Standard | app.js:297–300,316–337,466,514; content-parity.css:79 | parcial | layout único genérico e prova especial: app.js:509–542 | sim — slots futuros, testar primeiro layout padrão. |
| 5.2 | Capa individual com imagem, recorte/inteira, herança padrão do tipo | app.js:301–320,465,486 | não | não achei em app.js:465–472,520–542 | talvez — útil para livros/órgãos; dispensável em questão. |
| 5.3 | Título e propriedades editáveis; campos com vazio, data básica e adicionar propriedade | app.js:326–327,478,514,520–521 | parcial | somente leitura, valores da fonte formatados: app.js:79–95,465–467 | sim — editar metadados pessoais; proteger dados oficiais. |
| 5.4 | Chip de tipo clicável para mudar tipo e coleções associadas | app.js:325–326,477,487 | não | rótulo de tipo e título apenas: app.js:538; não achei mudança | talvez — alterar tipo só em conteúdo pessoal. |
| 5.5 | Backlinks e conteúdo relacionado em abas separadas, contagem e datas | app.js:340–355 | parcial | backlinks agrupados por tipo; relação direta em props; sem datas genéricas: app.js:311,465–467,537–541 | sim — distinção explícita entre relações de saída e entrada. |
| 5.6 | Criar/remover vínculos entre objetos | app.js:345,479 | parcial | relações calculadas de fábrica, sem editar: app.js:89–99,311 | sim — vínculos pessoais entre conceitos e fontes. |
| 5.7 | Menu de objeto com duplicar, anexar, exportar MD e excluir | app.js:465,484–486 | parcial | rowMenu só abrir, fixar, mover: app.js:339–344; não achei CRUD | sim — em objetos próprios; nunca duplicar/apagar fonte por acidente. |
| 5.8 | Sumário navegável e Info/estatísticas de texto, inspector fixável | workspace-refinement.js:22,27–28,34 | não | não achei em app.js:520–546,596–617 | sim — textos longos de edital e notas. |
| 5.9 | Grafo de objetos e links com zoom e seleção | app.js:436,491 | não | não achei rota em app.js:129; relações em app.js:614–617 | talvez — útil exploração, não requisito para resolver questões. |

## 6. Página de tipo / lista (8 lacunas)

| ID | O que A oferece | Evidência em A | B tem? | Evidência em B | Faz sentido para concursos? |
|---|---|---|---|---|---|
| 6.1 | Alternar Lista, Galeria e Tabela | app.js:289–292,488 | parcial | lista simples: app.js:533–535 | sim — comparar provas e documentos com colunas. |
| 6.2 | Busca local da lista por título, bloco e propriedades | app.js:289,291,515–516 | não | não achei na lista app.js:533–535; busca global em 631–652 | sim — filtrar um tipo sem sair da tela. |
| 6.3 | Filtro por tag | app.js:289–291,488 | não | não achei em app.js:533–535 | sim — revisão por etiqueta pessoal; filtros de domínio são prioridade. |
| 6.4 | Ordenação por última edição, criação ou título | app.js:291,488 | não | não achei em app.js:534–535 (ordem de Object.values) | sim — ordenar por data da prova e nome. |
| 6.5 | Coleções manuais com criar/adicionar membros, páginas e abas no tipo | app.js:290,294,487,514 | não | não achei em app.js:129,533–535 | sim — conjuntos de material e provas alvo. |
| 6.6 | Consultas dinâmicas simples por tipo, tag, texto; editar/salvar | app.js:295–296,468,488,514 | não | não achei em app.js:129,533–535 | sim — caderno de erros e revisão com critérios atualizáveis. |
| 6.7 | Nova entrada e configurações de tipo na própria lista | app.js:290,439,466 | não | não achei em app.js:533–535 | sim — quando objetos próprios forem liberados. |
| 6.8 | Estado por visita de layout, ordenação e filtros | app.js:82–110,274–279 | não | não achei em app.js:116,533–535 | sim — manter a visão preferida. |

## 7. Busca e paleta (4 lacunas)

| ID | O que A oferece | Evidência em A | B tem? | Evidência em B | Faz sentido para concursos? |
|---|---|---|---|---|---|
| 7.1 | Busca estendida em página, título, blocos e propriedades; filtro tipo | app.js:291,438,515–516 | parcial | paleta nome e enunciado; sem página/tipo/filtro de propriedades: app.js:634–641 | sim — encontrar questão, edital e campo oficial. |
| 7.2 | Comandos de ação na paleta (criar, calendário, tarefas, grafo, configurações) | app.js:461–462 | parcial | rotas e objetos apenas: app.js:636–646 | sim — atalhos de ações reais. |
| 7.3 | Salvar busca como consulta | app.js:438,468,488,514 | não | não achei em app.js:631–652 | sim — revisão recorrente. |
| 7.4 | Seletor genérico pesquisável para objetos, pins e relações | app.js:463,475,479,487,520 | não | não achei picker para CRUD; paleta de navegação em app.js:631–652 | sim — selecionar fontes e objetos sem duplicar. |

## 8. Calendário, tarefas, notas diárias (7 lacunas)

| ID | O que A oferece | Evidência em A | B tem? | Evidência em B | Faz sentido para concursos? |
|---|---|---|---|---|---|
| 8.1 | Calendário em Dia, Três dias, Semana, Mês; hoje, anterior/próximo | app.js:420–433,489 | não | não achei rota em app.js:129,328–335 | sim — provas, datas de inscrição e revisão. |
| 8.2 | Mini calendário independente, alternável e navegação por mês | app.js:373–374,421–432,489 | não | não achei em app.js:129,520–542 | sim — contexto de datas sem trocar dia de estudo. |
| 8.3 | Nota diária por espaço e data, só cria ao editar; marca Reviewed | app.js:358–369,403–409,521 | não | não achei em app.js:74–129,520–542 | sim — diário e revisão ativa. |
| 8.4 | Referências de data vs criados no dia (não confundir com dia do concurso) | app.js:370–372,403–412 | parcial | data é formatada para propriedade, sem index por dia: app.js:79–95,105 | sim — distinguir data oficial e registro pessoal. |
| 8.5 | Timeline de referências temporizadas e não temporizadas no compacto | app.js:376–412 | não | não achei em app.js:129,520–542 | sim — cronograma fiel a horários oficiais. |
| 8.6 | Tarefas CRUD, título, data, prioridade, conclusão e filtro Hoje/Abertas/Concluídas/Todas | app.js:434–435,467,490,514,521 | não | não achei em app.js:74–129,520–542 | sim — organizar preparação e prazos. |
| 8.7 | Criar objeto com data selecionada e tarefa a partir do dia | app.js:407,418,459–460,472 | não | não achei em app.js:520–542 | sim — captura contextual de agenda. |

## 9. Editor de blocos (5 lacunas)

| ID | O que A oferece | Evidência em A | B tem? | Evidência em B | Faz sentido para concursos? |
|---|---|---|---|---|---|
| 9.1 | Editor plano de texto com título h2/h3, texto, lista simples, to-do, citação, código, callout | app.js:7–8,356,481; state.json:1 | parcial | enunciado, parágrafos, texto de apoio e figura somente leitura: app.js:469–472,473–480 | sim — notas de estudo independentes da prova. |
| 9.2 | Adicionar bloco, Enter insere, Backspace vazio remove, / menu de tipo | app.js:480–483,522 | não | não achei editor; app.js:588–594,689–707 são teclado de prova | sim — escrever e revisar. |
| 9.3 | Duplicar, apagar e arrastar bloco para ordenar | app.js:481–483,523–525 | não | não achei em app.js:520–546,575–594 | sim — organizar resumos. |
| 9.4 | Checkbox de tarefa inline, persistência de conteúdo e revisão | app.js:356,520–521 | não | respostas/tesoura são controles de questão, não bloco: app.js:552–574 | sim — checklist de estudo, não misturar com resposta. |
| 9.5 | Anexo DataURL limitado a 3 MB, imagem/PDF/download | app.js:357,470,486 | parcial | figuras da fonte estáticas; sem upload: app.js:88,469–472 | sim — material pessoal e fonte; testar limite e segurança. |

## 10. Lixeira, exportar/importar, configurações (7 lacunas)

| ID | O que A oferece | Evidência em A | B tem? | Evidência em B | Faz sentido para concursos? |
|---|---|---|---|---|---|
| 10.1 | Lixeira de objetos, restaurar e excluir definitivo com confirmação | app.js:437,485 | não | apagar tentativas/reset não é lixeira: app.js:677–685 | sim — só dados criados pelo usuário; não apagar provas de fábrica. |
| 10.2 | Exportar objeto individual em Markdown simples | app.js:465,486 | não | backup JSON geral em app.js:665–669 | sim — portabilidade de notas e referências. |
| 10.3 | Backup/importar todo workspace com tipos, objetos e espaços, confirmação de substituição | app.js:492; state.json:1 | parcial | JSON estado pessoal, não dados oficiais, import substitui sem confirmação explícita: app.js:665–674 | sim — preservar respostas, incluir novos objetos e validar antes de substituir. |
| 10.4 | Tamanho da fonte do editor, largura do editor, visão padrão | app.js:440,521,328–330 | não | configura só tema e questões/página: app.js:657–664 | sim — leitura confortável e preferências de lista. |
| 10.5 | Persistência opcional no DB do artefato com fallback e estado de gravação | app.js:255–256,608; db/workspace/state.json:1 | parcial | localStorage e status de falha: app.js:114–136 | sim — depois de validar recuperação e evitar sobrescrever oficial. |
| 10.6 | Modo foco e temporizador de 5–60 min (sessão local) | workspace-refinement.js:18,30–34; workspace-refinement.css:6–9 | não | não achei modo/timer em app.js:657–707 | sim — estudo concentrado; separar timer de prova. |
| 10.7 | Assistente IA opcional com escolha explícita de até cinco objetos, estado sem modelo | app.js:442–450,495–513; CAPACITIES-FIDELITY-AUDIT.md:80–81 | não | não achei em app.js:129,657–707 | talvez — fase futura, privacidade e custo. |

## 11. Celular (3 lacunas)

| ID | O que A oferece | Evidência em A | B tem? | Evidência em B | Faz sentido para concursos? |
|---|---|---|---|---|---|
| 11.1 | Barra inferior fixa Overview/Calendar/Tasks/Search/New | app.js:283; shell-desktop.css:58–86 | não | nav superior + gaveta: index.html:384–409,460–479 | talvez — só se agenda/captura forem centrais; B já tem gestos melhores. |
| 11.2 | Calendário compacto com seletor de modo e ações do dia, timeline | app.js:403–418; content-parity.css:98–154 | não | não achei em index.html:384–438, app.js:129 | sim — planejamento móvel quando módulo existir. |
| 11.3 | Painel compacto de objeto independente e ações específicas (sem stack) | app.js:137,452; navigation-parity.css:14 | parcial | folha de mapa/props/rel; não objeto: index.html:378,411–415; app.js:596–629 | sim — abrir referência sem perder contexto, preservar folha B. |

## 12. Avisos, estados vazios, atalhos (5 lacunas)

| ID | O que A oferece | Evidência em A | B tem? | Evidência em B | Faz sentido para concursos? |
|---|---|---|---|---|---|
| 12.1 | Aviso ao tentar fechar aba fixada | app.js:280,518 | parcial | closeTab retorna silenciosamente se pin: app.js:389–390,385 | sim — explicar por que ação não acontece. |
| 12.2 | Aviso de limite de três painéis e recuperação de foco | app.js:140–149,58–80 | não | não achei painel empilhável em app.js:596–629 | talvez — se implementar múltiplos painéis. |
| 12.3 | Vazios específicos de backlinks, conteúdo relacionado, filtro, tarefas e lixeira | app.js:292,324,340–345,435,437 | parcial | vazios de lista/rel/erros/busca: app.js:532–541,617,641; não achei vazios dos módulos ausentes | sim — orientar ação contextual, distinguir filtro de ausência. |
| 12.4 | Atalhos extras Ctrl+P/O busca, Ctrl+N novo objeto, Ctrl+Shift+Left sidebar, Ctrl+H home, Ctrl+Shift+A overflow | app.js:522; workspace-refinement.js:35; navigation-parity.js:23 | parcial | Ctrl+K/B/. e A–E/Enter/setas para prova: app.js:689–707 | sim — acrescentar só ações existentes, sem conflito com prova/navegador. |
| 12.5 | Ajuda de atalhos e ações do editor | app.js:472 (help); workspace-refinement.js:16 | parcial | dicas por controle e Sobre: app.js:167–187,259–262; não achei ajuda de editor | sim — explicar navegação e atalhos reais. |

## Equivalências importantes (não contar como lacunas)

| Recurso | A | B tem? / evidência |
|---|---|---|
| Tema claro/escuro e local save | app.js:255,440,472 | sim — B app.js:136,192–200,657–664; também tema Sistema |
| Sidebar recolhível e alça de largura | app.js:49–55,528–598 | sim — B app.js:238–250; B ainda tem prévia por borda (251–258), que não achei em A |
| Seções recolhíveis e pin/ordem persistente dentro de Fixados | app.js:282,474–475,525 | sim — B app.js:326–375 |
| Clique simples / Ctrl+clique | app.js:517 | sim — B app.js:396–414; diferença: B reutiliza aba existente, A cria ao Ctrl e troca rota da aba atual |
| Aba fixada não fecha | app.js:280 | sim — B app.js:389–390; B ainda abre nova aba ao navegar de uma fixada (401–402); A go:257–273 não testa pinned |
| Última aba nunca deixa workspace sem conteúdo | app.js:280 | sim — B app.js:392–394 |
| Arrastar e navegar abas por teclado | app.js:523–525; navigation-parity.js:24–27 | sim — B app.js:424–460 |
| Backlinks básicos e relações | app.js:325,340–345 | sim — B app.js:311,537–541; formato separado é parcial (5.5) |
| Paleta Ctrl+K, feedback vazio | app.js:461–462,522 | sim — B app.js:634–652,691; B tem acentos normalizados e busca enunciados, navegação setas/Enter |
| Toast simples | app.js:254: 2300 ms | sim — B app.js:139–140: 2200 ms, com undo de pin em 232–235 (5 s); A não tem pilha de 8 nem undo de exclusão localizado |
| Navegação responsiva, menus e folha | app.js:283,598; navigation-parity.css:14 | sim — B index.html:342–438; B tem gestos próprios (app.js:273–301) |
| Avisos de persistência e reset | app.js:254–256,492 | sim — B app.js:131–136,677–685, preserva catálogos carregados |

## Limites: não transformar recursos do original em faltas comprovadas de A

Na recriação não achei: @ para filtrar tipo, ranking complexo/recentes por dia (A app.js:462,438); duplo clique na aba principal para fechar ou Alt+Shift prévia modal (A app.js:517–522,598; navigation-parity.js:9); pin desvia navegação (A app.js:257–273); entrada lateral provisória em itálico substituível (A app.js:112–113,252); propriedade tipada completa, filtro composto/kanban/agrupamento de tabela (A app.js:289–296,327,466,468); 30 dias de lixeira, undo Delete ou esvaziar tudo (A app.js:437,485); rich editor, undo/redo, destaque PDF, recorrência (A CAPACITIES-PARITY.md:9–11; CAPACITIES-FIDELITY-AUDIT.md:23–28); compartilhamento real (A app.js:441). O apoio descreve esses pontos do Capacities instalado (linhas 8–50), mas não são diferenças implementadas A→B. Tampouco atribuir ao A o atraso de preview 200ms: código de A navigation-parity.js:7 usa 400ms. B tem próprios recursos de prova (tesoura, mapa, número por página, revisão de erros, dados oficiais), que não devem ser removidos.

## Próximo passo recomendado (não executado)

Primeiro resolver identidade e modelo de domínio sem migrar a base oficial; depois histórico/painel/overflow e visões/busca; só então acrescentar capacidades pessoais (notas, editor, agenda, lixeira). Aprovar cada fatia separadamente e testar que respostas, tentativas e arquivos de origem continuam intactos. Não adotar interface proprietária indistinguível; preservar a identidade do Exams App.
