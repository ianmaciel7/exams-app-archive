# Capacities — glossário de conceitos e mapa de evidências

Data da curadoria: 2026-12-19  
Escopo: conceitos de organização, conteúdo e navegação do Capacities; documentação pública, estudo estático da build Windows 1.74.3 / 34355 e protótipo histórico independente.  
Idioma: português (Brasil), com aliases em inglês para pesquisa.

## Como interpretar este documento

- **Oficial**: conceito ou comportamento descrito na documentação pública atual em `docs.capacities.io`.
- **Histórico estático**: evidência lexical/estrutural obtida do pacote Windows 1.74.3 / build 34355. Não equivale a teste de runtime.
- **Protótipo**: comportamento/modelo existente na reconstrução “Capacities — Interactive Recreation”. É uma implementação experimental, não prova do produto original.
- **Não confirmado**: hipótese ou lacuna que exige captura/execução controlada no Capacities correspondente.

Exemplos deste glossário são fictícios e não representam dados de workspace real.

## Modelo mental em uma frase

Um **Space** contém um universo de conhecimento; cada conteúdo é um **Object** de um **Object Type**; **Properties** estruturam os objetos; **Tags** conectam temas entre tipos; **Collections** agrupam manualmente objetos de um mesmo tipo; **Queries** formam vistas dinâmicas por regras; o conteúdo editorial é composto por **Blocks**; links e backlinks tornam conexões navegáveis; a **Sidebar**, as **Tabs** e o **Side Panel** organizam o espaço de trabalho e o histórico de navegação.

---

## 1. Espaço — Space

- **PT:** Espaço.
- **EN / aliases:** Space, Workspace (termo genérico; não assumir equivalência exata).
- **Definição:** contêiner principal de conhecimento. Cada espaço possui seus próprios tipos de objeto, tags, coleções e estrutura organizacional. Espaços são separados entre si.
- **Diferença do vizinho:** não é uma pasta dentro de outro espaço. Uma coleção organiza manualmente objetos de um tipo; um espaço separa universos de organização.
- **Exemplo fictício:** espaço “Pesquisa” contém objetos Projeto, Pessoa e Reunião; espaço “Pessoal” mantém outro conjunto independente de tipos e tags.
- **Fonte oficial:** [Spaces](https://docs.capacities.io/reference/spaces), [Organizational structures](https://docs.capacities.io/reference/organizational-structures).
- **Histórico/protótipo:** o protótipo guarda espaços “Main” e “Personal” e associa objetos, tipos, coleções, tarefas e preferências a um espaço. A auditoria registra persistência de sidebar/navegação por espaço, mas identifica lacunas em templates/tipos e isolamento completo de pesquisa/relações.
- **Lacunas:** a documentação atual descreve a separação lógica; a fidelidade de cada detalhe de sincronização, cache e estado local depende de plataforma/versão. O protótipo não certifica isolamento de produção.
- **Como buscar:** `space`, `space switcher`, `space settings`, `per-space preferences`, `space isolation`, `espaço`, `seletor de espaço`.

## 2. Tipo de objeto — Object Type

- **PT:** Tipo de objeto; tipo de conteúdo.
- **EN / aliases:** Object Type, Content Type, Basic Object Type, Custom Object Type.
- **Definição:** esquema que determina a natureza e a estrutura recorrente dos objetos: propriedades, layouts, dashboard e apresentação padrão. Há tipos básicos fornecidos pelo produto e tipos personalizados.
- **Diferença do vizinho:** o tipo é a categoria/esquema; o objeto é uma instância concreta desse tipo.
- **Exemplo fictício:** “Reunião” é o tipo; “Revisão do projeto Atlas — 19/12” é um objeto do tipo Reunião.
- **Fonte oficial:** [Object types](https://docs.capacities.io/reference/content-types), [Object type reference](https://docs.capacities.io/reference/object-types).
- **Histórico/protótipo:** há tipos fictícios Notes, Projects, People, Books, Meetings, Ideas, Images, PDFs, Web links, Files, Tags, Queries e AI Chats. A auditoria marca CRUD/templates como iniciais e aponta ausência de tipagem completa, valores padrão, migração e objetos básicos específicos.
- **Lacunas:** não generalizar tipos personalizados para tipos básicos; a documentação afirma que alguns tipos básicos têm estrutura e comportamento próprios e não aceitam customização igual aos tipos customizados.
- **Como buscar:** `object type`, `custom content type`, `basic object type`, `type dashboard`, `tipo de objeto`, `esquema de conteúdo`.

## 3. Objeto — Object

- **PT:** Objeto.
- **EN / aliases:** Object, Object instance, Note (em alguns contextos, mas não como sinônimo universal).
- **Definição:** unidade de conteúdo do Capacities. Pode ser nota, imagem, PDF, tag, página, arquivo ou instância de um tipo personalizado. Em geral possui título, propriedades e conteúdo em blocos; tags são uma exceção importante quanto ao corpo editorial.
- **Diferença do vizinho:** objeto é o item individual; tipo de objeto define sua estrutura; bloco é uma unidade interna de conteúdo ou referência.
- **Exemplo fictício:** “Plano de lançamento” é um objeto Projeto, com status “Em andamento”, data e blocos de texto.
- **Fonte oficial:** [Glossary](https://docs.capacities.io/reference/glossary), [Object types](https://docs.capacities.io/reference/content-types), [Organizational structures](https://docs.capacities.io/reference/organizational-structures).
- **Histórico/protótipo:** o estado fictício do protótipo contém objetos com ID, tipo, título, corpo em blocos, propriedades, links, tags, datas e espaço.
- **Lacunas:** não confundir objeto com arquivo, página visual ou registro de banco; objetos básicos podem ter regras especiais.
- **Como buscar:** `object`, `object instance`, `object page`, `object lifecycle`, `objeto`, `instância`.

## 4. Propriedade — Property

- **PT:** Propriedade; campo.
- **EN / aliases:** Property, Default Property, Normal Property, Property Type.
- **Definição:** campo estruturado definido no tipo de objeto. Pode ter nome, descrição, ícone e tipo de dado. Propriedades padrão são fornecidas pelo sistema; propriedades normais são adicionadas ao tipo.
- **Diferença do vizinho:** propriedade pertence ao esquema do tipo e pode existir em todos os objetos desse tipo; bloco pertence ao conteúdo editorial; label é uma categoria implementada como tipo específico de propriedade.
- **Exemplo fictício:** tipo Livro possui propriedades Autor (Object Select → Pessoa), Gênero (Label), Data de leitura (Datetime) e Nota (Number).
- **Fonte oficial:** [Properties](https://docs.capacities.io/reference/properties), [Object Properties](https://docs.capacities.io/reference/object-properties).
- **Histórico/protótipo:** o protótipo guarda valores em `props` e define campos simples nos tipos Projects, People, Books e Meetings. A auditoria assinala que o esquema ainda não é totalmente tipado e que edição/migração requerem mais validação.
- **Lacunas:** copiar uma propriedade de outro tipo cria uma cópia independente; não presumir que os esquemas ficam sincronizados. Alterar tipo de propriedade pode gerar perda de valores incompatíveis.
- **Como buscar:** `property schema`, `default property`, `normal property`, `property type`, `object properties`, `campo estruturado`.

## 5. Relação / vínculo — Link, Relation

- **PT:** Relação; vínculo; link entre objetos.
- **EN / aliases:** Link, Linking, Relation, Object Link, Object Select, Two-way Linking.
- **Definição:** conexão entre objetos. Pode surgir de uma menção no texto, de um objeto incorporado em bloco ou de uma propriedade que seleciona outro objeto. Propriedades com nomes semânticos podem expressar relações específicas e, em tipos personalizados, podem ser bidirecionais.
- **Diferença do vizinho:** link é a conexão; backlink é a visão inversa que mostra quem aponta para o objeto atual. Tag é uma classificação temática compartilhada, não necessariamente uma relação nomeada entre duas instâncias.
- **Exemplo fictício:** um Livro possui propriedade Autor que aponta para Pessoa “Lia”; a Pessoa lista o Livro como backlink.
- **Fonte oficial:** [Object Properties](https://docs.capacities.io/reference/object-properties), [Backlinks](https://docs.capacities.io/reference/backlinks), [Different kinds of links](https://docs.capacities.io/faq/editing/different-kinds-of-links).
- **Histórico/protótipo:** o protótipo usa uma lista simples de IDs em `links`. A auditoria descreve links explícitos e grafo básico, mas aponta falta de propriedades tipadas, backlinks completos e concordância entre grafo, busca e referências.
- **Lacunas:** a estrutura de links não é uma única relação homogênea: a documentação MCP distingue menção, embed e propriedade. Relações bidirecionais têm restrições conforme o tipo básico/customizado.
- **Como buscar:** `link`, `relation`, `object select`, `two-way linking`, `backlink`, `outgoing link`, `relação entre objetos`.

## 6. Tag — Tag

- **PT:** Tag; etiqueta temática.
- **EN / aliases:** Tag, Hashtag, Topic Tag, Tag Page.
- **Definição:** palavra-chave/objeto organizacional que conecta objetos e blocos por tema, assunto ou contexto transversal a diferentes tipos.
- **Diferença do vizinho:** label categoriza dentro de um tipo; tag conecta conteúdo de tipos diferentes. Collection é um grupo manual de objetos de um único tipo.
- **Exemplo fictício:** tag “Acessibilidade” conecta uma Reunião, um Projeto e uma nota de pesquisa.
- **Fonte oficial:** [Tags](https://docs.capacities.io/reference/tags), [Tags, labels, and collections](https://docs.capacities.io/tutorials/tags-vs-collections).
- **Histórico/protótipo:** protótipo associa tags a objetos e simula página de tag; a auditoria registra suporte básico e limitações de busca e consultas.
- **Lacunas:** tag pode ser aplicada ao objeto inteiro ou a um bloco específico. A página de tag é uma vista de conteúdo marcado, não uma nota livre; tags não se relacionam umas às outras como objetos normais.
- **Como buscar:** `tag`, `hashtag`, `tag page`, `block tag`, `tags across types`, `etiqueta`, `tema transversal`.

## 7. Label — Label Property

- **PT:** Label; rótulo; categoria.
- **EN / aliases:** Label, Label Property, Single Select, Multi Select (dependendo da configuração).
- **Definição:** propriedade de seleção usada para categorizar objetos dentro de um mesmo tipo, com opções controladas.
- **Diferença do vizinho:** label é uma propriedade do tipo; tag é transversal a vários tipos e temas.
- **Exemplo fictício:** propriedade “Status” de Projeto oferece Planejado, Em andamento e Concluído.
- **Fonte oficial:** [Properties](https://docs.capacities.io/reference/properties), [Organizational structures](https://docs.capacities.io/reference/organizational-structures).
- **Histórico/protótipo:** os exemplos de estado incluem Status como campo simples; não demonstram fielmente um seletor de label tipado.
- **Lacunas:** confirmar opções, single/multi-select e regras de filtro em cada versão; não classificar todo campo textual como label.
- **Como buscar:** `label property`, `single select`, `multi select`, `fixed category`, `rótulo`, `categoria por tipo`.

## 8. Coleção — Collection

- **PT:** Coleção; grupo manual.
- **EN / aliases:** Collection, Manual Collection, Curated List.
- **Definição:** grupo criado e mantido manualmente, restrito a objetos de um único tipo. O usuário escolhe os itens que entram e saem.
- **Diferença do vizinho:** query é automática e baseada em regras; collection é manual. Tag atravessa tipos; collection não mistura tipos.
- **Exemplo fictício:** coleção “Livros para férias” reúne manualmente cinco objetos do tipo Livro.
- **Fonte oficial:** [Collections](https://docs.capacities.io/reference/collections), [Organizational structures](https://docs.capacities.io/reference/organizational-structures).
- **Histórico/protótipo:** o protótipo inclui coleção Research de tipo Note com itens selecionados manualmente. A auditoria classifica coleções e pins como básicos e pede validar remoção/restauração e bulk actions.
- **Lacunas:** coleções não são hierárquicas nem contêm outras coleções; objetos podem estar em mais de uma coleção.
- **Como buscar:** `collection`, `manual group`, `curated list`, `collection membership`, `grupo manual`, `lista curada`.

## 9. Consulta — Query

- **PT:** Consulta; vista dinâmica; consulta salva.
- **EN / aliases:** Query, Saved Query, Smart View, Dynamic View, Variable Query.
- **Definição:** conjunto de filtros, ordenação, agrupamento, limite e apresentação que seleciona automaticamente conteúdo correspondente. Resultados acompanham alterações nos dados.
- **Diferença do vizinho:** query segue regras; collection é uma seleção manual; dashboard é a superfície que pode exibir queries e outras seções.
- **Exemplo fictício:** query “Projetos ativos” retorna objetos Projeto cujo Status é Em andamento; quando o status muda, o resultado se atualiza.
- **Fonte oficial:** [Queries](https://docs.capacities.io/reference/queries), [Organizational structures](https://docs.capacities.io/reference/organizational-structures).
- **Histórico/protótipo:** o estado JSON declara `queries: []`; o protótipo possui tipo Queries e uma interface experimental. A auditoria identifica filtros por tipo/tag/texto como parciais e falta de filtros compostos/propriedades/backlinks.
- **Lacunas:** consultas podem ser incorporadas a objetos; queries variáveis usam “This object” e dependem do contexto do objeto hospedeiro. Recursos e disponibilidade podem variar por plano.
- **Como buscar:** `query`, `saved query`, `smart view`, `query filters`, `variable query`, `consulta dinâmica`, `filtro salvo`.

## 10. Bloco — Block

- **PT:** Bloco; bloco de conteúdo.
- **EN / aliases:** Block, Content Block, Text Block, Object Block, Group Block.
- **Definição:** unidade de conteúdo dentro de uma propriedade Content. Blocos podem representar texto formatado, título, lista, tarefa, mídia, objeto, grupo ou outros formatos suportados; podem ser reorganizados e aninhados.
- **Diferença do vizinho:** objeto é a unidade de conteúdo de primeiro nível; bloco é parte do conteúdo de um objeto. Um Object Block referencia outro objeto, não é necessariamente um novo objeto independente.
- **Exemplo fictício:** objeto “Plano de pesquisa” contém blocos de título, parágrafo, checklist e embed de um objeto Projeto.
- **Fonte oficial:** [Blocks](https://docs.capacities.io/reference/blocks).
- **Histórico/protótipo:** o protótipo guarda corpo como array de blocos simples (kind, text, done, id). A auditoria aponta editor rico, aninhamento, undo/redo, seleção múltipla e tabelas/colunas como lacunas.
- **Lacunas:** não equiparar todos os blocos a parágrafos; hierarquia, transclusão e referências a blocos são conceitos distintos.
- **Como buscar:** `block editor`, `content block`, `nested blocks`, `object block`, `block handle`, `bloco aninhado`.

## 11. Referência de bloco — Block Reference

- **PT:** Referência de bloco; vínculo para bloco.
- **EN / aliases:** Block Reference, Block-based Linking, Block Link, Block Embed, Transclusion.
- **Definição:** ligação direta a um bloco específico dentro de um objeto; permite referenciar ou incorporar o bloco e seus filhos em outra página. O conteúdo incorporado pode ser editado no local conforme o tipo de embed.
- **Diferença do vizinho:** referência de objeto aponta para o objeto como um todo; referência de bloco aponta para uma posição/unidade específica dentro dele. Backlink é a lista inversa de objetos/blocos que apontam para o alvo.
- **Exemplo fictício:** em “Plano de pesquisa”, um bloco de decisão é referenciado em “Ata da reunião”, sem duplicar o texto original.
- **Fonte oficial:** [Block-based linking](https://docs.capacities.io/reference/block-based-linking), [Blocks](https://docs.capacities.io/reference/blocks).
- **Histórico/protótipo:** a auditoria declara que o protótipo ainda não possui menção inline/âncora e referência a bloco com navegação ao bloco correto; o parity document marca essa capacidade como pendente.
- **Lacunas:** preservar identidade/âncora do bloco ao editar, mover ou reabrir; o estudo estático de build não prova o comportamento em runtime.
- **Como buscar:** `block reference`, `block-based linking`, `block embed`, `transclusion`, `block anchor`, `referência de bloco`.

## 12. Sidebar — Sidebar

- **PT:** Barra lateral; navegação lateral.
- **EN / aliases:** Sidebar, Left Sidebar, Navigation Sidebar, Space Overview.
- **Definição:** área de navegação que expõe seletor de espaço, tipos de objeto e destinos/atalhos de navegação. A composição depende da plataforma e das preferências.
- **Diferença do vizinho:** sidebar é uma área persistente de navegação; tab é um destino de trabalho aberto; side panel é uma área contextual de apoio.
- **Exemplo fictício:** sidebar lista Projeto, Pessoa, Reunião e Calendário; selecionar “Projeto” abre o dashboard desse tipo.
- **Fonte oficial:** [Navigation](https://docs.capacities.io/reference/navigation), [Object types](https://docs.capacities.io/reference/content-types), [Spaces](https://docs.capacities.io/reference/spaces).
- **Histórico/protótipo:** a auditoria visual de 1.74.3 descreve grupos de navegação, create/search, destinos principais, pins, tipos de objeto e controles inferiores. O protótipo implementa sidebar expansível e preferências por espaço, mas não comprova toda a navegação original.
- **Lacunas:** a disposição exata e estados hover/collapse/pin precisam de captura controlada da build e plataforma; não inferir motion ou semântica apenas de nomes de módulos.
- **Como buscar:** `sidebar`, `left sidebar`, `space overview`, `navigation groups`, `collapsed sidebar`, `barra lateral`.

## 13. Aba — Tab

- **PT:** Aba; guia de navegação.
- **EN / aliases:** Tab, Main Tab, Space Tab, Side Panel Tab, Tab History.
- **Definição:** contexto de trabalho aberto que permite manter vários destinos. Cada aba mantém histórico próprio, breadcrumbs e painel lateral associado, no dispositivo.
- **Diferença do vizinho:** uma tab preserva uma sequência de navegação; side panel é uma superfície de apoio dentro do contexto; preview modal é uma apresentação temporária sobre a página atual.
- **Exemplo fictício:** uma aba permanece no Projeto Atlas; outra mantém a consulta “Projetos ativos”, cada uma com seu histórico.
- **Fonte oficial:** [Navigation](https://docs.capacities.io/reference/navigation).
- **Histórico/protótipo:** o estudo estático registra identidade de abas, histórico e overflow como sinais de arquitetura; a auditoria do protótipo confirma pin, overflow e histórico básico, mas aponta falta de restauração completa de filtros/data/scroll.
- **Lacunas:** o histórico é local por dispositivo; não assumir sincronização entre telefone, tablet e computador. A semântica de preview e restauração deve ser testada por estado.
- **Como buscar:** `tabs`, `tab history`, `tab overflow`, `pinned tab`, `breadcrumbs`, `histórico por aba`.

## 14. Painel secundário — Side Panel

- **PT:** Painel lateral; painel secundário; painel de apoio.
- **EN / aliases:** Side Panel, Side Pane, Supporting Pane, Contextual Panel.
- **Definição:** área ao lado do conteúdo principal para abrir objetos/vistas adicionais sem abandonar a página principal. Pode conter várias vistas empilhadas e redimensionáveis.
- **Diferença do vizinho:** não é a sidebar de navegação nem uma tab principal; é um contexto auxiliar associado à aba. Preview modal sobrepõe temporariamente a página, enquanto o painel permanece ao lado.
- **Exemplo fictício:** abrir uma Pessoa com Shift+clique ao lado do Projeto para consultar os participantes sem perder o contexto do projeto.
- **Fonte oficial:** [Navigation](https://docs.capacities.io/reference/navigation), [Backlinks](https://docs.capacities.io/reference/backlinks).
- **Histórico/protótipo:** docs oficiais descrevem até três vistas no painel, redimensionamento e troca com a área principal por drag-and-drop. A auditoria do protótipo diz que a implementação tinha apenas uma vista lateral ativa, sem pilha equivalente.
- **Lacunas:** gestos, limites, comportamento de resize e foco precisam de teste real; estudo estático e screenshots não confirmam o comportamento completo.
- **Como buscar:** `side panel`, `side pane`, `supporting views`, `Shift+Click`, `resize side panel`, `painel contextual`.

## 15. Dashboard de tipo — Object Type Dashboard

- **PT:** Dashboard do tipo; painel de objetos.
- **EN / aliases:** Object Type Dashboard, Type Dashboard, Dashboard Sections.
- **Definição:** página de visão geral de um tipo de objeto, que lista e organiza objetos daquele tipo e pode conter seções como recentes, sem tags, sem coleção, sem backlinks, coleções e queries.
- **Diferença do vizinho:** dashboard é a página/área de apresentação; query é a regra de seleção que pode ser mostrada nele.
- **Exemplo fictício:** dashboard de Projetos apresenta recentes, coleção “Portfólio” e query “Em andamento”.
- **Fonte oficial:** [Object types](https://docs.capacities.io/reference/content-types), [Glossary](https://docs.capacities.io/reference/glossary).
- **Histórico/protótipo:** protótipo lista tipos com navegação e vistas; parity document descreve dashboards e layouts como parciais.
- **Lacunas:** opções e limites de seções podem depender de plano; distinguir seção de dashboard de uma coleção/query independente.
- **Como buscar:** `object dashboard`, `type dashboard`, `dashboard sections`, `recently opened`, `dashboard do tipo`.

## 16. Backlink — Backlink

- **PT:** Backlink; link de retorno; referência recebida.
- **EN / aliases:** Backlink, Incoming Link, Backlink Context.
- **Definição:** relação inversa que revela quais objetos/blocos apontam para o objeto atual; aparece com contexto e pode ser explorada como superfície de navegação.
- **Diferença do vizinho:** link/outgoing link parte do objeto atual; backlink chega ao objeto atual. Menção não vinculada é texto coincidente, não uma relação explícita.
- **Exemplo fictício:** abrir “Lia” mostra “Projeto Atlas” na lista de backlinks porque o projeto referencia Lia como colaboradora.
- **Fonte oficial:** [Backlinks](https://docs.capacities.io/reference/backlinks), [Graph view](https://docs.capacities.io/reference/graph-view).
- **Histórico/protótipo:** auditoria classifica backlinks como básicos/parciais e exige que edição de vínculo reflita consistentemente em busca, grafo e backlinks.
- **Lacunas:** backlinks de datas e menções não vinculadas têm regras próprias; não presumir que todo texto repetido gere backlink.
- **Como buscar:** `backlinks`, `incoming links`, `backlink context`, `unlinked mentions`, `referências recebidas`.

## 17. Ciclo de navegação — Navigation Lifecycle

- **PT:** Ciclo de navegação; fluxo de abertura e retorno.
- **EN / aliases:** Navigation, Navigation History, Back/Forward, Preview, Full-page, Side Panel.
- **Definição:** conjunto de transições entre abrir objeto em página principal, preview, painel secundário ou nova aba; inclui histórico, retorno, avanço, foco e restauração do estado da vista.
- **Diferença do vizinho:** não é um componente visual isolado; é o comportamento temporal que coordena tabs, preview, sidebar e painel lateral.
- **Exemplo fictício:** abrir uma busca, abrir um resultado em preview, fechá-lo e continuar na busca com filtro e scroll preservados; abrir outro resultado em side panel sem abandonar a página.
- **Fonte oficial:** [Navigation](https://docs.capacities.io/reference/navigation).
- **Histórico/protótipo:** estudo estático 1.74.3 aponta módulos de SpaceLayout, navegação e painéis; protótipo implementa histórico por aba e resize, mas não comprova paridade com runtime.
- **Lacunas:** a evidência estática lista sinais de implementação, não comprova estados de foco, interrupção, restauração ou acessibilidade.
- **Como buscar:** `navigation lifecycle`, `back forward history`, `open behavior`, `preview modal`, `tab restore`, `fluxo de navegação`.

---

## 18. Mapa rápido: qual conceito usar?

| Necessidade | Conceito |
|---|---|
| Separar universos de conteúdo | Space |
| Definir que estrutura um conteúdo terá | Object Type |
| Criar um item concreto | Object |
| Guardar informação estruturada | Property |
| Relacionar dois objetos com significado | Link / Object Select |
| Classificar dentro de um tipo | Label |
| Conectar temas entre tipos | Tag |
| Montar lista manual de itens de um tipo | Collection |
| Criar lista automática baseada em regras | Query |
| Escrever e organizar conteúdo | Blocks |
| Referenciar uma parte específica de uma nota | Block Reference |
| Ver quem aponta para um objeto | Backlinks |
| Navegar entre tipos e destinos | Sidebar |
| Manter vários contextos de trabalho | Tabs |
| Consultar conteúdo sem sair da página principal | Side Panel |
| Organizar a visão geral de um tipo | Object Type Dashboard |

## 19. Como pesquisar e indexar no Exams Archive

Use aliases em português e inglês, nomes exatos de documentação, nomes de arquivos e termos de evidência. Pesquise em camadas:

1. **Conceito:** `"side panel"`, `"painel lateral"`, `"block reference"`, `"referência de bloco"`.
2. **Comportamento:** `"Shift+Click"`, `"tab history"`, `"two-way linking"`, `"backlink context"`.
3. **Implementação histórica:** `SpaceLayout`, `PanelChrome`, `ObjectStudioModal`, `AddPropertyMenu`, `QueryEditor`, `BlockList`, `CalendarView`.
4. **Artefato/proveniência:** nome de arquivo, caminho, repositório, branch/ref, commit SHA e blob SHA.
5. **Contraprova:** buscar termos de ausência/lacuna: `partial`, `not implemented`, `runtime unverified`, `prototype`, `parity`, `gap`.

### Aliases canônicos para indexação

```yaml
capacities:
  space: [espaço, space, workspace, space-switcher]
  object_type: [tipo de objeto, object type, content type, custom object type, basic object type]
  object: [objeto, object, object instance, note]
  property: [propriedade, property, field, default property, normal property]
  relation: [relação, vínculo, link, relation, object select, two-way linking]
  tag: [tag, etiqueta, hashtag, topic tag, tag page]
  label: [label, rótulo, label property, single select, multi select]
  collection: [coleção, collection, manual collection, curated list]
  query: [consulta, query, saved query, smart view, dynamic view, variable query]
  block: [bloco, block, content block, object block, nested block]
  block_reference: [referência de bloco, block reference, block-based linking, block embed, transclusion]
  sidebar: [sidebar, barra lateral, left sidebar, navigation sidebar]
  tab: [aba, tab, main tab, side panel tab, tab history]
  side_panel: [painel secundário, painel lateral, side panel, side pane, supporting pane]
  dashboard: [dashboard, object type dashboard, type dashboard]
  backlink: [backlink, incoming link, referência recebida]
  navigation: [navegação, navigation, navigation history, back forward, preview]
```

### Metadados obrigatórios para novos registros

- `product`: Capacities.
- `concept_id`: identificador estável em snake_case.
- `aliases_pt` e `aliases_en`: termos de busca, incluindo sinônimos e variações.
- `source_kind`: `official_docs`, `installed_build_static`, `prototype`, `archive_history` ou `inference`.
- `source_url`: URL pública ou URI autorizada do artefato.
- `repository`, `path`, `ref`, `commit_sha`, `blob_sha`: quando houver fonte Git.
- `product_version`, `platform`, `build`, `capture_date`: quando aplicável.
- `evidence_level`: `documented`, `static_signal`, `runtime_observed`, `prototype_only` ou `unverified`.
- `limitations`: o que a evidência não prova.
- `related_concepts`: IDs de conceitos vizinhos.

Não misturar evidência estática com runtime observado. Não converter nome de módulo em comportamento confirmado. Preservar proveniência e versões.

---

## 20. Fontes consultadas e proveniência

### Documentação oficial atual

- [Glossary](https://docs.capacities.io/reference/glossary)
- [Organizational structures](https://docs.capacities.io/reference/organizational-structures)
- [Spaces](https://docs.capacities.io/reference/spaces)
- [Object types](https://docs.capacities.io/reference/content-types)
- [Object type reference](https://docs.capacities.io/reference/object-types)
- [Properties](https://docs.capacities.io/reference/properties)
- [Object Properties](https://docs.capacities.io/reference/object-properties)
- [Tags](https://docs.capacities.io/reference/tags)
- [Tags, labels, and collections](https://docs.capacities.io/tutorials/tags-vs-collections)
- [Collections](https://docs.capacities.io/reference/collections)
- [Queries](https://docs.capacities.io/reference/queries)
- [Blocks](https://docs.capacities.io/reference/blocks)
- [Block-based linking](https://docs.capacities.io/reference/block-based-linking)
- [Backlinks](https://docs.capacities.io/reference/backlinks)
- [Graph view](https://docs.capacities.io/reference/graph-view)
- [Views](https://docs.capacities.io/reference/views)
- [Navigation](https://docs.capacities.io/reference/navigation)
- [FAQ: structure without folders](https://docs.capacities.io/faq/editing/structure-without-folders)

### Estudo histórico versionado

- Documento: [Capacities Desktop 1.74.3 — installed-build research (2026-12-08)](https://github.com/ianmaciel7/exams-app-archive/blob/main/docs/references/ui-ux-research-sources/capacities-desktop-1.74.3-study-2026-12-08.md)
- Repositório: `ianmaciel7/exams-app-archive`
- Ref: `main`
- Commit/blob da versão do documento lida nesta curadoria: blob SHA `9818e7b1839732b9572db189d8a4fcca39dd0065`.
- Build estudada: Windows 1.74.3 / 34355; SHA-256 do pacote ASAR `5fbf1d0ab509263500b961a45093382c9f2c30ebb5b5f349a6080c0a7a558388`.
- Natureza: inspeção estática lexical/estrutural; não é auditoria semântica completa, teste de runtime ou reconstrução de fonte.

### Protótipo histórico

- [Capacities — Interactive Recreation](https://open-artifacts.ianmaciel76.workers.dev/a/art_0mxi2hbxf814646763028d830)
- Arquivos lidos: `CAPACITIES-FIDELITY-AUDIT.md`, `CAPACITIES-PARITY.md`, `navigation-evidence.md`, `db/workspace/state.json`.
- Evidência: protótipo com dados fictícios e implementação parcial. Hashes dos arquivos foram retornados pelo Open Artifacts MCP durante a leitura; não são commits Git.

### Exams Archive — busca e leitura efetivamente testadas

- Pesquisa FTS `Capacities` retornou registros de histórico em `exams-app`, incluindo o caminho `docs/Documentos/02-referencias/inventario-recuperadas.md`.
- A leitura subsequente via `archive_read` recuperou bytes/texto do blob no commit `2dd0922f7094f8c7f305fbb733bfa4dd7cc518f7`; SHA-256 do conteúdo retornado: `2fd0323e05ad21d8de98e9e0a27178642c80b9072617804307f84aa1bb707d0b`.
- Esse registro é inventário de imagens recuperadas, não o estudo Capacities 1.74.3. A busca provou busca lexical + leitura de um blob histórico, mas não provou que o índice tenha cobertura integral ou que o repositório `exams-app-archive` esteja totalmente indexado.
- A primeira chamada de estatísticas do Archive expirou por timeout; a busca/leitura subsequente funcionou.

## Limites desta curadoria

1. A documentação oficial é a referência conceitual principal, mas pode mudar com o tempo.
2. O estudo 1.74.3 é evidência de build/versão específica e explicitamente estática.
3. O protótipo é fonte de decisões e experimentos do usuário, não especificação normativa do Capacities.
4. Não foram acessados computador, perfis, workspace privado do Capacities ou credenciais.
5. Não foram alterados código, produto, histórico, infraestrutura, permissões ou configurações.
6. Este documento não declara que o MCP Archive indexou o novo arquivo do GitHub. A escrita em GitHub e a indexação do Archive são operações distintas.
