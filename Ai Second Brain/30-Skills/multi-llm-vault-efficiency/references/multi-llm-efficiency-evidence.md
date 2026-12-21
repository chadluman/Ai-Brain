---
status: draft
owner: vault-owner
created: 2026-12-21
last_verified: 2026-12-21
review_by: 2027-03-21
risk: R0
tags: [skills, multi-llm, context-efficiency, governance]
sources:
  - https://agents.md/
  - https://agentskills.io/specification
  - https://code.claude.com/docs/en/memory
  - https://code.claude.com/docs/en/skills
  - https://geminicli.com/docs/cli/gemini-md/
  - https://developers.openai.com/codex/guides/agents-md/
  - https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions
  - https://www.anthropic.com/research/effective-context-engineering-for-ai-agents
---

# Multi-LLM Vault Efficiency — Evidence and Baseline Audit

Verified 2026-12-21.

## Primary Sources

- [AGENTS.md Specification](https://agents.md/) (Agentic AI Foundation / Linux Foundation): Defines `AGENTS.md` as a plain-Markdown, schema-free open format for guiding coding agents across Codex, Cursor, Jules, Windsurf, Gemini CLI, GitHub Copilot coding agent, Aider, Zed, and others, distinct from human-facing `README.md`.
- [Agent Skills Specification](https://agentskills.io/specification): Defines the portable `<skill-name>/SKILL.md` standard (`name` 1–64 lowercase alphanumeric + hyphen matching parent directory; `description` 1–1024 chars describing what the skill does and when to use it) and 3-tier progressive disclosure: Tier 1 metadata (~100 tokens at startup), Tier 2 `SKILL.md` body (< 5,000 tokens recommended, **< 500 lines**), Tier 3 `references/`, `scripts/`, `assets/` loaded on demand and kept one level deep.
- [Claude Code Memory Docs](https://code.claude.com/docs/en/memory): Recommends concise `CLAUDE.md` files (under ~200 lines), notes Claude Code can read `CLAUDE.md` or `AGENTS.md`, and documents `@path/to/import` syntax so a thin `CLAUDE.md` can import `@AGENTS.md` without duplicating rules.
- [Claude Code Skills Docs](https://code.claude.com/docs/en/skills): Confirms the 500-line `SKILL.md` guideline and documents that skill descriptions share a dynamic character budget (**2% of context window**, configurable via `SLASH_COMMAND_TOOL_CHAR_BUDGET`), meaning verbose descriptions across large catalogs get truncated unless kept concise with the primary trigger first.
- [Gemini CLI `GEMINI.md` Docs](https://geminicli.com/docs/cli/gemini-md/) (updated 2026-06-18): Loads `GEMINI.md` hierarchically by default (configurable via `context.fileName`) and natively supports `@file.md` imports (e.g., `@./AGENTS.md`), enabling zero-duplication shims.
- [OpenAI Codex `AGENTS.md` Guide](https://developers.openai.com/codex/guides/agents-md/): Walks from Git root to current working directory reading `AGENTS.override.md` / `AGENTS.md` with a default `project_doc_max_bytes` cap of **32 KiB**.
- [GitHub Copilot Custom Instructions Docs](https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions): Documents `.github/copilot-instructions.md` (repository-wide across IDE and web surfaces), path-scoped `.github/instructions/*.instructions.md`, and agent instruction files (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`). Because Copilot does not expand `@import` directives in `.github/copilot-instructions.md`, a thin pointer to `AGENTS.md` preserves single-source-of-truth across all Copilot surfaces.
- [Anthropic — Effective Context Engineering for AI Agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) (published 2025-09-29): Defines **context rot** (recall accuracy degrading as token count grows), treats context as a finite attention budget, and recommends just-in-time progressive disclosure via lightweight identifiers (paths, search queries, links) rather than pre-loading large corpora.

## Cross-Harness Entrypoint Matrix

| Harness / Client | Native Entrypoint | Single-Source Pattern | Skill Auto-Discovery Note |
|---|---|---|---|
| OpenAI Codex | `AGENTS.md` (32 KiB default cap) | Canonical root `AGENTS.md` | Standard paths (`.agents/skills`, etc.) or explicit lookup |
| Cursor / Windsurf / Zed / Aider | `AGENTS.md` | Canonical root `AGENTS.md` | `.agents/skills/` / `.cursor/skills/` or explicit lookup |
| Anthropic Claude Code | `CLAUDE.md` (also supports `AGENTS.md`) | Thin `CLAUDE.md` containing `@AGENTS.md` | 2% context budget for skill descriptions |
| Google Gemini CLI | `GEMINI.md` (default) | Thin `GEMINI.md` containing `@./AGENTS.md` | Configurable via `settings.json` |
| GitHub Copilot | `.github/copilot-instructions.md` + `AGENTS.md` | Thin pointer in `.github/copilot-instructions.md` referencing `AGENTS.md` | No `@import` expansion in Copilot instructions |
| Smaller / Local Models | Manual or harness-injected system prompt | Load `AGENTS.md` + search-first 1–3 `SKILL.md` files only | Avoid opening `Skills Map.md` or logs whole |

## Ai-Brain Baseline Audit Snapshot (Measured 2026-12-21 on `main` @ `532e644`)

Measured via deterministic Python script (approximate tokens = `chars / 4`):

| Metric | Measured Value | Assessment |
|---|---|---|
| Total Markdown files / vault size | 580 files, ~629,373 tokens | Never load whole vault |
| Relative Markdown links / broken links | 2,613 links / **0 broken** | Healthy |
| `[[wikilinks]]` vault-wide | 194 total across 194 Title Case skill wrappers (`![[SKILL.md]]`) | Clean; note LLMs must open `SKILL.md` directly |
| `SKILL.md` count / frontmatter errors | 194 skills / **0 schema errors** | 100% `agentskills.io` frontmatter-valid |
| `SKILL.md` lines (min / median / p90 / max) | 35 / 57 / 136 / 677 lines | Healthy median; 1 file > 500 lines |
| `SKILL.md` tokens (min / median / p90 / max / total) | 772 / 1,421 / 2,987 / 7,834 / ~327,687 tokens | Compact median |
| `SKILL.md` > 200 lines | 7 files — all imported Bootstrap 6 skills (`bootstrap-v5-v6-migration` at 677 lines is the sole > 500-line outlier) | Checksummed third-party skills; do not edit casually |
| `description` length (min / median / p90 / max) | 225 / 309 / 392 / 609 chars (116 skills > 300 chars) | High aggregate metadata cost |
| All 194 skill frontmatters combined | 71,497 chars (~17,874 tokens) | Exceeds compact startup metadata budgets |
| `AGENTS.md` | 303 lines, 2,553 words, ~4,614 tokens (~18.5 KB) | Under Codex 32 KiB cap, above ~200-line target |
| `Skills Map.md` | 216 lines, 6,125 words, ~14,360 tokens | High discovery tax if opened whole |
| `Maintenance Log.md` | 905 lines, ~24,412 tokens | Archive older entries or grep by date |
| `Source Registry.md` | 700 lines, ~41,500 tokens | Grep only; never read whole |
| `Research Queue.md` | 170 lines, ~7,709 tokens | Grep by status/topic |
| `Playbooks` (23 files) | ~45,312 tokens total (largest: `Web Application Delivery.md` at 201 lines / ~4,197 tokens) | Healthy |

## Prioritized Repo-Wide Refactors (Deferred Pending Owner Approval)

1. **Split `Skills Map.md` (~14.4k tokens) into compact domain-grouped routing** (or add a lightweight 1-line-per-skill index) so an LLM without `rg` does not spend ~19k tokens (`AGENTS.md` + `Skills Map.md`) before selecting a skill.
2. **Trim `AGENTS.md` (~4,614 tokens / 303 lines) toward <= 200 lines (~2,500 tokens)** by keeping the non-negotiable safety gate, `R0`–`R3` table, response contract, and routing rules at root while linking to `00-System/` for detailed build-priority history and extended checklists.
3. **Tighten `SKILL.md` `description` fields (median 309 chars; 116 > 300 chars)** toward ~150–220 chars with the primary trigger phrase first, cutting total 194-skill frontmatter from ~17.9k tokens to ~8–10k tokens and preventing truncation in harnesses with 2% / 16k-char skill-metadata budgets.
4. **Rotate/archive older `Maintenance Log.md` (~24.4k tokens) entries** into `90-Archive/` by quarter or year so recent history stays fast to inspect.
5. **Add an opt-in `R2` Markdown/skill lint check** (locally or in GitHub Actions) verifying frontmatter schema, line/description budgets, and zero broken links on every PR.
6. **Evaluate `.agents/skills` discovery compatibility** (e.g., documented symlink/setup guidance rather than duplicating the vault tree) for harnesses that auto-discover skills only under `.agents/skills/`.
