# Domain and Certificate Evidence

Verified: 2026-10-21; certificate lifetime and issuance currency re-verified 2026-12-12

## Standards and Security Guidance

- [ACME, RFC 8555](https://www.rfc-editor.org/rfc/rfc8555.html) standardizes automated certificate-management interactions, including account, order, authorization, challenge, finalization, issuance, and revocation behavior.
- [CAA, RFC 8659](https://www.rfc-editor.org/rfc/rfc8659.html) defines DNS records that identify certificate authorities authorized to issue for a domain. It narrows issuance policy but does not prevent every account, DNS, CA, or application compromise.
- [Certificate Transparency v2, RFC 9162](https://www.rfc-editor.org/rfc/rfc9162.html) defines public logging and audit of certificate issuance. It supports detection and accountability rather than blocking issuance by itself.
- [OWASP Transport Layer Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html) provides application-facing HTTPS, protocol, certificate, and deployment guidance. Exact platform configuration must follow the current server and provider documentation.
- [OWASP HTTP Strict Transport Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Strict_Transport_Security_Cheat_Sheet.html) explains HSTS behavior and deployment risk, including the effect of `includeSubDomains` and preload.

## Decision Boundaries

- ACME automation removes manual renewal work only when challenge credentials, renewal jobs, failure alerts, account recovery, and replacement are all operated correctly.
- CAA changes can break expected issuance when the actual CA chain or delegated service is not understood. Test before enforcing during a migration.
- Transparency logs may expose hostnames. Avoid unnecessary sensitive names in public certificates and monitor for unexpected issuance.
- A DNS provider, registrar, CDN, hosting provider, and certificate authority may be the same vendor but remain distinct failure and permission domains.
- HTTPS at the edge does not prove encrypted, authenticated, or correctly routed traffic from the edge to the application origin.

## Certificate Lifetime and Issuance Currency (verified 2026-12-12)

- [CA/Browser Forum TLS Baseline Requirements](https://cabforum.org/working-groups/server/baseline-requirements/requirements/) (version 2.3.2, dated 2026-12-03), section 6.3.2, adopted through [Ballot SC-081](https://github.com/cabforum/servercert/pull/553): maximum validity for publicly trusted TLS subscriber certificates is 398 days for certificates issued before 2026-03-15, 200 days from 2026-03-15, 100 days from 2027-03-15, and 47 days from 2029-03-15. Section 4.2.1 cuts the domain and IP validation reuse period on the same dates to 200, 100, and then 10 days. The limits apply by issue date, so certificates already issued keep their expiry. The 200-day step is already in force. Private and internal PKI is outside the Baseline Requirements.
- [Let's Encrypt: Decreasing Certificate Lifetimes to 45 Days](https://letsencrypt.org/2025/12/02/from-90-to-45.html) (2025-12-02) and [Let's Encrypt profiles](https://letsencrypt.org/docs/profiles/) (updated 2026-10-04): the opt-in `tlsserver` profile has issued 45-day certificates with a 7-hour authorization reuse period since 2026-05-13 ([deployment confirmed 2026-05-14](https://community.letsencrypt.org/t/upcoming-let-s-encrypt-profile-changes-on-may-13-20th-and-27th/247049)). The default `classic` profile is scheduled to move to 64-day certificates with 10-day authorization reuse on 2027-02-10, then to 45 days with 7-hour reuse on 2028-02-16. A 6-day `shortlived` profile also exists. Let's Encrypt says a hard-coded 60-day renewal interval will no longer work and recommends ARI, or renewal at about two-thirds of the lifetime.
- [RFC 9773: ACME Renewal Information (ARI)](https://www.rfc-editor.org/info/rfc9773/) (Standards Track, June 2025) lets a CA suggest a renewal window, including early renewal ahead of a mass revocation. Client support varies, so confirm the exact ACME client and version.
- [Let's Encrypt: OCSP Service Has Reached End of Life](https://letsencrypt.org/2025/08/06/ocsp-service-has-reached-end-of-life) (2025-08-06): Let's Encrypt now publishes revocation only through CRLs. Do not build monitoring or stapling that assumes a Let's Encrypt OCSP responder exists.
- The same [Let's Encrypt profile announcement](https://community.letsencrypt.org/t/upcoming-let-s-encrypt-profile-changes-on-may-13-20th-and-27th/247049) limited the `tlsclient` profile to existing users until 2026-07-08 as Let's Encrypt ended TLS client-authentication certificates. Do not plan mutual TLS on publicly trusted Let's Encrypt server certificates. Use a private CA or workload identity per [Workload Identity Federation](../../workload-identity-federation/SKILL.md).
- Not verified this run: other CAs' default lifetimes and timelines, and the production availability of the proposed `dns-persist-01` ACME challenge (an IETF draft, which Let's Encrypt had said it expected in 2026). Check the chosen CA's own documentation.

### Decision effects

- With 47-day certificates and 10-day validation reuse, every public hostname needs fully automated validation and issuance. Manual DNS-01 updates, ticket-driven renewals, and certificates copied by hand onto appliances, CDNs, or load balancers will fail at the expected cadence.
- Inventory each place a certificate is installed (CDN, load balancer, origin, mobile certificate pinning, IoT, partner allow-lists), because each one needs automated replacement or a design that does not pin the leaf certificate.
- Alert on renewal failure and on remaining validity below roughly one-third of the lifetime, not on a fixed number of days chosen for 90-day or 398-day certificates.
