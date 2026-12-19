# Medidas do cabeçalho de objeto e da navegação: Capacities × Notion

Data: 2026-12-19. Referência de pesquisa para Exams App, não requisito aprovado. Não foram abertas sessões pessoais, nem armazenados ou publicados pixels de terceiros. Os links preservam a proveniência.

- **Medido, CSS:** caixa/estilo computado no Chromium no viewport 1363 × 936 CSS px, DPR 1, página pública sem autenticação.
- **Medido, imagem:** bounding box de pixels do arquivo original. O zoom/DPR e o redimensionamento editorial não estão estabelecidos. Não converter para CSS px nem usar a área pintada como hitbox.
- **Documentado:** comportamento, não dimensões. **Inferido:** não há número de implementação suficiente; sugestões para o Exams App não são medições desses produtos.

## Capacities

**Fonte principal:** [documentação User interface](https://docs.capacities.io/reference/user-interface), [PNG original 3020 × 2058](https://docs.capacities.io/_ipx/_/reference/media/user-interface/overview.png). Espécime padrão Page, com título 'Core Concepts of TypeScript', sem emoji personalizado. A imagem exibe o ícone de tipo dentro do chip Page, não um ícone grande independente. [Pages](https://docs.capacities.io/reference/basic-types/pages) e [Properties](https://docs.capacities.io/reference/properties#icon) confirmam o campo Icon e o seletor de ícones/emojis, mas não sua geometria. O build da captura pública não é identificado.

| Elemento | Medição ou lacuna |
|---|---|
| Chip acima do título | **Imagem:** corpo azul 178 × 50 px; glifo 20 × 24 px de tinta. Hitbox de edição e dimensões de um ícone/emoji personalizado não verificadas. |
| Título | **Imagem:** 845 × 59 px de tinta neste texto. Fonte efetiva, tamanho CSS, peso, entrelinha e tracking não verificáveis no PNG. O CSS histórico do build 34355 declara famílias Inter/Inter var, mas não amarra o H1 da Page a uma delas. |
| Espaçamentos | **Imagem:** 37 px da borda pintada do chip até a tinta do título; 43 px da tinta do título até a primeira tinta da linha Tags. Não são propriedades CSS de gap. |
| Sidebar, Images | **Imagem:** tile 36 × 36 px; glifo de tinta 24 × 20 px; altura pintada da amostra textual 27 px. Font-size CSS não confirmado. |
| Aba de documento, Core Concepts | **Imagem:** tile 36 × 36 px; glifo de tinta 20 × 24 px; altura pintada do texto 28 px. Font-size CSS não confirmado. |

Coordenadas [esquerda, topo, direita, base) para reprodução: chip [742,438,920,488], glifo [761,450,781,474], título [745,525,1590,584], Tags [760,627,859,655], tile sidebar [90,823,126,859], glifo sidebar [96,831,120,851], texto sidebar [140,830,232,857], tile aba [792,203,828,239], glifo aba [800,209,820,233], texto aba [841,209,1222,237]. Limiar: tinta principal max(R,G,B)<142; máscaras das cores dos tiles/glifos específicas da região. O gap subtrai os limites semiabertos, não os centros.

**Variação de layout:** a foto padrão mostra Tags abaixo; a [FAQ](https://docs.capacities.io/faq/editing/properties-on-object-page) documenta propriedades na área do cabeçalho acima do título quando habilitadas, ou não exibidas na página quando desabilitadas. Os [layouts de tipos personalizados](https://docs.capacities.io/reference/page-layouts) também permitem posicionar propriedades à esquerda. Não inferir um único gap vertical para todos os objetos. [O zoom de Appearance](https://docs.capacities.io/faq/general/global-font-size) impede inferir equivalência CSS sem calibrar a imagem.

**Archive consultado:** [estudo Windows 1.74.3, build 34355](capacities-desktop-1.74.3-study-2026-12-08.md), 1 imagem Calendar 1936 × 1048 não redistribuída, referências históricas de sidebar/tabs de documento. A leitura suplementar histórica de `dist34355.css` (SHA prefixo `a00b519bb5af`, offsets 9819–10241) registra escala de tipografia, não vínculos H1/Sidebar/Tab; não usar os tokens gerais como prova de uso.

## Notion

**Fontes públicas medidas:** [guia Projects, Tasks & Sprints](https://notion.notion.site/Getting-started-with-Projects-Tasks-Sprints-b9bc1775be334046a46c38149362a978), [página de database Marketing campaign](https://notion.notion.site/Marketing-campaign-bd2c21a63963425cb8d8edc9cb1cb0b1?pvs=25) e [database Projects & Tasks](https://notion.notion.site/Projects-Tasks-1ea72db0bc4f4c519e67ffed245560b2). [Help: estilo da página](https://www.notion.com/help/customize-and-style-your-content) documenta a troca de ícone pelo editor, não sua hitbox.

| Elemento | Medição ou lacuna |
|---|---|
| Ícone/emoji do cabeçalho | **CSS:** 78 × 78 px para elemento e wrappers em ambos os exemplos. **Imagem, aproximado:** círculo azul pintado ~58 × 58 px; emoji 📬 ~73 × 73 px. Sem login o wrapper não é um controle de edição, logo a área clicável de editor não foi medida. |
| H1 | **CSS:** 40 px, 700, 48 px de entrelinha, letter-spacing normal. Pilha inicia em ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI Variable Display, Segoe UI, Helvetica; é a pilha declarada, não identificação da fonte rasterizada em todos os SOs. Padding inline 8 px. |
| Ícone → título | **CSS:** 12 px em ambos. Guia: fundo da caixa y=218, H1 y=230. Campanha: y=278 e y=290. |
| Título → propriedades | **CSS:** 8 px no guia (fim de H1 y=326, primeira linha y=334); 10 px até primeira propriedade fixada Owner na campanha (y=338→348). Não confundir com o grupo geral posterior. |
| Sidebar de workspace | Não aparece nas páginas públicas. Em [PNG público da ajuda](https://images.ctfassets.net/spoqsaf9291f/7uyAupp0Q6w9tivfcSme0y/fdac27a956edbd1fd5ff22049eff0450/Group_62__1_.png), 3840 × 2394, layout mostrado sem versão: **imagem** glifo Home 64 × 63 px [72,481,136,544], altura pintada do rótulo 40 px [184,493,334,533]. Zoom/DPR e CSS do workspace atual não verificados. |
| Abas de database | **CSS:** ícone SVG 20 × 20 px; fonte 14 px, 500, entrelinha 16,8 px, tracking normal; gap 6 px; linha 32 px de altura. Verificadas Timeline, Board e Dashboard. |
| Abas da janela desktop | Não equivalem às abas do database. A [ajuda de abas desktop](https://www.notion.com/help/new-tabs-in-the-notion-desktop-app) confirma a superfície distinta, sem medidas de estilo verificadas. |

## Sugestão para Exams App, não medida de produto

Não copie dimensões de JPEG/PNG para tokens CSS. Use o cabeçalho Notion como referência de escala (H1 40/48, peso 700, intervalo 12) onde houver ícone destacado; se optar pelo padrão Capacities, preserve a distinção entre ícone do tipo no chip e ícone próprio do objeto. Para fechar as lacunas do desktop, é preciso medir os controles em um espaço fictício e registrar versão, zoom, DPR, caixas reais e estilo computado. Nenhuma alteração no Exams App foi feita.
