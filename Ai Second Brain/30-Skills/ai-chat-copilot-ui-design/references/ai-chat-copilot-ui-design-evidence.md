---
status: draft
owner: vault-owner
created: 2026-12-21
last_verified: 2026-12-21
review_by: 2027-03-21
risk: R0
tags:
  - skills
  - references
  - ai
  - frontend
  - security
sources:
  - https://ai-sdk.dev/docs/ai-sdk-ui/overview
  - https://ai-sdk.dev/docs/ai-sdk-ui/chatbot-tool-usage
  - https://owasp.org/www-project-top-10-for-large-language-model-applications/
  - https://genai.owasp.org/llm-top-10/
---

# AI Chat and Copilot UI Design Evidence

Verified: 2026-12-21

## Verified Primary Sources

- [AI SDK UI Overview](https://ai-sdk.dev/docs/ai-sdk-ui/overview) documents framework-agnostic UI abstractions (`useChat`, `useCompletion`, `useObject`) for managing chat message streams, loading/error states, and streamed structured JSON objects on the frontend.
- [AI SDK UI — Chatbot Tool Usage](https://ai-sdk.dev/docs/ai-sdk-ui/chatbot-tool-usage) documents three tool-execution modes in chat UIs: automatically executed server-side tools, automatically executed client-side tools (`onToolCall` + `addToolOutput`), and tools requiring user interaction (such as confirmation dialogs) represented as typed tool parts in an assistant message's `parts` array.
- [OWASP Top 10 for Large Language Model Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/) and [OWASP GenAI Security Project — 2025 Top 10 for LLMs and Gen AI Apps](https://genai.owasp.org/llm-top-10/) define the 2025 risk taxonomy directly relevant to chat/copilot UIs:
  - `LLM01:2025 Prompt Injection`
  - `LLM02:2025 Sensitive Information Disclosure`
  - `LLM05:2025 Improper Output Handling`
  - `LLM06:2025 Excessive Agency`
  - `LLM07:2025 System Prompt Leakage`
  - `LLM09:2025 Misinformation`
  - `LLM10:2025 Unbounded Consumption`

## Design Recommendations vs. Verified Facts

- **Verified facts:** The AI SDK UI hook abstractions and typed message-parts tool flow (server-side, client-side, and user-interaction confirmation tools) and the OWASP 2025 LLM Top 10 risk identifiers above are directly verified from the official docs on 2026-12-21.
- **Engineering recommendations:** Enforcing server-side approval tokens for R2/R3 HITL actions, restricting generative UI to an allowlist of schema-validated components, blocking unapproved Markdown image URLs to prevent data exfiltration, and visually separating untrusted model content from system approval chrome are established security and UX recommendations.

## Interpretation Boundaries and Safety Notes

- All sources above are R0 reference documentation. Adopting AI SDK UI, Markdown renderers, HTML sanitizers (such as DOMPurify), or UI component libraries requires exact-version R2 dependency review.
- Never rely solely on client-side confirmation dialogs to enforce authorization for R2/R3 tool calls; server-side authentication, authorization, and approval verification remain mandatory.
