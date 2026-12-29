# Browser Security Policy Evidence

Verified: 2026-10-21; Local Network Access section verified 2026-12-13

## Standards and Security Guidance

- [Content Security Policy Level 3](https://www.w3.org/TR/CSP/) is a W3C Working Draft that defines resource and execution controls, framing, sandboxing, reporting, and policy delivery. It states that CSP is defense in depth rather than a first-line injection defense.
- [OWASP Content Security Policy Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html) provides deployment patterns and warns that granular allow-list policies can remain bypassable when they are too permissive.
- [HTTP Strict Transport Security, RFC 6797](https://www.rfc-editor.org/rfc/rfc6797.html) defines browser enforcement of HTTPS for known HSTS hosts. Subdomain and preload scope require separate operational care.
- [Referrer Policy](https://www.w3.org/TR/referrer-policy/) defines how browsers control referrer information for subresources and navigation. It cannot stop every URL leak.
- [Permissions Policy](https://www.w3.org/TR/permissions-policy-1/) is a W3C Working Draft defining response and iframe controls for browser features. Syntax and interoperability can change.
- [Fetch Metadata Request Headers](https://www.w3.org/TR/fetch-metadata/) is a W3C Working Draft defining request-context signals such as site, mode, destination, and user activation.
- [OWASP CSRF Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html) describes Fetch Metadata policy with mandatory fallback behavior and places it alongside token and origin defenses.
- [Subresource Integrity](https://www.w3.org/TR/SRI/) is a W3C Working Draft defining browser verification of fetched resource integrity. Exact algorithm and browser support must be checked.
- [Trusted Types and HTML Sanitization](trusted-types-and-html-sanitization.md) records Trusted Types (Baseline Newly available since 2026-02-24) and HTML Sanitizer API support and limits, verified 2026-12-27.
- [OWASP HTTP Headers Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html) summarizes security-relevant response headers and their common boundaries. It is practical guidance rather than a copy-ready universal configuration.

## Local Network Access (verified 2026-12-13)

- [Local Network Access](https://wicg.github.io/local-network-access/) is a WICG Draft Community Group Report (updated 2026-08-07), not a W3C standard. It sorts addresses into `public`, `local` (RFC 1918, link-local, IPv6 ULA, `.local`), and `loopback` (`127.0.0.0/8`, `::1`, `localhost`) and gates requests that move to a more private space.
- [Chrome: New permission prompt for Local Network Access](https://developer.chrome.com/blog/local-network-access) says the prompt launched in Chrome 142 (stable 2025-10-28) and replaces Private Network Access preflights, which were put on hold.
- [Chrome Platform Status: Local network access restrictions](https://chromestatus.com/feature/5152728072060928) records Firefox as shipping. [Split permissions](https://chromestatus.com/feature/5068298146414592) (`local-network` and `loopback-network`, with `local-network-access` kept as an alias) are listed for Chrome 145. [WebSockets](https://chromestatus.com/feature/5197681148428288) and [WebTransport](https://chromestatus.com/feature/5126430912544768) gating are listed for Chrome 147 (stable 2026-04-07). [WebRTC gating](https://chromestatus.com/feature/5065884686876672) has no shipping milestone.
- [Chrome Modern Web Guidance: Local Network Access](https://developer.chrome.com/docs/modern-web-guidance/guides/security/local-network-access) (updated 2026-10-07) covers HTTPS-only pages, querying permission state, triggering from a user gesture, `targetAddressSpace` on `fetch()`, WebSocket host rules, iframe delegation, and fallbacks. It warns that querying the legacy `local-network-access` name can crash older Chrome renderers.
- [MDN: Local network access](https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Local_network_access) documents the permissions, the mixed-content relaxation once permission is granted, `Permissions-Policy` directives (default allowlist `self`), and how the alias combines the two states.
- [Firefox Help: local network permissions](https://support.mozilla.org/en-US/kb/control-personal-device-local-network-permissions-firefox) says LNA is on by default for all Firefox Desktop users from Firefox 153, with separate "Device apps and services" and "Local network devices" prompts and a `LocalNetworkAccess` enterprise policy.
- In a [Chromium issue thread](https://issuetracker.google.com/issues/529829553) (July 2026), Chrome staff said the default will stay Ask, the feature flags will be removed, enterprise allowlist policies stay long-term, and checks may extend to local-to-loopback requests. The thread was read from a search-index copy because the page does not load without a browser session. Treat it as a maintainer statement of intent, not a commitment.
- Conflict to recheck: Chrome Platform Status lists a WebSocket `targetAddressSpace` option for Chrome 154 but marks it "Proposed", while the 2026-10-07 Chrome guide says the WebSocket constructor does not take that option. Feature-detect it and do not depend on it.
- Not verified: Safari or WebKit LNA support. Chrome Platform Status shows no Safari signal.

## Interpretation Boundaries

- CSP source lists are not a trust inventory unless every allowed origin and script path is controlled. A compromised allowed host can undermine the policy.
- Nonces must be unpredictable and unique per response, applied only to intended elements, and not exposed to unsafe templating. Hashes bind exact content and add deployment coordination.
- `frame-src` controls frames the page loads; `frame-ancestors` controls who may embed the page. They are not interchangeable.
- HSTS is learned over HTTPS and can affect subdomains for its lifetime. Preload has an external submission and removal lifecycle.
- Fetch Metadata is request context, not identity or authorization. Some clients and webviews may omit it.
- Permissions Policy reduces available features but does not replace user permission prompts or safe capability use.
- A Local Network Access grant only lets the page try to connect. It does not authenticate the page to the local service. The service still has to check the caller.
- SRI helps with unexpected resource changes but not a malicious resource approved with a matching new hash, dynamic APIs, or unsupported fetch paths.

## Verification Prompts

- Are headers present on HTML, errors, redirects, authenticated pages, static responses, and edge-generated responses where intended?
- Does the CSP block untrusted inline script, dynamic evaluation, unexpected frames, form targets, workers, and connections?
- Can required third-party resources be removed, self-hosted, sandboxed, or isolated instead of allowed broadly?
- Are report endpoints authenticated where possible, rate-limited, size-limited, sampled, redacted, and retained briefly?
- Do older browsers and embedded webviews receive safe fallback behavior rather than silent authorization assumptions?

## Re-Review Triggers

- new origin, route, renderer, tag, CDN, frame, worker, browser capability, or webview
- a Local Network Access change: Safari support, local-to-loopback enforcement, WebRTC gating, or a WebSocket `targetAddressSpace` option shipping
- CSP, Permissions Policy, Fetch Metadata, SRI, browser, or framework behavior change
- policy violation spike, bypass report, data leak, mixed content, certificate failure, or third-party compromise
- HSTS scope or preload change, domain migration, or certificate-automation change
