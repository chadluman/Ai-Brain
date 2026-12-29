---
name: age-assurance-minor-protection
description: "Use when a web or mobile product may have users under 18 or age-restricted features: Apple Declared Age Range, Google Play Age Signals, web age assurance, minor defaults, and parental consent. Not legal advice."
---

# Age Assurance and Minor Protection

## Outcome

Produce an age-handling design in which each journey knows which age signal it relies on and how strong that signal is, minors get protective defaults, parental consent and its revocation are enforced, age data is collected and used only for age-appropriate experiences, and every legal claim is traced to a current primary source and confirmed by qualified counsel.

General personal-data design belongs to [Privacy and Data Governance](../privacy-data-governance/SKILL.md); store submission evidence to [App Store Policy Readiness](../app-store-policy-readiness/SKILL.md); account states to [User Account Lifecycle](../user-account-lifecycle/SKILL.md); reporting, blocking, and enforcement to [Content Moderation Operations](../content-moderation-operations/SKILL.md).

Read [Age Assurance Evidence](references/age-assurance-evidence.md) before relying on any API name, jurisdiction, or date below.

## Snapshot and re-check

Dated 2026-12-11; Louisiana, Brazil, and Australia added 2026-12-28. App-store age laws are changing quickly and some have been enjoined and reinstated. At this date: Texas SB 2420 applies to new Apple Accounts from 2026-06-04 after an injunction was lifted, and Google Play verifies eligible Texas users; Google Play returns age ranges on a mandatory basis in California and Brazil from January 2027; Utah's developer duties start 2027-05-06; Alabama awaits Attorney General rules. Louisiana's app-store age law (Acts 2026, No. 185) takes effect 2027-07-01. Brazil's Digital ECA has been in force since 2026-03-17. Australia's social media minimum age obligation has applied since 2025-12-10 to age-restricted social media platforms. The amended US COPPA Rule has applied in full since 2026-04-22. Re-check every one of these before a decision.

## Required Inputs

- intended audience and minimum age; whether the product is directed to children, mixed-audience, or general with actual knowledge of child users
- distribution channels (App Store, Google Play, web, other stores) and the jurisdictions where users are located
- features that change risk for minors: messaging and contact with strangers, user-generated content, recommendations, live streaming, location, purchases and virtual currency, advertising, AI chat, notifications and engagement mechanics
- personal data collected from or inferred about minors, and every vendor or SDK that receives it
- current sign-up, account, and support flows; existing self-declared age data

## Decisions That Are Hard to Reverse

1. **Age signal per journey.** Choose, per journey, between self-declaration, a store or operating-system signal, age estimation, or verification. Self-declaration does not satisfy laws that require store-verified categories, and Ofcom's guidance states that self-declaration without other methods is not regarded as age assurance (see the evidence note). Record which signal each feature trusts and what happens when the signal is missing, declined, or conflicts with what the product already knows.
2. **Age bands, not birth dates.** Request the minimum bands the product's age gates need (Apple age gates in `requestAgeRange(ageGates:)`; Google Play custom age ranges, up to three minimum ages, changeable once a year). Do not store a birth date or ID document when a band answers the question.
3. **Significant-change definition.** Where laws require renewed parental consent for a significant change, the developer decides what counts. Define it before shipping (for example: new data categories, new contact or sharing features, a new monetization model, a changed age rating) and record each decision.

## Workflow

1. **Applicability map.** For each jurisdiction and channel, record the obligation, its effective date, who verifies age (store, OS, or developer), and the primary source. Mark anything sourced only from secondary analysis as unverified and route it to counsel.
2. **Apple.** Add the Declared Age Range capability and build with the iOS/iPadOS 26.2 SDK (Xcode 26.2) or later. At launch and before age-gated features, check `AgeRangeService.requiredRegulatoryFeatures` (iOS 26.4+) to learn whether the user is in a region with age obligations, then call `requestAgeRange(ageGates:)`. Handle minor, confirmed adult, unconfirmed adult, and declined; from iOS 26.5 a confirmed age returns a single `confirmed` value instead of the specific method. Use PermissionKit's significant-update flow (`SignificantAppUpdateTopic`) to block a significant change for a minor until a parent approves, adopt the new StoreKit age-rating property, and configure the App Store server notification that reports withdrawn parental consent.
3. **Google Play.** Integrate the Play Age Signals API (beta; library 0.0.6 at snapshot). Optionally call `getApplicableAgeFeatures()` (returns `MANDATORY_SHARING` where a law requires sharing), call `requestAgeSignalsAccess()`, and only when the status is `SHARED` call `checkAgeSignals()`. Handle `NOT_SHARED`, `VERIFICATION_REQUIRED` (send the user to the Play Store to verify; do not build your own bypass), `ageRangeSource` tiers, `significantChangeStatus` (approved, pending, declined), and `installId` for revoked-approval notices. Declare significant changes in Play Console.
4. **Web and other channels.** There is no store signal on the open web. Choose a proportionate method for the risk: self-declaration with protective defaults for low risk; age estimation or verification through a reviewed provider where law or risk requires it (UK Ofcom "highly effective" criteria; EU DSA Article 28 guidelines). Each provider is a third-party service and an R2/R3 data flow; evaluate it with [Third-Party Service Evaluation](../third-party-service-evaluation/SKILL.md) and the [Security Review](../../60-Templates/Security%20Review.md).
5. **Protective defaults for minors.** Apply the strongest defaults the evidence supports: private profiles, no contact from unknown adults, no precise location sharing, no personalized advertising or profiling, engagement features (streaks, autoplay, non-essential push) off by default, purchase limits and parental approval where required, and safeguards on AI chat. The EU guidelines list these as recommended measures for platforms accessible to minors.
6. **Consent and revocation.** When a parent revokes consent (Apple server notification, Google revoked-approval notice, or your own flow), stop the affected access promptly, preserve the account state, and tell the user what changed. Under COPPA, obtain verifiable parental consent before collecting personal information from children under 13 and get separate consent before disclosing it to third parties where the amended rule requires it.
7. **Conflicting signals.** Define what wins when a store signal, self-declaration, and the product's own knowledge disagree. Some laws prefer the store signal; others require the lower age or the developer's more accurate knowledge. Default to the more protective outcome until counsel confirms otherwise.
8. **Test.** Use Apple's sandbox and Google's `FakeAgeSignalsManager` and license-tester builds to cover each status, band, declined sharing, pending, approved, and declined significant changes, revoked consent, region not applicable, device not supported, network errors, and assistive technology.

## Safety and Permission Boundaries

- Age signals may be used only to provide age-appropriate experiences and comply with law. Google's API terms forbid using them for advertising, marketing, profiling, or analytics; apply the same limit to every source.
- Do not send age bands, verification results, or `installId` values to analytics or ad SDKs. Log decisions, not raw signals.
- Do not collect ID documents or biometric images yourself when a store, OS, or reviewed provider can return a band.
- Never block a user's access to their own data export or deletion because of an age check.
- This skill is not legal advice. Children's-privacy and app-store age laws need qualified counsel for each jurisdiction before launch.
- Turning on age gates, consent blocks, or account restrictions for real users is R3: get authorization immediately before the change, and keep a tested rollback that does not strand minors in an unprotected state.

## Completion

Deliver the jurisdiction and channel applicability map with sources and dates, the age-signal decision per journey, the significant-change policy, protective-default settings, consent and revocation handling, a data-flow entry for every age signal in the privacy record, test evidence per platform and status, the counsel review record, and remaining risks with re-check dates.
