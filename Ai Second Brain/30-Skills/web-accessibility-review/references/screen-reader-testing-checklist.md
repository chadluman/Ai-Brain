---
status: draft
owner: vault-owner
created: 2026-12-24
last_verified: 2026-12-24
review_by: 2027-03-24
risk: R0
tags: [skill, reference, accessibility, screen-reader, aria, voiceover, nvda, jaws, talkback]
sources:
  - https://www.w3.org/TR/using-aria/
  - https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/
  - https://www.w3.org/TR/wai-aria-1.2/
---

# Screen Reader Testing Checklist

Verified 2026-12-24. Use this practical smoke-test workflow alongside [Web Accessibility Review](../SKILL.md) to verify real assistive-technology behavior across desktop and mobile pairings.

## Recommended Browser + Screen Reader Pairings

Test at least one desktop pairing and one mobile pairing for critical journeys (and add JAWS when enterprise/government support matrices require it):

| Platform | Screen Reader | Primary Browser Pairing | Quick Start / Navigation Essentials |
|---|---|---|---|
| macOS | **VoiceOver** | Safari | Toggle `Cmd + F5`; Rotor `VO + U` (headings, landmarks, links, form controls); next/prev `VO + Right/Left` |
| Windows | **NVDA** (free/OSS) | Firefox or Chrome | Elements List `NVDA + F7`; Headings `H`, Landmarks `D`, Forms `F`; Browse/Focus mode `NVDA + Space` |
| Windows | **JAWS** | Chrome or Edge | Headings List `Insert + F6`, Links `Insert + F7`, Form Fields `Insert + F5`; Virtual PC Cursor `Insert + Z` |
| iOS | **VoiceOver** | Safari | Swipe Right/Left to step; double-tap to activate; two-finger rotate for Rotor (headings/landmarks/forms) |
| Android | **TalkBack** | Chrome | Swipe Right/Left to step; double-tap to activate; swipe up-then-down (or three-finger tap) for reading controls |

## Critical-Journey Smoke-Test Checklist

1. **Page entry & document structure**
   - Page announces a unique, descriptive `<title>` and correct document `lang`.
   - First `Tab` reveals a working **"Skip to main content"** link that moves focus into `<main>`.
   - Landmarks (`banner`, `navigation`, `main`, `contentinfo`) and heading hierarchy (`<h1>`–`<h3>`, no skipped/empty headings) appear cleanly in the Rotor / Elements List.
2. **Interactive controls & names/roles/states**
   - Every button, link, checkbox, switch, tab, and menu item announces an accurate **name, role, and current state** (e.g., `expanded/collapsed`, `selected`, `checked`, `pressed`, `disabled`).
   - Icon-only buttons announce their action (not "button" or raw SVG paths), and decorative icons/images are silent (`alt=""` / `aria-hidden="true"`).
3. **Keyboard & roving tabindex**
   - `Tab` / `Shift + Tab` reaches every interactive control in visual/logical order with a visible focus ring and zero keyboard traps.
   - Composite widgets (tabs, menus, comboboxes, radio groups) use arrow keys via roving `tabindex` and close cleanly with `Escape`.
4. **Modals, drawers & SPA route changes**
   - Opening a dialog moves focus inside it, prevents background reading/tabbing, and closing returns focus to the exact trigger button.
   - Navigating between client-side routes updates `document.title` and moves focus or announces the new view so screen-reader users are not stranded on stale content.
5. **Forms, validation & live regions**
   - Every input announces its visible label, required status, and any helper/error text wired via `aria-describedby` and `aria-invalid="true"`.
   - Async status updates (toast notifications, filter result counts, loading completion) announce via a pre-mounted `aria-live="polite"` / `role="status"` region; urgent errors announce via `role="alert"` without spamming repeated messages.
6. **Record evidence**
   - Log exact OS, browser, screen-reader version, tested journeys, pass/fail notes, and any browser-specific quirks before release.
