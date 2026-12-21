# GitHub Copilot Repository Instructions

Read and follow [AGENTS.md](../AGENTS.md) at the repository root as the canonical operating contract for every task in this repository. Do not weaken any safety gate, risk classification (`R0`–`R3`), or verification rule defined there.

## Minimum-Context Routing

- Never load the whole vault. Start from [Vault Map.md](../Ai%20Second%20Brain/00-System/Vault%20Map.md) or search skill frontmatter (`Ai Second Brain/30-Skills/*/SKILL.md`) before opening large maps such as `Skills Map.md`, `Maintenance Log.md`, or `Source Registry.md`.
- Open canonical `SKILL.md` files directly (the Title Case sibling notes contain Obsidian `![[SKILL.md]]` embeds for human readers).
- Follow only the conditional files in `references/` that a selected skill routes to.

<!-- Single source of truth: do not duplicate rules here. Edit AGENTS.md instead. -->
