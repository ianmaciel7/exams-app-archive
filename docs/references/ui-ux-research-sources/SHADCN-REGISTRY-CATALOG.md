# Catálogo shadcn de 2026: interfaces de IA e registries

Verificação documental: 20/12/2026. Um catálogo consultável de componentes, não uma recomendação de adoção. Nenhum comando executado nem pacote instalado.

## Encontre pela intenção

| Busca PT / EN | Primeira referência | Cobertura e limites |
| --- | --- | --- |
| Cursor do agente, IA usando a interface, agent cursor, computer use, browser-use replay | [assistant-ui Elements → Computer use](https://www.assistant-ui.com/elements/computer-use) | Mostra uma tela fornecida pelo chamador, cursor, trilha e passo atual. A versão autônoma recebe passos e índice; a integração pode agrupar chamadas de ferramenta. Não executa comandos nem controla navegador. É a correspondência mais forte, não uma identificação definitiva do pacote lembrado. |
| Simulação de navegador, browser demo, typed URL, cursor click | [framecn → Browser Flow, entrada no catálogo](https://shadcnregistry.com/framecn), [upstream framecn](https://github.com/shadcn-labs/framecn) | Composição para demonstrar digitação de URL, carregamento, rolagem e clique simulado. Comando localizado em catálogo secundário; demo específica e disponibilidade do item não validadas nesta rodada. Exclua do fluxo de execução real. |
| Etapas do agente, logs, aprovação, parâmetros, tool trace, agent activity | [shadcn/ui → AI Elements](https://ui.shadcn.com/docs/ai-elements) | Padrões oficiais para chat, Tool, Plan, Reasoning, Task, Terminal e testes, compostos sobre componentes da biblioteca. Copiar o padrão documentado; não há um novo pacote de AI Elements a instalar. O antigo AI SDK Elements é uma fonte histórica distinta. |

## Instalação e licença: separar documentação de execução

- **Computer use:** `npx shadcn@latest add "@assistant-ui/elements-computer-use"`, documentado pelo fornecedor. [Licença do repositório assistant-ui: MIT](https://github.com/assistant-ui/assistant-ui/blob/main/LICENSE). A página também distingue o modo controlado por propriedades da integração com o runtime; nenhum serviço hospedado foi necessário para pesquisar. Dependências e licença do payload efetivo devem ser verificadas antes de instalar.
- **Browser Flow:** `npx shadcn@latest add @framecn/browser-flow`, encontrado na documentação de catálogo, não testado. [Licença do projeto framecn](https://github.com/shadcn-labs/framecn): MIT para código original; confirme o item e suas dependências, pois [há também uma oferta Pro](https://www.framecn.dev/about). Não pressuponha que todos os templates do catálogo sejam gratuitos.
- **AI Elements oficial:** siga a página do padrão e use somente os componentes exigidos pela receita. [Anúncio de migração](https://ui.shadcn.com/docs/changelog/2026-10-ai-elements) distingue composições atuais de wrappers antigos. [Licença MIT do upstream shadcn/ui](https://github.com/shadcn-ui/ui/blob/main/LICENSE.md). Nenhuma dessas referências concede acesso a uma ferramenta real, permissões ou histórico de execução.

## Índice de descoberta

| Família | Ponto de entrada | Termos de busca |
| --- | --- | --- |
| Primitivos e páginas | [shadcn/ui Blocks](https://ui.shadcn.com/blocks), [coss UI](https://coss.com/ui) | sidebar, app shell, sidebar-07, command, sheet, resizable, Base UI, Radix |
| Dados, organização e composição | [ReUI](https://reui.io/), [Dice UI](https://diceui.com/), [Kibo UI](https://www.kibo-ui.com/), [Tremor](https://www.tremor.so/docs) | data grid, data table, column picker, scheduler, sortable, kanban, charts |
| Interação e movimento | [Magic UI](https://magicui.design/docs), [framecn](https://www.framecn.dev/) | animated beam, cursor flow, browser flow, hover, press, demo |
| Busca transversal | [Diretório oficial e feed](https://ui.shadcn.com/docs/registry/registry-index), [Shoogle](https://shoogle.dev/mcp) | registry, source discovery, registries comunidade; Shoogle é ferramenta de descoberta, não um registry, e não foi conectado nesta verificação |

A leitura anterior registrou **673 nomes únicos** no [JSON oficial](https://ui.shadcn.com/r/registries.json), SHA-256 `43e9ee3a4e975c785c0976d71cbda123cdd224f79279898a24e550ad710446e6`. É o inventário bruto daquela coleta, não uma contagem de componentes auditados, prova de qualidade, licença individual ou medida de tendência. A página e o feed podem refletir caches distintos. O índice não cobre necessariamente GitHub registries não cadastrados nem ofertas privadas.

### Checklist de curadoria

Por item: maintainer + slug + versão/URL, plataforma e primitivas, licença do item, comandos documentados versus executados, estados e suporte a teclado/tema/reduced motion, custo fora do componente, e evidência de código/docs/demo. Não classificar como funcionalidade disponível só porque há um vídeo ou imagem. Para UI de execução de IA, manter separado o que foi solicitado, o que começou, o que requer aprovação e o que foi confirmado. Não confundir uma animação decorativa com telemetria.

**Cobertura:** diretório amplo, curadoria inicial por família e três equivalentes detalhados. Não há teste de instalação, validação visual nem inclusão no índice MCP histórico neste registro.
