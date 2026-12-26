---
status: draft
owner: vault-owner
created: 2026-12-25
last_verified: 2026-12-25
review_by: 2027-03-25
risk: R0
tags: [skill, reference, ux, psychology, evidence]
sources:
  - https://lawsofux.com/
  - https://www.nngroup.com/articles/ten-usability-heuristics/
---

# UX Psychology Principles — Evidence

Synthesized 2026-12-25 from a user-supplied copy of *Laws of UX, Second Edition* by Jon Yablonski (O'Reilly Media, February 2024; ISBN 978-1-098-14696-2; source PDF SHA-256 `fe24b23b51808853090f63b182caf59902456bd3a6350aa67612625567fd9422`). The book is copyrighted; this note and the skill paraphrase its ideas in original wording and reproduce no passages or figures. The underlying research is cited by its original publication so claims can be checked independently of the book.

## Source Book

- Jon Yablonski, *Laws of UX*, 2nd ed. (O'Reilly Media, 2024). Publisher page: [oreil.ly/laws-of-UX-2e](https://oreil.ly/laws-of-UX-2e). Companion site: [lawsofux.com](https://lawsofux.com/).
- Scope used: Preface (including the second-edition note on LLMs, AI image generation, and spatial computing), Chapters 1–10 (one principle each), Chapter 11 (building awareness, team design principles, and linking principles to supporting observations and rules), and Chapter 12 (ethics, distilled separately into [Ethical UX Design](../../ethical-ux-design/SKILL.md)).
- The book presents these as guidelines, not strict laws, and not a substitute for user research. The skill keeps that framing.

## Principle Origins

| Principle | Origin cited | Notes for interpretation |
|---|---|---|
| Jakob's Law | Jakob Nielsen, "End of Web Design," Nielsen Norman Group, 2000; Nielsen, "Mental Models," 2010 | Convention is a default, not a prohibition on novelty; test departures. |
| Fitts's Law | Paul M. Fitts, "The Information Capacity of the Human Motor System in Controlling the Amplitude of Movement," *Journal of Experimental Psychology* 47(6), 1954 | Index of difficulty uses distance and target width. Applies to pointer, touch, and gaze targeting. |
| Miller's Law | George A. Miller, "The Magical Number Seven, Plus or Minus Two," *Psychological Review* 63(2), 1956; Nelson Cowan, "The Magical Number 4 in Short-Term Memory," *Behavioral and Brain Sciences* 24(1), 2001 | The durable lesson is chunking. Later work puts short-term capacity nearer four chunks, and capacity varies by person and familiarity. |
| Hick's Law | W. E. Hick, 1952, and Ray Hyman, 1953, on reaction time and number of stimuli; Sheena S. Iyengar and Mark R. Lepper, "When Choice Is Demotivating," *JPSP* 79(6), 2000 | Choice overload is context-dependent; the jam study is a well-known illustration, and later replications have found mixed results. |
| Postel's Law | Jon Postel, RFC 793, *Transmission Control Protocol*, 1981 (robustness principle) | A networking principle adapted to UX. Liberal input acceptance still requires validation and security checks on the server. |
| Peak-End Rule | Daniel Kahneman, Barbara L. Fredrickson, Charles A. Schreiber, and Donald A. Redelmeier, "When More Pain Is Preferred to Less: Adding a Better End," *Psychological Science* 4(6), 1993; Redelmeier and Kahneman, *Pain* 66(1), 1996 | A memory bias; negative moments weigh heavily (negativity bias). |
| Aesthetic-Usability Effect | Masaaki Kurosu and Kaori Kashimura, "Apparent Usability vs. Inherent Usability," CHI '95; Noam Tractinsky, A. S. Katz, and D. Ikar, "What Is Beautiful Is Usable," *Interacting with Computers* 13(2), 2000; Andreas Sonderegger and Jürgen Sauer, *Applied Ergonomics* 41(3), 2010 | Aesthetics can mask usability problems and bias subjective test ratings. |
| Von Restorff Effect | Hedwig von Restorff, "Über die Wirkung von Bereichsbildungen im Spurenfeld," *Psychologische Forschung* 18, 1933; Shelley E. Taylor and Susan E. Fiske, 1978, on salience | Related attention effects: banner blindness and change blindness. |
| Tesler's Law | Larry Tesler, law of conservation of complexity, as described in Dan Saffer, *Designing for Interaction* (Peachpit, 2006); John M. Carroll and Mary Beth Rosson, "Paradox of the Active User," 1987 | Complexity is moved, not removed. Users tend to start using software without reading manuals. |
| Doherty Threshold | Walter J. Doherty and Ahrvind J. Thadani, "The Economic Value of Rapid Response Time," *IBM Systems Journal* 21(3), 1982; Robert B. Miller, "Response Time in Man-Computer Conversational Transactions," FJCC, 1968; Brad A. Myers, "The Importance of Percent-Done Progress Indicators," CHI '85 | Under 400 ms supports productivity. Miller's response-time limits inform the roughly 10-second attention limit. |

## Supporting Concepts

- Cognitive load: John Sweller, "Cognitive Load During Problem Solving," *Cognitive Science* 12(2), 1988.
- Fast and slow thinking (System 1 and System 2): Daniel Kahneman, *Thinking, Fast and Slow* (2011). First impressions of websites form very quickly: Gitte Lindgaard et al., "You Have 50 Milliseconds to Make a Good First Impression!," *Behaviour & Information Technology* 25(2), 2006.
- Flow: Mihály Csíkszentmihályi, *Flow: The Psychology of Optimal Experience* (1990).
- Cognitive biases: Amos Tversky and Daniel Kahneman, 1972 onward.
- Touch target guidance referenced by the book: Apple Human Interface Guidelines (44 × 44 pt touch, 60 × 60 pt spatial), Material Design (48 × 48 dp, 8 dp spacing), WCAG. Current normative web requirement: [WCAG 2.2 SC 2.5.8 Target Size (Minimum)](https://www.w3.org/WAI/WCAG22/understanding/target-size-minimum.html), 24 × 24 CSS px with exceptions; treat platform recommendations as preferred sizes.
- Responsive design: Ethan Marcotte, "Responsive Web Design," A List Apart, 2010. Progressive enhancement: Steve Champeon and Nick Finck, SXSW 2003.

## Interpretation Limits

- These are heuristics about tendencies. Effect sizes vary with task, audience, culture, and context.
- Popular restatements (for example, a fixed seven-item limit) are often misreadings; prefer the underlying mechanism.
- Psychology explains why users may behave a certain way; it does not prove that a specific design works for a specific audience. Validate consequential decisions with representative users.
- Second-edition additions on AI and spatial computing are framed as applications of the same principles, not new laws.

## Review Questions

- Can each major interaction decision be traced to a principle, a user need, or evidence?
- Were any principles applied as rigid numeric rules?
- Were convention departures tested with users?
- Were accessibility requirements checked independently of aesthetic or emphasis choices?
