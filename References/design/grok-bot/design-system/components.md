# Componentes e estados
**M** medido no Grok Web anônimo, **D** documentado em fonte oficial ou visto em uma demo indicada, **—** sem evidência suficiente. Para valores, use [tokens.json](tokens.json); não confunda a interface demonstrativa com a aplicação.

| Componente | Repouso | Hover | Foco | Pressionado / selecionado | Desabilitado / carregando / erro |
|---|---|---|---|---|---|
| Ações primária/secundária | M: Sign up / Sign in; 36 px | M: transição; cor final — | M: anel sólido real no Sign in | — | — |
| Botão Settings e menu | M: 36 px; superfície e raio do menu | — | M: Escape fecha e foco retorna ao acionador | M: escolha clara/escura/sistema; aberto/fechado | — |
| Campo de mensagem | M: 58 px externo, 24 px interno | — | — | — | — |
| Anexar / enviar | M: 32 px, ícones 20 px | — | — | — | M: aparência atenuada do envio vazio; sem envio de mensagem |
| Sugestões | M: altura, intervalo, raio e texto | M: CSS de cor, sem estado final validado | — | — | — |
| Aviso de cookies | M: dimensões, borda e três ações | M: transição declarada, sem cor final | — | — | — |
| Abas demo de ciclo de vida | D: seis controles públicos | — | — | M: cada controle selecionou seu estado | — |
| Roster e item de sidebar | D: ilustração oficial de lista e conversa | D: avatar revela atividade no hover | — | D: item selecionado na ilustração; medidas do produto — | D: avatar representa trabalho/espera/bloqueio |
| Avatar | M: Idle, Working, Waiting, Blocked, Thinking, Done selecionados na demo | D: ação atual no produto | — | M: abas na demo; não é o estado do avatar escolhido pelo usuário no app | D: estados comunicam atividade e bloqueio; não equivalem aos tokens globais de erro |
| Cards/widgets, eventos e listas | D: cards estruturados no transcript e eventos expansíveis | — | — | D: exemplo interativo de alternar widget no artigo | — |
| Painel e diálogo | D: painel fixado e tomada de controle separados; triagem não abriu o app | — | — | — | — |
| Tooltip e ícones | D: tooltip de ação; M: tamanhos SVG específicos no Grok Web | D: ação ao passar sobre o avatar | — | D: ícone do computador ativo roxo, sem HEX | — |

Fonte de produto: [estudo de design](https://grok.com/news/designing-grok-bot). Não foi medida grade responsiva em larguras diferentes, z-index global, tipografia do painel do Bot, aparência de erro/sucesso, nem estilos da sessão autenticada.
