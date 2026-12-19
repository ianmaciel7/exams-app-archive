# Product vision — Exams App

Índice de proveniência. Roadmap histórico, decisões aprovadas e escopo ativo são coisas diferentes. A data de commit não comprova aprovação pelo Ian. Não estão incluídas respostas pessoais, notas privadas nem dumps.

| Linha / tentativa | Fonte primária | Decisões datadas e limite da evidência |
|---|---|---|
| Tentativa 0 / board legado | `exams-app-antigo-2@54490fb3d56293f0a5ea654ab9020214e2c432f2`, `prototypes/board-exam-app/board.json` (original) e `prototypes/board-exam-app/BOARD.md` (gerado), bloco **e154** | O plano histórico vai de leitura de provas e referências, a navegação e domínio, 70 questões DATAPREV, coleções, treino e certificações. Não inferir data de aprovação nem considerar marcadores do quadro como estado atual. **PRD separado não localizado** nas refs recuperadas por nomes PRD/product-requirements. A visão rastreável é o board e `docs/board/boards/01-produto-e-dominio.md` @ `c081658580cdf73e46aa21dcfacb2efaee97b7a7`; não os renomeei para PRD. |
| Implementação histórica `exams-app-old` (número de tentativa não presumido) | `47f4fa36bcfa122adddfa43577ff4b2f530a6477:docs/adr/README.md`; memórias pontuais em `.serena/memories/` no commit `cc43fb998824101d68da7fad237fd5457986e1cb` | ADRs históricos registram decisões técnicas como stack Next.js/TS, base de UI, tema e Firebase. As datas/autoria devem ser consultadas em cada ADR; não são aprovação do escopo atual. |
| Tentativa 01 congelada | `exams-app-attempt-01@8de19825becb59f03b5e1362785b0bc5af687c4b` → `archive/attempt-01/artifacts/intent/doc/tabs/b12c3b0e-d7d8.json` e `archive/attempt-01/artifacts/spec/doc/tabs/ca1e2cca-0607.json` | **01/12/2026:** a Spec registra aprovação por Ian, derivada do Intent v0.2.0. **02/12/2026:** Spec v0.3.0 registra revisão da R4 para lista vertical paginada de dez questões, mantendo decisões 1B–8A; a data da revisão não é uma nova assinatura. |
| Ciclo ativo / Fatia 1 | Product Design Process e Product Specification do workspace privado; Fatia 1 como protótipo, não roadmap completo | **17/12/2026:** Ian restringiu os dados oficiais de estudo às provas reais DATAPREV 2026 e PPSA 2025; sem tratar QA/simulado como prova real. **19/12/2026:** pediu registrar referências visuais além da aparência padrão do shadcn; esse pedido não aprova alterar a Fatia 1. |

## Como confirmar

- Roadmap: `archive_read` com repo `exams-app-antigo-2`, SHA acima e `path="prototypes/board-exam-app/BOARD.md", offset=20000, limit=5500`; procure a marca `container e154`. Leia o `board.json` correspondente para a fonte canônica. `HEAD` não substitui um SHA histórico.
- ADRs: `archive_read` de `docs/adr/README.md` no SHA acima. Para memória técnica específica: `.serena/memories/memory_maintenance.md`, commit `cc43fb998824101d68da7fad237fd5457986e1cb`. Memórias diferentes exigem seu caminho e commit próprios.
- Spec: leia o caminho fixado e a linha de versão no JSON nativo. Se surgir um PRD independente da tentativa 0, adicione caminho, SHA e evidência de autoria no índice, mantendo este apontador para o board.
