# Entendimento do Capacities para mudar a Fase 1 (21/12/2026)

> Cópia pública revisada: dados individuais, identificadores privados e menções pessoais removidos ou generalizados. Mantidos os conceitos, regras e proveniência técnica.

Junta quatro fontes e o código da Fase 1. Só leitura; nada existente foi alterado.

**Legenda de origem**
- [app] visto pela Dot no Capacities 1.74.3 rodando (Memória, "checagem dos 12 pontos" e "Arquitetura do Capacities").
- [código] leitura estática do pacote do Capacities (capacities-logica-21-12.md, seções 1–9).
- [doc] documentação oficial do Capacities, citada pela Dot na Memória. Não foi testada rodando.
- [archive] Exams Archive (archive-o-que-ja-foi-feito.md).
- [recriação] nossa recriação "Capacities — Interactive Recreation" (não prova o original).
- [Fase 1] app.js d436cc42 e index.html 69e3c2b6, lidos agora.
- [responsável pelo produto] fala registrada do responsável pelo produto (via Memória ou via a mensagem que originou esta tarefa).

Limites: a Dot diz que os valores do app são aproximações pela captura. "Não vi" significa que a Dot não observou o estado, não que ele não exista.

---

## A. Em uma página

- **Espaço**: ambiente que contém os tipos, objetos, etiquetas e coleções. Vi o seletor e a troca. Isolamento entre espaços é só documentado. [app][doc]
- **Tipo de objeto**: modelo com nome, plural, ícone, cor, descrição, propriedades e modelos. [código] Define os campos e, nos tipos personalizados, o layout. [doc]
- **Objeto**: um registro de um tipo, com identidade própria. Abrir o mesmo objeto por lista, aba ou painel não cria cópia. [app][doc]
- **Propriedade**: campo estruturado do objeto (texto, data, número, caixa, rótulo, objeto ligado, capa, ícone, criado/atualizado em, apelidos até 8). Cada uma pode ser sempre visível, escondida se vazia ou oculta. [código]
- **Ícone**: aparece como propriedade do objeto e como ícone/cor do tipo. [código] Ícone, capa e imagem dependem do tipo e do layout; não são obrigatórios. [app]
- **Descrição**: o código mostra descrição no **tipo**. Não achei nas fontes uma descrição por objeto (ver G). [código]
- **Alias (apelido)**: propriedade do objeto, máximo 8. Menções não ligadas são achadas por nome ou apelido. [código]
- **Coleção**: seleção manual de objetos de **um** tipo, sem cópias; um objeto pode estar em várias. Não é pasta nem consulta. [doc]
- **Tag**: objeto com cor que agrupa objetos ou blocos de qualquer tipo. [código][doc] Tag não ganha corpo livre de nota. [doc]
- **Página diária**: nota ligada a uma data; não é criada ao abrir o dia, só ao escrever ou escolher modelo. É diferente da página de calendário. [código][app]
- **Bloco**: unidade do conteúdo (parágrafo, título, imagem, referência). Não é objeto, mas pode referenciar um. [doc]
- **Como se ligam**: o espaço guarda tipos; o tipo gera objetos; o objeto tem propriedades e um corpo de blocos; uma propriedade de objeto ou um bloco aponta para outro objeto (relação de saída); quem é apontado recebe um backlink; coleção/tag/consulta apenas reúnem objetos. [doc][código]
- **Quatro coisas diferentes** (Dot): o **objeto** guarda o conteúdo; a **página** mostra um objeto ou é destino de navegação; a **vista** muda como uma lista é apresentada; a **aba** guarda o lugar de trabalho. [Dot na Memória, síntese dela de app+doc]

---

## B. Cada tipo de página

Em todas, o que a Fase 1 mostra hoje está em **Fase 1 hoje**. Cabeçalho comum da Fase 1: ícone do tipo, título e uma linha de texto (`head()`, app.js:464). [Fase 1]

### B1. Página de objeto (instância)
Capacities, de cima para baixo:
1. Referência ao tipo (chip) e ação de coleções acima do título. [app][recriação]
2. Título (vazio vira "Untitled"). [código]
3. Etiquetas e propriedades em linhas (ícone, nome, valor; "+ Property"). [app][recriação]
4. Corpo em blocos. [app]
5. Conteúdo relacionado e, quando existem, Backlinks no fim. Não vi rodapé fixo universal. [app][doc]
- Layouts por tipo: Standard, Index card, Profile, Encyclopedia; Profile e Encyclopedia põem as propriedades numa coluna lateral da própria página. Largura normal ou larga; capa pequena ou larga. [código][doc]
- Seções internas: Conteúdo, Propriedades, Tarefas, Notas; barra com Sumário, Objetos e Estatísticas. [código]

**Fase 1 hoje:** objeto genérico = título + linha com o nome do tipo + lista de propriedades e chips de relação (`propsHtml`) + seção "Questões" + seções "X relacionados" (backlinks agrupados por tipo). Sem ícone/descrição/apelido por objeto (só ícone do tipo); sem chip de tipo clicável; sem coleções; sem corpo em blocos. A **Prova** é página especial: cabeçalho, 4 grupos de relação com `props: {}`, seletor de questões por página, questões, paginação — **sem** os campos da prova na página (eles vão para o painel direito) e sem seção de backlinks. [Fase 1 app.js:509–541][Dot na Memória, itens 2 e 6]

### B2. Tipo / lista (dashboard do tipo)
- Capacities: identidade do tipo → seções/vistas (Todos, Coleções) → filtrar, ordenar, agrupar → resultados. Vi só na recriação: título com ícone, "+ New", abas "All …" e "+", Filter, Sort, busca e alternador Lista/Galeria/Tabela, contador embaixo. [doc][recriação] Não vi a tela completa no app.
- Modos: embed, lista, tabela, galeria, mural, kanban. Padrão: coleção = galeria, tag = mural, tarefas = lista. Cada visão guarda layout, filtros, ordenação, agrupamento, colunas. [código]
- Uma linha abre o objeto; a lista não é a página dele. [doc]

**Fase 1 hoje:** `type:` mostra título, "N objetos", seção "Todos" e uma lista simples de itens; sem Lista/Tabela/Galeria, sem filtro, sem ordem, sem "+ Novo". [Fase 1 app.js:533–535]

### B3. Coleção, tag, consulta
- Coleção = seleção manual; tag = itens etiquetados; consulta = regra que calcula os que encaixam (termos, tipos, tags "qualquer/todas", coleções, datas, limite). Lista, tabela, galeria e mural são apresentações desses conjuntos. [doc][código] Não vi a casca completa no app.
- **Fase 1 hoje:** nenhuma dessas páginas. A tela "Caderno de erros" é uma lista derivada, o mais próximo de uma consulta fixa. [Fase 1][recriação: lacuna 1.12, 6.5, 6.6]

### B4. Página diária e Calendário
- Calendário: Dia, Três dias, Semana, Mês. Vi o modo Dia: escolha de período e navegação → data e ações rápidas → filtros → áreas de nota e tarefas, com minicalendário à direita quando há espaço. O minicalendário é do calendário, **não** do inspetor. Não vi a nota diária preenchida. [app][código]
- **Fase 1 hoje:** não existe. [Fase 1][recriação: 8.1–8.7]

### B5. Busca / paleta
- Ctrl+K (ou Ctrl+P) abre sobreposição: recentes ou candidatos → rodapé de atalhos; `@` lista tipos e etiquetas para filtrar. [app] Ordem de relevância: exato < começo do título < frase < todas as palavras < parcial < uma palavra; recentes agrupados por dia; "Criar novo {tipo}…" e "Abrir na busca estendida". [código] Não vi o layout da busca estendida.
- Rótulo do grupo antigo: "Anterior" no app, "Antes" no código. [app diverge de código]
- **Fase 1 hoje:** Ctrl+K com lista simples (nome e enunciado, acentos normalizados); Enter usa Ctrl/Meta, não Shift. [Fase 1 app.js:631–652][recriação]

### B6. Outras páginas citadas
- Lixeira (30 dias; aviso confere no app; "Desfazer" na página não apareceu logo após excluir), Tarefas (status, prioridade, data), Grafo, Explorar (voltado a chats de IA no estado visitado), Configurações. [app][código]
- **Fase 1 hoje:** Início, Caderno de erros, páginas de tipo e de objeto, Configurações; nada de lixeira/tarefas/grafo. [Fase 1]

---

## C. Painel da direita

**Duas coisas diferentes, que a Fase 1 fundiu.**

| | Inspetor flutuante | Painel lateral |
|---|---|---|
| Para quê | Ajudar a **ler a página atual** | Abrir **outro objeto inteiro** ao lado, sem sair da página |
| Conteúdo | **Sumário** (títulos da página; salta no corpo; vazio se não há seções) e **Informações** (criação, contagem de texto) [doc][código]. Não é segunda ficha de propriedades. | Entrada inicial "Explorar" (grafo, backlinks, objetos internos, contexto) e objetos abertos com Shift [doc]; modos Explore/Links/IA [recriação]; até 3 áreas (1 com abas + 2 empilhadas, mín 120 px) [código] |
| Quando abre | Borda direita do leitor; no hover ou fixado [doc]. **Não vi** cada estado rodando. | Shift+clique na sidebar ou num link; Shift+Enter num resultado da busca (vi); menu "…" do objeto [app][código]; Alt+Shift = prévia modal [código] |
| Por aba? | Faz parte da página | **Sim**: conteúdo por aba; some ao mudar de aba principal e volta com a primeira (vi) [app] |
| Largura | — | ~45% da área útil a 1280 px (vi); some a ~640 px e volta ao maximizar (vi) [app]; padrão 45%, 10–90%, duplo clique volta; só com janela ≥ 1024 px [código] (limiar não testado) |
| Entrada | — | Provisória (título em itálico), substituída pela próxima; duplo clique no título a fixa [código] |

O **minicalendário** pertence à página de calendário, não ao inspetor. [app]

**Fase 1 hoje (painel `#panel`, aria "Painel do objeto"):** abas Propriedades, Relacionamentos e Mapa (Mapa só na Prova). Lê **sempre o mesmo objeto da aba central**; clicar num relacionado navega o centro ou abre aba nova; a aba escolhida do painel é global (`S.pt`); largura fixa 324 px ou folha; **não existe** Shift+clique nem abrir outro objeto ao lado; as propriedades aparecem duplicadas (genérico) ou só no painel (Prova); não há Sumário nem Informações. [Fase 1 app.js:596–623, index.html:131–132, 475–478][Dot na Memória, diferenças 1–5]

**Regra do responsável pelo produto, 21/12:** propriedades ficam **só na página do objeto**; não duplicar no inspetor; não obrigar a abrir o painel para ver um campo. [responsável pelo produto via Dot na Memória] Mapa é função própria do Exams (navegação da Prova), separado do inspetor; Explorar é outra função. [Dot na Memória, proposta, não aceite]

---

## D. Sidebar e abas (regras já confirmadas)

Ordem de confiança: app rodando > código > documentação.

**Confirmadas no app rodando** [app]
- Botão de recolher: aberta, dentro do topo da sidebar, à direita do seletor do Space; fechada, à esquerda da faixa de navegação.
- Aba fixada: clicar em outro item abre aba nova e a fixada fica. Um X aparece sob o ponteiro; clicar mostra "Desfixe primeiro" e **não fecha**.
- Duplo clique na aba ativa não fixada fecha; a outra fica ativa.
- Sem espaço: a ativa vira faixa de ícones de ~60 px; uma seta abre "Buscar abas" com as que não cabem.
- Clique simples navega (Explorar, Calendário).

**Pelo código, não medidas no app** [código]
- Sidebar 18rem (288 px), mín 14rem, máx 24rem; duplo clique na alça volta a 14rem (224 px); Ctrl+Shift+← recolhe; **sem prévia ao encostar na borda**. (A Dot não conseguiu medir: prévia, largura padrão e reset ficam "não medido".)
- Cliques: simples = aba atual; Ctrl/Cmd = aba nova (ou ativa a que já mostra o item); Shift = painel lateral; Alt+Shift = prévia modal; botão do meio: não encontrado.
- Fechar a aba ativa ativa a **usada por último**; histórico por aba; aba fixada não fecha.
- Seções: fixados por seção, ordem manual (arrasto, inclusive entre seções) ou alfabética; linha de 29 px.
- Atalhos: Ctrl+T, Ctrl+W, Ctrl+Tab, Ctrl+K/P, Ctrl+←/→ (voltar/avançar), Ctrl+Shift+M, Ctrl+U.
- Seções ("Adicionar seção" cria grupo; "+" do grupo abre seletor; "Fixar em…" no menu do objeto). [doc]

**Decisão do responsável pelo produto de 21/12 sobre aba fixada:** a aba fixada **mostra o X**, o clique **não fecha** e avisa para desfixar. Na dúvida, vale o mais próximo do Capacities. [responsável pelo produto] (O contrato histórico do Exams previa fixada sem X; a decisão atual substitui isso.) [archive: 2.1]

**Não confirmado:** largura mínima da aba (60–200 px é código), limiar de 1024 px do painel, duração de toast (4 s) e dica (200 ms), fonte Inter 15,5 px.

---

## E. O que o Exams Archive já mostra

**Decidido ou rejeitado pelo responsável pelo produto** [archive]
- 23/11: "ficou horrível, apague e tente de novo recuperando coisas das branches antigas"; a paleta papel quente e as alternativas B/C foram apagadas. Não reaplicar. (6.1)
- Vocabulário: "espaço", não "workspace". (S5, registrado no documento; a aprovação individual não aparece, só o registro.)
- Dos fatos de 21/12 (fora do Archive): responsável pelo produto reprovou o boneco animado no lugar do ícone, o botão de recolher fora da sidebar e o celular abaixo de Apple/Material; mandou propriedades só na página. [responsável pelo produto via Memória]

**Decidido por agentes sem consultar o responsável pelo produto** [archive]
- S1 (sidebar protótipo, 23/11): popovers fixos na janela, tooltip em ícone, ações visíveis no toque, bloqueio de arrasto em ordem A–Z; deixou Explorar/Calendário/Tarefas, sincronização, estúdio e rail de fora. (6.3)
- Peek de 300/150 ms, largura 160–360 (padrão 240), passo 16; toast de 5000 ms; limite de oito abas. Valores históricos, não regra atual. (1.6, 1.8, 2.2)
- Plano de ícone neutro por linha (S3) aguardava aprovação; S5 escolheu monocromático; padrão 240 (S1) vs 288 (S5) divergem. (6.2, 6.4)
- Guia de escolha de shell (27/11) é pesquisa geral, não decisão do responsável pelo produto. (6.5)
- Bug histórico: arrastar para Fixados criava **novo ID** em vez de referenciar o original; a Fase 1 deve referenciar. (1.7)
- A **prévia ao encostar na borda** da Fase 1 é invenção da própria Claude (capacities-logica seção 9), não regra do Capacities nem decisão do responsável pelo produto. [código][recriação]

**Regras úteis do Archive** (não são decisões do responsável pelo produto): Fixados = referências, não cópias (1.2); Novo ≠ Buscar (3.1); ações no hover e no foco, equivalentes por ⋯ e botão direito (1.4, 1.5); selecionar alternativa não envia, Responder confirma (4.2); alternativa marcada ≠ gabarito oficial (4.5); relação canônica com backlinks derivados (5.2); sem prova de que a página "Tentativa/Resposta" já existiu visualmente (C).

---

## F. O que mudar na Fase 1 (priorizado, 20 itens)

**Fatia 1** = protótipo de leitura de provas reais, sem analytics, sem criação livre de conteúdo.

| # | O que mudar | Por quê (fonte) | Fatia 1? |
|---|---|---|---|
| 1 | Tirar as propriedades do painel; mostrá-las só na página do objeto, inclusive na Prova (hoje a Prova só tem quatro relações na página) | responsável pelo produto, 21/12; Dot diferença 2; app.js:514,607–612 | **Sim** |
| 2 | Separar **inspetor** (Sumário que salta no corpo sem trocar a aba; Informações só com dado real) do **painel lateral**; Mapa continua como navegação própria da Prova | Dot diferença 3; [doc] inspetor | **Sim** |
| 3 | Painel lateral que abre **outro objeto inteiro** ao lado (Shift+clique, Shift+Enter na busca, menu "Abrir ao lado"), com estado **por aba**, ~45%, só em janela larga; a Prova A continua aberta com a seleção | [app] Shift+Enter e 45%; [código]; Dot diferenças 1, 4, 8; lacunas 4.1, 4.2, 2.7 | **Sim** (ler prova ao lado do edital) |
| 4 | Página de objeto no modelo do Capacities: chip do tipo, ícone e título, propriedades em linhas (ícone, nome, valor), corpo, relacionados/backlinks no fim; descrição e apelido só se existirem nos dados reais | [app] anatomia; [código] propriedades; responsável pelo produto (ícone, descrição, alias, propriedades) | **Sim**, só leitura |
| 5 | Aba fixada: mostrar o X; clicar não fecha e avisa "Desfixe primeiro"; navegar a partir dela abre aba nova | responsável pelo produto 21/12; [app] ponto 5; lacuna 12.1 | **Sim** |
| 6 | Abas: fechar a ativa volta à usada por último; duplo clique fecha; histórico voltar/avançar por aba; botão do meio fecha só se confirmado | [app] ponto 6; [código]; lacunas 3.1, 3.3 | **Sim** (pequeno) |
| 7 | Página de tipo com **vistas** Lista, Tabela e Galeria sobre o mesmo conjunto, ordenar e filtrar; sem "+ Novo" | [doc]; [recriação]; Dot diferença 7; lacunas 6.1–6.4 | Lista/Tabela: **sim**; filtros avançados: depois |
| 8 | "Minhas provas" como seção real e a página da Tentativa mostrando as alternativas registradas pelo candidato (alternativa marcada ≠ gabarito) | responsável pelo produto F270–F282 (S1-169, S1-170, via Memória); [archive] 4.5 | **Sim** |
| 9 | Em Relacionamentos, rotular saída ("aponta para"), entrada (backlinks) e derivado ("calculado") | Dot diferença 5; [doc] backlinks | **Sim** |
| 10 | Busca: ordem por tipo de acerto, recentes agrupados, `@` filtra tipo; confirmar rótulo "Anterior"/"Antes" | [código] §4; [app] ponto 9 | Parcial; ranking/recentes depois |
| 11 | Sidebar: "Adicionar seção", "+" do grupo e "Fixar em…"; mover fixado entre seções com alternativa ao arrasto; remover seção sem apagar objetos | [doc] Sections; Dot (Adicionar seção); lacunas 2.2, 2.3 | **Sim** (atalhos, não criação de conteúdo) |
| 12 | Corrigir entidades que faltam: Questão com identidade, Gabarito com versão, Documento/retificação, aplicação/prazo; validar a conversão letra do caderno × matriz | Lacunas (propostas de domínio); Memória "Fase 1 corrigida" | Modelagem de leitura **sim**; sem criação |
| 13 | Decidir a **prévia ao encostar na borda**: manter como decisão própria aprovada pelo responsável pelo produto ou retirar | [código] não existe; Fase 1 tem; Dot (preserve só se aprovada) | **Sim** (decisão) |
| 14 | Largura padrão da sidebar e reset: 288/224 pelo código, 256/256 hoje; medir no app antes de mudar | [código] vs [Fase 1]; [app] ponto 2 não medido | Depois da medição |
| 15 | Shift+clique e Alt+Shift na sidebar e em links (hoje nada) | [código]; lacuna 2.7 | Shift: **sim** (liga ao item 3); Alt+Shift: depois |
| 16 | Aviso (toast) com pilha e chave; dica a 200 ms; confirmar tempos | [código] §5; [app] ponto 11 não medido | Depois |
| 17 | Fonte Inter 15,5 px (hoje Figtree 15) | [código] §7; [app] ponto 12 não medido | Decisão do responsável pelo produto; depois |
| 18 | Celular pelo **aparelho**, não pela largura; barra inferior só se agenda/captura forem centrais | [código] §1; lacuna 11.1 | Depois (a Fase 1 já tem gaveta e folha) |
| 19 | Backlinks/links editáveis, coleções, consultas salvas, modelos de objeto | Lacunas 6.5, 6.6, 1.15–1.17 | Depois (criação livre) |
| 20 | Calendário, tarefas, nota diária, editor de blocos, lixeira, exportar | Lacunas áreas 8, 9, 10 | Depois |

---

## G. Ainda não sei

1. **Descrição e apelido por objeto.** O código mostra descrição no **tipo** e "apelidos" como propriedade; o responsável pelo produto diz que no objeto dá para pôr ícone, descrição, alias e propriedades. Nenhuma fonte mostra a tela de edição disso no app rodando. Também não sei quais objetos reais do Exams teriam apelido (por exemplo sigla de órgão ou banca).
2. **Inspetor rodando.** A Dot não viu cada estado do inspetor (hover, fixado, vazio). Sumário e Informações vêm da documentação e do código.
3. **Painel lateral:** não vi a aba Explorar completa, o limiar exato de 1024 px nem a pilha de três áreas; o destino "Explorar" da sidebar não prova a anatomia do Explorar do painel.
4. **Páginas de coleção, tag e consulta, dashboard do tipo e busca estendida:** só documentadas ou vistas na recriação, não no app.
5. **Prévia ao encostar na borda, largura padrão, reset 224, Ctrl/Shift/Alt+Shift, botão do meio, "Desfazer" após excluir, tempos de toast e dica, fonte:** não medidos no app (seção 12 do capacities-logica).
6. **Divergência:** rótulo do grupo da busca, "Anterior" (app) × "Antes" (código).
7. **Divergência:** aba fixada sem X (contrato histórico do Exams) × com X e aviso (Capacities rodando e decisão do responsável pelo produto) — resolvida pelo responsável pelo produto, mas o contrato escrito ainda diz o contrário.
8. **Divergência de numeração:** 288 px (código, S5) × 240 px (S1, old-10) × 256 px (Fase 1) × 236 px (recriação).
9. **Página da Tentativa/Resposta:** o Archive não achou a tela histórica com alternativa marcada e gabarito lado a lado; "Minhas provas" como seção própria não foi comprovada no histórico. [archive C]
10. **Entradas da Memória:** a busca por "MODELO do Capacities" não retornou trechos; usei a entrada "Arquitetura do Capacities: objeto, página, vista e painel" e a "checagem dos 12 pontos". Se houver outra entrada mais nova, não a vi.
11. **Mapeamento de gabarito e caderno:** a conversão entre letras do caderno e matriz exige validação independente; dados individuais omitidos.
12. **Ordem das abas fixadas** (indo para a frente): o código do Capacities não mostra essa regra; a Fase 1 faz assim por decisão própria.
