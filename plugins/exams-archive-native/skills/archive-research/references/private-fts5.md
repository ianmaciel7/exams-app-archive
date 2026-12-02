# Pesquisa histórica centralizada — 2026-11-30

A única fonte canônica do acervo é `ianmaciel7/exams-app-archive`. O antigo Notes App é uma origem histórica, não um serviço de consulta ativo. Não recrie nem escreva na fila antiga.

## Consulta remota de leitura
1. Confirme acesso e visibilidade do arquivo via GitHub conectado. Leia `reports/FULL-INDEX.json`, `reports/ARCHIVE-STATUS-2026-11-24.md`, `reports/CENTRAL-ARCHIVE-2026-11-24.md`, `inventory/` e os documentos/referências públicos pertinentes. Leia arquivos conhecidos pelo caminho e ref explícitos.
2. Para descoberta, liste releases via GitHub; a release indicada em FULL-INDEX.json contém o índice de mensagens de commit, caminhos e imagens, não o conteúdo integral. Se houver executor autorizado, use a CLI existente e verifique SHA-256. Sem executor ou suporte a binários, use os relatórios e inventários acessíveis e indique a cobertura parcial.
3. A busca integral de conteúdo privado NÃO está disponível remotamente até existir um executor privado autorizado com o índice restaurado. A antiga fila do Notes retornou 404. A Action do arquivo central exige repositório privado e não deve ser acionada enquanto público. Nunca escreva consultas, resultados, índices ou dados privados em branches, logs, releases públicas ou Pages.
4. Os quatro pacotes centrais GPG devem ser preservados. A recuperação requer chave local autorizada e verificação de hashes. Não solicite a frase secreta em chat, não a inclua em comandos, logs ou arquivos públicos.

## Classificação e acesso seguro
A auditoria de 24/11 (Actions runs 45438524406 e 45439814107) encontrou candidatos a segredos; não confirmou validade. O Notes teve 38 candidatos; Exams App 6; Exams App Old 29; Antigo 2 3; shadcn-template 8; shadcn-firebase-template 17. Binários e blobs grandes foram excluídos; dados pessoais, screenshots, logs e metadados ainda exigem revisão. Não classifique backups como seguros com base nessa triagem.
Em ambiente privado autorizado, restaure cópias temporárias, escaneie todas as refs e extraia documentos, imagens e logs com cobertura registrada. Revise candidatos, revogue/rotacione credenciais reais, produza um corpus derivado sanitizado com proveniência por SHA e teste de não vazamento antes de qualquer publicação. Preserve originais cifrados; não publique bundles ou índices brutos. Publique apenas conteúdo explicitamente aprovado para exposição pública. Se a chave/executor não estiver disponível, reporte o bloqueio; não alegue que a pesquisa integral foi restaurada.

As operações históricas content_search, linked_context, context_pack, get_evidence e graph_neighbors só podem ser declaradas disponíveis após teste real em executor autorizado; exija ok:true, ID, index_release e index_checksum, e diferencie metadados de bytes recuperados.
