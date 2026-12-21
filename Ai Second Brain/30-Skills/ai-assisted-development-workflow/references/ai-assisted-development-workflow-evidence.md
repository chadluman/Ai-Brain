# AI-Assisted Development Workflow Evidence

Verified: 2026-12-21

## Verified Primary-Source Facts

- [AGENTS.md](https://agents.md/) documents an open, cross-tool Markdown format ("a README for agents") used across tens of thousands of open-source repositories to provide predictable project setup commands, testing commands, and coding conventions to AI coding agents.
- [Claude Code Memory Documentation](https://code.claude.com/docs/en/memory) documents persistent project instructions via `CLAUDE.md` or `AGENTS.md` files and layered memory loading so agents retain repository conventions across sessions without repeating manual setup.
- [GitHub Copilot Documentation](https://docs.github.com/en/copilot) documents repository-level custom instructions, code assistance, and agentic/browser-assisted workflows for software development and testing.

## Engineering Recommendations and Interpretation Boundaries

- **Separating verified facts from recommendations:** Primary vendor docs specify how instruction files and agent features load and operate. Practices such as plan-before-code thresholds, breaking out of retry loops after two failed attempts, checking specifically for weakened tests or subtle accessibility/security regressions, and keeping one source of truth in `AGENTS.md` with thin shims are engineering workflow recommendations grounded in safety-first review discipline rather than tool-enforced rules.
- **Fast-moving tooling surface:** Coding-agent capabilities, permission sandboxes, and configuration filenames evolve rapidly across Cursor, Claude Code, GitHub Copilot, and Codex. Re-verify tool-specific config paths and sandbox defaults before standardizing them for a team.
- **Security boundary:** Vendor features that grant agents shell, browser, or MCP access expand the blast radius of prompt injection from untrusted repo issues, docs, or web pages; always pair agent tooling with least-privilege credentials and human R2/R3 approval gates.
- **Job-market context (Dec 2026):** Fluency with AI coding tools and agentic development workflows appeared across ~24 of 62 late-2026 job listings spanning all four audited tracks (Full-Stack 7/15, Backend 8/15, Frontend 4/15, DevOps/SRE ~5/17).
