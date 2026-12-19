# Exams App — Design System Benchmark 2026

**Data de referência:** 19/12/2026  
**Revisão:** segunda rodada, consolidação independente  
**Escopo:** workspace de questões, navegação, componentes, foundations, visualização de desempenho, acessibilidade e motion.

## Critérios de evidência

- **Medição estática:** valor extraído de build, CSS, imagem ou recurso identificado por versão e hash.
- **Medição visual:** valor observado em imagem oficial, sem necessariamente representar CSS computado.
- **Documentação oficial:** comportamento ou orientação publicado pelo fabricante.
- **Não confirmado:** hipótese sem evidência suficiente.
- **Recomendação:** decisão proposta para o Exams App.

As medições do Grok e Capacities descritas neste documento foram fornecidas pelo orquestrador. Não foram reextraídas neste chat. São preservados versão, hash, escopo e limitações para que possam ser reproduzidas separadamente.

## 1. Hover previews: Capacities, Notion, Linear, Obsidian e Arc

| Produto | Gatilho | Delay / largura | Conteúdo | Ação |
|---|---|---|---|---|
| Capacities 1.74.3 | Hover sobre abas; hover sobre propriedades multi-select | Delay e largura não confirmados | Preview de objeto nas abas e pequeno card de preview em propriedades multi-select, conforme Release 66; cards universais de propriedades não comprovados | Consultar o objeto sem abri-lo pela aba; inspecionar o item multi-select |
| Notion | Hover sobre link mention | Não publicado | Ícone, fonte, título e, quando suportado, conteúdo vinculado | Abrir o link |
| Linear | Space sobre item em visualização compatível | Não publicado | Peek de issue ou projeto | Peek temporário ou alternado |
| Obsidian | Hover sobre link interno, conforme configuração | Não publicado | Prévia da nota | Navegar para a nota |
| Arc | Clique em aba fixada ou favorita | Não é hover; largura não confirmada | Conteúdo da página em Peek | Visualização temporária |

Fontes oficiais:
- [Capacities — Navigation](https://docs.capacities.io/reference/navigation)
- [Capacities — Release 66](https://capacities.io/whats-new/release-66)
- [Notion — Links and backlinks](https://www.notion.com/help/create-links-and-backlinks)
- [Linear — Custom views / Peek preview](https://linear.app/docs/custom-views)
- [Obsidian — Page preview](https://obsidian.md/help/plugins/page-preview)
- [Arc — Help Center](https://resources.arc.net/hc/en-us)

Linear oferece a referência mais clara para inspeção rápida de itens. Capacities documenta preview de objetos ao passar o cursor sobre abas e pequeno card de preview ao passar o cursor sobre propriedades multi-select no Release 66. Isso não comprova cards universais para todas as propriedades. Notion diferencia link, mention e preview. Arc Peek é uma interação por clique, não um hover card convencional.

**Recomendação para o Exams App:** preview inicial de 250 ms como hipótese de teste, largura de 320–360 px, conteúdo compacto e ação explícita de abertura. Esses números são parâmetros propostos, não medidas dos produtos.

O preview deve ter dois níveis: tooltip para informação curta e object preview para objetos com propriedades. Deve ser acessível por teclado e ter alternativa por clique em dispositivos touch.

## 2. Navegação e catálogo de foundations

| Sistema | Organização relevante | Aplicação |
|---|---|---|
| Linear | Design, temas, tokens e padrões de interface | Consistência entre workspace e componentes |
| Geist | Foundations, cores e tipografia | Escalas tipográficas e hierarquia |
| Radix Themes | Theme, color, typography, spacing, radius e shadows | Configuração sistemática de tema |
| Polaris | Foundations, componentes e padrões | Estados e comportamento de componentes |
| Primer | Foundations, components, patterns e guidelines | Documentação e exemplos |
| Atlassian | Foundations, tokens, components e patterns | Tokens semânticos e acessibilidade |

Fontes oficiais:
- [Linear — Styling Linear for the future with StyleX](https://linear.app/now/styling-linear-for-the-future-stylex)
- [Vercel Geist](https://vercel.com/geist)
- [Radix Themes](https://www.radix-ui.com/themes/docs/overview/introduction)
- [Shopify Polaris](https://polaris.shopify.com/)
- [GitHub Primer](https://primer.style/)
- [Atlassian Design System](https://atlassian.design/foundations/)

**Arquitetura recomendada para o Exams App:**

1. Foundations: color, typography, spacing, radius, elevation, motion e iconography.
2. Components: actions, inputs, navigation, overlays, feedback e data display.
3. Patterns: workspace, question flow, object preview, search e dashboard.
4. Guidelines: acessibilidade, responsividade, teclado e conteúdo.
5. Playground: variantes, estados, temas e configurações.

Não misturar foundations com componentes. Um token de cor é uma foundation; um Badge é um componente que consome tokens.

## 3. Border radius: Grok, Capacities, Claude e Linear

| Produto | Evidência | Resultado |
|---|---|---|
| Grok Bot Windows 1.13.1 | Build estático identificado | Radius desktop não confirmado |
| Grok Bot website | Referência visual externa | 28 px não representa o desktop |
| Capacities 1.74.3 | CSS do build 34355 | Base 0,5 rem (8 px); small 0,3 rem (4,8 px) |
| Claude | Evidência insuficiente | HEX e radius não confirmados |
| Linear | Imagem oficial | Não permite inferir radius CSS |

**Capacities — evidência estática fornecida:**
- Build: 1.74.3, build 34355.
- Arquivo: dist/dist34355.css.
- SHA-256: a00b519bb5afba5bed0b9851ec13093dab669f6d44f6b974ab4e182a5f6d2b80.
- GenericCard e LinkSmallCard usam o radius base e borda.
- Não atribuir automaticamente sombras gerais a esses cartões ou à seção Properties.

Radix documenta seis níveis de radius e configuração global por tema: [Radix Radius](https://www.radix-ui.com/themes/docs/theme/radius).

**Recomendação:** escala semântica de 4, 6, 8, 12, 16 e 20 px, com controles menores e containers maiores. Não replicar os 28 px do site do Grok como medida de desktop.

## 4. Alturas 36/40/44 e alvos de toque

Medições visuais/CSS fornecidas para Grok web:

| Referência | Altura |
|---|---:|
| Botões do header | 36 px |
| Attach/send do composer | 32 px |
| Sugestões | 48 px |

Esses valores são do Grok web e não devem ser atribuídos automaticamente ao aplicativo Windows.

WCAG 2.2: alvo mínimo AA de 24 × 24 CSS px, sujeito às exceções do critério 2.5.8; critério Enhanced 2.5.5: 44 × 44 CSS px.

Fonte: [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/).

**Recomendação para o Exams App:**
- 36 px: toolbar e controles compactos.
- 40 px: controles padrão desktop.
- 44 px: controles touch e ações principais.
- Área efetiva de interação deve ser verificada separadamente da altura visual.
- Não reduzir o alvo clicável só porque o controle visual é compacto.

## 5. Chips e tags: neutros, marcadores e tintados

Evidência disponível:
- Capacities claro: chip neutro #FBFAF9, texto #101014.
- Capacities: tag escura histórica #424074 / #EFF2FE.
- Notion: status pastel acompanhado de ponto indicador.
- Não classificar os demais produtos sem evidência equivalente.

Referências oficiais: [Capacities](https://capacities.io/) e [Notion Help](https://www.notion.com/help/guides).

**Decisão recomendada:**
- Neutro como padrão para metadados, disciplinas, concursos e filtros.
- Tintado para estados semanticamente importantes.
- Marcador, texto ou ícone acompanhando a cor.
- Contraste de texto de pelo menos 4,5:1 para texto normal.
- Não atribuir uma cor saturada permanente a cada disciplina.

O objetivo é preservar densidade informacional sem transformar listas de questões em uma coleção de etiquetas coloridas.

## 6. Gráficos, paletas e daltonismo

Referências oficiais:
- [Duolingo Blog](https://blog.duolingo.com/)
- [Anki Statistics](https://docs.ankiweb.net/manual/stats.html)
- [Notion Charts](https://www.notion.com/help/charts)
- [Linear Docs](https://linear.app/docs)

Não há evidência suficiente para atribuir uma paleta interna completa e universal de analytics aos quatro produtos.

### Paleta categórica Carbon Light

| Cor | HEX |
|---|---|
| Purple | #6929C4 |
| Blue | #1192E8 |
| Teal | #005D5D |
| Magenta | #9F1853 |
| Red | #FA4D56 |
| Dark red | #570408 |
| Green | #198038 |
| Navy | #002D9C |

Na simulação Machado fornecida, teal e magenta aproximaram-se em protanopia e deuteranopia. A razão de luminância original entre essas cores é aproximadamente 1,00; cinco das oito cores ficam abaixo de 3:1 sobre #161616.

Portanto, essa paleta não deve ser aplicada diretamente como oito categorias distinguíveis em gráficos escuros.

### Paletas complementares

- Sequencial azul: #EDF5FF, #A6C8FF, #4589FF, #0043CE, #001D6C.
- Divergente: roxo para valores negativos, neutro no zero e teal para positivos, com sinal explícito.

**Regras obrigatórias:**
1. Rótulos e valores explícitos.
2. Marcadores e separadores.
3. Tooltip com valores exatos.
4. Tabela alternativa aos gráficos.
5. Simulação de protanopia, deuteranopia e tritanopia.
6. Contraste de elementos gráficos avaliado separadamente do contraste textual.

Carbon é uma referência documentada para seis durações e seis curvas de motion, não um padrão universal de cores ou animação.

Fonte: [IBM Carbon Design System](https://carbondesignsystem.com/).

## 7. Dark mode: Grok, Claude e Linear

### Grok Bot Windows 1.13.1 — CSS claro

Evidência estática fornecida:
- app.asar SHA-256: 8dd164e1b25642d45d3d061ff6ceda2596dc46262dad48973b51f26aaa59098a.
- Chrome: #FCFCFC.
- Pane/elevated: #FFFFFF.
- Sidebar: #F5F5F5.
- Borda translúcida: #1C1C1C1F.
- Texto: #1C1C1C.
- Acento textual: #0B6DD3.

### Grok web — dark

Medição CSS fornecida:
- Fundo: #1E1D1D.
- Composer: #191919.
- Borda: #383836.
- Texto: #E6E5E3.

Não tratar os valores do site como tokens comprovados do aplicativo Windows.

### Linear

Imagem oficial, não CSS:
- Sidebar/gutter: #0F1011.
- Cartão selecionado: #1B1C1D.
- Amostra pontual de borda: #202122.
- Tooltip interno: #36373A.

Referência: [Linear — Styling Linear for the future with StyleX](https://linear.app/now/styling-linear-for-the-future-stylex).

### Claude

HEX não confirmado. Não inferir cores a partir de screenshots comprimidos ou de páginas promocionais.

**Recomendação para o Exams App:** tokens semânticos independentes para background, surface, surface-secondary, surface-elevated, border, foreground, muted-foreground, accent, success e destructive. O dark mode deve ser uma escala própria, não uma inversão mecânica do tema claro. Validar contraste e gráficos nos dois temas.

## 8. Motion: Grok, Linear, Raycast e Carbon

### Grok Bot Windows 1.13.1 — módulo Page Title Ask

Medições estáticas fornecidas; escopo restrito ao módulo, não globais:

| Interação | Duração |
|---|---:|
| Press down | 60 ms |
| Press up | 120 ms |
| Micro | 120 ms |
| Popover | 100 ms |
| Entrada | 200 ms |
| Saída | 160 ms |
| Settle | 240 ms |
| Sheet | 500 ms |

Curvas:
- Entrada: cubic-bezier(0.22, 1, 0.36, 1).
- Saída: cubic-bezier(0.4, 0, 1, 1).

### Grok web

- Hover dos starters: 120 ms.
- Curva: cubic-bezier(0.2, 0, 0, 1).

Não generalizar essas curvas para todo o Grok.

### Capacities

- Properties: transição CSS de 300 ms ease-out; não é delay de hover preview.
- Curva: cubic-bezier(0, 0, 0.2, 1).
- Divisores: 1 px.
- Layout varia conforme a largura disponível.

### Linear e Raycast

Não há, nesta evidência, tabela comparável de durações e curvas globais. Não atribuir os números do Grok ou Carbon a esses produtos.

### Carbon

A documentação oficial oferece seis durações e seis curvas. É uma escala de referência, não um padrão universal.

Fonte: [Carbon Motion](https://carbondesignsystem.com/guidelines/motion/overview/).

**Recomendação:** definir tokens semânticos de duração e curva, com escopo explícito por interação. Não criar um único tempo global. Validar:
- hover e press;
- popover e menu;
- dialog e sheet;
- sidebar e resize;
- seleção múltipla;
- feedback de erro;
- reduced motion.

Com reduced motion, remover deslocamentos e escalas não essenciais, preservar mudanças de estado e evitar animações contínuas. Não depender da animação para transmitir informação.

## 9. Empty, error, loading, offline e saving

Documentação oficial relevante:
- [Capacities — Sync](https://docs.capacities.io/misc/sync)
- [Notion — Use pages offline](https://www.notion.com/help/use-pages-offline)
- [Obsidian — Sync messages](https://obsidian.md/help/sync/messages)
- [Atlassian Design System](https://atlassian.design/components/)
- [Primer](https://primer.style/)

| Estado | Apresentação | Comportamento esperado |
|---|---|---|
| Empty | Título, explicação e próxima ação | Orientar recuperação |
| Loading | Skeleton contextual | Preservar estrutura |
| Error | Mensagem específica | Retry e recuperação |
| Offline | Indicador de desconexão | Distinguir conteúdo local e remoto |
| Saving | Operação pendente | Não afirmar persistência antes da confirmação |
| Saved | Confirmação discreta | Indicar persistência confirmada |
| Conflict | Aviso de conflito | Preservar dados e permitir resolução |

**Distinção essencial:** indicador offline não prova que os dados foram salvos no servidor. O produto deve distinguir:
1. alteração no estado da interface;
2. persistência local;
3. envio da alteração;
4. confirmação do servidor;
5. sincronização concluída.

Para o fluxo de questões, não mostrar “Salvo” apenas porque a alternativa mudou visualmente. Exibir estado pendente quando a persistência ainda não foi confirmada.

## 10. Previews e estados: Polaris, Primer e Radix

| Sistema | Referência | O que aproveitar |
|---|---|---|
| Polaris | Documentação de componentes e padrões | Estados e comportamento de componentes |
| Primer | Componentes, exemplos e Storybook | Inspeção de variantes e propriedades |
| Radix Themes | Componentes e Theme Playground | Tema, radius, escala e variantes |

Fontes oficiais:
- [Polaris](https://polaris.shopify.com/)
- [Primer](https://primer.style/)
- [Radix Themes — Components](https://www.radix-ui.com/themes/docs/components)
- [Radix Themes — Theme](https://www.radix-ui.com/themes/docs/theme/overview)

Cada componente importante do Exams App deve documentar:
- Default, hover, focus, active e selected.
- Disabled, loading, error e success quando aplicáveis.
- Tema claro e escuro.
- Variantes e tamanhos.
- Conteúdo curto e longo.
- Ícone isolado e texto com ícone.
- Container estreito e largo.
- Navegação por teclado.
- Reduced motion.
- Contraste e comportamento responsivo.

O preview deve permitir alterar tema, tamanho, variante e estado sem sair da página. Documentação de um componente não prova que todas as combinações e casos extremos já foram testados pelo fabricante.

## 11. Ressalvas sobre CSS de build do Capacities

### Evidência estática fornecida

- Produto: Capacities 1.74.3.
- Build: 34355.
- Arquivo: dist/dist34355.css.
- SHA-256: a00b519bb5afba5bed0b9851ec13093dab669f6d44f6b974ab4e182a5f6d2b80.
- Base radius: 0,5 rem.
- Small radius: 0,3 rem.
- GenericCard e LinkSmallCard: radius base e borda.
- Fontes Inter e Inter var embutidas; família computada não aferida.
- Properties: transição CSS de 300 ms ease-out (não é delay de hover preview), divisores de 1 px e layout variável conforme largura.

Referência complementar: [Capacities Properties Style — índice de pesquisa no Exams Archive](https://github.com/ianmaciel7/exams-app-archive/blob/a1bd44286a1fc1bdd34232cf09627f88096d53ae/docs/references/ui-ux-research-sources/capacities-properties-style-2026-12-19/INDEX.md).

### O que CSS permite concluir

| Evidência | Conclusão possível |
|---|---|
| font-family | Família declarada naquele contexto |
| border-radius | Valor declarado em uma regra |
| box-shadow | Sombra declarada |
| custom properties | Variáveis e valores definidos |
| media queries | Condições de aplicação |
| selectors | Elementos e estados potencialmente afetados |

### O que CSS não prova automaticamente

1. Que o valor é usado em todos os componentes.
2. Que a regra não é sobrescrita.
3. Que o valor pertence à versão desktop.
4. Que o valor pertence à versão atual.
5. Que o valor é um token oficial.
6. Que a propriedade aparece no layout final.
7. Que uma classe minificada identifica semanticamente um Card.
8. Que uma regra é intencional e não legado.

### Procedimento correto de auditoria

1. Identificar versão e hash do build.
2. Registrar origem dos arquivos.
3. Identificar regras e variáveis relevantes.
4. Resolver cascata, herança e especificidade.
5. Verificar media queries e temas.
6. Inspecionar aplicação efetiva no DOM.
7. Medir resultado renderizado.
8. Separar observação, inferência e especificação.
9. Registrar evidências reproduzíveis.
10. Não transformar valores internos em tokens oficiais sem validação adicional.

**Conclusão:** CSS de build é evidência de implementação, não documentação normativa. Não foram acessados computador, conta ou sessão do Capacities nesta revisão.

## Síntese de decisões para o Exams App

| Área | Decisão |
|---|---|
| Hover preview | Object Preview contextual; 250 ms como hipótese de teste |
| Foundations | Catálogo separado de components e patterns |
| Radius | Escala semântica; não copiar o Grok marketing |
| Controls | 40 px desktop; 44 px touch; 36 px compacto |
| Chips | Neutros por padrão; tintados semânticos |
| Charts | Paletas categórica, sequencial e divergente com redundância visual |
| Dark mode | Tokens independentes por tema |
| Motion | Tokens por interação; reduced motion |
| Loading | Skeleton contextual |
| Saving | Estados explícitos de persistência e sincronização |
| Component viewer | Variantes, estados, temas e casos extremos |
| CSS inspection | Evidência de implementação separada de especificação |

## Veredito

Adotar Radix como referência de theming e fundamentos técnicos; Geist para organização tipográfica; Primer e Polaris para documentação de componentes e estados; Atlassian e Carbon para tokens, motion e acessibilidade; Linear para interação e analytics; Capacities para o modelo de workspace e propriedades contextuais.

Grok permanece referência visual e de interação, com medições limitadas aos módulos e builds identificados. Não extrapolar seus valores para toda a aplicação.

Claude não recebe valores numéricos sem evidência verificável.

**Status desta pesquisa:** revisão documental concluída. Nenhum código de produto, dado de conta ou artefato de produção foi incluído.
