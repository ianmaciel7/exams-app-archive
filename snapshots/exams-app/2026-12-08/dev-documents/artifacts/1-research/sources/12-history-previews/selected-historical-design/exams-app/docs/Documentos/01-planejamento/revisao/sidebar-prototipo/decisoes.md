# Protótipo da sidebar: o que veio de onde

Arquivo: `prototipo-sidebar.html` (único, abre no navegador, sem instalar nada). Capturas em `capturas/` (claro/escuro, desktop 1280×800 e celular 390×844, estados). Conferido com Playwright em 23/11/2026: sem erros no console; arrastar reordenou a seção personalizada.

## Trazido de cada fonte

**exams-app-antigo-2 (prototype/exam-app-0.1.1)**
- Concursos em árvore (concurso → edição → cargo) com contador.
- Leituras com triagem por estágio (A ler, Lendo, Lidas).
- Tipos de objeto como árvore, com "Ocultar da barra".
- Seções personalizadas e linha "Adicionar seção" que aparece no hover da barra.
- Cabeçalho de seção com contador, menu ⋯ (ordenar manual ou alfabética) e "+".
- Arrastar com indicador antes/depois.
- Rodapé com Grafo, Lixeira e Ajuda (submenu colapsável).
- Atalhos Ctrl+K (busca), Ctrl+Alt+N (Novo), Ctrl+B; duplo clique no divisor volta à largura padrão; safe-area.
- Itens de menu "Abrir em nova aba" e "Copiar link do objeto".

**notes-app old-4 / old-5**
- Botão Novo abre a lista de tipos de objeto com busca.
- Chip de ícone colorido por tipo (um SVG por tipo) e contador.
- Menu ⋯ e botão direito: no tipo, Criar, Novo a partir do modelo, Fixar, Configurações do tipo, Importar; no item, Renomear (F2 ou duplo clique, inline), Fixar/Desafixar, Duplicar, Mover para a lixeira.
- Fixados (reordenáveis; arrastar um item para Fixados fixa).
- Lixeira com Restaurar e Excluir de vez, e "Desfazer" no aviso.
- Reordenar por teclado (Alt+↑/↓), além do arraste.

**notes-app old-10**
- Recolher off-canvas, peek ao parar o mouse na borda esquerda (300 ms abre, 150 ms fecha).
- Redimensionar por arraste e por teclado (160–360, padrão 240, passo 16), Home/End.
- Atalho `[`, gaveta modal no celular com Esc e fundo escurecido.

**notes-app old-11**
- Space switcher com busca, marcação do atual, criar space (diálogo), configurações do space; Ctrl+1..9 troca.
- Menu do usuário (conta, configurações, tema, atalhos, sair) e alternar tema no rodapé.
- Estados carregando (skeleton), vazio (com Novo) e erro (`role="alert"`, Tentar de novo).

## Decisões tomadas sem perguntar
- Menus e popovers são `position: fixed` e presos à janela, para não cortarem na borda da sidebar (problema visto no protótipo anterior).
- Tooltip só em botão só de ícone, à direita.
- No celular as ações da linha (fixar, ⋯) ficam sempre visíveis, porque não há hover.
- Arrastar só reordena no mesmo nível; soltar numa seção personalizada cria um atalho; soltar em Fixados fixa.
- Ordenação alfabética bloqueia o arraste e avisa.

## Ficou de fora e por quê
- **Explorar, Calendário e Tarefas** (old-5): presumem agenda e tarefas que o produto ainda não tem (dúvida aberta no mapeamento).
- **Status de sincronização** no rodapé: depende de backend.
- **Object type studio completo** (criar tipo com ícone e cor): só um placeholder em "Configurações do tipo" e no "+" de Tipos de objeto.
- **Modo trilha de ícones** ao recolher: mantido off-canvas com peek, como recomendado na auditoria do old-2.
- **Reordenar spaces por arraste**: só por Alt+↑/↓ dentro do switcher.
