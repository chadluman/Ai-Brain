---
name: multi-llm-vault-efficiency
description: >-
  Audit and optimize an Obsidian/Markdown agent vault for multi-LLM and
  cross-harness efficiency (Claude Code, Codex, Gemini CLI, Cursor, Copilot,
  local models). Use for token budgets, shims, frontmatter, and skill routing.
---

# Multi-LLM Vault Efficiency

## Purpose and Invocation Boundary

Use this skill when designing, auditing, or refactoring the structure, entrypoints, frontmatter, or discovery paths of a shared Markdown/Obsidian AI knowledge base so diverse LLMs and harnesses load the right guidance with minimal token overhead and no rule drift.

Do not use this skill for routine reading or editing of individual vault notes during a normal task; use `second-brain-context-access` for session-level vault lookup and `obsidian-vault-practices` for Obsidian portability conventions.

## Required Inputs

- Repository root and vault root paths.
- Target harnesses and model tiers (frontier cloud models and, if applicable, smaller or local context-constrained models).
- Governance constraints from root `AGENTS.md` (especially single-source-of-truth, safety gates, and checksummed third-party assets).

## Core Efficiency Principles

1. **One canonical contract, thin harness shims.** Keep root `AGENTS.md` as the single source of truth. Provide thin pointer files (`CLAUDE.md` with `@AGENTS.md`, `GEMINI.md` with `@./AGENTS.md`, and `.github/copilot-instructions.md` pointing to `AGENTS.md`) with zero duplicated rules.
2. **Treat context as a finite attention budget.** Model recall degrades as context grows ("context rot"). Keep always-loaded root instructions concise (target <= 200 lines / ~2,500 tokens where feasible; stay well below Codex's 32 KiB default `project_doc_max_bytes` cap) and offload reference details to on-demand notes.
3. **Enforce 3-tier progressive disclosure (`agentskills.io`):**
   - **Tier 1 (Metadata):** `name` (1–64 lowercase hyphenated chars, matching folder) and `description` (1–1024 chars, practical target **140–240 chars** with the primary trigger first so large skill catalogs stay under harness description budgets such as Claude Code's 2% context cap).
   - **Tier 2 (`SKILL.md` body):** Target <= 200 lines (hard spec ceiling: **500 lines / < 5,000 tokens**). Keep only workflow, decision criteria, safety constraints, and completion evidence.
   - **Tier 3 (`references/`, `scripts/`, `assets/`):** Load conditionally on demand; keep references one directory level deep from `SKILL.md`.
4. **Search-first deterministic routing over large catalogs.** When a vault exceeds ~50 skills, opening a flat `Skills Map.md`, `Maintenance Log.md`, or `Source Registry.md` burns 10k–40k+ tokens before work starts. Route via filename and frontmatter search first:
   - `rg -n "^description:" 30-Skills/*/SKILL.md | rg -i "<keyword>"`
   - `rg -n "^name:" 30-Skills/*/SKILL.md`
   - Open `30-Skills/<slug>/SKILL.md` directly rather than the Title Case Obsidian wrapper note (which contains only `![[SKILL.md]]`, causing a wasted round trip for non-Obsidian LLMs).
5. **Preserve Obsidian + plain-Markdown portability.** Use standard relative Markdown links everywhere except intentional Obsidian embeds (`![[SKILL.md]]`) in human-facing wrapper notes. Avoid spaces in new machine-consumed paths when vault naming conventions allow, and URL-encode spaces in relative links.

## Audit Workflow

1. **Measure before changing.** Count lines, words, and approximate tokens (`chars / 4`) for:
   - Root instruction files (`AGENTS.md`, `README.md`) and cross-harness shims.
   - Routing maps and logs (`Vault Map.md`, `Skills Map.md`, `Playbooks Map.md`, `Maintenance Log.md`, `Source Registry.md`).
   - All `30-Skills/*/SKILL.md` files: min, median, p90, max lines/tokens; description character lengths; total frontmatter token footprint; outliers > 200 and > 500 lines.
2. **Check structural compliance:**
   - Every `SKILL.md` has strictly valid `name` and `description` frontmatter (`name` == parent folder, <= 64 chars; `description` <= 1024 chars).
   - Zero broken relative links; no stray `[[wikilinks]]` outside Title Case `![[SKILL.md]]` wrappers.
   - Cross-harness entrypoints exist and contain zero duplicated rules.
3. **Classify findings by blast radius:**
   - **Low-conflict R0 fixes (do now):** Add missing thin shims, document search-first routing, flag outliers.
   - **Repo-wide refactors (propose as roadmap for owner approval):** Trimming root `AGENTS.md`, tightening 100+ skill descriptions, splitting flat maps by domain, archiving old log rows, or adding a CI/lint check.

## Safety and Integrity Constraints

- Never weaken `AGENTS.md` safety gates, `R0`–`R3` definitions, or review requirements in the name of token savings.
- Never mirror the vault into a second generated tree or rely on private tool caches as authoritative state.
- Never edit checksummed or externally reviewed skills (such as imported Bootstrap 6 prerelease skills) without triggering a full security re-review.
- Keep audit and documentation updates `R0`; do not add executable scripts or CI workflows unless explicitly scoped and approved as `R2`.

## Completion Evidence

- Exact measured metrics (before and after) with no estimated or fabricated counts.
- List of files added or modified, verification checks run (frontmatter validation, relative link check, `git diff --check`), and any deferred index updates.
- Clear separation between changes applied now and larger repo-wide refactors awaiting owner approval.
- Primary sources and verification dates recorded in [references/multi-llm-efficiency-evidence.md](references/multi-llm-efficiency-evidence.md).
