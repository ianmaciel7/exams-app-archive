# Agent motion: reproducible expression and independent ambient timing

Date: 2026-12-30. Scope: original general design guidance for a fictional avatar; historical research reconciliation for #151 after #150. This does not reconstruct Grok Bot or establish platform-specific behavior.

## Evidence and limits

- Official product context: [xAI design case study](https://x.ai/news/designing-grok-bot), already cataloged in the professional benchmark. It motivates functional status feedback, not a measured animation contract.
- [Independent desktop study](https://github.com/ArvinYin1/grokbot-animation-anatomy): community research lead only; its landing page was reported accessible. The [linked explainer](https://grokbot.yin.wiki/) could not be re-opened on this recheck. No media, code, assets, exact values or geometric implementation copied.
- [Independent motion guide](https://ronglecat.github.io/grok-bot-avatar-engine/guide/motion): a separate public community guide, not an official product specification. It informs questions about variation and reproducibility; no claim of native equivalence or rights to reuse implementation.

## Transferable original proposals

1. Separate functional status from decoration. An ambient animation must never overwrite the text label or change the meaning of an agent's state; status updates stay legible when motion is off.
2. For a collection of avatars, vary the phase of optional ambient motion to reduce synchronized distraction; avoid replacing an explicit notification or accessibility cue with movement.
3. In an original animation system, use a reproducible test fixture so that a motion regression can be replayed and measured without relying on random timing. A deterministic QA fixture is not a claim that the native product uses the same mechanism.
4. Where an avatar becomes small, simplify expression and retain legible static state. Prefer cancelable motion and a reduced-motion static alternative. Preserve the current state if an animation is interrupted.

## Proposed acceptance (not executed)

Use newly authored geometric avatars and synthetic statuses. Verify static labels for each status; repeated replay gives the same fixture sequence; optional ambient phases do not change labels or obstruct reading; interruption keeps the final functional status; reduced-motion and smaller viewports retain equivalent state information. Record the source classification and test revision separately. These are test proposals, not performance, visual parity, or product-efficacy results.
