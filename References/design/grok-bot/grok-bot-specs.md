# Grok / Grok Bot — especificações de referência

## Método e fronteiras
19/12/2026, Chromium em sessão anônima, 1363 × 936 CSS px, DPR 1. Grok Web acessado em https://grok.com/; temas trocados pelo menu Settings. Estilos computados, dimensões e estados verificados no navegador. A [demonstração do Bot](https://grok.com/news/designing-grok-bot#what-are-they-doing) é uma evidência oficial distinta da interface instalada. Nas tabelas, **medido** identifica observação direta; **documentado** é afirmação da fonte oficial; **inferido** é recomendação para avaliação no Exams App, não uma especificação do Grok. Campos sem fonte ficam sem valor. Não foram usadas contas, cookies pessoais, bundles privados ou conversas.

## Cores
Comparar os dois temas no [JSON](design-system/tokens.json). Valores LAB foram convertidos de D50 para sRGB/D65, arredondados para 8 bits; o valor original está preservado. HEX com oito dígitos guarda alfa, sem composição com a superfície. As fontes, cores e geometria observadas na home não valem automaticamente para diálogos, barras laterais ou widgets do Bot. No Bot, o destaque roxo do ícone ativo é documentado, mas seu HEX não foi medido no app. Sucesso/erro/risco globais continuam sem confirmação.

## Movimento
| Disparo / superfície | Evidência | Medição ou descrição |
|---|---|---|
| Hover/foco de links Sign in e Sign up — Grok Web | Medido no estilo computado; foco de teclado em Sign in também observado | background-color, color, opacity; 120 ms; cubic-bezier(0.2, 0, 0, 1). Foco real: linha sólida de 1 px. Cor final do hover não estabelecida. |
| Abrir Settings — Grok Web | Medido | Opacidade e transformação; 120 ms; cubic-bezier(0, 0, 0, 1); sem atraso. Uma amostra transitória mostrou 230,4 px contra 240 px em repouso (0,96× nessa amostra; não prova o ponto inicial). Origem computada: 240 px, −6 px neste viewport. Escape fechou o menu. |
| Ações de privacidade — Grok Web | Medido no estilo computado | Transição de cor 150 ms, cubic-bezier(0.4, 0, 0.2, 1). Não mede a entrada do aviso inteiro. |
| Trocar estado do avatar — demo pública | Medido: seis seleções, SVG 128 × 128, amostras pontuais | Idle: corpo 115 × 114 e olhos claros; Working: 115 × 114 com olhos mais acima/direita na amostra; Waiting: 117 × 116 e olhos mais baixos; Blocked: duas geometrias visíveis compatíveis com exclamação; Thinking: múltiplas formas, incluindo pontos transitórios; Done: corpo de ~99 px naquela amostra, com olhos claros. Não são limites de escala, duração ou parâmetros de mola. |
| Hover no avatar do produto | Documentado | Mostra a ação atual; o movimento do avatar comunica presença antes da descrição. |
| Computador ativo / abrir / assumir | Documentado | Ícone roxo quando ativo; botão abre painel lateral fixado; modo de controle pode ocupar tela inteira. Não há duração, curva, rigidez, amortecimento ou overshoot publicados nas referências consultadas. |
| Notch, canto e cursor seguidor | Documentado como exploração | São vídeos de estudo para macOS, não comportamentos garantidos no Windows. Os 280/340 ms mencionados pelo designer são exemplos, não medições da versão lançada. [Índice de vídeos](video/README.md). |

**Inferido para a Fatia 1:** reservar movimento para mudança de estado e usar a cor de destaque para indicar que existe algo ativo, não para decorar. Separar duração, opacidade e deslocamento; validar teclado e movimento reduzido no próprio Exams App antes de adotar uma referência. Não copiar o avatar para o produto.

## Forma, medidas e layout
Grok Web, medido: coluna de entrada 764 px neste viewport, sem inferir max-width ou breakpoint; caixa 58 px de altura, raio 29 px, borda 1 px, padding 12 px. Campo interno: 654 × 24 px. Botões de cabeçalho: 36 px de altura, pílula de 999 px, padding horizontal de 12 px e gap de 6 px nos links. Anexos/Enviar: 32 × 32, ícones SVG de 20 px; Settings 36 × 36, SVG de 22 px. Sugestão visível: altura 48 px, raio 10 px, gap 8 px. Menu Settings: 240 × 114 px quando estabilizado, raio 20 px. Aviso de cookies: 528 × 157,5 px, raio 16 px, padding 14 × 16 px. Família e espessura de traço de ícones não foram atribuídas.

Na demo do Bot: painel do ciclo de vida 816 × 382 px, raio 16 px, não é token do aplicativo. A página oficial também ilustra lista de Bots, item selecionado e rotinas; não use os valores da home do Grok como substitutos para o app autenticado.

## Tipografia
Medido no Grok Web: corpo e editor X-VF (com fallback para sistema), 15 px, peso 425, entrelinha de 24 px; título usa X-VF Display, 28 px, peso 525, entrelinha computada `normal` e caixa observada de 34 px; links de cabeçalho 15 px, 525, 22 px; ações do aviso 14 px, 500, 21 px. Fonte do roster do Bot não verificada no app. Os nomes das famílias são referências; nenhum arquivo de fonte ou CSS proprietário é distribuído.

## Aplicativo e mídia
[Grok Web](https://grok.com/product/download) tem distribuições web/iOS/Android; [Grok Bot](https://grok.com/bot/download) é um produto distinto, com instalador Windows. Seus [temas](https://docs.grok.com/grok-bot/settings-and-notifications) incluem sistema, claro e escuro; há opção de destaque com a cor do Bot ou preto em contextos documentados. O pacote instalado não foi analisado: a [política de uso](https://spacexsi.com/legal/acceptable-use-policy), incorporada pelos [termos do Bot](https://spacexsi.com/legal/grok-bot-terms), restringe engenharia reversa para obter código. Não foi criado um leitor estático. As [diretrizes de marca](https://spacexsi.com/legal/brand-guidelines) não foram tratadas como licença para republicar a biblioteca, vídeos ou fontes.
