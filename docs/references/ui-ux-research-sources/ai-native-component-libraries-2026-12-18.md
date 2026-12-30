# AI-native component libraries — 2026-12-18

Incremental source register, not a code audit. Keep existing shadcn/Base UI stack; study alternatives without automatically installing them.

## Verified documentation findings
- https://coss.com/ui — Base UI + Tailwind, source-owned components used for Cal.com. Composer supports growing input, persistent actions, optional mentions/slash commands. Command combines Dialog and Autocomplete; Drawer supports gestures, snap points and nesting. Study keyboard, focus, mobile and reduced motion before adoption.
- https://x.ant.design/components/introduce/ — Ant Design X 2.10.0, React/TypeScript, atomic conversation components, RICH interaction paradigm, theme customization, separate X SDK and Markdown. Study composition without importing entire design system.
- https://developers.openai.com/api/docs/guides/chatkit — embeddable chat, attachments, interactive widgets and tool calls. Agent Builder ended 2026-11-30; ChatKit remains available via custom server integration. Authenticate users and restrict thread/file access. Not evidence of internal ChatGPT component source.
- https://github.com/gravity-ui/aikit — SDK-agnostic atomic chat UI library; TypeScript, theming and customization.
- https://github.com/lobehub/lobe-ui — open-source AIGC UI library.
- https://github.com/assistant-ui/assistant-ui — TypeScript/React AI chat library.
- https://github.com/CopilotKit/CopilotKit — agent frontend and generative UI stack.
- https://github.com/a2ui-project/a2ui — streamed layout data rendered by native components across platforms; distinguish protocol from visual kit.
- https://github.com/ag-ui-protocol/ag-ui — agent-user interaction protocol, not visual design system.

## Further source candidates (not audited)
https://www.prompt-kit.com/ (access failed), https://mui.com/x/react-chat, https://createui.co/, https://www.boardui.com/, https://widgets.chatkit.studio/, https://github.com/danny-avila/LibreChat, https://github.com/lobehub/lobe-chat, https://github.com/open-webui/open-webui, https://github.com/huggingface/chat-ui, https://github.com/ChatGPTNextWeb/ChatGPT-Next-Web, https://github.com/ItzCrazyKns/Perplexica, https://github.com/enricoros/big-AGI, https://github.com/onyx-dot-app/onyx, https://github.com/janhq/jan, https://github.com/Mintplex-Labs/anything-llm, https://github.com/langgenius/dify.

## Reusable evaluation contract
Index composer, conversation navigation, message actions/branches, streaming, tool status, approvals, citations, attachments, artifact preview, generative widgets and recovery separately. For each capture source URL and commit, license, dependency versions, anatomy, states, keyboard/focus, screen reader announcements, reflow, motion/reduced motion, error/cancel/retry, and evidence from runtime tests. Do not assert visual parity or absence of legacy dependencies without inspecting source and running tests. Deduplicate against existing AI-native taxonomy. No product code changed. Plugin publication remains separate.
