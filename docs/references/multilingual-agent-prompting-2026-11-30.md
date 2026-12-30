# Multilingual agent prompting — public research snapshot

Observed 2026-11-30. External references, not historical project evidence. Release dates not established for all tools; no installations or benchmarks performed.

- [cc-trans](https://github.com/midagedev/cc-trans): Claude Code mod with input/output translation, code preservation, preview and configurable providers.
- [herdr-polyglot](https://github.com/wazum/herdr-polyglot): Herdr input translation for multiple terminal agents, using DeepL or Google Cloud Translation.
- [hookglot](https://github.com/dai4uoy/hookglot): translation hooks, with token reduction as a stated goal, not independently verified.
- [claude-rephrase-hook](https://github.com/kalak-io/claude-rephrase-hook): prompt reformulation and optional output translation.
- [prompt-en listing, 10 November](https://www.claudecodeagents.com/mods/prompt-en): language coaching and translation display.
- [Learning When to Translate for Multilingual Reasoning](https://arxiv.org/abs/2606.02465), 1 June 2026: selective translation rather than universal translation; does not establish parity for Portuguese coding agents.

Proposal: compare Portuguese originals, English translations and hybrid prompts on identical agent tasks; measure tests, constraints, cost, latency, and translation errors. Preserve identifiers, commands and negations. Avoid sending secrets or proprietary code to external translation providers. No verified Antigravity-specific solution in this search.

## Mechanism follow-up — 2026-11-30

- cc-trans README: https://github.com/midagedev/cc-trans — live input preview, English submitted in place of original, display-layer response translation; default Haiku uses account access, optional OpenAI-compatible or local command engine; session cache; failures preserve original text. Portuguese compatibility described generically, not tested. Small third-party project, audit before installing.
- Herdr: https://github.com/wazum/herdr-polyglot — terminal input overlay, optional confirmation, translates before submission; code fenced or backticked is excluded; optional local command; no documented bidirectional output in reviewed README.
- https://github.com/AndrewK404/translate-hooks — `UserPromptSubmit` injects translation as additional context rather than replacing original; potential token overhead. No benchmark or installation performed.
