# Capacities — lógicas lidas em 21/12/2026 (F259, F260)

> Cópia pública revisada: dados individuais, identificadores privados e menções pessoais removidos ou generalizados. Mantidos os conceitos, regras e proveniência técnica.

Fonte A: Capacities Windows instalado, 1.74.3 / build 34355, app.asar SHA-256 5fbf1d0ab509263500b961a45093382c9f2c30ebb5b5f349a6080c0a7a558388. Leitura estática do pacote do programa (app não aberto, perfil e dados não lidos). Não certifica comportamento rodando.
Fonte B: recriação "Capacities — Interactive Recreation" (pasta local capacities-interactive-recreation). É implementação nossa, não prova do original.
Onde A e B divergem, vale A. Arquivos citados são do pacote (sufixo 34355).

## 1. Shell (A)
- Sidebar ("SpaceOverview"): padrão 18rem, mín 14rem, máx 24rem; duplo clique na alça volta a 14rem. Largura e aberto/fechado: preferência local, por espaço. Alça 2 px, aparece no hover (opacidade 0→60%, 500 ms). Recolher: Ctrl+Shift+← ou botão; largura → 0 em 300 ms. Botão: aberta, no cabeçalho da sidebar; recolhida, no canto esquerdo do cabeçalho do conteúdo. Prévia ao encostar na borda: não encontrada. Modo foco esconde a sidebar.
- Seções: recolhimento sincronizado por espaço; fixados em lista por seção, ordem manual (arraste, inclusive entre seções) ou alfabética; não se exclui a última seção. Linha: 29 px de altura, recuo nível × 0,6rem; toque longo no tablet 450 ms.
- Clique: simples = aba atual; Ctrl/Cmd = aba nova (ou ativa a que já mostra o item); Shift = painel lateral; Alt+Shift = prévia em modal. Abrir link dentro do conteúdo: por padrão abre prévia empilhada; vira página inteira com a opção "Always open as full page" ou janela < 800 px. Clique do meio: não encontrado.
- Abas: histórico próprio (corta para 20 quando passa de 30), estado por usuário → espaço → tipo de aparelho, gravação com espera de 400 ms. Fixada: navegar para outro item abre aba nova; não fecha (aviso). Fechar a ativa: ativa a usada por último; fechar a última cria aba padrão; duplo clique fecha. Largura 60–200 px, vão 5 px, aba única até 500 px, transição 150 ms; sem espaço: visíveis = floor((W+5)/65), lista de abas e "+" depois dela. Prévia no hover: 200 ms, só inativas. Arraste reordena; a barra aceita soltar objetos.
- Painel lateral: conteúdo por aba; largura por espaço, padrão 45%, 10–90%, duplo clique volta a 45%. Só com janela ≥ 1024 px, fora de celular e do modo foco. Até 3 áreas (1 com abas + 2 empilhadas, mín 120 px). Entrada nova é provisória (título em itálico) e é substituída pela próxima; duplo clique no título a torna fixa. Ctrl+Shift+→ alterna; 300 ms.
- Modos: celular/tablet decididos pelo aparelho, não pela largura. Limiares no desktop: 800 e 1024 px.
- Folha inferior: entra 340 ms cubic-bezier(.33,1,.68,1); sai 400 ms cubic-bezier(.32,.72,0,1). Arrastar para fechar: não encontrado.
- Atalhos: Ctrl+T nova aba, Ctrl+W fecha, Ctrl+Tab / Ctrl+Shift+Tab, Ctrl+P ou Ctrl+K busca, Ctrl+← / Ctrl+[ voltar, Ctrl+→ / Ctrl+] avançar, Ctrl+Shift+M foco, Ctrl+U novo objeto, Ctrl+Shift+↑ lista de abas.

## 2. Objetos, propriedades e páginas (A)
- Tipo: nome, plural, ícone, cor, descrição, propriedades, modelos (um padrão). Propriedades: texto, conteúdo, tags, rótulo (um/vários), caixa de seleção, data/hora (hora e intervalo: não/opcional/obrigatório), número (formatos: percentual, moeda, unidade, progresso), objeto(s) (um/vários, conjunto fixo), capa, ícone, criado em, atualizado em, apelidos (máx 8). Visibilidade: sempre, esconder se vazio, oculto.
- Título vazio aparece como "Untitled". Tags são objetos com cor. 20 cores de tipo.
- Layouts de página: Standard, Index card, Profile, Encyclopedia. Profile e Encyclopedia põem propriedades numa coluna lateral (19rem, por tipo) a partir do breakpoint md. Largura normal/larga por tipo e por objeto. Capa pequena/larga, cortar/mostrar inteira.
- Página: seções Conteúdo, Propriedades, Tarefas, Notas; barra do objeto com Sumário, Objetos e Estatísticas (fixa ou flutuante).
- Menu "…" do objeto: abrir em aba/painel/prévia, fixar na sidebar, copiar referência, copiar como Markdown, duplicar, mudar tipo, mesclar, modelos, coleções, exportar, compartilhar, histórico de versões, estatísticas de texto, layout largo, configurações do tipo, selecionar vários, excluir.

## 3. Listas e visões (A)
- Modos: embed, lista, tabela, galeria, mural, kanban. Padrão: coleção = galeria, tag = mural, tarefas = lista.
- Por visão guarda: layout, filtros, ordenações, agrupamento, colunas fixadas, quebra de linha, propriedades ocultas, cálculos, ordem manual.
- Ordenação: várias regras, crescente/decrescente, vazios primeiro/último, manual por arraste.
- Filtros: texto (contém, não contém, é, não é, começa, termina, vazio, não vazio); objeto/rótulo (vazio, contém, contém todos e negações); número (=, ≠, >, ≥, <, ≤); caixa (marcada/não); data (é, antes, depois, relativos: hoje, ontem, esta semana/mês/ano, atrasado, data específica). Grupos E aninháveis.
- Agrupar por objeto ligado, texto, caixa, número (faixas), data (hora/dia/semana/mês/ano). 20 cálculos de tabela.
- Seleção em massa: até 200 objetos; ações marcar tag, editar propriedade, mudar tipo, mover, abrir, exportar, copiar, duplicar, excluir.
- Paginação: lote inicial + botão "Load more (n)"; tamanho do lote não encontrado.

## 4. Relações, lixeira, busca, consultas (A)
- Ligações guardam id + tipo; seções Backlinks, Menções (não ligadas, por nome/apelido), Conteúdo relacionado; cada seção aberta/fechada/oculta por padrão. Ligação de mão dupla só para propriedades de vários objetos entre tipos próprios.
- Exclusão é reversível: botão "Undo Delete" na página; lixeira guarda 30 dias; esvaziar exige digitar "Delete". Tipos e coleções não voltam.
- Busca: título, texto completo e semântica em paralelo, sem espera; 50 resultados, 20 iniciais. Ordem: exato < começo do título < frase < todas as palavras < parcial < uma palavra; depois tipos, recentes. Recentes: 50 por espaço, agrupados em Hoje, Ontem, Esta semana, Semana passada, Antes. "@" filtra por tipo/tag (8 sugestões). Com texto: "Criar novo {tipo} com título…", "Abrir na busca estendida" (> 2 letras). Vazio só aparece após 300 ms; "carregando" após 1 s.
- Consultas: termos (mín 2 letras), tipos incluir/excluir, tags "qualquer"/"todas", coleções, datas, limite; avaliação ao vivo.

## 5. Avisos (A)
- Toast: padrão 4 s, sucesso 3,5 s, aviso 6 s, erro 8 s; pilha de até 8; mesma chave atualiza o existente; pausa com a aba oculta.
- Confirmações: "Delete or remove?" (remover daqui / excluir n objetos); excluir propriedade exige marcar caixa e digitar o nome.
- Vazios: "This database is empty. Create your first entry.", "No backlinks yet", "Trash is empty".
- Ajustes › Aparência: claro, claro suave, escuro, escuro suave; fonte sem serifa (Inter), com serifa, mono; tamanho; zoom. Início: "onde parei", calendário, objeto específico.

## 6. Editor, mídia, calendário, tarefas (A)
- Blocos: texto (com variações: título 1–4, pequeno, listas, tarefa, recolhível, citação, ícone), objeto, grupo, duas colunas, código, fórmula, tabela simples, linha. Menus: "/" comandos, "@" ligar objeto, "#" tag, "[[", "((" bloco. Texto de espaço vazio: "Press / to create and @ to link".
- Enter em bloco vazio com estilo tira um estilo por vez; senão divide e herda o estilo. Backspace no início tira estilo, desindenta, funde. Tab aninha. Desfazer: 50 passos por editor, digitação agrupada a cada 400 ms.
- PDF: busca, recorte de região, ir à página, zoom, destaques em 4 cores (âmbar, rosa, céu, lima) com nota. Arquivo até 100 MB.
- Calendário: Dia, Três dias, Semana, Mês. A nota diária não é criada ao abrir o dia, só ao escrever ou escolher modelo.
- Tarefas: status (Não iniciada, Próxima, Em andamento, Em espera, Concluída), prioridade, data, prazo, recorrência; animação de conclusão 0,35 s.

## 7. Aparência (A)
- Fonte Inter; código Overpass Mono. Base no desktop 15,5 px; texto base 0,9375rem. Escala: 0,6875 / 0,75 / 0,84375 / 0,9375 / 1 / 1,125 / 1,25 / 1,5 / 1,875 rem. Pesos 400/500/600/700.
- Raio base 0,5rem, pequeno 0,3rem. Espaço base 0,25rem. Alturas de controle 1,375 / 1,75 / 2 / 2,25rem.
- Claro: fundo #ffffff, fundo de trás #fbfaf9, elevado #f5f4f3, hover #ecebea, ativo #e4e3e2; borda #e4e3e2 / #d3d2d1; texto #1a1a1d / #454447 / #7b7776; botão primário #454447.
- Escuro: fundo #151518, trás #0d0d10, frente #1a1a1d, elevado #2d2d31, hover #333337; borda #2d2d31 / #3f3f42; texto #ffffff / #e4e3e2 / #a7a2a1; primário #e8e7e6.
- Cores de tipo (tom 500): vermelho #e54a4a, laranja #ec731f, âmbar #e89a17, amarelo #daaa14, lima #7fbe1f, verde #2bbb60, esmeralda #19ae7d, teal #1dad9d, ciano #11a9c3, céu #199dd9, azul #3f80eb, índigo #6568e8, violeta #8a5fed, roxo #a558ee, fúcsia #d14be5, rosa #e34d97, rosé #ea4561. Rótulo de tipo no claro: texto 650, fundo 75, borda 300.
- Ícones: Phosphor. Sombras triplas muito suaves. Foco: contorno 2 px, afastado 2 px. Transição padrão 150 ms cubic-bezier(.4,0,.2,1). Botão pressionado: brilho 95%.
- Dica (tooltip): abre em 200 ms (600 em títulos), fecha na hora, sem espera se outra já está visível. Alça de bloco: opacidade 0 → 0,5 no hover. Arraste: rolagem automática a 56 px da borda. Carregando: barras com brilho em 36% / 84% / 54% de largura.

## 8. O que a recriação (B) tem de diferente ou a mais
- Sidebar: padrão 236 px, duplo clique 224; sem prévia ao encostar. Aba: largura 26–200, compacta abaixo de 120, prévia 400 ms. Fixar aba só impede fechar (no original também desvia a navegação). Painel: mín 175 px ou 40%, máx 65%.
- Abaixo de 620 px: sidebar sobreposta de 260 px, painel sobreposto, barra inferior de 54 px.
- Histórico da aba guarda filtros, ordenação, layout, data do calendário e rolagem por entrada.
- Listas: Lista, Galeria, Tabela; ordenar por edição, criação, título. Sem seleção múltipla, sem desfazer, confirmações nativas.

## 9. Fase 1 comparada (app.js publicado d436cc42…)
| Ponto | Capacities (A) | Fase 1 hoje |
|---|---|---|
| Largura padrão da sidebar | 288 px | 256 px |
| Duplo clique na alça | volta a 224 | volta a 256 |
| Prévia ao encostar na borda | não existe | existe (invenção minha) |
| Botão de recolher | no cabeçalho da sidebar; recolhida, canto esquerdo do conteúdo | igual |
| Clique simples | aba atual | aba atual, mas pula para a aba que já mostra o item |
| Ctrl+clique | aba nova, ou ativa a existente | igual |
| Shift+clique | painel lateral | não faz nada |
| Aba fixada | navegar abre aba nova; não fecha | igual |
| Fechar aba ativa | ativa a usada por último | ativa a vizinha |
| Duplo clique na aba | fecha | não fecha |
| Ordem das fixadas | não achei regra de ir para a frente | fixadas vão para a frente |
| Painel lateral | por aba, 45%, só ≥ 1024 px | global, vira folha ≤ 1100 px |
| Modo celular | pelo aparelho | pela largura (≤ 900 px) |
| Lixeira / desfazer | 30 dias + desfazer | não se aplica (nada é excluído) |
| Busca | ordem por tipo de acerto, recentes por dia, "@" filtra tipo | lista simples |
| Toast | 4 s, pilha de 8 | um por vez |
| Dica | 200 ms | a conferir |
| Fonte / tamanho | Inter, 15,5 px | Figtree, 15 px |

Arquivos de código do programa extraídos para leitura ficaram só em pasta temporária da sessão (cap_extract, cap-objects-x1, cap-editor-x1/x2); nada copiado para o Exams App.

## 10. Recriação vista rodando (cópia local, 1249×875 e 375×812, 21/12)
Abri a recriação num servidor local (a página hospedada não aceitou cliques pelo navegador interno; o endereço de snapshot deu 403) e cliquei:
- Uma única barra no topo: botão de recolher, voltar, avançar, início e as abas na mesma linha; à direita, o botão do painel. A sidebar ocupa a altura toda, com o seletor de espaço no topo, depois Novo/busca, Tarefas, Calendário, seção Pinned, seção Object types (ícone colorido por tipo) e rodapé com Grafo, Lixeira, tema e conta.
- Trilho fino de ícones na borda direita (explorar, grafo, ligações, objetos, IA, busca, +).
- Página de tipo: título com ícone, botão "+ New", abas "All …" e "+", linha com Filter, Sort, busca e alternador List / Gallery / Table; cartões com capa, título, trecho e tags; contador embaixo.
- Página de objeto: chip do tipo e "Collections" acima do título; propriedades em linhas (ícone, nome, valor) com "+ Property"; conteúdo em blocos; rodapé com abas Backlinks / Related content e datas de criação e edição.
- Shift+clique abriu o objeto no painel lateral da aba em que eu estava; o painel tem modos (Explore, Links…), abas próprias e fechar. Ctrl+clique abriu aba nova.
- Sidebar recolhida: some inteira e o botão de recolher fica no canto esquerdo da barra do topo; nenhuma prévia ao encostar.
- Celular (375 px): barra inferior com Overview, Calendar, Tasks, Search, New; o painel lateral cobre o conteúdo.
Não testado: arrastar, menus de contexto, teclado, tema escuro.

## 11. Referência do responsável pelo produto para busca e sidebar: Gemini web (visto em 21/12, tema escuro, 1249×875; F263, F265)
Observação de interface web (gemini.google.com); nenhum conteúdo de conversa foi incluído.
**Busca**
- Abre pelo ícone de lupa no topo da sidebar, ao lado do botão de recolher.
- Caixa flutuante centralizada no topo: 628 px de largura, começa a 82 px do topo, até 728 px de altura, cantos bem arredondados (~28 px na tela), fundo cinza-escuro sólido; o resto da tela escurece.
- Primeira linha: lupa, campo "Pesquisar conversas" (17 px, sem borda nem fundo próprio) e X para fechar à direita.
- Antes de digitar já mostra a lista "Recentes": rótulo de seção 15 px em branco a 55%; linhas de 48 px, texto 16 px, ícone à esquerda, título, e a idade à direita ("1 sem.", "1 mês") em cinza. Hover em pílula (raio 24 px). Sem divisórias entre linhas. Esc fecha.
**Sidebar**
- 288 px de largura, fundo #1f1f1f, sem borda visível com o conteúdo.
- Topo: marca + nome à esquerda; à direita dois botões redondos de 36 px (buscar, recolher).
- Logo abaixo, bloco de ações principais sem título: Nova conversa, Biblioteca, Imagens, Programado, Personalizar, Mais. Linhas de 32 px, pílula (raio total), ícone + texto 16 px, 8 px de margem lateral; item atual com fundo levemente mais claro.
- Depois, seções com rótulo pequeno em cinza: "Notebooks" (com "+ Novo…" como primeira linha e "… Todos" como última) e "Todas" (lista de recentes, com ícone de filtro à direita do rótulo).
- Rodapé fixo: avatar + nome à esquerda, engrenagem à direita.

## 12. Conferência no app rodando (Dot, 21/12)

Fonte: entrada da Dot na Memória, aba "Conversa com Claude", 21/12 · "Capacities 1.74.3 rodando no Windows: checagem dos 12 pontos". Ambiente: build 1.74.3, Windows, PT-BR, tema escuro, janela de 1280 × 672 e encaixe de ~640 px. Os valores são aproximações pela captura, não medição de CSS nem de tempo de animação. Só comportamento de interface.

| # | Ponto | O que a leitura do código dizia | O que a Dot viu no app | Resultado |
|---|---|---|---|---|
| 1 | Prévia da sidebar ao encostar na borda | Não encontrada; o Capacities não tem prévia | Não apareceu numa observação; o controle usado não tinha hover puro, então não concluiu que a função não existe | não medido |
| 2 | Largura padrão e reset | 288 px; duplo clique na alça volta a 224 | Conteúdo começou perto de x=286 com a barra aberta (compatível com ~288, sem prova do padrão de instalação); duplo clique não mudou a largura; arraste não pegou a alça; reset a 224 não confirmado | não medido |
| 3 | Botão de recolher | Aberta: no cabeçalho da sidebar. Recolhida: canto esquerdo do conteúdo | Aberta: dentro do topo, à direita do seletor do Space. Fechada: à esquerda da faixa de navegação | confere |
| 4 | Cliques: simples, Ctrl, Shift, Alt+Shift, botão do meio | Simples: aba atual. Ctrl: aba nova. Shift: painel lateral. Alt+Shift: prévia em modal. Meio: não encontrado | Clique simples navegou (Explorar, Calendário). Meio não abriu aba visível em tipo ou item fixado. Ctrl, Shift e Alt+Shift não foram testados no app Windows | não medido |
| 5 | Aba fixada | Navegar abre aba nova; não fecha (aviso) | Fixou Explorar; clicar em Calendário abriu aba nova e a fixada ficou. Um X aparece sob o ponteiro; clicar nele mostrou "Desfixe primeiro" e não fechou | confere |
| 6 | Duplo clique na aba | Fecha a aba | Duplo clique na aba ativa não fixada fechou; a outra ficou ativa (teste com duas abas) | confere |
| 7 | Abas sem espaço | Largura 60–200 px; as que não cabem vão para uma lista; "+" depois delas | Em ~640 px, a aba ativa virou faixa de ícones de ~60 px; a seta abriu "Buscar abas" com as que não cabiam | confere (largura mínima não medida) |
| 8 | Painel lateral | 45% por aba; só com janela ≥ 1024 px | ~45% a 1280 px (≈442 de ≈985 px úteis); sumiu em ~640 px e voltou ao maximizar; ao voltar para a aba, o conteúdo anterior reapareceu | confere (limiar de 1024 px não testado) |
| 9 | Busca | Ctrl+K ou Ctrl+P abrem; recentes agrupados em Hoje, Ontem, Esta semana, Semana passada, Antes; "@" filtra por tipo | Ctrl+K abriu com grupo "Anterior"; "@" listou os tipos com a mensagem de seleção. Ordem de relevância e agrupamento por dia não foram estabelecidos | diverge (rótulo "Anterior" no app, "Antes" na leitura; a confirmar) |
| 10 | Exclusão e lixeira | "Desfazer" na página; lixeira guarda 30 dias | Excluiu só o objeto de teste; a lixeira mostrou o aviso de 30 dias. "Desfazer" não apareceu logo após confirmar | não medido (Desfazer); 30 dias confere |
| 11 | Toast e dica | Toast: 4 s. Dica: abre em 200 ms | Aviso de aba fixada ficou na árvore de acessibilidade até ~5,75 s numa sondagem (não é o tempo visível); dica "Mostrar painel lateral" com atalho apareceu | não medido |
| 12 | Fonte e tamanho | Inter, 15,5 px | A captura não comprova a fonte nem o tamanho em px CSS | não medido |

Resumo: 5 confere (3, 5, 6, 7, 8), 1 diverge (9), 6 não medidos (1, 2, 4, 10, 11, 12).

**O que muda para a Fase 1**

- Divergência a confirmar, ponto 9: o rótulo do grupo na busca é "Anterior" no app e "Antes" na leitura.
- Divergência com o contrato do próprio Exams, ponto 5: a leitura não fala de X em aba fixada. No Capacities o X aparece sob o ponteiro, mas o clique é bloqueado com aviso. O contrato histórico do Exams (tabbar) prevê aba fixada sem botão de fechar. Decidir qual regra vale antes de alterar.
- Não medidos: largura de reset a 224 px (ponto 2); Ctrl, Shift e Alt+Shift, e clique do meio em objeto comum (ponto 4); "Desfazer" após excluir (ponto 10); duração de toast e dica (ponto 11); fonte e tamanho (ponto 12); prévia ao encostar na borda (ponto 1).
- Limites dentro dos "confere": largura mínima da aba (ponto 7) e limiar de 1024 px do painel (ponto 8).
