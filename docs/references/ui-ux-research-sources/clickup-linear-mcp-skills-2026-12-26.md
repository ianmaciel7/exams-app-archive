# ClickUp e Linear — MCP, skills e descoberta de capacidades

**Data de consulta:** 2026-12-26. Pesquisa de referência, não requisito aprovado de produto. Complementa [ClickUp: auditoria histórica](clickup-coverage-audit-2026-11-27.md) e [inventário](clickup/README.md); não altera snapshots, aplicações ativas ou conteúdo real. [Registros estruturados](clickup-linear-mcp-skills-2026-12-26.json).

**Evidência:** M = retorno real de consultas autenticadas e somente leitura em conectores da plataforma, sanitizado; D = documentação oficial; U = hipótese ou comportamento não validado. Os totais de ferramentas são a superfície exposta nesta sessão, não uma medida de qualidade, cobertura universal ou autorização. Nenhuma criação, atualização, exclusão, chamada paga ou operação de UI foi executada nesta coleta. Nenhum identificador de conta, credencial, objeto real ou consulta privada é armazenado aqui.

| Capacidade | Evidência ClickUp | Evidência Linear |
|---|---|---|
| Descoberta | M: 83 definições, 62 pares principais modelo/operação em 24 modelos, mais suboperações. | M: 190 definições; DescribeEntityTypes retornou Issue, Comment, Project e UserSkill. |
| Estrutura | M: get_schema retornou relações ER entre task, list, doc/page, channel, status e entidades relacionadas; cql.query possível na descrição, não executada. | M: esquema de Issue oferece campos, relações, pai/subissues, comentários e histórico; projeção seletiva, paginação e grep disponíveis no contrato. |
| Skills | M: search_skills retornou 0 em um workspace; descrição apresenta versão, subskills, arquivos e status draft/active/disabled. CRUD somente anunciado. | M: ReadSkillGuide entity-filtering retornou guia interno; custom-views está anunciado, sem leitura neste teste. ListUserSkills pessoal retornou zero, não prova ausência de skills de equipe. |
| Gratuidade | D: Free Forever 100 chamadas/pessoa/24h móveis, initialize e tools/list excluídos, sem AI Super Credits; OAuth. | D: MCP incluído no Free; 250 issues e 2 equipes, limites de API e recursos tarifados separados. |

**Distinção importante:** o catálogo do conector autenticado da plataforma pode expor operações que a documentação pública do servidor remoto do fornecedor não expõe (inclusive operações com nomes de exclusão). Não conclua que a mesma operação existe no MCP remoto nem que aquela conta pode executá-la. Nenhuma exclusão foi testada.

## Critérios transferíveis (propostas, não implementação)

1. Descoberta sob demanda com esquema tipado, relações e campos selecionáveis; visibilidade definida por autorização, não pelo catálogo.
2. Skills internas separadas de skills do usuário/equipe; metadados resumidos, leitura do documento sob demanda, versões e hierarquia quando aplicável.
3. Consultas com filtros tipados, validação de operadores, paginação, seleção explícita de campos e relações; nunca aceitar filtros de forma irrestrita.
4. Escrita e exclusão protegidas por autorização fresca, conflito de versão, recuperação e confirmação pertinente. Testes negativos e fixtures descartáveis; nada em dados reais.
5. Cota e custo visíveis; invalidar caches de autorização e de esquema quando versões ou permissões mudarem.

A evidência aqui é de contratos/discovery, não de experiência visual. Para comprovar UI, recolher pixels originais em contexto e realizar o gate visual; para afirmar paridade funcional, executar testes reais por ação e permissão com dados fictícios.

## Fontes primárias (consulta 26/12/2026)

- [ClickUp — Supported MCP tools](https://developer.clickup.com/docs/mcp-tools) — documentação oficial; apenas link e síntese própria.
- [ClickUp — Connect an AI assistant to ClickUp MCP](https://developer.clickup.com/docs/connect-an-ai-assistant-to-clickups-mcp-server) — documentação oficial; apenas link e síntese própria.
- [Linear — MCP server](https://linear.app/docs/mcp) — documentação oficial; apenas link e síntese própria.
- [Linear — Pricing and plan limits](https://linear.app/pricing) — documentação oficial; apenas link e síntese própria.

O Context7 foi consultado na frente de pesquisa antes de complementar com as páginas oficiais; os dados M vêm da descoberta e das respostas do conector autenticado, não do Context7. A superfície e os limites são dinâmicos; reconfirmar antes de integrar.
