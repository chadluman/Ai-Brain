---
status: draft
owner: vault-owner
created: 2027-01-01
last_verified: 2027-01-01
review_by: 2027-04-01
risk: R0
tags: [skill, reference, desktop, macos, windows, electron, security]
sources:
  - https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution
  - https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/smartscreen-reputation
  - https://learn.microsoft.com/en-us/azure/artifact-signing/overview
  - https://learn.microsoft.com/en-us/azure/artifact-signing/quickstart
  - https://www.electronjs.org/docs/latest/tutorial/code-signing
---

# Desktop Code Signing for macOS and Windows

Verified 2027-01-01 against public official documentation. Use when choosing signing identities or preparing a macOS or Windows desktop app for distribution outside an app store. Update verification, rollout, and rollback remain in [Desktop App Distribution Design](../SKILL.md). Purchasing certificates or subscriptions, creating signing credentials, submitting a build for notarization, and publishing a release require separate authorization.

## macOS Direct Distribution

[Apple's notarization guide](https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution) describes notarization as an automated check of Developer ID-signed software; it is not App Review. Since macOS 10.15, all software built after 2019-06-01 and distributed with Developer ID must be notarized. Mac App Store distribution does not require this notarization step.

Apple requires:

- Valid code signatures for all distributed executables, using a Developer ID certificate appropriate to the artifact. Mac Distribution, ad hoc, Apple Developer, and local development certificates are not substitutes for direct distribution.
- The Hardened Runtime capability for the app and command-line targets.
- A secure timestamp on the code signature.
- No enabled `com.apple.security.get-task-allow` entitlement in the distributed app, except for the specific debugging case Apple describes.
- Properly formatted entitlements and linking against the macOS 10.9 or later SDK.

Review the notarization log for warnings even when notarization succeeds, and test the notarized build. Staple the ticket so the ticket is attached to the software; the notary service also publishes it online for Gatekeeper. If a Developer ID signing key is exposed, Apple can work with the developer to revoke tickets for unauthorized versions.

Plugins and drivers loaded by an app may require additional entitlements. Apple notes that the Disable Library Validation entitlement is no longer needed beginning in macOS 10.15. Record a justification for every entitlement instead of copying a broad set from another project.

## Windows

[Microsoft's SmartScreen guidance](https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/smartscreen-reputation) says SmartScreen evaluates publisher reputation and file-hash reputation. A newly signed binary can still show a warning until reputation accumulates. Unsigned files start without reputation for each new version. Microsoft Store apps are re-signed by Microsoft and do not receive SmartScreen download warnings.

- Extended Validation (EV) certificates no longer bypass SmartScreen. Do not buy EV solely to avoid warnings.
- A self-signed certificate produces the same first-download behavior as no signature.
- Keep a consistent signing identity, sign every release, and do not modify files after signing. There is no mechanism to submit a file manually for consumer SmartScreen reputation review.
- On Windows 11, Smart App Control may supersede SmartScreen. It blocks unsigned files unless they have a positive reputation, and it applies to executable files whether or not they were downloaded from the internet.

Microsoft recommends Artifact Signing (formerly Trusted Signing) for non-Store distribution. [Microsoft Learn](https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/smartscreen-reputation) listed its price as starting at $9.99/month when checked on 2027-01-01; recheck before budgeting. It requires identity validation and no hardware token, and its signed files still accumulate reputation over time. According to [Microsoft's overview](https://learn.microsoft.com/en-us/azure/artifact-signing/overview), keys are held in FIPS 140-3 level 3 certified HSMs, and only a digest is signed; the file itself does not leave the endpoint.

The [Artifact Signing quickstart](https://learn.microsoft.com/en-us/azure/artifact-signing/quickstart) lists Public Trust certificates as available to organizations in the United States, Canada, the European Union, the United Kingdom, Australia, New Zealand, Japan, South Korea, Singapore, Switzerland, Norway, and Israel. Individual developers must be in the United States or Canada. Check eligibility before planning a release around this service. Alternatives described in Electron's documentation include traditional certificates and provider-hosted cloud signing.

## Electron-Specific Considerations

[Electron's code-signing documentation](https://www.electronjs.org/docs/latest/tutorial/code-signing) states that macOS signing requires Apple Developer Program enrollment, which has an annual fee, and Xcode on a macOS computer. On macOS, Electron ties several features to signing:

- Without a valid, consistent signature, `safeStorage` may cause Keychain prompts after every update. The `cookieEncryption` fuse has the same requirement.
- Login items set with `app.setLoginItemSettings()` can fail silently when the app is not packaged, signed, and notarized.
- `autoUpdater`, through `Squirrel.Mac`, requires the app to be signed for automatic updates to work.

Test an update between two signed builds of the actual app on macOS, and confirm that previously stored `safeStorage` data remains accessible.

The same Electron page differs from Microsoft's SmartScreen guidance in two places. Electron says Artifact Signing gets rid of SmartScreen warnings, whereas Microsoft says Artifact Signing reputation accumulates over time. Electron also says Microsoft has required EV certificates since June 2023 and that OV certificates no longer provide benefits, whereas Microsoft lists valid OV and EV certificates together. Use Microsoft's guidance for Windows trust behavior, and confirm with the chosen certificate provider which certificate types are currently offered and how their private keys must be stored.

## Release Checks

These checks are engineering recommendations:

1. Choose distribution channels and signing identities per operating system, and record eligibility, cost, key custody, and renewal ownership.
2. Complete exact-version security reviews for packaging, signing, and notarization tools before adding them to the pipeline.
3. Restrict signing jobs to protected release workflows and keep signing credentials out of pull-request builds from untrusted contributors.
4. Finish packaging and any file modifications before signing. Keep the signed artifact's checksum and signing identity with the release record.
5. On clean test machines, download the artifact through the intended release host and check installer launch, first run, platform-specific secure storage, and updates. Do not treat a local unsigned build as evidence for these checks.
6. Prepare a response for a compromised signing identity: stop releases, involve the certificate provider, revoke affected certificates or notarization tickets, and distribute a corrected signed release.

## Sources and Boundaries

| Source | Publisher | Version or date | Use |
|---|---|---|---|
| [Notarizing macOS software before distribution](https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution) | Apple | Living page, accessed 2027-01-01 | macOS notarization requirements |
| [SmartScreen reputation for Windows app developers](https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/smartscreen-reputation) | Microsoft | Updated 2026-05-06 | Windows reputation and certificate options |
| [What is Artifact Signing?](https://learn.microsoft.com/en-us/azure/artifact-signing/overview), [Artifact Signing quickstart](https://learn.microsoft.com/en-us/azure/artifact-signing/quickstart) | Microsoft | Overview updated 2026-05-12; quickstart accessed 2027-01-01 | Cloud signing design and eligibility |
| [Code Signing](https://www.electronjs.org/docs/latest/tutorial/code-signing) | Electron | Living page, accessed 2027-01-01 | Electron requirements and behavior |

Content is summarized from the publishers' documentation; licenses were not separately checked. Linux distribution and store submission workflows were not evaluated here. This reference does not approve any signing provider or tool and has not been exercised in a project. Re-check when signing prices, eligibility, certificate requirements, or operating-system trust behavior change.
