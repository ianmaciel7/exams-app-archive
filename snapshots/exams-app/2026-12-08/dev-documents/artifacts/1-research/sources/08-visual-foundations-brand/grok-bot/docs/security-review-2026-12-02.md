# Grok Bot alternatives — preliminary security review

Date: 2026-12-02. Documentation-based qualitative assessment, not a vulnerability audit or proof of malware. No binaries executed, no dependency scans, no penetration tests. Ratings assume ordinary configurations and vary with deployment and privileges.

| Project | Indicative risk | Evidence and concerns |
|---|---|---|
| Rakazo | Moderate | [Secrets](https://github.com/elie222/rakazo/blob/main/docs/bot-secrets.md), [self-host secrets](https://github.com/elie222/rakazo/blob/main/docs/self-host-secrets.md), [self-hosting](https://github.com/elie222/rakazo/blob/main/docs/self-host.md): sandbox, database RLS, encrypted secrets; deployment configuration matters. |
| Errand | Moderate | [README](https://github.com/runta-dev/errand): OS-backed encryption, narrow Electron bridge, signed/notarized release workflow; Runta Cloud data custody remains a dependency. |
| BotRoster | Moderate to high | [README](https://github.com/mandarwagh9/botroster), [releases](https://github.com/mandarwagh9/botroster/releases): session-scoped approvals, shared machine and policy controls. |
| Orgo Teammates | High | [README](https://github.com/nickvasilescu/orgo-teammates): cloud machines and xAI/Orgo/Composio trust boundaries. |
| Hydo | High | [README](https://github.com/fortun8te/hydo), [Hermes security](https://github.com/NousResearch/hermes-agent/blob/main/website/docs/user-guide/security.md): local execution, Hermes approvals and profile separation; shared browser logins, profile separation not an OS sandbox. |
| OpenMausBot | High | [Approval levels](https://github.com/milind-soni/OpenMausBot/blob/main/docs/approval-levels.md), [README](https://github.com/milind-soni/OpenMausBot): Full Access default documented; CLI/server API keys stored in plaintext config. |
| OpenGrokBot | High | [README](https://github.com/nickylin/OpenGrokBot/blob/main/README.md): loopback binding, local settings.json for keys, local execution, unsigned macOS installer and no auto-update documented for v0.6.1. |

Prefer isolated disposable VM, no shared host folders or clipboard, test credentials with least privilege and spending limits, no access to production repositories or work accounts, explicit tool approvals, restricted outbound networking, pinned reviewed dependencies and release verification. For UI-only study use mock data without agents or external credentials. No evidence of malicious intent established; no independent audit verified. Some security policy page details could not be retrieved.
