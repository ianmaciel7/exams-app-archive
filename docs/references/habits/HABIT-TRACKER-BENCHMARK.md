# Acompanhamento de hábitos: referências de tela, componentes e regras

20/12/2026 · pesquisa pública, sem conta, instalação ou implementação. Pesquisa geral relacionada: [Fundamentos de apps](https://github.com/ianmaciel7/exams-app-archive/blob/fdfe5bba55ef65f4399cd25dbe81ff72b18627fc/docs/references/ui-ux-research-sources/fundamentos-de-apps-2026-12-19.md).

**Evidência:** visual = imagem do próprio fornecedor observada; documental = descrição pública; não verificado = não se conclui que exista nem que esteja ausente. As capturas são ligadas à fonte, não copiadas.

| App | Referência de tela e componentes | Lógica documentada | Não verificado |
| --- | --- | --- | --- |
| [Loop Habit Tracker](https://github.com/iSoron/uhabits) · Android | [Galeria do repositório](https://github.com/iSoron/uhabits/tree/dev/screenshots) como ponteiro público; não há medição de tela neste registro. | O projeto descreve metas em frequências flexíveis, pontuação de força do hábito, histórico e exportação CSV/SQLite. Pontuação e sequência não são o mesmo indicador. | Sem teste do fluxo de lançamento retroativo, correção ou efeito exato de pulos sobre a pontuação. |
| [Streaks](https://streaksapp.com/press/) · iPhone | Visual: captura oficial da tela de tarefas com duas colunas de anéis e ícones; captura de estatísticas com gráficos, contagem e melhor sequência. Dias e tendências ficam fora da visão rápida. | [Site oficial](https://streaksapp.com/) documenta tarefas com dias específicos, condições ligadas à Saúde e tarefas para interromper um hábito. O estado da meta não depende da mesma entrada para todos os tipos. | Sem verificar arranjo em outras plataformas, dimensões, motion, gesto/atalho de edição, acessibilidade ou efeito de pausa na sequência. |
| [Habitify](https://habitify.me/) | Visão diária e progresso como referências de produto; não houve inspeção de pixels. | [Ajuda oficial sobre pausa](https://intercom.help/habitify-app/en/articles/11597864-how-to-pause-or-cut-off-your-habits) distingue marcar um dia como pulado, escolher o período da pausa e arquivar para retirar da rotina. | Runtime, como desfazer e efeitos de cada caso nas estatísticas e nas plataformas não testados. |
| [Habitica](https://habitica.com/static/faq) | A FAQ distingue três grupos de tarefas: Habits, Dailies e To-Dos. Nenhuma tela logada foi inspecionada. | Habits representam ações repetíveis positivas e/ou negativas; Dailies vencem em dias agendados; To-Dos são pontuais. A penalidade da diária faz parte da mecânica de jogo, não equivale a falha de um objetivo de saúde/estudo. | Sem medir efeitos motivacionais nem validar a mecânica de dias sem atividade, fuso horário, descanso ou recuperação com sessão real. |

## Lógica para comparar sem misturar conceitos

- **Hoje / Today:** identificar quais ocorrências estão previstas para a data, qual já tem registro e qual não se aplica. Contrastar linha de registro rápido (Loop), anel com progresso (Streaks), grupos por tipo de tarefa (Habitica). Para mínimo de ações, medir da tela inicial até **registrar e corrigir**, não só até tocar no botão.
- **Recorrência / Schedule:** dias fixos, N vezes por período e quantidade acumulada são eixos distintos. Compare segunda/quarta/sexta, 3 sessões por semana e 60 minutos por semana como casos independentes; não atribua o último exemplo a um fornecedor sem documentação.
- **Calendário / Calendar history:** dia sem tarefa, tarefa pendente, concluído, parcial, pulado, pausado, falhou e ajuste retroativo são estados diferentes para investigação. A captura por si só não revela o denominador de porcentagem nem a regra de sequência.
- **Histórico e edição / Edit or backfill:** distinguir correção de uma ocorrência de mudança de agendamento futuro. Casos de teste de pesquisa: ontem atrasado, cancelar correção, pausa de uma semana, troca de fuso, mudança de meta no meio da semana. Registrar se há confirmação, desfazer e impacto em calendário/estatísticas. Nenhum desses casos foi executado nesta rodada.
- **Indicadores / Streak score:** separar sequência atual/melhor, frequência recente, tendência, quantidade e distância até a meta. Estado vazio, ausência planejada e falha não devem ser inferidos da mesma cor; investigar também texto, ícone e leitor de tela.

**Aliases PT/EN:** rastreador de hábitos, habit tracker, habit tracking, hoje, calendário de hábito, check-in diário, quick logging, meta por frequência, meta por quantidade, pausa, dia pulado, skip day, editar registro, backfill, sequência, streak, habit score, gamificação.

Amostra: quatro produtos. Uma fonte visual observada para Streaks e ponteiros públicos para os demais; não é uma verificação visual ou cobertura integral multiapp.
