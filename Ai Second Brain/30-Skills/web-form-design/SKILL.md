---
name: web-form-design
description: "Design or review accessible, secure, resilient web forms: native semantics, aria-describedby/aria-invalid error wiring, multi-step flows, accessible CAPTCHA alternatives, and authoritative server validation."
---

# Web Form Design

## Outcome

Produce a form flow that asks only for necessary data, works with native browser and assistive behavior, validates authoritatively on the server, prevents unsafe state changes, and gives users clear recovery paths.

Read [form evidence](references/form-evidence.md) before choosing controls, validation, or security behavior.

## Inputs

Identify the user goal, data fields and sensitivity, legal or retention constraints, authentication state, side effects, duplicate-submission risk, localization, device and input modes, abandonment cost, time limits, offline or interrupted behavior, upload needs, and abuse cases.

## Workflow

1. Minimize fields and data retention. Define each field's purpose, owner, validation rule, storage destination, retention, and deletion behavior.
2. Use the correct native form, label, input, button, fieldset, legend, autocomplete, inputmode, and type semantics. Add custom controls only when native behavior cannot meet a real requirement.
3. Make instructions, required state, format expectations, and privacy consequences available before input. Do not rely on placeholder text as the only label or instruction.
4. Use client-side validation for timely assistance. Apply the same authoritative business and security validation on the server, independent of client code and static types.
5. **Wire errors and hints explicitly for assistive tech:** On failure, preserve safe user input, identify errors in text, associate hints and inline error messages via `aria-describedby` (referencing both hint and error IDs when present), set `aria-invalid="true"` on invalid controls, provide a top error summary when multiple fields fail, move focus deliberately (to the summary or first invalid field), and avoid erasing progress.
6. **Structure multi-step forms cleanly:** Show a clear progress indicator (e.g., "Step 2 of 4 — Shipping"), move focus to the new step heading or main container on transition, preserve entered state across Back/Next navigation and reloads, validate each step incrementally (and the full payload on the server), and include a review step before irreversible submissions.
7. Protect state-changing requests according to the session and request model. Address CSRF, authorization, replay and duplicate submission, rate limits, idempotency, mass assignment, injection, and sensitive values in URLs or logs.
8. **Use accessible abuse-prevention instead of puzzle CAPTCHAs:** Prefer server-side rate limiting, behavioral/risk scoring, honeypot fields (hidden from both visual users and screen readers via `aria-hidden="true"` and `tabindex="-1"`), invisible/managed challenges (such as Cloudflare Turnstile), or passkeys/WebAuthn for authentication (aligning with WCAG 2.2 SC 3.3.8 Accessible Authentication) rather than distorted-text or visual/audio puzzle CAPTCHAs that block assistive-technology users.
9. Define loading, success, partial success, timeout, retry, interruption, expired-session, conflict, and server-failure states. Confirm consequential submissions and make reversals available where possible.
10. Test the critical flow with keyboard, screen reader, zoom, touch, autofill, password managers where relevant, client JavaScript unavailable or failed, slow and duplicate requests, invalid server responses, and supported browsers.

## Psychology-Informed Form Heuristics

Apply these alongside the workflow above; see [UX Psychology Principles](../ux-psychology-principles/SKILL.md) for the underlying principles.

- **Tolerate human input (Postel's Law):** Accept common variations such as spaces, hyphens, or punctuation in phone numbers, names with spaces, hyphens, apostrophes, or very short lengths, and pasted values with surrounding whitespace. Normalize on the server, and never tell a user their name is "wrong" or "not accepted" when the format is merely unexpected.
- **Let the system carry complexity (Tesler's Law):** Prefill known data, reuse a billing address for shipping when the user chooses, support autofill and password managers, and avoid asking again for information the system already has.
- **Enlarge and place targets (Fitts's Law):** Associate each label with its control so clicking or tapping the label activates it, keep the submit action close to the last field, and separate destructive or opposing actions from the primary action.
- **Design the ending (Peak-End Rule):** Make confirmation and success states clear and reassuring, show password or format requirements live before failure, and make error recovery preserve progress, because people remember frustrating peaks and final moments strongly.
- **Keep consent honest:** Do not preselect marketing opt-ins or hide decline options; see [Ethical UX Design](../ethical-ux-design/SKILL.md).

## Safety Boundaries

- Never trust hidden fields, disabled controls, client validation, client-generated identifiers, prices, roles, or authorization claims.
- Never include secret values or sensitive personal data in example submissions, URLs, analytics, logs, or vault notes.
- File upload, payment, identity proofing, health, legal, and regulated forms require their specialized security and compliance playbooks.
- Do not add analytics, session replay, CAPTCHA, fraud, address, or identity services without dependency, privacy, accessibility, data-flow, and account authorization review.

## Completion

Deliver the field and data inventory, semantic structure, client and server validation contract, ARIA error and multi-step behavior, security and accessible anti-abuse controls, idempotency and recovery rules, accessibility and failure tests, retention and telemetry boundaries, evidence dates, and known risks.
