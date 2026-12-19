# Suplemento 02 — Leis de UX, heurísticas e acessibilidade web e app
Data de consulta: 2026-12-19. Curadoria autoral, sem decisões de produto ou implementação.
Complementa [Fundamentos de aplicativos](https://github.com/ianmaciel7/exams-app-archive/blob/fdfe5bba55ef65f4399cd25dbe81ff72b18627fc/docs/references/ui-ux-research-sources/fundamentos-de-apps-2026-12-19.md).

## 1. Estatuto das fontes
EMP = modelo empírico; TEORIA = explicação psicológica; HEUR = regra de avaliação; NORM = requisito de conformidade da especificação indicada; GUIDE = orientação informativa ou de plataforma; EX = exemplo fictício, não observação de produto. WCAG não é lei; eventual obrigação jurídica depende de jurisdição, instrumento, versão incorporada e alcance. Não se analisa legislação nesta rodada. Datas de consulta não são datas de publicação. Não há um conjunto universal de “leis UX 2026”.

## 2. Modelos empíricos e teorias
### Fitts / Fitts's law — EMP
Fitts (1954), Journal of Experimental Psychology 47(6), 381–391: [registro original](https://pubmed.ncbi.nlm.nih.gov/13174710/), [artigo original em PDF](https://www2.psychology.uiowa.edu/faculty/mordkoff/infoproc/pdfs/Fitts%201954.pdf). Experimentos de movimentos rápidos e repetidos com amplitudes e tolerâncias distintas investigaram a relação velocidade–precisão. Forma posterior comum em HCI: MT = a + b log2(1 + D/W), D distância, W largura efetiva na direção do movimento, a/b ajustados ao dispositivo e população. Não confundir com a formulação original. EX: acertar um botão pequeno distante pode exigir mais tempo que um alvo maior próximo. Limites: dispositivo, postura, erro, habilidade motora, modalidade e geometria; não prevê compreensão, descoberta, tempo total de tarefa nem define tamanho acessível obrigatório. Bordas de tela só oferecem vantagens quando realmente limitam o movimento do ponteiro.

### Hick–Hyman / choice reaction time — EMP
Hick (1952), [artigo](https://doi.org/10.1080/17470215208416600), [PDF público](https://www2.psychology.uiowa.edu/faculty/mordkoff/InfoProc/pdfs/Hick%201952.pdf); Hyman (1953), [registro](https://pubmed.ncbi.nlm.nih.gov/13052851/), [DOI](https://doi.org/10.1037/h0056940). Hick comparou até dez alternativas em experimentos de reação e condições de compromisso velocidade–erro. Hyman relacionou informação do estímulo e tempo de reação. Modelo RT = a + bH, H = -sum(p log2 p); alternativas equiprováveis dão log2(n). EX: escolher entre comandos igualmente desconhecidos não equivale a selecionar um comando familiar num menu organizado. Limites: probabilidade, prática, compatibilidade estímulo–resposta, busca visual, agrupamento e consequências. Não prescreve número máximo de itens. O texto integral de Hyman não foi verificado; registro bibliográfico confirmado.

### Gestalt / perceptual grouping — TEORIA
Proximidade (proximity), similaridade (similarity), continuidade (good continuation), fechamento (closure), figura-fundo (figure-ground), destino comum (common fate). Tradição de organização perceptiva associada a Wertheimer (1923); fonte original não recuperada nesta rodada, portanto síntese conceitual, não alegação de verificação primária. EX: rótulo mais próximo de seu campo tende a parecer relacionado a ele; itens com movimento conjunto podem parecer agrupados. Limites: pistas competem, cultura/contexto e visão influenciam percepção; agrupamento visual não cria relação semântica para leitor de tela. Não é regra de espaçamento universal.

### Carga cognitiva / cognitive load — TEORIA com evidência experimental
Sweller (1988), [artigo e resumo público](https://doi.org/10.1207/s15516709cog1202_4): modelo computacional e experimentos sobre resolução de problemas e aquisição de esquemas; esforço de busca de solução pode competir com aprendizagem. EX: instruções dispersas e jargão podem impor esforço alheio à tarefa. Limites: conhecimento prévio, complexidade e objetivo; estudo educacional não prova que reduzir controles melhora toda interface. Não confundir carga cognitiva com quantidade de elementos nem usar 7±2 como limite de menus. Choice overload, efeito estética-usabilidade, peak-end e Doherty não são aqui tratados como leis universais; não houve verificação primária suficiente para incluí-los como resultados medidos.

## 3. Heurísticas de Nielsen — HEUR
Fonte do próprio autor: [Jakob Nielsen, 1994, revisada em 30/01/2024](https://www.nngroup.com/articles/ten-usability-heuristics/). São instrumentos de inspeção, não normas nem garantia de sucesso. Exemplos fictícios:
| PT / alias EN | Exemplo |
|---|---|
| Visibilidade do estado / Visibility of system status | Indicar salvando, salvo ou falhou, sem falso sucesso. |
| Correspondência com mundo real / Match with real world | Usar vocabulário reconhecível, não códigos internos. |
| Controle e liberdade / User control and freedom | Cancelar operação ou desfazer exclusão recuperável. |
| Consistência / Consistency and standards | Ações equivalentes mantêm significado e convenções. |
| Prevenção de erros / Error prevention | Distinguir ação destrutiva de ação comum. |
| Reconhecimento em vez de memorização / Recognition rather than recall | Mostrar opções e contexto necessário. |
| Flexibilidade e eficiência / Flexibility and efficiency | Caminho visível e atalhos opcionais. |
| Design estético e minimalista / Aesthetic and minimalist design | Remover informação irrelevante sem esconder informação essencial. |
| Diagnóstico e recuperação / Error recognition, diagnosis and recovery | Explicar falha e indicar correção, preservar dados. |
| Ajuda e documentação / Help and documentation | Ajuda contextual pesquisável. |

Jakob's Law / Lei de Jakob: [vídeo do próprio Nielsen, 18/08/2017](https://www.nngroup.com/videos/jakobs-law-internet-ux/). Familiaridade com outros produtos molda expectativas; não implica copiar aparência nem proibir inovação. Consistência interna e externa podem conflitar. Feedback deve comunicar estado real; undo/redo é diferente de cancelar ação ainda pendente, retry ou restaurar versão. Heurística não exige que toda ação irreversível possa ser desfeita. Avaliação por especialistas não substitui observação de usuários.

## 4. WCAG 2.2 — NORM para conteúdo web
[W3C Recommendation, edição original 05/10/2023](https://www.w3.org/TR/2023/REC-WCAG22-20231005/); [versão canônica](https://www.w3.org/TR/WCAG22/); [Understanding](https://www.w3.org/WAI/WCAG22/Understanding/). POUR: perceptível/perceivable, operável/operable, compreensível/understandable, robusto/robust. A, AA, AAA são níveis cumulativos; conformidade AA inclui A e AA. Conformidade envolve páginas completas, processos completos, tecnologias com suporte de acessibilidade e não interferência. AAA não é exigência universal; esta tabela é seleção, não checklist completo. Understanding e Techniques são informativos. 4.1.1 Parsing foi removido em 2.2.

| Critério e nível | Síntese autoral / exemplo fictício |
|---|---|
| 1.1.1 A Non-text Content | Alternativa textual apropriada à finalidade; imagem decorativa não deve poluir leitura. |
| 1.2.2 A Captions (Prerecorded); 1.2.4 AA Captions (Live); 1.2.5 AA Audio Description (Prerecorded) | Acesso ao conteúdo audiovisual conforme tipo de mídia e exceções. |
| 1.3.1 A Info and Relationships; 1.3.2 A Meaningful Sequence | Estrutura e ordem significativa programaticamente disponíveis. |
| 1.3.4 AA Orientation | Não restringir orientação sem necessidade essencial. |
| 1.3.5 AA Identify Input Purpose | Identificar programaticamente finalidade dos campos pessoais previstos, quando tecnologia suporta. |
| 1.4.1 A Use of Color | Não usar cor como única pista de informação ou ação. |
| 1.4.3 AA Contrast (Minimum) | Texto comum 4,5:1; grande 3:1; exceções para logotipos, conteúdo incidental etc. |
| 1.4.6 AAA Contrast (Enhanced) | Texto comum 7:1; grande 4,5:1; exceções previstas. |
| 1.4.4 AA Resize Text | Texto ampliável até 200% sem perda de conteúdo/função, exceto legendas e imagens de texto. |
| 1.4.10 AA Reflow | Sem rolagem bidimensional a largura equivalente a 320 CSS px para conteúdo vertical ou altura 256 CSS px para horizontal; exceção de conteúdo que exige duas dimensões. |
| 1.4.11 AA Non-text Contrast | 3:1 para informação visual necessária a identificar componentes/estados e objetos gráficos, contra cores adjacentes; exceções previstas. |
| 1.4.12 AA Text Spacing | Sem perda ao ajustar altura de linha 1,5×, espaço após parágrafo 2×, letras 0,12× e palavras 0,16× do tamanho da fonte, conforme escrita aplicável. |
| 1.4.13 AA Content on Hover or Focus | Conteúdo adicional dispensável, alcançável pelo ponteiro e persistente nas condições previstas. |
| 2.1.1 A Keyboard; 2.1.2 A No Keyboard Trap | Operação por teclado, salvo função inerentemente dependente de trajetória; saída de componente sem aprisionamento. |
| 2.1.4 A Character Key Shortcuts | Atalhos de caractere único desligáveis, remapeáveis ou ativos apenas com foco, conforme critério. |
| 2.2.1 A Timing Adjustable; 2.2.2 A Pause, Stop, Hide | Ajuste de limites temporais e controle de movimento/atualização automática nas condições e exceções normativas. |
| 2.3.1 A Three Flashes or Below Threshold; 2.3.3 AAA Animation from Interactions | Limites de flashes; animação de movimento acionada por interação desativável salvo essencialidade. |
| 2.4.1 A Bypass Blocks; 2.4.3 A Focus Order | Saltar blocos repetidos; ordem de foco preserva sentido e operação. |
| 2.4.6 AA Headings and Labels; 2.4.7 AA Focus Visible | Títulos/rótulos descritivos e foco visível. |
| 2.4.11 AA Focus Not Obscured (Minimum) | Componente focado não totalmente oculto por conteúdo do autor. |
| 2.4.12 AAA Focus Not Obscured (Enhanced) | Nenhuma parte do componente focado ocultada por conteúdo do autor. |
| 2.4.13 AAA Focus Appearance | Indicador com área equivalente a perímetro de 2 CSS px e mudança de contraste 3:1 entre mesmos pixels focado/não focado, com exceções. |
| 2.5.1 A Pointer Gestures; 2.5.2 A Pointer Cancellation | Alternativa de ponteiro único sem trajetória para gestos multiponto/trajetória; cancelamento conforme condições. |
| 2.5.3 A Label in Name; 2.5.4 A Motion Actuation | Nome acessível contém rótulo textual visível; alternativa a movimento de dispositivo/usuário e desativação, salvo exceções. |
| 2.5.7 AA Dragging Movements | Alternativa de ponteiro único sem arrastar, salvo essencialidade ou comportamento do agente não modificado. |
| 2.5.8 AA Target Size (Minimum) | 24×24 CSS px ou exceção aplicável, inclusive regra geométrica de espaçamento. |
| 2.5.5 AAA Target Size (Enhanced) | 44×44 CSS px, com exceções específicas; não é mínimo AA. |
| 3.1.1 A Language of Page; 3.1.2 AA Language of Parts | Idioma identificável programaticamente conforme exceções. |
| 3.2.1 A On Focus; 3.2.2 A On Input | Evitar mudança inesperada de contexto; observar condições do critério. |
| 3.2.3 AA Consistent Navigation; 3.2.4 AA Consistent Identification; 3.2.6 A Consistent Help | Ordem de navegação repetida, identificação funcional e posição relativa da ajuda consistentes quando aplicável. |
| 3.3.1 A Error Identification; 3.3.2 A Labels or Instructions; 3.3.3 AA Error Suggestion | Identificar erro em texto, orientar entrada e sugerir correção conhecida quando apropriado. |
| 3.3.4 AA Error Prevention (Legal, Financial, Data) | Para submissões cobertas: reversão, verificação ou confirmação antes de finalizar. Não exige undo universal. |
| 3.3.7 A Redundant Entry | Evitar reentrada no mesmo processo, salvo exceções. |
| 3.3.8 AA Accessible Authentication (Minimum); 3.3.9 AAA Accessible Authentication (Enhanced) | Restringem testes cognitivos de autenticação; alternativas/mecanismos de auxílio e exceções variam por nível. |
| 4.1.2 A Name, Role, Value; 4.1.3 AA Status Messages | Semântica e estados disponíveis a tecnologia assistiva; mensagens de status identificáveis sem exigir mudança de foco. |

Texto grande na WCAG: pelo menos 18 pt tipográficos ou 14 pt em negrito (aproximadamente 24 ou 18,67 CSS px), ou equivalente em outras fontes. Não confundir com pontos lógicos Apple. Reflow a 320 CSS px corresponde, por exemplo, a viewport inicial de 1280 CSS px com zoom de 400%; não confundir com critério separado de texto a 200%. Contraste de componentes não exige contorno de todo botão se identificação já é suficiente; não confundir com contraste textual. APCA não substitui fórmula normativa WCAG 2.2.

## 5. Tamanho de alvo: unidades e escopo
| Referência | Valor | Estatuto |
|---|---|---|
| WCAG 2.2 2.5.8 | 24×24 CSS px | AA web, exceções |
| WCAG 2.2 2.5.5 | 44×44 CSS px | AAA web, exceções |
| Apple HIG iOS/iPadOS | 44×44 pt padrão; 28×28 pt mínimo recomendado | GUIDE plataforma |
| Apple HIG macOS | 28×28 pt padrão; 20×20 pt mínimo recomendado | GUIDE plataforma |
| Apple HIG tvOS | 66×66 pt padrão; 56×56 pt mínimo recomendado | GUIDE plataforma |
| Apple HIG visionOS | 60×60 pt padrão; 28×28 pt mínimo recomendado | GUIDE plataforma |
| Apple HIG watchOS | 44×44 pt padrão; 28×28 pt mínimo recomendado | GUIDE plataforma |
| Android/Compose | 48×48 dp | GUIDE plataforma |

Fontes: [Apple HIG Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility) ([Markdown oficial](https://developer.apple.com/design/human-interface-guidelines/accessibility.md)); [Android Compose accessibility](https://developer.android.com/codelabs/jetpack-compose-accessibility); [WCAG](https://www.w3.org/TR/WCAG22/). CSS px, ponto lógico Apple, dp Android e pixel físico são unidades distintas. Android sp para texto considera escala de fonte; não é unidade de alvo equivalente a dp. Ícone visível de 16 pode ter área acionável maior. WCAG AA permite alvo menor quando círculos de diâmetro 24 CSS px centrados nas caixas dos alvos menores não interceptam outro alvo nem círculo de outro alvo menor; há também exceções de equivalente, inline, agente de usuário e essencialidade. AAA não tem essa mesma exceção de espaçamento. Não converter recomendações de plataforma em exigência WCAG nativa.

## 6. Software não web e plataformas
[WCAG2ICT](https://www.w3.org/TR/wcag2ict/) — W3C Group Note de 11/12/2025, orientação não normativa sobre critérios A/AA em documentos e software não web. [Visão geral](https://www.w3.org/WAI/standards-guidelines/wcag/non-web-ict/). Examinar interpretação critério a critério, pressupostos de navegador, software de plataforma, funcionalidade fechada e comentários de conformidade. Não estabelece conformidade nativa automaticamente; necessidades adicionais podem existir.
[Apple HIG Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility) — GUIDE: Dynamic Type, VoiceOver, Full Keyboard Access, Voice Control, Switch Control, AssistiveTouch, contraste, alternativas a gestos, preferências de sistema. HIG indica ampliação ideal de texto de pelo menos 200% (140% watchOS), não uma transposição automática de SC 1.4.4.
[Android accessibility](https://developer.android.com/guide/topics/ui/accessibility), [Compose accessibility](https://developer.android.com/develop/ui/compose/accessibility), [Material 3](https://m3.material.io/) — GUIDE: semântica, descrições, ordem de navegação, TalkBack, escalonamento de fonte, ações alternativas, alvos de toque. A documentação de Compose foi consultada via codelab oficial; páginas gerais e Material são referências complementares, não auditadas integralmente.
WebView/híbrido: separar conteúdo web, shell nativo e integração assistiva; não presumir que um único teste cobre ambos.

## 7. WAI-ARIA e APG
[WAI-ARIA overview](https://www.w3.org/WAI/standards-guidelines/aria/); [WAI-ARIA 1.2](https://www.w3.org/TR/wai-aria-1.2/) (Recommendation, 06/06/2023); [APG](https://www.w3.org/WAI/ARIA/apg/about/introduction/), [Keyboard interface](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/), [Patterns](https://www.w3.org/WAI/ARIA/apg/patterns/). ARIA é especificação normativa de semântica web; APG é orientação informativa, não design system nem código de produção garantido. Preferir semântica HTML nativa quando adequada; ARIA não adiciona comportamento de teclado automaticamente. Nome acessível, função, estado e valor são distintos. Foco não é seleção. Tab entre componentes e setas dentro de widgets compostos quando previsto pelo padrão específico; não generalizar para todo componente. EX: diálogo modal tem nome, foco inicial adequado, contenção enquanto modal e retorno de foco lógico; Escape conforme padrão e contexto. Tabs, combobox, menu, disclosure, tree, grid e alert têm contratos diferentes. Testar interoperabilidade real.

## 8. Casos transversais (EX fictícios, não requisitos de produto)
- Foco/teclado: barra fixa não oculta totalmente controle focado; ordem acompanha tarefa, não apenas posição visual; sem armadilhas.
- Leitor de tela: botão de ícone tem nome funcional; checkbox anuncia estado; gráfico tem alternativa que transmite informação relevante; atualização de salvamento não sequestra foco.
- Gestos: reorganização por arrastar também oferece ação de mover por clique/toque; teclado é avaliação adicional, não substituto da alternativa de ponteiro do SC 2.5.7.
- Movimento reduzido: respeitar preferência do sistema (web prefers-reduced-motion; Apple Reduce Motion; Android configurações de animação conforme plataforma); substituir deslocamentos não essenciais preservando feedback. Não afirmar que toda animação é proibida em AA.
- Formulários: rótulo persistente, instrução quando necessária, erro específico associado ao campo, preservar entrada, evitar depender de placeholder/cor; autenticação não bloqueia colagem ou gerenciador de senhas sem alternativa conforme critérios aplicáveis.
- Zoom/contraste: testar ampliação, reflow, modo claro/escuro, alto contraste, espaçamento e texto longo; não truncar informação essencial.
- Recuperação: cancelar, desfazer, repetir, restaurar e confirmar são mecanismos diferentes; escolher avaliação conforme consequência, não aplicar mecanicamente.

## 9. Avaliação humana e assistiva — GUIDE
[W3C Evaluating Web Accessibility](https://www.w3.org/WAI/test-evaluate/) e [Involving Users](https://www.w3.org/WAI/test-evaluate/involving-users/) (consultados 19/12/2026). Ferramentas automáticas ajudam a detectar problemas verificáveis; não certificam acessibilidade. Combinar inspeção de critérios, navegação por teclado, zoom/reflow, contraste, leitura da árvore de acessibilidade, testes com NVDA/Firefox ou Chrome, JAWS/Edge ou Chrome quando pertinente, VoiceOver/Safari e TalkBack/Android, controles por voz/switch e testes com pessoas com deficiências diversas. Combinações são exemplos de matriz, não lista universal nem resultados executados. Registrar versão de SO, navegador, tecnologia assistiva, dispositivo, tarefa, resultado esperado/real, evidência e limitações. Teste com uma pessoa não generaliza a todas. Não houve auditoria de produto nesta rodada.

## 10. Índice PT/EN
Lei de Fitts / Fitts's law; lei de Hick–Hyman / Hick-Hyman law; tempo de reação de escolha / choice reaction time; agrupamento perceptivo / perceptual grouping; proximidade / proximity; similaridade / similarity; carga cognitiva / cognitive load; avaliação heurística / heuristic evaluation; lei de Jakob / Jakob's law; feedback / system status; consistência / consistency; desfazer / undo; recuperação / error recovery; acessibilidade / accessibility; conformidade / conformance; alvo de toque / touch target; área acionável / hit area; pixel CSS / CSS pixel; ponto lógico / logical point; pixel independente de densidade / density-independent pixel; contraste / contrast ratio; ampliação / zoom; reflow / redistribuição de conteúdo; foco visível / visible focus; foco não obscurecido / focus not obscured; leitor de tela / screen reader; nome acessível / accessible name; tecnologia assistiva / assistive technology; gesto alternativo / alternative gesture; movimento reduzido / reduced motion; mensagem de status / status message; autenticação acessível / accessible authentication; testes com usuários / user testing.

## 11. Limites e proveniência
Pesquisa web normal, fontes públicas. Não houve teste de interfaces, leitura de dados privados, execução de código de produto ou consulta ao PC. Inventário histórico não repetido nesta rodada; suplemento vinculado ao commit público da primeira versão. Gestalt carece de recuperação primária nesta rodada; Hyman confirmado bibliograficamente; páginas complementares de Material/Android não foram lidas integralmente. A tabela WCAG é síntese seletiva, não substitui texto normativo e exceções. Sem análise legal. Branch derivada do commit da primeira versão para preservar ligação sem alterar main. Readback externo após gravação.
