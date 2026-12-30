# Sidebar

Navegação principal de uma aplicação: coluna recolhível e redimensionável, com cabeçalho, ações primárias, navegação por seções, rodapé e gaveta no mobile. Este documento separa duas coisas:

- **Parte 1, núcleo reutilizável.** Não conhece nenhum produto. Funciona em qualquer projeto, recebendo dados e slots.
- **Parte 2, configuração do Exams App.** Só dados e slots preenchidos para o nosso produto. Trocar esta parte não toca no núcleo.

Aparência: linguagem da documentação da Claude Platform (sem ícone por linha, títulos de seção em 14 px peso 600, linhas de 14 px, ativo com `surface-cream-strong`, hover com `surface-card`, borda hairline). Mapeamento das fontes e justificativas em `mapeamento-sidebars.md`.

---

# Parte 1. Núcleo reutilizável

## Anatomia (cinco faixas, todas opcionais exceto a navegação)

| Faixa | Slot | Conteúdo padrão |
| --- | --- | --- |
| Cabeçalho | `header` | seletor de contexto (o "space") com popover, e botão de recolher |
| Ações primárias | `primary` | botão de criar com menu, botão de busca e campo de filtro da própria barra |
| Navegação | `sections` | lista de seções; rola sozinha |
| Rodapé | `footer` | linhas utilitárias (lixeira, configurações, ajuda) e a linha do usuário |
| Barra de ícones | `iconBar` | atalhos só de ícone, com tooltip |

## Contrato de dados

```ts
type Sidebar = {
  contexts: { id: string; name: string }[];          // o "space"; reordenável
  activeContextId: string;
  primary?: { create?: MenuItem[]; search?: boolean; filter?: boolean };
  sections: Section[];
  footer?: { utilities?: Utility[]; user?: User; iconBar?: IconAction[] };
  state: 'ready' | 'loading' | 'empty' | 'error';
  persistence?: { get(key): unknown; set(key, v): void };  // quem consome decide onde salvar
};
type Section = {
  id: string; label: string;
  addLabel?: string;                  // se existir, mostra o botão "+"
  sortable?: boolean;                 // habilita ordenar manual ou alfabético
  items: Item[];
};
type Item = { id: string; label: string; href: string; badge?: number;
              children?: Item[]; actions?: MenuItem[] };
```

O consumidor fornece seções, itens, rotas, contadores, ações e persistência. O núcleo nunca importa nada do domínio.

## Estados da coluna

- **Aberta** (padrão 240 px, redimensionável de 160 a 360 px) e **recolhida** (0 px, fora da tela). O recolhimento é salvo só no desktop, por dispositivo.
- **Peek**: com a coluna recolhida, passar o mouse no botão ou na borda esquerda (300 ms para abrir, 150 ms para fechar) ou focá-los mostra a barra como camada flutuante (`surface-raised`, `shadow-popover`). Fecha com Esc ou clique fora e **nunca fixa nem salva** o estado. `open`, `peek` e `mobileOpen` são três estados separados.
- **Rail**: faixa fina clicável na borda, que alterna a barra. Some durante o peek.
- **Modo recolhido alternativo (opcional)**: `collapsible: 'offcanvas' | 'icon'`. O padrão é `offcanvas`. A trilha de ícones (`icon`, 48 px) existe para quem precisar, mas **não é o padrão**: a auditoria do Capacities nas branches `old-2` do notes-app avisa que prejudica a descoberta. Se usada, linhas viram só ícone com tooltip à direita e os cabeçalhos de seção somem.

## Redimensionar

Divisor com `role="separator"`, `aria-orientation="vertical"`, `aria-valuemin`, `aria-valuemax`, `aria-valuenow` e `aria-valuetext`.

- Arrastar muda a largura; passar de 160 px para a esquerda recolhe.
- Setas esquerda e direita mudam 16 px; Home e End vão a 160 e 360.
- **Duplo clique** (ou Enter e Espaço) volta a 240 px.

## Seções

- Cabeçalho é um botão real com `aria-expanded` e `aria-controls`; mostra **contador** de itens.
- **Menu da seção** (aparece no hover ou no foco do cabeçalho): ordenar manualmente, ordenar alfabeticamente, renomear, recolher todas, remover. Ordenar alfabeticamente nunca destrói a ordem manual; arrastar volta para manual.
- **Botão "+"** só quando a seção declara `addLabel`.
- **Seções personalizadas**: a linha "Adicionar seção" aparece ao passar o mouse na barra ou ao focar.
- **Filtro ativo**: seções recolhidas são ignoradas enquanto há texto, para não esconder resultados.
- **Estado salvo por contexto** (recolhidas, ordenação, nós dobrados). Trocar de space troca o estado.
- Ações escondidas ficam com `visibility:hidden` e `pointer-events:none`, nunca só `opacity:0`: um alvo invisível ainda clicável é defeito (registrado em `old-4`).

## Linhas

- Árvore com recuo de 14 px e **fio vertical** à esquerda dos subníveis; nós dobram com chevron e `aria-expanded`.
- **Contador** em badge (`tabular-nums`), sem `pointer-events`, com texto oculto ("pendentes").
- **Ações** (fixar, mais) aparecem no hover ou foco da própria linha, reservam o espaço para o rótulo não reposicionar; item ativo com `aria-current="page"`.
- **Menu de contexto** (botão direito, tecla Menu ou Shift + F10) com os mesmos comandos do botão "mais": abrir, abrir em nova aba, abrir no painel lateral, fixar, renomear, duplicar, copiar link, excluir.
- **Arrastar para reordenar** com indicador antes ou depois e a linha arrastada a 40 % de opacidade. **Equivalente por teclado**: `Alt` + seta para cima ou para baixo, com anúncio em região `aria-live`. Mover entre seções só se a seção permitir.
- **Tooltip** à direita, só quando o texto está truncado e sempre em botões só de ícone; aparece também no foco por teclado.
- Cada linha tem seu próprio hover, ativo e foco; cabeçalho e filhos nunca competem.

## Estados de conteúdo

`loading` (esqueleto com `aria-busy`), `empty` (mensagem com a ação que resolve) e `error` (`role="alert"` com "Tentar de novo"). O consumidor escolhe o texto.

## Cabeçalho: seletor de contexto

Popover com `role="dialog"` e lista com `role="listbox"`: campo de busca, estado "nenhum resultado", entradas **reordenáveis por arraste e por `Alt` + setas** (com alça visível), ✓ no ativo, e ações de criar e renomear. Esc fecha e devolve o foco ao botão.

## Rodapé

Linhas utilitárias (cada uma opcional): lixeira, configurações, ajuda com **submenu colapsável** (`aria-expanded`), e a **linha do usuário** com avatar, nome e menu (conta, configurações, alternar tema, sair). Abaixo, a **barra de ícones** com tooltip. Respeita `env(safe-area-inset-left)` e `env(safe-area-inset-bottom)`.

## Mobile (abaixo de 768 px)

Gaveta modal de até 300 px ou 86 % da tela, com scrim. O foco entra na gaveta e volta ao botão que a abriu, Esc fecha, o estado nunca é salvo, não há resize nem peek.

## Teclado

| Atalho | Ação |
| --- | --- |
| `Ctrl B` (`⌘ B`) ou `[` | recolher e abrir |
| `Ctrl K` | abrir a busca ou focar o filtro |
| `Ctrl Alt N` | menu de criar |
| `Esc` | fechar menu, popover, peek ou gaveta |
| `Alt ↑ ↓` | reordenar a linha ou o contexto focado |
| `← → Home End` no divisor | redimensionar |

Atalhos de uma tecla (`[`) são ignorados em campos editáveis e durante composição de IME. Os atalhos são configuráveis pelo consumidor.

## Acessibilidade

`aside` com nome ("Principal") contendo `nav`; botões de cabeçalho reais; menus com `role="menu"` e navegação por setas; anel de foco de 2 px em coral; contadores com texto oculto; mudanças de estado anunciadas em `aria-live="polite"`; `prefers-reduced-motion` desliga transições; nenhum comportamento depende só do hover (tudo tem equivalente por foco ou teclado).

## Persistência

O núcleo não escolhe onde salvar. Recebe `persistence.get/set` e usa as chaves `sidebar:open`, `sidebar:width` e, por contexto, `sidebar:<contexto>:closed`, `:sort`, `:folded`. Referência de origem: cookies `sidebar_state` e `sidebar_width` por 7 dias (notes-app, `old-10`).

---

# Parte 2. Configuração do Exams App

Tudo abaixo é dado e slot. Nada disso pertence ao núcleo.

- **Contexto** = *space* (o app não usa a palavra "workspace").
- **Ações primárias, menu Criar**: Questão, Simulado, Leitura (PDF), Flashcard, Concurso, Coleção.
- **Seções**: Fixados, Estudo (Questões, Simulados, Revisão com contador de pendentes), Leituras (com triagem por estágio), Concursos (árvore concurso → edição → cargo), **Tipos de objeto** (árvore; o usuário cria e edita tipos), seções personalizadas.
- **Rodapé**: Lixeira, Configurações, Ajuda.
- **Fora desta versão, entram depois como slots opcionais**: Explorar, Calendário, Tarefas, Grafo e status de sincronização. Existem nas branches antigas (`old-5` do notes-app e o protótipo), mas dependem de funcionalidades que o produto ainda não tem.

# Origem

- `notes-app@old-10`: `space-frame.tsx`, `domain/sidebar.ts` (peek, resize, persistência, gaveta).
- `notes-app@old-5`: `app-sidebar-sortable-dnd.tsx`, `app-sidebar-overview.tsx` (ordenação, menus, arrastar), `app-sidebar-object-type-studio.tsx`.
- `notes-app@old-11`: `exam-navigation.tsx`, `sidebar-user-menu.tsx` (estados e menu do usuário).
- `notes-app@old-2` e `old-4`: auditoria e evidências medidas do Capacities.
- `exams-app-antigo-2@dev`: `prototype/exam-app-0.1.1__index.html` (seções, switcher, rodapé, duplo clique no divisor).
- `shadcn-template@main`: `src/components/ui/sidebar.tsx` (vocabulário de slots, rail, tooltip só quando recolhida).
