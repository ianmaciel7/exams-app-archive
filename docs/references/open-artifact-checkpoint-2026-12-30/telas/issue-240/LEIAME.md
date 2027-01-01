# Capturas de tela — Issue #240

Comparação antes (`before`) e depois (`after`) das superfícies alteradas para preservar o comportamento nativo de links (`<a>` com `href` canônico) sem alterar a aparência atual inspirada no Claude.

## Linha de base (`before`)
- Worktree anterior no commit `f2edf6bc` (4 commits atrás do `main` atual `b3934a99`; nenhuma dessas 4 alterações modificou o layout das telas da biblioteca ou dos menus do Shell, portanto é uma linha de base fiel).
- Fixture descartável idêntica em `before` e `after`: 2 artefatos de página (`Architecture Notes`, `Quarterly Metrics`) e 2 pastas (`Design Docs`, `Archive`) servidos em `127.0.0.1` via daemon local temporário (encerrado após a captura).
- Capturas feitas com Playwright (Chromium), temas `light` e `dark`, larguras `1440px` (`1440×900`) e `390px` (`390×844`).

## Arquivos

### Biblioteca (abas `Artifacts` / `Settings` e cards/pastas)
- `before-library-light-1440.png` / `after-library-light-1440.png`
- `before-library-dark-1440.png` / `after-library-dark-1440.png`
- `before-library-light-390.png` / `after-library-light-390.png`
- `before-library-dark-390.png` / `after-library-dark-390.png`

### Configurações (abas e barra lateral / pílulas de navegação)
- `before-settings-light-1440.png` / `after-settings-light-1440.png`
- `before-settings-dark-1440.png` / `after-settings-dark-1440.png`
- `before-settings-light-390.png` / `after-settings-light-390.png`
- `before-settings-dark-390.png` / `after-settings-dark-390.png`

### Shell (menu de título, submenu `Switch artifact`, `All artifacts` e `Open in new tab`)
- `before-shell-menu-light-1440.png` / `after-shell-menu-light-1440.png`
- `before-shell-menu-dark-1440.png` / `after-shell-menu-dark-1440.png`
- `before-shell-menu-light-390.png` / `after-shell-menu-light-390.png`
- `before-shell-menu-dark-390.png` / `after-shell-menu-dark-390.png`

## Resultado visual
Nenhuma regressão visual: abas, barra lateral de configurações, pílulas no mobile (390px) e itens de menu do Shell mantêm exatamente a mesma tipografia, espaçamento, cores e contraste nos temas claro e escuro, agora renderizados como links semânticos `<a>` com `href` canônico.
