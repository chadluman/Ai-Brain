---
status: draft
owner: vault-owner
created: 2026-12-27
last_verified: 2026-12-27
review_by: 2027-03-27
risk: R0
tags: [skill, reference, security, trusted-types, sanitizer, dom-xss, csp]
sources:
  - https://www.w3.org/TR/trusted-types/
  - https://developer.mozilla.org/en-US/docs/Web/API/Trusted_Types_API
  - https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/require-trusted-types-for
  - https://web.dev/articles/trusted-types
  - https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html
  - https://developer.mozilla.org/en-US/docs/Web/API/HTML_Sanitizer_API
  - https://html.spec.whatwg.org/multipage/dynamic-markup-insertion.html
---

# Trusted Types and HTML Sanitization

Verified 2026-12-27 from the sources below. Browser-support facts are snapshots; recheck MDN compatibility data and [web-features](https://github.com/web-platform-dx/web-features) before relying on them for a support decision.

Use this note with [Browser Security Policy](../SKILL.md) when a web app writes HTML, script text, or script URLs from strings in client-side JavaScript, renders user-generated, CMS, Markdown, or AI-generated HTML, or is adding a Content Security Policy. It is defense in depth for DOM-based XSS. It does not replace contextual output encoding, safe DOM APIs, server-side escaping, or framework defaults.

## Why it matters

DOM-based XSS happens when attacker-controlled data reaches a browser API that interprets it as HTML, JavaScript, or a script URL. Trusted Types make those APIs reject plain strings unless the value was produced by a named policy, which confines the code that must be security-reviewed to a small set of policies.

## Trusted Types

- **Status:** Baseline Newly available since 2026-02-24 (web-features 3.51.0). MDN browser-compat-data lists support from Chrome and Edge 83, Firefox 148, and Safari 26 (desktop and iOS). Browsers and webviews older than those versions ignore the enforcement, so Trusted Types cannot be the only XSS control for a support policy that includes them.
- **Specification:** [Trusted Types](https://www.w3.org/TR/trusted-types/) is a W3C Working Draft (7 October 2026). Treat directive details as subject to change.
- **Enforcement:** `Content-Security-Policy: require-trusted-types-for 'script'` makes DOM XSS sinks such as `innerHTML`, `outerHTML`, `insertAdjacentHTML`, `document.write`, `DOMParser.parseFromString`, `iframe srcdoc`, script `src`/`text`, `eval`, and string arguments to `setTimeout`/`setInterval` reject string input with a `TypeError`. The sinks then accept only `TrustedHTML`, `TrustedScript`, or `TrustedScriptURL` objects created by a policy.
- **Policy allow-list:** the `trusted-types` CSP directive lists which policy names may be created, so unexpected code cannot create its own policy. Use `'none'` when no policy should exist.
- **Secure contexts only:** Trusted Types works only in secure contexts (HTTPS or `localhost`).
- **Policies do not sanitize by themselves.** A policy's `createHTML` must apply a suitable sanitizer or validation. An overly permissive policy, or one that returns its input unchanged, defeats the protection (OWASP XSS Prevention Cheat Sheet).
- **Default policy:** a policy named `default` receives strings that reach sinks. Use it to discover and log remaining string sinks during migration, not as a silent global sanitizer that hides unfixed code.
- **Rollout:** deploy `Content-Security-Policy-Report-Only: require-trusted-types-for 'script'` with a report destination first, fix or route reported sinks through policies, then enforce. Report-only data can contain URLs and code samples; apply the reporting privacy rules in the parent skill.
- **Polyfills:** a polyfill or tinyfill can help reuse policy code in unsupported browsers, but it does not give native sink-level enforcement there (OWASP). Review any polyfill as an R2 dependency.
- **Third-party scripts and frameworks:** libraries that assign to `innerHTML` or compile templates at runtime can break under enforcement. Inventory them during report-only mode before enforcing.

## HTML Sanitizer API

- **Status:** not Baseline (Limited availability on MDN). `Element.setHTML()`, `ShadowRoot.setHTML()`, `Document.parseHTML()`, and `Sanitizer` are supported in Chrome and Edge from 146 and Firefox from 148; Safari has no implementation (MDN browser-compat-data; WebKit bug 303808). Do not depend on it without feature detection and a reviewed fallback sanitizer.
- **Safe methods** (`setHTML()`, `parseHTML()`, and the related `appendHTML`/`prependHTML`/`beforeHTML`/`afterHTML`/`replaceWithHTML` methods) always remove XSS-unsafe elements and attributes, even when a custom `Sanitizer` configuration is supplied. MDN recommends `setHTML()` with the default sanitizer as a drop-in replacement for `innerHTML` when inserting user-provided HTML.
- **Unsafe methods** (`setHTMLUnsafe()`, `parseHTMLUnsafe()`, and siblings) apply only the sanitizer they are given, or none. Treat them like `innerHTML`: pass `TrustedHTML` from a reviewed policy when Trusted Types are enforced.
- **Mutation XSS (mXSS):** sanitization is context-aware. Serializing sanitized DOM (for example reading `innerHTML`) and re-parsing it elsewhere can reintroduce unsafe markup. Insert sanitized content directly and do not round-trip it through strings.
- **Implementation notes (MDN browser-compat-data):** before Chrome 152 and Firefox 159, sanitization ran after parsing rather than during parsing. Firefox's `setHTML()` is noted as not removing `<base>` from a configuration's allow-list, which can change relative URLs. Chrome removed `<base>` from allow-lists from version 153. Prefer current browser versions and test the exact sanitizer configuration.

## Decision Guide

1. Prefer not to build HTML from strings: use `textContent`, DOM creation APIs, or the framework's escaping templates.
2. When untrusted HTML must be rendered, sanitize it. Use `setHTML()` where supported; otherwise use a reviewed, pinned sanitizer library.
3. Add Trusted Types in report-only mode to find string sinks, route them through a few named, reviewed policies, restrict policy names with `trusted-types`, then enforce.
4. Keep a nonce- or hash-based CSP as a separate layer; Trusted Types addresses sink inputs, not every script-injection path.
5. Test enforcement and fallback behavior in every supported browser and embedded webview, including negative tests that confirm string assignment to a sink is rejected.

## Sources

- [W3C Trusted Types, Working Draft 7 October 2026](https://www.w3.org/TR/trusted-types/) — directive and type definitions.
- [MDN: Trusted Types API](https://developer.mozilla.org/en-US/docs/Web/API/Trusted_Types_API) — Baseline Newly available since February 2026; sink categories; default policy behavior.
- [MDN: CSP require-trusted-types-for](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/require-trusted-types-for) — directive syntax and policy example.
- [web.dev: Prevent DOM-based cross-site scripting vulnerabilities with Trusted Types](https://web.dev/articles/trusted-types) — sink list, report-only rollout, secure-context requirement.
- [OWASP Cross Site Scripting Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html) — Trusted Types as an additional defense; policies must sanitize; polyfill limitation.
- [MDN: HTML Sanitizer API](https://developer.mozilla.org/en-US/docs/Web/API/HTML_Sanitizer_API) — safe vs unsafe methods, Trusted Types interaction, mXSS warning.
- [WHATWG HTML: dynamic markup insertion](https://html.spec.whatwg.org/multipage/dynamic-markup-insertion.html) — normative sanitizer behavior.
- MDN browser-compat-data (`api/TrustedTypePolicyFactory`, `api/Element/setHTML`, `api/Document/parseHTML_static`) and web-features 3.51.0 (`trusted-types`, `sanitizer`) — version support, retrieved 2026-12-27.
