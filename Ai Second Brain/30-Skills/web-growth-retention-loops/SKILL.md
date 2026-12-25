---
name: web-growth-retention-loops
description: "Use after launch to grow activation and retention: cohort analysis, habit loops, consent-aware lifecycle triggers, qualitative feedback, honest cancellation flows, and experimentation cadence."
---

# Web Growth and Retention Loops

## Outcome

Establish a sustainable post-launch growth operating loop that compounds product value through measured activation-to-retention cohorts, consent-respecting lifecycle touchpoints, qualitative user feedback, fair cancellation/win-back flows, and disciplined hypothesis-driven experimentation.

This skill bridges launch and ongoing growth without duplicating neighboring skills: use [User Onboarding Design](../user-onboarding-design/SKILL.md) for the first session through initial activation, [Analytics and Experimentation Design](../analytics-experimentation-design/SKILL.md) for event contracts and A/B test validity, [Email Deliverability Operations](../email-deliverability-operations/SKILL.md) for SPF/DKIM/DMARC/RFC 8058 transport compliance, and [Legal Policy Pages Design](../legal-policy-pages-design/SKILL.md) for disclosures and auto-renewal rules. Read [Growth and Retention Evidence](references/growth-retention-evidence.md) for regulatory notes (including 2026 FTC status).

## Required Inputs

- Clear activation event (the first moment a user receives real value) and natural usage cadence (daily, weekly, monthly, transactional)
- Dated baseline cohort retention curves, acquisition channel breakdown, churn/cancellation reasons, and gross/unit economics ([Product Economics Planning](../product-economics-planning/SKILL.md))
- Consent records and channel permissions (email marketing opt-in, push permission, in-app preferences, GPC/opt-out flags)
- Support ticket tags, session/interview notes, and product roadmap capacity

## Workflow

1. **Diagnose where value breaks before spending on acquisition:** Build simple time-based retention cohorts (Day 1 / Day 7 / Day 30 or natural billing cycles) segmented by acquisition channel and core persona. Prioritize fixing leaky activation or core retention before scaling paid traffic.
2. **Map the core habit and value loop:** Identify the real Trigger -> Core Action -> Tangible Reward -> Stored Value / Next-Trigger cycle that brings users back naturally. Prefer genuine utility (saved state, collaboration, useful alerts, digests) over artificial streaks or guilt notifications.
3. **Design consent-aware lifecycle messaging:** Trigger transactional, onboarding, milestone, and re-engagement messages from real product state—not arbitrary calendar blasts. Separate essential transactional mail from marketing/subscribed streams, honor explicit opt-in where required (GDPR/ePrivacy), enforce frequency caps and quiet hours, and include clear one-click unsubscribe and in-message opt-out ([Email Deliverability Operations](../email-deliverability-operations/SKILL.md); FTC CAN-SPAM / RFC 8058).
4. **Build continuous qualitative feedback loops:** Collect lightweight, non-blocking signals at high-intent moments (post-activation check-in, feature abandonment, support resolution, cancellation reason picklist + optional free text). Pair quantitative drop-off points with 5–10 real user conversations before designing big solutions.
5. **Implement honest, friction-light cancellation and offboarding:** Provide a findable self-serve cancellation path comparable in effort to signup, disclose billing end dates and data export/retention windows clearly, offer optional neutral alternatives (pause, downgrade) without obstruction or confirmshaming, and delete or export user data per policy.
6. **Run a steady, hypothesis-driven experimentation cadence:** Maintain one prioritized backlog scored by user impact, evidence confidence, and engineering effort (avoid arbitrary precision). Define hypothesis, single treatment, primary metric, long-term guardrails (retention, refunds, spam complaints, unsubscribe rate, Core Web Vitals, support load), stop rule, and documented learn/ship/rollback decision.
7. **Review growth health monthly with anti-vanity discipline:** Pair acquisition volume with activation rate, retained active cohorts, net revenue/churn (when monetized), complaint/unsubscribe rates, and customer support trends. Retire experiments and messages that lift short-term clicks while raising churn, refunds, or complaints.

## Guardrails

- **No spam, dark patterns, or forced retention:** Never send marketing email without appropriate consent/legal basis, never hide unsubscribe links behind logins, and never build "roach motel" cancellation mazes. Keep frequency caps tight to protect sender reputation and user trust.
- **2026 FTC Negative Option Rule status:** Do **not** cite the vacated 2024 Click-to-Cancel rule as in-force federal law (conformed 2026-02-12); instead, design transparent auto-renewal disclosures, affirmative consent, and frictionless online cancellation to meet ROSCA, FTC Act Section 5, and applicable state auto-renewal laws (for example California's ARL). Verify current legal obligations with counsel.
- **Privacy and data minimization:** Segment cohorts and trigger lifecycle flows from first-party minimal events; do not upload customer lists to ad networks or third-party engagement tools without review, disclosure, and lawful basis/consent (R3).
- **R3 boundaries:** Launching live lifecycle email/SMS campaigns, changing subscription pricing or cancellation flows, enabling third-party marketing pixels/CDPs, or sending bulk re-engagement blasts requires explicit owner authorization and suppression verification.

## Completion

Deliver the cohort retention baseline (by channel/segment), habit/value loop map, lifecycle trigger matrix (stream class, consent basis, trigger, frequency cap, exit rule, unsubscribe link), qualitative feedback plan, offboarding/cancellation checklist, prioritized experiment backlog with guardrails, and monthly review scorecard.
