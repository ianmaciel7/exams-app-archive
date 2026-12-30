# Hierarchical multi-agent model routing

Research date: 2026-11-30. Scope: public official documentation, checked through Context7 and official web pages. This is external research, not historical project evidence or a runtime test.

- Codex: configure `agents.default_subagent_model`, `agents.default_subagent_reasoning_effort`, per-role TOML model/effort and explicit spawn overrides. Source: https://developers.openai.com/codex/multi-agent and https://github.com/openai/codex/blob/main/codex-rs/config/src/config_toml.rs
- Claude Code: custom agents select `model` and `effort`; per-invocation selection normally precedes role config, environment default, and inheritance. Force mode overrides model selection; built-in agents may have their own defaults. Sources: https://code.claude.com/docs/en/sub-agents and https://code.claude.com/docs/en/agent-teams
- Antigravity: Orchestrator mode pairs planner and executor with automatic handoffs; custom agents support tier selection. Plan and client availability vary. Sources: https://antigravity.google/docs/models and https://antigravity.google/docs/subagents and https://antigravity.google/docs/build-plugins/ and https://antigravity.google/docs/dynamic-workflows/

Recommendation (not vendor guarantee): delegate bounded low-risk work to economical models, reserve capable models for architecture, critical implementation, escalation and independent review. Avoid unnecessary parallel agents, constrain concurrency, track quality, token usage, latency and retries. No measured savings or account entitlement is asserted. This standalone record is not yet integrated into the allowlisted research index.
