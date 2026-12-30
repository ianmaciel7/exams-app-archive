# Chat sidebar references — 2026-12-18

Research leads, not a completed source audit or proof of ChatGPT parity.

- HextaUI: https://github.com/preetsuthar17/hextaui and https://hextaui.com/blocks/chat-sidebar — investigate collapsible navigation, nested projects, profile footer and motion. Full commercial block not audited.
- Chat Components: https://github.com/miskibin/chat-components — investigate composable session navigation, drag and drop, resizing and shadcn registry.
- Scrim UI: https://scrimui.dev/components/conversation-sidebar — investigate history, search, pinning and inline rename. Public repository not confirmed.
- ShadcnAgents: https://www.shadcnagents.com/stacks/chat-gpt — visual reference; commercial source not audited.
- Official baseline: https://ui.shadcn.com/docs/components/sidebar and https://ui.shadcn.com/blocks/sidebar.

## Selection and acceptance
Use official shadcn primitives where possible; verify Base UI compatibility, licenses and current source before reuse. Separate header/footer from scrolling navigation. Specify expanded, collapsed, hover peek, mobile, focus, keyboard, reduced motion, nested disclosure, overflow and persistence. Compare screenshots at identical viewport, theme and zoom; test interaction and accessibility. Do not claim pixel parity without evidence. Keep implementation, examples, registry and documentation synchronized. No complete source audit or runtime validation has been performed for this record.
