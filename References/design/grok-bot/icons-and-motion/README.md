# Ícones e movimento — Grok Chat e Grok Bot
Pesquisa em 19/12/2026, só fontes públicas e sessão web anônima. **Grok Chat web, site/demonstração do Bot e app desktop do Bot são superfícies distintas**. Não foram acessados conta, conversa, arquivos instalados ou dados pessoais; texto fictício do compositor não foi enviado e foi apagado.

## 1. Biblioteca, traço e cantos

O [Grok Chat público](https://grok.com/) renderiza **um sprite SVG da interface**: símbolos `icon-{xs,sm,md,lg,xl}-{nome}` com viewBoxes quadrados de **14 / 16 / 20 / 22 / 32 unidades** e geometrias distintas por escala. Foram observados `settings-gear`, `plus`, `arrow-up`, `image`, `pencil` e `code-simple`. Empacotamento próprio não prova autoria ou biblioteca de origem. A seta observada não coincide com a variante padrão de [Lucide](https://lucide.dev/contribute/icons/design-principles) nem com a regular de [Phosphor](https://github.com/phosphor-icons/core/blob/main/assets/regular/arrow-up.svg); não extrapolar essa comparação para todo o app. **Origem do pacote inteiro não confirmada**; tampouco foi identificada biblioteca do app Grok Bot.

| Controle web | Medido | Tratamento do glifo |
|---|---|---|
| Settings | SVG 22 × 22 px, botão 36 × 36 px, raio CSS 999 px | Engrenagem preenchida em `currentColor`; não faz sentido atribuir espessura genérica do traço |
| Add / Send | SVG 20 × 20 px, botão 32 × 32 px, raio 999 px | Contorno preenchido com filete complementar de 0,28 (plus) e 0,31 (arrow-up) unidades no símbolo md, cap/join arredondados. Isso não é a espessura óptica do glifo |
| Light / Dark / System | SVG 16 × 16 px em viewBox 24; cada opção ~68,7 × 32 px, raio 12 px | Três formas estáticas preenchidas, não um SVG que vira de sol em lua |
| Sugestões do início | SVG de 18 × 18 px, raio do controle 10 px | Glifos estáticos distintos; a animação medida abaixo pertence ao botão |
| Avatar na [demo do Bot](https://grok.com/news/designing-grok-bot#what-are-they-doing) | SVG 128 × 128 CSS px, viewBox `-15 -15 259 259` | Ilustração preenchida e expressiva; não é um ícone funcional de traço nem fixa o tamanho no desktop |

Viewport 1363 × 936 CSS px, DPR 1. Raio listado é da área clicável, não raio geométrico de cada canto do glifo. Underlying `<use>` aponta para símbolo no mesmo documento; não há URL de arquivo por glifo.

## 2. O que anima, com gatilho, tempo e curva

| Alvo | Gatilho e efeito | Tempo/curva | Evidência |
|---|---|---|---|
| Grok Chat: tema | Clique numa das três opções. Muda tema e seleção; sol/lua/sistema continuam glifos separados. | **0 ms CSS** e sem animação nos radiobuttons/SVG medidos; não é medição do tempo de renderização da página. | [GIF A/B](grok-web-theme-ab.gif) de duas capturas, sem gravação da transição. |
| Grok Chat: Enviar | Campo vazio → texto fictício: fundo neutro passa a azul e seta a branca; mesmo `#icon-md-arrow-up`. | **0 ms CSS**, `animation-name: none` no botão e no SVG amostrados. O clique de envio, estado de resposta e eventual stop não foram testados. | [GIF A/B](grok-web-send-ab.gif) sem enviar mensagem. |
| Grok Chat: sugestões | Hover do botão de sugestão. Transição declarada no botão, não desenho do glifo. | **120 ms**, `cubic-bezier(.2,0,0,1)` no controle. | CSS computado no [Grok web](https://grok.com/). |
| Grok Chat: novo chat | Fora da tela pública auditada. | Não medido; sem evidência de morph, rotação ou quique. | Não substituído por uma captura de outro app. |
| Grok Chat: sidebar, sino e compartilhar | Clique no divisor expande sidebar compacta, segundo notas oficiais. As notas também registram a **remoção** da cascata de linhas e das animações do sino/compartilhar ao carregar páginas. Compartilhar pode usar ícone de link ou seta segundo ação; não prova morph. | Sem valor verificado para abrir/recolher ou na interação atual de cada ícone. | [Changelog do Grok](https://grok.com/product/grok/changelog). |
| Grok Bot: personagem | Demo por clique de estado: Idle, Working, Waiting, Blocked, Thinking e Done. Observados mudanças de silhueta/escala e de posição dos olhos, além de formas transitórias; ocioso não significa imóvel. No produto, hover revela a ação atual; não significa que hover inicia toda a animação. | Sem duração/curva confirmada do personagem; SVG raiz tem `0s` de CSS, o que não exclui movimento via código filho. | [Demo e estudo oficiais](https://grok.com/news/designing-grok-bot#what-are-they-doing). |
| Grok Bot: rótulo da demo de estados | Hover em aba inativa: opacidade-base 0,45 → 0,80 pela regra pública. | **300 ms**, `cubic-bezier(0.23,1,0.32,1)` só no texto. | CSS computado e classe da própria demo pública. |
| Grok Bot: avatar personalizado desktop | Notas oficiais citam animação durante trabalho, pensamento e escuta, para Desktop 1.3.0+. | Não medido no produto, não atribuir as curvas da demo. | [Changelog do Grok Bot](https://grok.com/product/bot/changelog). |
| Grok Bot: Enviar | Guia mostra instantâneos do botão com acento padrão e acento do Bot após seleção em Appearance. | Só mudança de cor verificada; envio real e easing não medidos. | [Guia oficial](https://learn.grok.com/learn/article/getting-started-with-grok-bot-in-5-steps). |

Não houve confirmação de animação por desenho progressivo do traço nos glifos funcionais auditados. Tampouco um parâmetro de mola ou curva CSS do personagem pode ser recuperado com confiança de quadros de marketing (edição, escala, quadros discretos e múltiplos movimentos sobrepostos).

## 3. GIFs, vídeos e medições reproduzíveis

- [Meet the Team — GIF original oficial](https://media.x.ai/v1/website/grok-bot-guides-designing-grok-bot-with-grok-bot-meet-the-team-b9959c98.gif): **960 × 540 px, 83 quadros, 5.190 ms por loop**, repetição infinita. Foram somados os atrasos reais do arquivo: **62 × 60 ms + 21 × 70 ms**. Veja a [tabela quadro a quadro](grok-bot-team-frame-times.csv) e o [recorte comparativo](grok-bot-team-frames.jpg). Em quadros amostrados, olhos se deslocam/orientam, silhuetas variam e adornos surgem/desaparecem. São posições no GIF, não duração de cada gesto ou curva do app. SHA-256 do GIF analisado: `e1295de1c6e9fd56227eaae6fa460750e7aae09400da9c1a8110b6fb37e7cafe`.
- [Corner Peek (MP4)](https://media.x.ai/v1/website/grok-bot-guides-designing-grok-bot-with-grok-bot-corner-peek-e2e844ce.mp4) e [Cursor Buddy (MP4)](https://media.x.ai/v1/website/grok-bot-guides-designing-grok-bot-with-grok-bot-cursor-buddy-96bdc164.mp4): publicados no [guia de experimentos](https://grok.com/guides/bot/designing-grok-bot-with-grok-bot). São **protótipos**, não sidebar do Grok Chat. Metadados desses MP4 não medidos nesta rodada.
- [Filme de apresentação](https://grok.com/news/introducing-grok-bot): referência editorial de ambiente e personagem, não fonte do tempo de um clique.
- Os GIFs A/B de tema e envio alternam dois recortes reais a cada **1.400 ms por quadro**, intervalo **escolhido para comparação** e não existente na interface observada. Os recortes não mostram o campo de texto nem dados de conta. Não encontrei um vídeo público adequado para medir novo chat, envio real ou abertura da sidebar com começo e fim inequívocos.

## 4. SVGs públicos e licença

O sprite inline e o avatar SVG são visíveis nas páginas [Grok Chat](https://grok.com/) e [demo oficial do Bot](https://grok.com/news/designing-grok-bot#what-are-they-doing). Veja [inventário de símbolos](PUBLIC-SVG.json) para localizar as instâncias pelo ID no HTML público. **Não foi localizado um kit oficial e reutilizável dos ícones funcionais ou um download licenciado do avatar.** Visível no HTML não equivale a licença de reutilização. Não redistribuí paths ou sprites proprietários como pacote de produção. A [página oficial de marca atual](https://spacexsi.com/legal/brand-guidelines), para onde a antiga URL de marca redireciona, disponibiliza um ZIP cujo conteúdo observado é **somente quatro SVGs da SpaceX**, não o conjunto Grok. Não serve como substituto.

**Para o Exams App (recomendação, não medição):** use uma biblioteca licenciada consistente, preserve a área clicável independentemente do tamanho do glyph e use cor/estado sem morph onde não há ganho de compreensão. Reserve movimento expressivo do avatar para estados com significado, com opção de movimento reduzido. Não converta os 300 ms da aba ou 5.190 ms do GIF em tokens do app.
