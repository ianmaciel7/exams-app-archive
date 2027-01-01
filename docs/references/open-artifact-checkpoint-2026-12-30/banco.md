# Banco de dados e arquivos dos artefatos (só o formato, sem dados)

Lido em 30/12/2026 23:00 UTC, só leitura. **Nenhuma linha do banco foi copiada, nem amostra**: este repositório é
público, e o banco guarda documentos, conversas, sessões e acessos. Nada foi exportado ainda; o dono decide onde a
cópia fica (precisa ser privado).

## Onde os dados moram

| Lugar | O que guarda | Tamanho |
| --- | --- | --- |
| D1 `open-artifacts` (Cloudflare) | o catálogo: usuários, pastas, artefatos (ficha), chat, links, tokens, auditoria | 6,76 MB, 47 tabelas, migrações 1 a 33 (sem 4 e 30) |
| Durable Object `ArtifactObject` (binding `ROOMS`) | **os arquivos de cada artefato**, um objeto por artefato, em SQLite próprio | 119 artefatos no catálogo; tamanho não lido (sem API de conta) |
| Durable Object `SiteHubObject` (binding `HUB`) | eventos, presença, fluxos da página inicial | passageiro, não precisa de cópia |
| KV, R2 | nada (KV sem namespaces; R2 desligado na conta) | 0 |
| Segredos do Worker | chaves de assinatura, chave do dono, segredos de login | não se exportam; ficam no cofre do dono |

Importante: **exportar o D1 não leva o conteúdo dos artefatos.** O D1 tem a ficha (nome, dono, pasta); os arquivos
estão nos Durable Objects.

## Tabelas e contagem de linhas (D1)

| Tabela | Linhas | | Tabela | Linhas |
| --- | --- | --- | --- | --- |
| outbox | 3016 | | artifact_chat_members | 7 |
| audit | 1858 | | identities | 1 |
| mcp_seen | 161 | | users | 1 |
| links | 135 | | site | 1 |
| artifacts | 119 | | pins | 1 |
| mcp_creations | 77 | | artifact_chat_wakes | 1 |
| oauth_codes | 51 | | schema_migrations | 31 |
| artifact_chat_deliveries | 23 | | agent_tokens | 12 |
| oauth_clients | 23 | | oauth_grants | 10 |
| sessions | 23 | | folders | 10 |
| artifact_chat_messages | 21 | | | |

Vazias (0 linhas): account_conversation_deliveries, account_conversation_members, account_conversation_messages,
account_conversations, archive_import_requests, artifact_chat_images, artifact_chat_marks, artifact_chat_reactions,
artifact_chat_wake_subscriptions, device_codes, folder_grants, folder_guests, folder_links, folder_notes, folder_pins,
grants, guests, mcp_event_deliveries, mcp_event_subscriptions, plugin_kv, projects, request_states,
type_package_chunks, type_packages, type_skills, types.

O esquema (CREATE TABLE) está no código público:
`packages/host/src/core/catalog/schema.ts` e `packages/host-cloudflare/src/d1.ts` no commit fixado.

## Como exportar (pronto, NÃO executado)

Precisa de um token da Cloudflare com D1 e de um destino privado. Sem custo novo.

```bash
# 1. Marcar o ponto no tempo (o D1 já guarda 7 dias no plano grátis, 30 no pago)
npx wrangler d1 time-travel info open-artifacts

# 2. Catálogo inteiro para um arquivo SQL. Atenção: enquanto roda, o banco não atende o site (segundos, com 6,76 MB).
npx wrangler d1 export open-artifacts --remote --output=catalog-2026-12-30.sql

# 3. Arquivos dos artefatos: não existe exportação de conta para Durable Objects.
#    Cada artefato sai pelo próprio site: aba Export > "Whole folder (.zip)", ou por um computador ligado
#    (a cópia de trabalho é completa). São 119; dá para roteirizar pela ferramenta de agente (Artifact export).
```

Depois de exportar: apagar do `catalog.sql` nada; guardar inteiro, mas só em lugar privado. As tabelas `sessions`,
`agent_tokens`, `oauth_*`, `links` e `identities` dão acesso à conta: tratar o arquivo como senha.

## Como restaurar

```bash
# Voltar o mesmo banco a um minuto anterior (não precisa de arquivo)
npx wrangler d1 time-travel restore open-artifacts --bookmark=<o do passo 1>

# Ou subir a cópia num banco novo e apontar o Worker para ele
npx wrangler d1 create open-artifacts-restaurado
npx wrangler d1 execute open-artifacts-restaurado --remote --file=catalog-2026-12-30.sql

# Artefatos: importar cada zip de novo (artifacts.import, ou pelo computador ligado).
```

Limites conhecidos: um artefato apagado de vez não volta com a restauração do D1 (o objeto some); números muito
grandes podem perder precisão na exportação; os segredos do Worker precisam ser postos de novo num Worker novo.

Fontes: conector da Cloudflare (lista de bancos, `sqlite_master`, `COUNT(*)`), `deploy/cloudflare/README.md` (seção
"Backup and export") e `wrangler.jsonc` do Open Artifact, documentação da Cloudflare "Import and export data" e
"Time Travel" (lida em 30/12/2026).
