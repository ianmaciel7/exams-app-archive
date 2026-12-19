# Design system observado — site de produto Grok Bot

Medição em Chromium, 19/12/2026, sem login, viewport 1363 × 936 CSS px, DPR 1. A superfície é [grok.com/product/bot](https://grok.com/product/bot), **não** Grok Chat nem o desktop. O site apresentou tema claro. Não há tokens de tema escuro validados para esta página.

## Prioridade: paleta
| Papel | Valor medido | Origem |
|---|---|---|
| Fundo da página | `#F8F8F6` | Body |
| Cabeçalho | `#F8F8F6EB` | Mesmo RGB com alfa 0,92 |
| Texto editorial / ação principal | `#0A0A0A` | H1/H2/H3 e fundo de Download do hero |
| Texto secundário de card | `#0A0A0ABF` | Alfa 0,75; sem compor sobre o fundo |
| Texto da ação primária | `#FDFDFC` | Download |
| Fundo de card de recurso | `#F2F0EE` aprox. sRGB | Convertido de `lab(95.021 0.167727 1.12774)` |
| Cor de borda computada | `#E9E9E7` | Elementos de conteúdo; o card medido não tinha espessura de borda |
| Contorno da CTA secundária | `#0A0A0A1F` | Anel inset de 1 px, alfa 0,12 |

## Componentes, geometria e motion
- Header de 57 px de altura. O hero usa grade de 12 colunas dentro de 1136 px, com gap horizontal de 24 px, neste viewport. No bloco de recursos são duas colunas de 556 px e gap de 24 px; cards com raio e padding de 28 px.
- H1: xVf, 68/69,36 px, peso 525, tracking −0,68 px. H2: 34/39,1 px, peso 525. H3: 24/27,6 px, peso 500. Corpo do cartão: 14,5/21,75 px, peso 400. Corpo global: 16/24 px, peso 400.
- Download / Get a demo: altura 36 px, pílula, padding de 16 px nas laterais, gap 6 px, texto 14/19,6 px e peso 550. Hover/foco: duração CSS de cor 200 ms, curva `cubic-bezier(0.4, 0, 0.2, 1)`; não foi medida a cor estabilizada no hover. Header também declara 200 ms para cor de borda.
- A ilustração animada do hero mostra avatares coloridos e cartões de aprovação em uma janela simulada. Ela não estabelece a paleta, o raio ou o sistema de movimento do aplicativo real. Para o personagem, use a [demo oficial de seis estados](https://grok.com/news/designing-grok-bot#what-are-they-doing).
- Não foi medido: breakpoints exatos, tema escuro do site, z-index global, parâmetros de mola, cores semânticas completas ou identidade da biblioteca de ícones.

**Para o Exams App (inferido):** usar como referência a hierarquia de superfícies. Fundo quase neutro, cartões um pouco mais quentes e ações essenciais em preto. Não adquirir a fonte, nem copiar marca ou código, e não transferir a paleta para o desktop sem validação.

## Acentos dos avatares na documentação oficial
Na [figura do estudo de design](https://grok.com/news/designing-grok-bot#who-is-this), a cor de frente declarada para o personagem rosa é **`#FF309B`** e para o personagem vermelho **`#FF263C`**. A demonstração contém [oito amostras legíveis](bot-avatar.palette.json), não a lista completa da versão instalada. O vermelho do avatar também foi confirmado em pixels da capa da publicação e na imagem de compartilhamento do site do Bot.

Em branco, o contraste calculado é 3.42:1 (rosa) e 3.75:1 (vermelho vivo). Para o Exams App, use como acentos de identidade; não os copie como cor de texto pequeno nem confunda com o vermelho funcional de negação.
