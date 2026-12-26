---
name: ux-psychology-principles
description: "Use when designing or reviewing UI/UX against human perception and cognition: familiarity, target size, cognitive load, choices, input tolerance, peaks and endings, emphasis, complexity, and response time."
---

# UX Psychology Principles

## Outcome

Apply well-established findings from cognitive and behavioral psychology as design heuristics, so interfaces fit how people perceive, decide, remember, and act. The result is a design or review whose major interaction choices can be traced to a named principle, a user need, and evidence, without treating any principle as a rigid rule.

These principles are guidelines drawn from observed behavior. They explain likely tendencies; they do not replace usability testing or research with real users. For manipulative uses of the same psychology, use [Ethical UX Design](../ethical-ux-design/SKILL.md). For conformance testing, use [Web Accessibility Review](../web-accessibility-review/SKILL.md).

## Required Inputs

- The critical journeys, user goals, and the moments where users decide, wait, make errors, or abandon.
- Target platforms and input modes: pointer, touch, keyboard, voice, assistive technology, and spatial or gaze input where relevant.
- Existing conventions and design-system patterns the audience already knows.
- Evidence available: analytics, usability findings, support tickets, or none yet (label assumptions).

## The Ten Principles as Decision Heuristics

| Principle | Design implication | Common misuse to avoid |
|---|---|---|
| Jakob's Law (familiarity) | Start from conventions users bring from other products: layout, navigation placement, search, checkout flow, and design-system components. Familiarity lowers the effort spent learning the interface. | Treating it as a ban on innovation. Depart from convention only with a clear task benefit, then test that users understand it. |
| Fitts's Law (target acquisition) | Acquisition time grows with distance and shrinks with target size. Make targets large enough, separate adjacent targets, and place frequent actions near where attention or the pointer already is. | Sizing to the bare minimum, or crowding opposing actions such as accept and deny. |
| Miller's Law (chunking) | Working memory is limited, so group related content and controls into visually distinct chunks using spacing, headings, dividers, and proximity. | Citing "seven plus or minus two" to cap visible navigation items. Visible menus are scanned, not memorized. |
| Hick's Law (choice) | Decision time rises with the number and complexity of options. Show the right choices at the right moment, split complex tasks into steps, and highlight a recommended option when one exists. | Simplifying until icons or controls lose their meaning; pair icons with text labels, especially in navigation. |
| Postel's Law (robustness) | Accept varied, human input (formats, devices, input methods, assistive tech, connection quality) and normalize it, while keeping system output reliable, consistent, and accessible. | Strict format rules that reject valid names, addresses, or phone formats, or error messages that tell people their input is "wrong". |
| Peak-End Rule (memory) | People recall an experience mainly by its most intense moment and its ending. Design the moments of highest value and the final step deliberately, and prevent or soften negative peaks such as confusing errors. | Polishing only the happy path while leaving errors, waits, and confirmations neglected. |
| Aesthetic-Usability Effect | A visually coherent, pleasing interface is perceived as easier to use and earns more tolerance for minor issues. | Letting polish hide real usability defects, including in usability tests where participants rate attractive designs more favorably. |
| Von Restorff Effect (isolation) | The item that differs from its neighbors is noticed and remembered. Use contrast sparingly to mark the primary action or key information. | Emphasizing so many elements that none stands out, styling emphasis like advertising, or signaling difference by color alone. |
| Tesler's Law (conservation of complexity) | Every process has irreducible complexity; it is carried either by the system or by the user. Move as much as possible into design and engineering: defaults, prefill, inference, reuse of known data. | Pushing complexity onto users to save implementation effort, or hiding necessary controls until the interface becomes abstract. |
| Doherty Threshold (responsiveness) | Interaction feels productive when the system responds within roughly 400 ms. Give immediate feedback, and use perceived-performance techniques when real work takes longer. | Leaving actions without feedback, or making automatic changes so fast that users miss or distrust them. |

## Workflow

1. Name the journey and the decision points. For each screen or step, note what the user must recognize, choose, enter, wait for, and remember.
2. Check familiarity first (Jakob). List conventions the audience expects and record any deliberate departure with its rationale and test plan.
3. Check effort: target size, spacing, and placement (Fitts); number and complexity of choices (Hick); grouping and scanability (Miller).
4. Check tolerance: input formats accepted, normalization, device and assistive-technology range, localization and text expansion (Postel); complexity absorbed by the system (Tesler).
5. Check attention and memory: one clear emphasis per view (Von Restorff); visual coherence without masking defects (Aesthetic-Usability); peaks, endings, errors, and confirmations (Peak-End).
6. Check time: feedback within about 400 ms or an immediate progress state, skeleton or optimistic UI where appropriate, and honest progress for waits beyond about 10 seconds (Doherty).
7. Resolve conflicts explicitly. For example, reducing choices (Hick) must not remove cues users need (oversimplification), and adding friction can be right for destructive or consequential actions.
8. Validate with representative users where the decision matters. Compare observed task performance with subjective ratings, because attractive designs can inflate perceived usability.
9. Record which principle informed each material decision, the evidence, and any open question.

## AI and Spatial Interfaces

- **Intent-based AI interfaces.** Natural-language and generative interfaces shift complexity from commands to the system (Tesler), but they also remove visible options. Show what the system can do, offer examples or suggested prompts, keep familiar controls available, and make results editable and verifiable.
- **Mental models for AI.** Users bring expectations from search, chat, and human assistants. State capabilities and limits plainly, show progress while generating, and avoid implying certainty the system does not have.
- **Spatial computing.** Familiar components such as windows, sidebars, tabs, and search fields help people adopt new spatial platforms (Jakob). For gaze and gesture targeting, keep primary content in the central field of view, keep interactive elements at a consistent depth, and prefer rounded targets; platform guidance sets larger minimum target sizes for spatial input (Fitts).

## Turning Principles into Team Design Principles

1. Agree on a small set of team design principles that state priorities and trade-offs, are opinionated, memorable, and able to settle real disagreements. Avoid vague truisms.
2. For each team principle, name the psychological observation that supports it.
3. Derive a few concrete, checkable rules for the product from that pairing.
4. Make the principles visible in reviews and documentation, and revisit them when research contradicts them.

Example structure: team principle "clarity over abundance of choice" is supported by Hick's Law, which yields rules such as showing advanced options only after the primary task starts.

## Safety and Scope

- Do not use these principles to justify manipulative patterns such as disguised emphasis, forced friction on cancellation, or engagement loops. Route those questions to [Ethical UX Design](../ethical-ux-design/SKILL.md).
- Accessibility requirements take precedence over aesthetic or emphasis choices: contrast, non-color cues, target size, and reduced motion are checked against WCAG.
- This skill is R0 guidance. It approves no tool, library, or research platform.

## Outputs and Evidence

- A principle-by-principle review of the journey, with findings, severity, and recommended changes.
- Recorded convention departures and their test plans.
- Team design principles mapped to supporting observations and concrete rules, when requested.
- Validation evidence or a stated plan, and unresolved questions.

See [UX Psychology Principles Evidence](references/ux-psychology-principles-evidence.md) for sources, origins, and interpretation limits.
