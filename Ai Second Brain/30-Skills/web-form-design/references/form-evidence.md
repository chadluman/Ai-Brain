# Web Form Evidence

Verified 2026-10-21; ARIA wiring, multi-step patterns, and accessible CAPTCHA alternatives verified 2026-12-24.

- The [WHATWG forms standard](https://html.spec.whatwg.org/multipage/forms.html) defines native forms, labels, controls, submission, client validation, autofill, input modes, and server communication. It notes that many forms need no client scripting and that scripts can progressively augment behavior.
- The [W3C WAI Forms Tutorial](https://www.w3.org/WAI/tutorials/forms/) covers labels, groups, instructions, validation, notifications, multi-page flows, custom controls, and time limits. It recommends short forms that request only what the process requires.
- [MDN client-side form validation](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Form_validation) explains the user-experience benefit of immediate feedback and explicitly warns that client checks are easy to bypass and are not an exhaustive security measure.
- The [OWASP Input Validation Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html) routes server-side parsing, allowlist validation, structured and Unicode data, rich content, files, and common pitfalls.
- The [OWASP CSRF Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html) documents framework protections, token patterns, Fetch Metadata, origin checks, SameSite limits, and interaction defenses. Select controls from the actual authentication and request model; do not copy one pattern universally.
- [W3C WCAG 2.2 Understanding SC 3.3.8: Accessible Authentication (Minimum)](https://w3c.github.io/wcag/understanding/accessible-authentication-minimum) and [W3C Inaccessibility of CAPTCHA](https://www.w3.org/TR/turingtest/) explain why cognitive/visual puzzle tests exclude users with disabilities and why non-cognitive mechanisms (password managers, WebAuthn/passkeys, server-side risk checks, or non-interactive challenges) should be preferred.
- [Cloudflare Turnstile Docs](https://developers.cloudflare.com/turnstile/) documents a managed, non-interactive CAPTCHA alternative that can run without forcing visual/audio puzzles on visitors (evaluate vendor privacy and data-flow boundaries before adopting).

## Review Questions

- Can the user understand and complete the form without placeholder-only instructions, pointer-only input, or client JavaScript?
- Are field hints and inline error messages wired via `aria-describedby` and `aria-invalid="true"`, with deliberate focus movement on error or multi-step transitions?
- Does the server parse, normalize where appropriate, validate, authorize, and constrain every submitted value before side effects?
- Can retries, double clicks, reordered requests, expired sessions, or network recovery create duplicate or contradictory state?
- Does abuse protection avoid inaccessible puzzle CAPTCHAs and preserve password-manager / passkey sign-in?
- Are sensitive values excluded from URLs, logs, analytics, crash reports, and unnecessary storage?
