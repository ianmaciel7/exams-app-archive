# Fundamentos de aplicativos realmente bons — pesquisa de 19/12/2026

> Pesquisa pública e autoral para conhecimento do Exams Archive. Não constitui especificação, priorização ou decisão de produto para o Exams App. Não recomenda maximizar tempo de tela, dependência ou frequência artificial de uso.

## Como interpretar esta pesquisa

As afirmações são classificadas como:
- **Prática observada:** comportamento/documentação de produto ou plataforma.
- **Evidência medida:** resultado de experimento, estudo primário, revisão sistemática ou meta-análise.
- **Orientação:** recomendação de guideline ou síntese profissional; não é prova causal.
- **Lacuna:** limite de generalização, falta de estudos ou ausência de verificação.

A data de acesso é 2026-12-19. Não existe um padrão universal de “app bom em 2026”; padrões dependem da tarefa, público, risco, plataforma e contexto.

## 1. Sistemas de design, interface e comportamento

### 1.1 Apple Human Interface Guidelines (HIG)

**Fonte oficial:** [Apple HIG](https://developer.apple.com/design/human-interface-guidelines/) · [Design principles](https://developer.apple.com/design/human-interface-guidelines/design-principles) · [Motion](https://developer.apple.com/design/human-interface-guidelines/motion) · [Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility).

**Termos PT/EN:** propósito / purpose; agência / agency; responsabilidade / responsibility; familiaridade / familiarity; flexibilidade / flexibility; simplicidade / simplicity; craft / craft; encantamento / delight; feedback / feedback; continuidade / continuity; recuperação / recovery; movimento / motion.

**Prática observada/documentada:** a página de princípios da Apple, reintroduzida em 8/06/2026, organiza os princípios em Purpose, Agency, Responsibility, Familiarity, Flexibility, Simplicity, Craft e Delight. A orientação enfatiza utilidade, liberdade de ação, recuperação de erros, transparência, privacidade, consistência, acessibilidade, adaptação e detalhes bem executados. A orientação de Motion recomenda movimento intencional, breve, preciso e opcional; movimento não deve ser o único meio de transmitir informação.

**Lição concreta:** uma interface deve preservar a agência: permitir explorar, escapar de fluxos guiados quando possível, entender o que ocorreu e desfazer/recuperar sem penalidade desnecessária. Delight não é decoração; deve servir ao contexto e nunca obstruir a tarefa.

**Evidência:** guideline oficial, não experimento causal comparando interfaces. Não interpretar recomendações como efeito quantitativo comprovado.

**Lacunas:** HIG é específico ao ecossistema Apple. Aplicação na web exige tradução para convenções web, sem copiar chrome nativo nem presumir equivalência de APIs.

### 1.2 Material Design 3 (M3)

**Fontes oficiais:** [Material Design 3](https://m3.material.io/) · [Material 3 in Jetpack Compose](https://developer.android.com/develop/ui/compose/designsystems/material3) · [Material 3 Adaptive](https://developer.android.com/jetpack/androidx/releases/compose-material3-adaptive).

**Termos PT/EN:** fundamentos / foundations; tokens / design tokens; papéis de cor / color roles; tipografia / typography; forma / shape; elevação / elevation; movimento / motion; componentes / components; padrões / patterns; layout adaptativo / adaptive layout; classes de tamanho de janela / window size classes.

**Prática observada:** M3 organiza linguagem visual, tokens, componentes e orientação de uso. A biblioteca adaptativa do Compose oferece estruturas para layouts que respondem a configurações de janela e postura do dispositivo. A documentação de Compose mostra componentes com níveis diferentes de ênfase, estados e suporte de acessibilidade.

**Lição concreta:** componente não é só aparência. É anatomia, semântica, comportamento, estados, acessibilidade, responsividade e regras de composição. Um design system precisa definir quando usar, quando não usar e como o componente se comporta em situações reais.

**Atualização confirmada em 2026:** a página de releases do Material 3 Adaptive lista versão estável 1.3.0 em 7/10/2026 e 1.4.0-alpha03. Isso é informação de release da biblioteca Android, não uma afirmação de que toda a especificação visual M3 mudou nessa data.

**Lacunas:** APIs Compose não são especificações diretamente transferíveis para web. Separar princípios M3, guidelines e implementação específica de plataforma.

### 1.3 Comparação HIG × M3

HIG é um conjunto de princípios e convenções de experiência Apple; M3 é um sistema de design com fundamentos, tokens, componentes e padrões. Ambos tratam acessibilidade, consistência, feedback e adaptação, mas diferem em ecossistema, terminologia e implementação. Usá-los como fontes complementares não significa misturar suas convenções indiscriminadamente.

### 1.4 Referências de produtos: lições, não provas

| Produto e fonte | Padrões a observar | Lição investigável | Limite |
|---|---|---|---|
| [Linear](https://linear.app/) | Atalhos, navegação por teclado, estados de issues, command menu | Reduzir custo de operações frequentes sem esconder o caminho visual | Produto comercial; marketing e screenshots não provam eficiência |
| [Raycast](https://www.raycast.com/) | Launcher, comandos, extensões, busca e descoberta progressiva | Encurtar o caminho intenção→ação; manter comandos previsíveis e extensíveis | Atalhos podem aumentar curva de aprendizado |
| [Grok](https://grok.com/) | Organização de conversa, ferramentas e continuidade contextual | Observar transições entre conteúdo, ações e contexto | Não há avaliação independente de eficácia nesta pesquisa |
| [Notion](https://www.notion.com/) | Objetos, propriedades, relações e múltiplas visualizações | Separar identidade do dado de suas representações | Flexibilidade pode elevar complexidade e custo de decisão |
| [GitHub](https://github.com/) | Histórico, diffs, estados, revisão e proveniência | Tornar mudanças rastreáveis e recuperáveis | Fluxos de desenvolvedor não generalizam para todo público |

Para cada exemplo, pesquisa posterior deve capturar versão, plataforma, data, tarefa testada, estado da interface e evidência de comportamento. Não chamar uma captura isolada de benchmark validado.

### 1.5 Inventário histórico do Exams Archive

**Resultado desta rodada:** a chamada ao MCP Exams Archive foi tentada primeiro (estatísticas e busca textual), mas expirou por timeout. Portanto, nenhum conteúdo histórico foi lido nesta execução. Não é possível afirmar quais documentos específicos já existem, o que está faltando ou se o índice cobre as fontes citadas.

A memória/contexto anterior registra que o Archive já contém estudos e referências sobre Apple HIG, Material Design 3, shadcn/Base UI, Linear, Grok Bot, acessibilidade, motion, navegação, componentes e sistemas de design. Isso é uma pista histórica, não um readback do repositório nesta rodada.

**Classificação correta para o inventário posterior:** existente e fundamentado; existente e superficial; link citado sem conteúdo; desatualizado; duplicado; fonte primária ausente; não localizado; não verificável por indisponibilidade. Não converter “não localizado” em “não existe”.

## 2. Onboarding, ativação, hábitos e retenção responsável

**Termos PT/EN:** integração inicial / onboarding; ativação / activation; primeiro valor / time-to-first-value (TTFV); momento de valor / aha moment; conclusão de tarefa / task completion; engajamento / engagement; retenção / retention; formação de hábito / habit formation; definição de metas / goal setting; automonitoramento / self-monitoring; pistas / prompts and cues; reforço positivo / positive reinforcement; gamificação / gamification; sequência / streak; ranking / leaderboard; recompensa / reward; autonomia / autonomy; competência / competence; pertencimento / relatedness; bem-estar digital / digital wellbeing.

### 2.1 Onboarding e ativação

**Prática/orientação:** onboarding eficaz ajuda a pessoa a entender o propósito, chegar à primeira tarefa significativa e reconhecer o valor sem obrigar a percorrer um tutorial longo. Distinguir:
- cadastro concluído;
- configuração concluída;
- primeira ação;
- primeira tarefa concluída;
- primeiro resultado útil percebido;
- retorno voluntário posterior.

**Exemplo:** em um editor, abrir um documento de exemplo e realizar uma pequena edição pode demonstrar valor melhor do que completar dez telas explicativas. Em um serviço de análise, importar dados e ver uma primeira visualização pode ser um primeiro valor concreto.

**Métrica:** TTFV deve definir início e evento final, população e janela temporal. Medir mediana e distribuição, não apenas média. A taxa de ativação deve ter denominador explícito (por exemplo, novos usuários elegíveis) e evento de ativação observável. Tempo menor não é sucesso se o resultado for superficial ou induzido.

**Lacuna:** não há uma fórmula universal de ativação nem um número universal de minutos aceitável. Definir a partir da tarefa e validar com usuários.

### 2.2 Hábito e mudança de comportamento

**Evidência medida:** revisão sistemática de intervenções digitais de mudança de comportamento identificou automonitoramento, metas e prompts/pistas como técnicas comuns; estratégias também incluíram feedback descritivo, metas autoestabelecidas, pistas temporais e recompensas virtuais. A revisão mapeou 41 artigos e 32 estratégias, mas observou falta de estudos sobre certas formas de interação implícita. [Revisão sistemática (2024, PubMed)](https://pubmed.ncbi.nlm.nih.gov/38787601/) · [Texto completo](https://pmc.ncbi.nlm.nih.gov/articles/PMC11161714/).

**Interpretação:** metas específicas, feedback compreensível e pistas escolhidas pela pessoa podem apoiar repetição intencional. Não demonstram que qualquer lembrete ou recompensa cria hábito duradouro, nem que o hábito é sempre desejável.

**Exemplo:** a pessoa define uma meta semanal realista, acompanha o próprio progresso e recebe feedback informativo. Deve poder ajustar ou pausar a meta.

### 2.3 Gamificação e aprendizagem

**Evidência medida:** meta-análise e revisão de 35 intervenções independentes, envolvendo 2.500 participantes, encontrou efeito global pequeno da gamificação sobre motivação intrínseca (Hedges’ g = 0,257). Houve efeitos positivos sobre autonomia percebida e pertencimento, mas efeito mínimo sobre competência. Os autores apontaram desafios de autonomia e competência. [Meta-análise, Educational Technology Research and Development](https://link.springer.com/article/10.1007/s11423-023-10337-7).

**Evidência 2026:** meta-análise de 28 estudos empíricos (N=5.230) em aprendizagem online assíncrona relatou efeito moderado na motivação (g=0,52) e pequeno a moderado no desempenho acadêmico (g=0,41). O efeito variou por desenho; narrativa teve resultados mais fortes que pontos/medalhas/rankings. O artigo também relata viés de publicação, então os números não devem ser generalizados automaticamente. [Treve, 2026, Online Learning Journal](https://doi.org/10.24059/olj.v30i3.5188).

**Rankings:** revisão sistemática de 20 artigos, 22 estudos e 29 intervenções em ensino superior concluiu que rankings podem beneficiar motivação, engajamento e desempenho, mas dependem do desenho. Cerca de metade das intervenções durou até uma hora; faltam estudos longitudinais e em outros níveis educacionais. [Journal of Computer Assisted Learning, publicado em 4/10/2024](https://doi.org/10.1111/jcal.13077).

**Exemplos de mecânicas e riscos:**
- Progresso / progress: tornar avanço real visível; evitar barras que avançam sem competência ou conclusão.
- Metas / goals: oferecer metas próprias, revisáveis; evitar metas arbitrárias e pressão.
- Recompensas / rewards: reconhecer esforço ou domínio; evitar recompensas que substituam o objetivo intrínseco.
- Rankings / leaderboards: considerar comparação social, contexto, privacidade, grupos equivalentes e opção de não participar.
- Sequências / streaks: podem sinalizar continuidade, mas também gerar culpa, ansiedade ou uso por obrigação; prever pausas, recuperação e ausência de punição.
- Desafios / challenges: adequar dificuldade e dar feedback útil; evitar competição desnecessária.

### 2.4 Retenção não é sinônimo de valor

**Termos:** retenção por coorte / cohort retention; retorno voluntário / voluntary return; conclusão / completion; resultado / outcome; uso compulsivo / compulsive use.

Medir retorno sem entender o motivo é insuficiente. Retenção pode refletir valor recorrente, mas também dependência, necessidade de corrigir falhas, notificações excessivas ou ausência de alternativa.

Separar:
1. retorno porque o produto ajuda;
2. retorno porque a tarefa exige continuidade;
3. retorno por pressão social ou recompensa;
4. retorno por interrupção, fricção ou perda de dados;
5. retorno involuntário ou prejudicial.

### 2.5 Padrões manipulativos e bem-estar

**Termos PT/EN:** padrões obscuros / dark patterns; nagging; confirmação enviesada / confirmshaming; falsa urgência / false urgency; obstrução / obstruction; ação forçada / forced action; privacidade por padrão / privacy by default.

**Fonte oficial:** relatório da FTC de 2022 descreve práticas que obscurecem ou subvertem escolhas, como anúncios disfarçados, cancelamento difícil, termos escondidos e interfaces que induzem compartilhamento de dados. [FTC — Bringing Dark Patterns to Light](https://www.ftc.gov/news-events/news/press-releases/2022/09/ftc-report-shows-rise-sophisticated-dark-patterns-designed-trick-trap-consumers).

**Orientação pública W3C (2026):** Web Sustainability Guidelines em documento de nota de trabalho recomendam evitar notificações não solicitadas, oferecer controles claros e deixar notificações opcionais desligadas até opt-in. É uma nota de trabalho, não uma recomendação normativa WCAG. [W3C WSG 2026](https://www.w3.org/TR/2026/DNOTE-web-sustainability-guidelines-20260728/).

**Princípio:** não explorar medo de perder sequência, culpa, urgência falsa, notificações repetitivas, fricção para sair ou configurações enviesadas. Tornar pausa, silêncio, exportação, cancelamento e exclusão tão compreensíveis quanto adesão.

**Lacuna:** efeitos de longo prazo de mecânicas específicas variam por público, cultura, objetivo e contexto. Resultados de ambientes educacionais não equivalem automaticamente a apps comerciais.

## 3. Foco sustentado, carga cognitiva e fadiga

**Termos PT/EN:** carga cognitiva / cognitive load; memória de trabalho / working memory; atenção sustentada / sustained attention; alternância de tarefas / task switching; custo de troca / switch cost; interrupção / interruption; latência de retomada / resumption lag; memória de metas / memory for goals; fadiga mental / mental fatigue; fluxo / flow; sobrecarga de escolhas / choice overload.

### 3.1 Carga cognitiva e escolhas

**Princípio:** memória de trabalho é limitada; interface com informação concorrente, decisões sem hierarquia e instruções simultâneas aumenta esforço. Distinguir carga intrínseca (complexidade própria da tarefa), extrínseca (forma de apresentação) e germane/relacionada à construção de esquemas, reconhecendo debates e revisões posteriores na teoria.

**Lei de Hick-Hyman:** estudos relacionam tempo de reação de escolha à quantidade de alternativas e incerteza. Revisão de Proctor e Schneider (2018) descreve evidência, mas também limites: compatibilidade estímulo-resposta, prática, conjuntos grandes e dependências sequenciais. [Revisão](https://doi.org/10.1080/17470218.2017.1322622) · [Modelo de memória de Hick (2011)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3031137/).

**Lição concreta:** agrupar opções por tarefa, usar rótulos específicos, revelar controles avançados quando necessários e preservar comparação entre alternativas. Não transformar Hick em regra simplista de “sempre menos opções”: escolhas relevantes e familiares podem ser rápidas; ocultar opções pode prejudicar descoberta.

**Choice overload:** não é lei universal. Resultados variam com complexidade, preferência, conhecimento, dificuldade da tarefa e forma de apresentação. Testar a situação real, não assumir que menus curtos sempre vencem.

### 3.2 Interrupção e retomada

**Evidência medida:** estudo com 34 participantes em ambiente multitarefa encontrou interação entre interrupção, complexidade e fadiga; tarefas primárias complexas exigiram mais tempo para retomar e fadiga mental prejudicou desempenho, carga percebida e latência de retomada. [Estudo (2022, PubMed)](https://pubmed.ncbi.nlm.nih.gov/35390668/).

Estudos de retomada também apontam que interrupções mais longas e cognitivamente exigentes aumentam o tempo de recuperação de metas. [Monk, Trafton & Boehm-Davis (2008)](https://pubmed.ncbi.nlm.nih.gov/19102614/). Pesquisa sobre preparação para retomar sugere que pistas e codificação da meta antes da interrupção podem facilitar a retomada. [Trafton et al. (2003)](https://doi.org/10.1016/S1071-5819(03)00023-5).

**Lição concreta:** preservar contexto, estado, posição, rascunho e próximo passo. Depois de interrupção, apresentar uma pista curta e confiável do que estava em andamento. Não forçar o usuário a reconstruir mentalmente a sessão.

### 3.3 Flow (estado de fluxo)

**Termos:** equilíbrio desafio-habilidade / challenge-skill balance; metas claras / clear goals; feedback imediato / immediate feedback; sensação de controle / sense of control; concentração / focused attention.

**Evidência medida:** meta-análise de 28 estudos encontrou relação moderada entre equilíbrio percebido de desafio e habilidade e flow; metas claras e sensação de controle também foram contribuintes robustos. Relação com motivação intrínseca foi menor. [Fong et al., 2015](https://doi.org/10.1080/17439760.2014.967799).

**Lição concreta:** tarefas com objetivo compreensível, feedback pertinente e desafio adequado podem favorecer concentração. Flow é experiência subjetiva e contextual; não é sinônimo de produtividade nem um estado que interface possa garantir.

### 3.4 Sessão longa não significa sessão eficaz

**Evidência medida:** meta-análise de micro-pausas com 22 amostras independentes e N=2.335 encontrou pequenos benefícios para vigor (d=0,36) e redução de fadiga (d=0,35), mas efeito global não significativo sobre desempenho (d=0,16; p=0,116). Benefício de desempenho apareceu em tarefas menos cognitivamente exigentes; tarefas muito exigentes podem exigir recuperação maior. [Albulescu et al., PLOS ONE, 2022](https://doi.org/10.1371/journal.pone.0272460).

**Lição concreta:** não otimizar minutos consecutivos como proxy de aprendizagem ou trabalho. Avaliar qualidade, precisão, retenção do conteúdo, conclusão, esforço percebido e bem-estar. Pausas podem ajudar bem-estar sem necessariamente elevar desempenho em toda tarefa.

**Lacunas:** não existe duração ideal universal de sessão, intervalo ou ciclo Pomodoro comprovado para todas as pessoas e tarefas. Varia por dificuldade, experiência, saúde, ambiente e objetivo.

## 4. Outros fundamentos de qualidade

### 4.1 Arquitetura da informação e descoberta

**Termos PT/EN:** arquitetura da informação / information architecture; navegação / navigation; taxonomia / taxonomy; busca / search; descoberta / discoverability; progressive disclosure / divulgação progressiva; affordance / possibilidade de ação; signifier / indicador de ação.

**Prática/orientação:** nomes reconhecíveis, agrupamento por modelo mental, hierarquia consistente, busca tolerante a sinônimos e caminhos alternativos para encontrar conteúdo. A descoberta não deve depender apenas de lembrar nomes internos ou de explorar menus por tentativa e erro.

**Exemplo:** um comando pode ser acessível por menu, busca e atalho; o atalho acelera quem conhece, mas não substitui descoberta visual e rótulos claros.

**Lacuna:** estrutura ideal depende do vocabulário do público e da escala do conteúdo. Validar por tree testing, card sorting, busca sem resultado e tarefas de localização.

### 4.2 Acessibilidade e inclusão

**Fonte normativa:** [WCAG 2.2 (W3C Recommendation)](https://www.w3.org/TR/WCAG22/) e [Understanding WCAG 2.2](https://www.w3.org/WAI/WCAG22/Understanding/intro).

**Termos PT/EN:** perceptível / perceivable; operável / operable; compreensível / understandable; robusto / robust; foco visível / visible focus; tamanho do alvo / target size; reflow; contraste / contrast; nome, função e valor / name, role, value; redução de movimento / reduced motion.

**Orientação:** testar teclado sem mouse, leitores de tela, zoom/reflow, contraste, foco, formulários, mensagens de erro, alvos e preferências de movimento. Não comunicar estado apenas por cor, som ou animação.

**Evidência:** WCAG é padrão técnico de acessibilidade, não um experimento de usabilidade. Apple também recomenda experiências perceptíveis, intuitivas e adaptáveis: [Apple Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility).

### 4.3 Feedback, estados vazios, erro, offline e retomada

**Termos PT/EN:** feedback de sistema / system feedback; estado vazio / empty state; estado sem resultados / no-results state; estado de erro / error state; estado offline / offline state; salvamento / save state; recuperação / recovery; retry; undo; optimistic UI.

**Prática/orientação:** distinguir ausência legítima de dados, filtro sem resultados, falha de permissão, indisponibilidade do servidor e desconexão. Explicar o que aconteceu, o que foi preservado, o que não foi concluído e o próximo passo seguro. Em ações destrutivas, explicar consequência e oferecer recuperação proporcional.

**Exemplos documentados:** Carbon Design System recomenda que estados vazios apareçam no contexto do dado ausente e variem conforme a causa; estados de erro devem orientar correção. [Carbon Empty States](https://www.carbondesignsystem.com/building-blocks/core/patterns/empty-states). SAP Fiori também orienta explicar por que a área está vazia e o que fazer em seguida. [SAP Fiori Empty States](https://www.sap.com/design-system/fiori-design-web/v1-96/foundations/best-practices/global-patterns/designing-for-empty-states).

**Lição concreta:** “Nada aqui” não é mensagem suficiente quando o motivo pode ser erro, filtro, falta de permissão ou ausência inicial. A mensagem deve refletir a causa real, sem culpar o usuário.

**Lacuna:** exemplos de design systems são orientação profissional. Cada aplicação precisa testar fluxos de falha reais, persistência, idempotência, sincronização e perda de conexão.

### 4.4 Desempenho percebido e responsividade

**Termos PT/EN:** desempenho percebido / perceived performance; carregamento / loading; responsividade / responsiveness; estabilidade visual / visual stability; feedback progressivo / progressive feedback; skeleton; latência / latency.

**Métricas oficiais de campo (Core Web Vitals):**
- LCP (Largest Contentful Paint): bom até 2,5 s.
- INP (Interaction to Next Paint): bom até 200 ms.
- CLS (Cumulative Layout Shift): bom até 0,1.
- Avaliação recomendada no percentil 75, segmentada por dispositivo.

Fontes: [web.dev — Core Web Vitals](https://web.dev/articles/vitals) · [Metodologia dos limites, atualizada em 7/05/2025](https://web.dev/articles/defining-core-web-vitals-thresholds).

**Lição concreta:** desempenho é também previsibilidade. Resposta imediata a controles, evitar deslocamento inesperado, mostrar progresso honesto e priorizar conteúdo útil. Skeleton não deve fingir que conteúdo já está disponível nem piscar sem necessidade.

**Limite:** Core Web Vitals são métricas de experiência web, não medida completa de satisfação, velocidade de tarefas ou qualidade do produto.

### 4.5 Privacidade, segurança e confiança

**Termos PT/EN:** minimização de dados / data minimization; privacidade por padrão / privacy by default; transparência / transparency; consentimento informado / informed consent; controle do usuário / user control; proveniência / provenance; retenção de dados / data retention.

**Orientação:** coletar apenas o necessário; explicar finalidade, compartilhamento e retenção; solicitar permissões no contexto em que fazem sentido; permitir revisar e revogar; proteger dados e estados sensíveis; oferecer exportação e exclusão compreensíveis.

**Fonte:** Apple HIG — Responsibility e Agency; FTC dark patterns report; W3C WSG 2026 sobre notificações e controle. Links nas seções anteriores.

**Lição concreta:** confiança é construída pela coerência entre o que o produto diz, faz, armazena e permite controlar. Uma tela de consentimento não corrige coleta excessiva ou escolhas enviesadas.

### 4.6 Notificações responsáveis

**Termos PT/EN:** notificação push / push notification; opt-in; preferência granular / granular preference; quiet hours; frequência / frequency; relevância / relevance; controle de interrupção / interruption control.

**Orientação:** notificar por evento útil e esperado, com opt-in explícito para o que é opcional, frequência controlável, agrupamento e horários configuráveis. Evitar reengajamento sem propósito, falsa urgência e notificações que apenas recuperam atenção para métricas internas.

**Fonte oficial:** [W3C Web Sustainability Guidelines — Avoid unwanted notifications (2026)](https://www.w3.org/TR/2026/DNOTE-web-sustainability-guidelines-20260728/). Documento de nota de trabalho; não é norma WCAG.

**Exemplo:** um aviso sobre tarefa ou evento que a pessoa pediu para acompanhar é diferente de um lembrete genérico enviado apenas porque ela não abriu o app.

## 5. Como avaliar qualidade sem confundir métricas

| Dimensão | Medida possível | O que não prova sozinha |
|---|---|---|
| Descoberta | sucesso em localizar tarefa, tempo, erros | satisfação global |
| Onboarding | conclusão da tarefa inicial, TTFV | valor duradouro |
| Ativação | proporção que alcança resultado definido | retenção saudável |
| Aprendizagem | retenção, transferência, precisão | minutos de uso |
| Foco | interrupções, retomada, erros, esforço percebido | flow garantido |
| Engajamento | participação relevante, conclusão voluntária | bem-estar |
| Retenção | retorno por coorte e motivo | ausência de compulsão |
| Acessibilidade | conformidade + testes com pessoas | experiência perfeita para todos |
| Desempenho | LCP, INP, CLS e métricas da tarefa | qualidade semântica |
| Confiança | compreensão de privacidade, controle, incidentes | segurança apenas por percepção |

Boas práticas de pesquisa:
1. Definir hipótese e resultado antes de escolher métrica.
2. Usar tarefa e população representativas.
3. Combinar telemetria com observação, entrevista e teste de usabilidade.
4. Segmentar por dispositivo, experiência, acessibilidade e contexto.
5. Registrar efeitos adversos e grupos prejudicados, não apenas médias.
6. Distinguir correlação, efeito experimental e opinião.
7. Fazer estudos longitudinais quando o fenômeno é hábito, aprendizagem ou retenção.
8. Publicar limites, versão, data, método e dados que sustentam a conclusão.

## 6. Glossário de busca e expansão

| Termo PT | Termo EN para busca |
|---|---|
| Primeiro valor | Time to First Value; Time to Value |
| Ativação | Product Activation; Activation Event |
| Retenção por coorte | Cohort Retention |
| Formação de hábito | Habit Formation; Behavior Change Techniques |
| Autonomia, competência e pertencimento | Self-Determination Theory; Basic Psychological Needs |
| Gamificação | Gamification; Gameful Design |
| Padrões obscuros | Dark Patterns; Deceptive Design |
| Carga cognitiva | Cognitive Load Theory; Working Memory |
| Custo de troca | Task Switching Cost; Switch Cost |
| Retomada de tarefa | Task Resumption; Resumption Lag; Memory for Goals |
| Foco sustentado | Sustained Attention; Vigilance Decrement |
| Fluxo | Flow Theory; Challenge-Skill Balance |
| Sobrecarga de escolhas | Choice Overload; Hick-Hyman Law |
| Estado vazio | Empty State; Zero Data State |
| Recuperação | Error Recovery; Undo; Resilience |
| Desempenho percebido | Perceived Performance; Core Web Vitals |
| Privacidade por padrão | Privacy by Default; Data Minimization |
| Notificação responsável | Notification Design; Notification Fatigue |
| Arquitetura da informação | Information Architecture; Findability |
| Descoberta progressiva | Progressive Disclosure; Discoverability |

## 7. Fontes principais e classificação

### Oficiais / normativas / orientação
- [Apple HIG — Design principles](https://developer.apple.com/design/human-interface-guidelines/design-principles) — atualização indicada em 8/06/2026; guideline oficial.
- [Apple HIG — Motion](https://developer.apple.com/design/human-interface-guidelines/motion) — guideline oficial.
- [Apple HIG — Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility) — guideline oficial.
- [Material Design 3](https://m3.material.io/) — sistema oficial Google.
- [Material 3 Adaptive releases](https://developer.android.com/jetpack/androidx/releases/compose-material3-adaptive) — release estável 1.3.0 em 7/10/2026.
- [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/) — recomendação W3C.
- [W3C WSG 2026](https://www.w3.org/TR/2026/DNOTE-web-sustainability-guidelines-20260728/) — nota de trabalho, não norma.
- [FTC dark patterns report](https://www.ftc.gov/news-events/news/press-releases/2022/09/ftc-report-shows-rise-sophisticated-dark-patterns-designed-trick-trap-consumers) — relatório institucional.
- [web.dev Core Web Vitals](https://web.dev/articles/vitals) — orientação e métricas de campo Google.

### Pesquisa primária, revisão sistemática e meta-análise
- [Digital Behavior Change Intervention Designs for Habit Formation (2024)](https://pubmed.ncbi.nlm.nih.gov/38787601/) — revisão sistemática.
- [Gamification, autonomy, relatedness and competence (2023/2024)](https://link.springer.com/article/10.1007/s11423-023-10337-7) — meta-análise e revisão sistemática.
- [Gamification in Asynchronous Online Learning (2026)](https://doi.org/10.24059/olj.v30i3.5188) — meta-análise de 28 estudos; considerar viés de publicação.
- [Leaderboards in higher education (2024)](https://doi.org/10.1111/jcal.13077) — revisão sistemática.
- [Task interruption and mental fatigue (2022)](https://pubmed.ncbi.nlm.nih.gov/35390668/) — estudo experimental com 34 participantes.
- [Task resumption after interruption (2008)](https://pubmed.ncbi.nlm.nih.gov/19102614/) — três experimentos.
- [Preparing to resume an interrupted task (2003)](https://doi.org/10.1016/S1071-5819(03)00023-5) — estudo experimental.
- [Challenge-skill balance and flow (2015)](https://doi.org/10.1080/17439760.2014.967799) — meta-análise de 28 estudos.
- [Micro-breaks meta-analysis (2022)](https://doi.org/10.1371/journal.pone.0272460) — 22 amostras, N=2.335.
- [Hick's law review (2018)](https://doi.org/10.1080/17470218.2017.1322622) — revisão teórica/empírica.

## 8. Limites e próximos passos de pesquisa do Archive

- Reexecutar inventário MCP e fazer leitura de bytes dos documentos históricos antes de declarar cobertura, ausência ou atualização.
- Comparar datas, versões e URLs canônicas; identificar links quebrados, duplicatas e fontes secundárias substituíveis por primárias.
- Registrar cada fonte com tipo (guideline, norma, paper, revisão, estudo de caso, produto), data, método, população, plataforma, achado, limitações e confiança.
- Em exemplos de produto, documentar versão/data/plataforma e a tarefa realmente observada.
- Procurar estudos longitudinais e replicações para gamificação, notificações, hábitos e bem-estar.
- Não transformar evidência educacional, mobile ou de desktop em regra universal.
- Não converter este documento em requisito, roadmap, feature ou implementação do Exams App sem uma decisão separada.

**Status de publicação:** documento criado em branch própria. O readback do arquivo deve ser feito antes de considerar a publicação verificada.
