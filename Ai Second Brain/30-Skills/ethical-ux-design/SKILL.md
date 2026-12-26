---
name: ethical-ux-design
description: "Use when reviewing persuasive or engagement design, defaults, consent, cancellation, notifications, or dark patterns, to check that an interface serves user goals instead of exploiting attention, data, or mistakes."
---

# Ethical UX Design

## Outcome

Produce an ethics review of an interface or flow that identifies where design steers people toward outcomes they did not intend or that work against their interests, and proposes changes that keep the product useful while respecting users' time, attention, privacy, money, and autonomy.

Psychology makes interfaces easier to use, and the same mechanisms can be used to manipulate. This skill is the ethical counterpart to [UX Psychology Principles](../ux-psychology-principles/SKILL.md). It is design guidance, not legal advice; route privacy notices and consent law to [Legal Policy Pages Design](../legal-policy-pages-design/SKILL.md) and [Cookie Consent Management](../cookie-consent-management/SKILL.md).

## Required Inputs

- The flows under review, especially signup, consent, checkout, subscription, cancellation, account deletion, notifications, feeds, and permission requests.
- Business goals and metrics attached to those flows, such as conversion, retention, time on site, or data collection.
- Defaults, preselected options, and the relative prominence of accept, decline, cancel, and close actions.
- Target audience, including minors or other vulnerable groups.

## How Interfaces Shape Behavior

Review each mechanism and ask whether it serves the user's goal or only the product's metric:

| Mechanism | Typical form | Ethical question |
|---|---|---|
| Variable rewards | Pull to refresh, unpredictable notifications, reward loops | Does unpredictability serve the user, or is it there to drive compulsive checking? |
| Infinite loops | Infinite scroll, autoplay of the next item | Can the user pause, stop, or set limits easily? |
| Social affirmation | Likes, streaks, public counts | Does it support genuine connection, or tie self-worth to engagement? |
| Personalization | Recommendation feeds tuned to interaction signals | Are recommendations transparent and controllable, and do they avoid narrowing users into filter bubbles? |
| Defaults | Preselected privacy, marketing, or sharing settings | Would most users knowingly choose this default if asked? |
| Removed friction | One-tap purchase, automatic renewal | Is the action easy because it benefits the user, or because it bypasses a decision they should make? |
| Reciprocity | Suggested connection requests, prompts to respond or endorse | Does the prompt create a social obligation the user did not choose? |
| Deceptive patterns | Forced actions, hidden costs, confirmshaming, disguised ads, obstructed cancellation | Is any option presented so that users misunderstand, overlook, or cannot easily reverse it? |

## Workflow

1. Map the flow from the user's point of view and write down the user's goal at each step.
2. Compare the user's goal with the metric the flow optimizes. Flag steps where the design favors the metric over the user.
3. Inspect choices for symmetry: declining, cancelling, deleting, or opting out should be about as easy and visible as accepting, subscribing, or opting in.
4. Inspect defaults. Prefer privacy-protective, low-commitment defaults, and never preselect consent for optional data use or marketing.
5. Inspect language and emphasis for pressure, guilt, false urgency, hidden costs, or misleading visual hierarchy.
6. Look beyond the happy path. Consider errors, vulnerable users, shared devices, minors, and long-term effects, not only the ideal first-time user.
7. Decide where friction helps. Confirmation steps, deliberate pauses, or explanations can prevent mistakes, protect privacy, and build trust; do not remove friction from consequential or irreversible actions.
8. Check evidence beyond metrics. Quantitative data shows what users do, not why or how the product affects them; pair it with qualitative feedback.
9. Record each finding with the mechanism, the user harm, severity, the smallest durable change, and how the change will be verified.

## Design Defaults

- Make the honest option the easy option: clear prices and renewal terms before commitment, and cancellation that is no harder than signup.
- Give users control over attention: stop autoplay, notification controls, and visible ways to end a session.
- Explain consequential processes instead of rushing them; a short, informative wait can increase trust.
- Keep persuasive emphasis truthful. Highlighting a recommended plan is acceptable when the recommendation is genuine and alternatives remain equally reachable.
- Include diverse perspectives in review; homogeneous teams miss harms outside their own experience.

## Safety and Scope

- Never design flows that trick users into purchases, subscriptions, data sharing, or permissions.
- Products aimed at or likely to be used by minors need the additional protections in [Age Assurance and Minor Protection](../age-assurance-minor-protection/SKILL.md).
- Regulatory exposure (consumer protection, privacy, subscription law) requires qualified legal review before release.
- This skill is R0 guidance and approves no analytics, experimentation, or engagement tool.

## Outputs and Evidence

- Flow map with user goals and the metrics each step optimizes.
- Findings table: mechanism, location, user harm, severity, recommended change, verification.
- Defaults and choice-symmetry assessment.
- Open legal or policy questions for qualified review.

See [Ethical UX Design Evidence](references/ethical-ux-design-evidence.md) for sources and interpretation limits.
