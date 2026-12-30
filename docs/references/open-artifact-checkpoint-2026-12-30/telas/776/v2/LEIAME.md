# Perguntas no Chat — 776, versão 2

As oito capturas mostram a mesma página privada de demonstração com o Chat aberto. O navegador está em inglês. Todos os dados são fictícios.

| Resolução | Tema | Antes | Depois |
| --- | --- | --- | --- |
| 1440 × 900 | Claro | [Antes](antes-1440-claro.png) | [Depois](depois-1440-claro.png) |
| 1440 × 900 | Escuro | [Antes](antes-1440-escuro.png) | [Depois](depois-1440-escuro.png) |
| 390 × 844 | Claro | [Antes](antes-390-claro.png) | [Depois](depois-390-claro.png) |
| 390 × 844 | Escuro | [Antes](antes-390-escuro.png) | [Depois](depois-390-escuro.png) |

## O que conferir

Antes, o Chat mostra o estado da conversa. Depois, o botão do Chat indica três pendências. Duas perguntas e um recado aparecem no início da conversa. A primeira pergunta tem uma opção recomendada. Cada campo de resposta mostra o limite de 40.000 caracteres e permite anexar imagens. O recado oferece três respostas rápidas. O painel Dev continua ausente.

## Como foram feitas

Usei Playwright com Chromium padrão e servidores locais. Para o “antes”, reverti as diferenças do Shell e do servidor de páginas em cópias temporárias dos arquivos da base atual e gerei os componentes visuais dessa versão. Para o “depois”, usei os componentes compilados com a alteração. Mantive os mesmos dados, dimensões, tema e preferência de movimento reduzido em cada par. A página de teste declara `dev`, `db` e `assets`. A sessão representa o proprietário.
