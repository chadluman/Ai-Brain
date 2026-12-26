---
name: ai-chat-copilot-ui-design
description: Use when building conversational AI chat, copilot, or agentic product UIs covering thread state, tool-call progress, human-in-the-loop approvals, generative UI, citations, and safe output rendering.
---

# AI Chat and Copilot UI Design

## Outcome

Produce a trustworthy, accessible, and secure conversational or copilot UI where users can track multi-step tool execution, explicitly approve consequential actions, inspect grounded citations, recover cleanly from errors or cancellations, and remain protected from XSS and prompt-injection UI abuse.

## Required Inputs

- Interaction surface: standalone chat, inline copilot/sidebar, or multi-step agent workspace, plus persistence needs (ephemeral session vs saved threads across reloads/devices).
- Capabilities exposed to the model: read-only retrieval, structured UI cards/widgets, client-side tools, and server-side tools—classified by risk level (R0–R3).
- Grounding and verification needs: whether responses cite documents/URLs/records and how users verify or edit generated outputs before acting on them.
- Target client stack, accessibility requirements ([Web Accessibility Review](../web-accessibility-review/SKILL.md)), and security boundaries ([Web App Security Review](../web-app-security-review/SKILL.md)).

## Workflow

1. **Build on the streaming foundation rather than reinventing it.** Delegate transport choice, partial-token rendering, server-side budgets, and stream cancellation mechanics to [AI Streaming Web Design](../ai-streaming-web-design/SKILL.md), and delegate backend tool orchestration and policy rules to [AI Agent Workflow Design](../ai-agent-workflow-design/SKILL.md) and [AI Runtime Governance](../ai-runtime-governance/SKILL.md).
2. **Model thread state with typed message parts.** Represent assistant turns as ordered, typed parts (text segments, tool calls, tool results, citations, structured UI payloads, and terminal status) rather than concatenating raw strings:
   - Separate optimistic user messages, in-flight streaming turns, and persisted server-confirmed messages with stable client/server IDs so retries and reloads do not duplicate turns.
   - Make stop, regenerate, edit-and-branch, and retry states explicit, and never auto-replay a non-idempotent tool call on retry or reconnect.
3. **Render tool-call and multi-step progress transparently.** Show concise, human-readable status for each tool invocation (pending, running, awaiting approval, succeeded, failed) with collapsible detail views for inputs/outputs when helpful, while redacting secrets, internal prompt instructions, and unauthorized data.
4. **Gate consequential actions with human-in-the-loop (HITL) approval surfaces.** Align with OWASP `LLM06:2025 Excessive Agency`:
   - Pause execution before any R2/R3 action (external messages, payments, writes/deletes, permission changes, or code execution) and render a dedicated confirmation card showing the exact action, target, parameters, and reversible/irreversible impact.
   - Enforce the approval check **on the server** using a bound action token or server-side state machine—never trust a client-only UI flag to authorize tool execution.
   - Support approve, edit-parameters, and reject paths cleanly, feeding the user's decision back as a structured tool result.
5. **Use schema-validated structured and generative UI.** When rendering interactive cards, forms, tables, or charts from model output, validate payloads against strict schemas ([AI Prompt Structured Output Design](../ai-prompt-structured-output-design/SKILL.md)) and map them to a fixed allowlist of reviewed application components. Never execute arbitrary model-generated HTML, JSX, or JavaScript in the browser.
6. **Design honest citation and source attribution UX.** Attach citations to specific claims or spans using server-verified source identifiers (document ID, title, verified URL, and excerpt) rather than letting the model invent arbitrary links. Distinguish retrieved source evidence from model synthesis, and warn users when an answer is ungrounded or a cited source could not be verified.
7. **Treat all model output as untrusted input in the browser.** Align with OWASP `LLM01:2025 Prompt Injection` and `LLM05:2025 Improper Output Handling`:
   - Render Markdown through a strict sanitizer (disable raw HTML passthrough, block `javascript:`/`data:` URL schemes, and neutralize image/link exfiltration such as unapproved external tracking pixels in Markdown images).
   - Visually separate untrusted model/retrieved content from trusted system chrome and approval controls so prompt-injected text cannot spoof system banners, buttons, or authorization prompts.
   - Ensure keyboard navigation, focus management, and ARIA live-region announcements keep streaming updates, tool cards, and approval dialogs accessible without hijacking scroll or focus.

## Mental Models, Expectations, and Trust

See [UX Psychology Principles](../ux-psychology-principles/SKILL.md) for the underlying principles.

- **Familiar conventions (Jakob's Law):** Keep recognizable chat patterns such as a message composer, send and stop controls, message history, and clear speaker distinction, so users can focus on their task.
- **Intent-based interaction (Tesler's Law):** Natural language moves complexity into the system but hides available actions. Show example prompts, suggested next actions, or capability hints, and keep direct controls for frequent tasks.
- **Response time (Doherty Threshold):** Acknowledge a submitted prompt immediately and show streaming text or step progress; long tool runs should show what is happening rather than an idle screen.
- **Calibrated trust:** Do not present generated output as more certain than it is; pair confidence cues with citations and verification paths, and make AI-generated content identifiable.
- **Peaks and endings:** Errors, refusals, cancellations, and completed actions shape how users remember the assistant; make them clear, recoverable, and specific.
- **Ethical boundaries:** Avoid engagement loops, guilt-based prompts, or designs that encourage emotional dependence; see [Ethical UX Design](../ethical-ux-design/SKILL.md).

## Safety and Scope

- Never render unsanitized HTML, arbitrary Markdown image URLs to untrusted third-party origins (which can exfiltrate conversation data via query strings), or model-generated executable code.
- Client-side UI confirmation is a UX surface, not a security boundary by itself; the backend must independently authenticate the user, authorize the target resource, and verify approval for R2/R3 tool calls.
- Never display raw system prompts, internal tool schemas with secrets, or other tenants' retrieval snippets in error states or debug drawers (OWASP `LLM02:2025` / `LLM07:2025`).
- AI UI SDKs, Markdown parsers, HTML sanitizers, and syntax highlighters are executable dependencies requiring exact-version R2 review. Enabling autonomous R3 actions in production requires explicit user approval and server-side guardrails.

## Outputs and Evidence

Deliver:

- Thread and typed message-part state model (including optimistic, streaming, cancelled, failed, and persisted states)
- Tool-progress and HITL approval UX specification paired with server-side authorization boundary
- Structured/generative UI component allowlist and schema-validation contract
- Citation/attribution pattern and Markdown/XSS/exfiltration sanitization policy
- Accessibility and error/retry/cancellation verification checklist

See [AI Chat and Copilot UI Design Evidence](references/ai-chat-copilot-ui-design-evidence.md) for verified primary sources and interpretation boundaries.
