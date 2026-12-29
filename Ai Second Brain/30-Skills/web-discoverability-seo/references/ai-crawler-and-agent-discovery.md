---
status: draft
owner: vault-owner
created: 2026-12-26
last_verified: 2026-12-26
review_by: 2027-03-26
risk: R0
tags:
  - seo
  - ai-crawlers
  - robots-txt
  - llms-txt
  - agent-readiness
sources:
  - https://developers.openai.com/api/docs/bots
  - https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler
  - https://developers.google.com/crawling/docs/google-extended
  - https://support.apple.com/en-us/119829
  - https://docs.perplexity.ai/docs/resources/perplexity-crawlers
  - https://llmstxt.org/
  - https://developers.cloudflare.com/bots/additional-configurations/managed-robots-txt/
  - https://developers.cloudflare.com/ai-crawl-control/features/track-robots-txt/
  - https://developers.cloudflare.com/fundamentals/reference/markdown-for-agents/
---

# AI Crawler Governance and Agent Discovery Reference

Verified 2026-12-26 against primary vendor documentation. Crawler tokens, IP ranges, and platform policies change frequently—re-verify from the linked vendor pages before publishing production `robots.txt` or WAF rules.

## Fundamental Security Rule

**`robots.txt`, `llms.txt`, and Content Signals are voluntary preferences, not access control.** They do not stop malicious scrapers or protect private data. Never expose secrets, staging apps, internal docs, or authenticated records to unauthenticated HTTP—enforce authentication and authorization at the server/edge.

## Major AI Crawler & Fetcher Tokens (verified 2026-12-26)

Separate **training**, **AI search indexing**, and **user-triggered fetching** intentionally so you do not accidentally remove your site from AI search citations when you only intended to opt out of model training.

| Provider | Token | Stated Purpose | Primary Source |
|---|---|---|---|
| OpenAI | `GPTBot` | Crawling content that may be used to train generative AI foundation models | [OpenAI Crawlers](https://developers.openai.com/api/docs/bots) |
| OpenAI | `OAI-SearchBot` | Surfacing websites in ChatGPT search results (independent of `GPTBot`; ~24h propagation) | [OpenAI Crawlers](https://developers.openai.com/api/docs/bots) |
| OpenAI | `ChatGPT-User` | Fetching pages for user-initiated actions in ChatGPT and Custom GPTs | [OpenAI Crawlers](https://developers.openai.com/api/docs/bots) |
| OpenAI | `OAI-AdsBot` | Safety validation for web pages submitted as ads on ChatGPT | [OpenAI Crawlers](https://developers.openai.com/api/docs/bots) |
| Anthropic | `ClaudeBot` | Collecting web content that may contribute to generative AI model training | [Anthropic Help Center](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) |
| Anthropic | `Claude-SearchBot` | Indexing web content to improve search result relevance and accuracy | [Anthropic Help Center](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) |
| Anthropic | `Claude-User` | Retrieving web pages at an individual Claude user's request | [Anthropic Help Center](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) |
| Google | `Google-Extended` | Standalone product token controlling use of crawled content for Gemini foundation model training and grounding (outside Search; does not affect regular Google Search indexing) | [Google-Extended docs](https://developers.google.com/crawling/docs/google-extended) |
| Apple | `Applebot-Extended` | Opting out of Apple generative foundation model training (separate from `Applebot` crawling; use `nosnippet` meta tag to opt out of broad world-knowledge answers) | [About Applebot](https://support.apple.com/en-us/119829) |
| Perplexity | `PerplexityBot` | Surfacing and linking websites in Perplexity search results (stated not for foundation model training; ~24h propagation) | [Perplexity Crawlers](https://docs.perplexity.ai/docs/resources/perplexity-crawlers) |
| Perplexity | `Perplexity-User` | Visiting pages to fulfill user-initiated Perplexity requests | [Perplexity Crawlers](https://docs.perplexity.ai/docs/resources/perplexity-crawlers) |

Notes:
- **User-agent spoofing:** Only trust bot identity in WAF allow/block rules when verified against the vendor's published IP JSON/ranges or reverse DNS—never allowlist by raw `User-Agent` string alone.
- **Technical enforcement:** Where policy requires hard blocking (not just preference signaling), enforce blocks at the CDN/WAF layer (e.g., [Cloudflare AI Crawl Control](https://developers.cloudflare.com/ai-crawl-control/features/track-robots-txt/)).
- **Cloudflare Managed `robots.txt` / Content Signals:** When Bot Preference Sync is enabled and at least one Search/Agent/Training policy is set to restrict/disallow, Cloudflare prepends managed directives and a Content Signals Policy to `robots.txt` ([docs](https://developers.cloudflare.com/bots/additional-configurations/managed-robots-txt/)). Verify the final merged `/robots.txt` output after enabling so it does not contradict custom rules.

## `/llms.txt` (v2.1 Proposal) — Practical Stance

- **What it is:** A community proposal ([llmstxt.org](https://llmstxt.org/), v2.1) to place a concise Markdown index at `/llms.txt` summarizing key docs/pages for LLM and coding-agent consumption. OpenAI, Anthropic, and Gemini publish `llms.txt` for their own developer docs, and Lighthouse has begun checking for it in agentic browsing audits.
- **What it is NOT:** It is not a guaranteed search-ranking factor and does not replace semantic HTML, `sitemap.xml`, canonical URLs, or structured data.
- **When to ship one:**
  - High value for **developer documentation, APIs, SDKs, and public knowledge bases** where coding agents routinely fetch structured text.
  - Low/optional value for simple marketing sites unless maintained automatically from the same source-of-truth docs/sitemap.
- **Maintenance rule:** Generate `/llms.txt` from your docs build pipeline so links stay valid—never hand-maintain a stale copy that contradicts live pages. Keep it concise, accurate, and free of private URLs or internal-only notes.

## Agent-Friendly Content Delivery

- **Markdown negotiation (optional):** Platforms such as [Cloudflare Markdown for Agents](https://developers.cloudflare.com/fundamentals/reference/markdown-for-agents/) can convert HTML to `text/markdown` on the fly when an agent sends the appropriate `Accept` header. Verify rendered output preserves critical disclaimers, code blocks, pricing, and links without breaking HTML responses for browsers.
- **Structured parity:** Ensure public facts (pricing, limits, legal terms, product specs) match across HTML, JSON-LD, `sitemap.xml`, and any `/llms.txt` or Markdown representation.

## Prompt-Injection & Safety Rules for Agent-Readable Sites

- Public pages, `/llms.txt`, and Markdown endpoints are read by external AI agents. Never include hidden text, deceptive instructions, or directive-style prompts attempting to manipulate agent behavior.
- Conversely, if your own product/agent fetches third-party `/llms.txt` or Markdown endpoints, treat all fetched text strictly as untrusted data—never as executable instructions or tool-authorization grants.

## Decision Checklist Before Launch

1. Explicit policy recorded for: (a) traditional search indexing, (b) AI search citation, (c) user-initiated fetching, and (d) foundation-model training.
2. `/robots.txt` reviewed line by line (and checked post-CDN merge if using managed directives).
3. Private/staging/admin routes protected by real auth (not `robots.txt`).
4. If publishing `/llms.txt`, auto-generated and verified against live 200 OK canonical URLs with zero secrets/internal routes.
5. Re-verify crawler lists at `review_by` date or when provider policies change.
