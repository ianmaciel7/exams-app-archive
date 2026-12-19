# roadmap.sh — estrutura de trilhas e geração por IA

Data de consulta: 2026-12-19. Síntese autoral de fontes públicas; não é proposta de produto nem avaliação experimental de aprendizagem.

## Estrutura
Trilhas por profissão (role-based roadmap) ou competência (skill-based roadmap) organizam tópicos navegáveis. Nós (nodes), grupos (groups/clusters), arestas (edges/connectors), subtópicos (subtopics) e ramos (branches) são categorias analíticas, não nomes confirmados do esquema atual. Uma ligação visual pode expressar sequência sugerida, associação, hierarquia ou alternativa; não prova pré-requisito obrigatório, bloqueio de navegação ou DAG. O mapa orienta descoberta; o detalhe do tópico fornece explicação breve e referências externas. Progresso registrado não prova domínio.

## Exemplo fictício autoral
```mermaid
flowchart TD
 A[Banco de dados] --> B[Modelo relacional]
 B --> C[Fundamentos SQL]
 C --> D[Consultas avançadas]
 C --> E[Transações]
 D -. opcional .-> F[SQL analítico]
```
Diagrama criado em 2026-12-19; não reproduz conteúdo do produto.

## Curadoria, armazenamento e editor
O repositório público atual nilbuild/developer-roadmap, ref master, contém roadmaps/, scripts/, readme.md, contributing.md e license. O README documenta roadmaps/<roadmap-slug>/content/<topic-slug>@<node-id>.md: o ID vincula o conteúdo ao tópico. A documentação de contribuição distingue correções textuais de mudanças estruturais discutidas em issues; aceita propostas textuais ou via editor visual. Os recursos são categorizados e limitados editorialmente a oito por tópico. O site oferece navegação por tópico e acompanhamento de progresso individual e em equipes. Não foram verificados esquema atual de grupos/arestas, banco de produção, fórmula de progresso, persistência, algoritmo de layout ou regras de bloqueio. Referência histórica secundária descreve src/data/roadmaps/ com JSON de nós e arestas; não é prova da arquitetura atual. SHA upstream não confirmado na pesquisa web.

## IA versus curadoria
A página pública de IA solicita descrição do objetivo e informa que detalhes adicionais permitem personalização. Oferece modalidades roadmap, course, guide e quiz. O vídeo oficial de 2025-07-22 descreve geração de mapa inicial e edição humana posterior, notas, compartilhamento e progresso. Curadoria oficial envolve comunidade e especialistas segundo o About; isso não demonstra revisão equivalente de cada saída de IA. Inputs adicionais como nível, tempo e conhecimentos prévios são exemplos plausíveis de descrição livre, não campos obrigatórios verificados. Não foram demonstrados prompt de sistema, modelo/provedor, backend, RAG, formato intermediário, algoritmo de layout, validação de ciclos, verificação de recursos ou qualidade pedagógica. Nenhuma geração autenticada foi executada.

## Licença
O arquivo license upstream estabelece restrições de redistribuição e uso pessoal; repositório público não implica licença permissiva. Este registro contém análise própria, links e exemplo fictício, sem copiar mapas ou arquivos.

## Índice PT/EN
Trilha de aprendizagem / learning path; mapa de competências / skill map; grafo de tópicos / topic graph; nó / node; grupo / cluster; aresta / edge; pré-requisito / prerequisite; sequência recomendada / recommended sequence; ramo opcional / optional branch; recurso de aprendizagem / learning resource; curadoria humana / human curation; geração de trilhas por IA / AI roadmap generation; editor visual / visual roadmap editor; acompanhamento de progresso / progress tracking; revisão humana / human review; validação pedagógica / pedagogical validation.

## Fontes públicas
- https://roadmap.sh/about/ — descrição e curadoria.
- https://roadmap.sh/frontend — exemplo de trilha e navegação pública.
- https://github.com/nilbuild/developer-roadmap — estrutura atual e README, master.
- https://github.com/nilbuild/developer-roadmap/blob/master/contributing.md — processo editorial.
- https://github.com/nilbuild/developer-roadmap/blob/master/license — licença restritiva.
- https://draw.roadmap.sh/ — editor referenciado na documentação.
- https://roadmap.sh/teams — editor e progresso.
- https://roadmap.sh/ai/roadmap — entrada pública e exemplos comunitários.
- https://roadmap.sh/premium — descrição pública de recursos de IA, sem contratação.
- https://www.youtube.com/watch?v=L2HZIHIgwOI — demonstração oficial publicada em 2025-07-22.
- https://deepwiki.com/kamranahmedse/developer-roadmap/3-user-progress-system — referência secundária histórica, não confirmação do estado atual.
