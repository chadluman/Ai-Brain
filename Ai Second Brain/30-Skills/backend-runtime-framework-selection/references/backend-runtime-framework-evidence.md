# Backend Runtime and Framework Evidence

Verified: 2026-10-21. The Node.js snapshot and security advisory currency below were checked 2026-12-23 (prior check 2026-12-14). The other lifecycle links were not re-fetched on that date.

## Runtime Lifecycle Sources

- [Node.js releases](https://nodejs.org/en/about/previous-releases) documents current release phases, LTS status, end-of-life lines, and a changing release-cycle policy. The page says production applications should use supported LTS lines.
- [Python version status](https://devguide.python.org/versions/) records supported CPython branches, status, schedules, and end-of-life dates.
- [.NET support policy](https://dotnet.microsoft.com/en-us/platform/support/policy/dotnet-core) distinguishes LTS and STS support, patch requirements, supported releases, and OS-policy dependencies.
- [Go release history and policy](https://go.dev/doc/devel/release) states that a major Go release is supported until two newer major releases exist and records security and bug-fix releases.
- [Rust platform support](https://doc.rust-lang.org/rustc/platform-support.html) defines target support tiers and their build, test, host-tool, and guarantee differences. It does not provide a long-term support branch.
- [Oracle Java SE support roadmap](https://www.oracle.com/java/technologies/java-se-support-roadmap.html) documents Oracle JDK support and licensing timelines. Other OpenJDK distributions have separate support and license terms and must be evaluated independently.

## Node.js Snapshot (accessed 2026-12-14)

The [Node.js releases page](https://nodejs.org/en/about/previous-releases) says production applications should use Active LTS or Maintenance LTS. On that page, accessed 2026-12-14:

- Node.js 26 (Lithium) is LTS. The [26.13.0 release note](https://nodejs.org/en/blog/release/v26.13.0) (2026-10-28) says 26 entered LTS that day and will receive updates through the end of April 2029.
- Node.js 24 and 22 are also listed as LTS. Read the release schedule for their exact end dates before writing them into an ADR. This check did not copy an end date for either line.
- Node.js 20 and 25 are EOL. Do not select them for new production work.
- Node.js 27 is Alpha. It is not a production line.

[Evolving the Node.js release schedule](https://nodejs.org/en/blog/announcements/evolving-the-nodejs-release-schedule) (2026-03-10) says that, starting with Node.js 27, there is one major per year and every major becomes LTS after its Current phase. Node.js 26 is the last line under the previous odd/even model. The post says the schedule can still change and points at `schedule.json` as the current support record.

### Node.js Security Advisory Currency (checked 2026-12-23)

- **Critical `JSON.parse()` memory corruption (`CVE-2026-143945`).** Per the [Node.js 26.15.1 security notice](https://nodejs.org/en/blog/vulnerability/december-2026-json-parse-vulnerability), V8 14.6 in Node.js 26.x up to `26.15.0` (and Node.js 27 alpha up to `27.0.0-alpha.0.3.0`) leaves internal state corrupted on certain deeply nested, malformed JSON documents even when `JSON.parse()` throws `SyntaxError`. Wrapping calls in `try`/`catch` or relying on a framework JSON parser does not prevent it; upgrade to `26.15.1` or later (Node.js 27 alpha: `27.0.0-alpha.0.4.0`). The fix shipped in `26.15.1` on 2026-12-17. Node.js 24 and 22 are **not** affected.
- **2026-12-09 security releases.** Per [Node.js December 9, 2026 Security Releases](https://nodejs.org/en/blog/vulnerability/december-2026-security-releases), updates `v26.15.0`, `v24.24.0`, and `v22.24.0` fixed high-severity issues across 26.x, 24.x, and 22.x—HTTP/2 `respondWithFD()` use-after-free crash (`CVE-2026-143941`), TLS 1.2 renegotiation leaving `socket.authorized` true (`CVE-2026-143942`), bracketed IPv6 literal skipping IP SAN matching (`CVE-2026-143943`), and PEM public key `Proc-Type`/`DEK-Info` headers blocking the event loop on OpenSSL pass-phrase input (`CVE-2026-143948`)—plus medium-severity fixes and dependency updates (`llhttp`, `openssl`, `undici`, `zstd`).
- **Minimum patched LTS floors (2026-12-23):** Node.js `26.15.1`, `24.24.0`, and `22.24.0`. Re-check the [Node.js vulnerability blog](https://nodejs.org/en/blog/vulnerability) before pinning or upgrading.

## Interpretation Boundaries

- A supported language runtime does not imply support for a framework, database driver, native dependency, operating system, container base, serverless host, or CPU architecture.
- Long-term support describes maintenance timing, not application fitness, security assurance, or zero-cost support.
- Framework documentation and benchmarks are maintainer evidence. Reproduce the workload with exact versions, deployment settings, and representative data.
- Developer throughput includes type checking, builds, test speed, debugging, profiling, deployment, incident work, upgrades, and hiring, not only lines of code.
- Memory-safe languages can eliminate classes of defects but do not prevent authorization, injection, logic, dependency, or operational failures.
- Serverless or edge runtime labels can hide limits on sockets, binaries, filesystem, duration, concurrency, background work, regions, and observability. Verify the selected host contract.

## Candidate Review Record

For every candidate, record:

- runtime, distribution, framework, server, package manager, and exact versions
- official support and security-policy URLs plus end dates
- license and production-support terms
- supported OS, architecture, hosting, driver, SDK, and observability matrix
- dependency count, native components, install hooks, downloads, telemetry, and network destinations
- measured workload results and the scripts or fixtures used to reproduce them
- patch, upgrade, rollback, and exit plan

## Re-Review Triggers

- runtime or framework support, license, security policy, or release-cycle change
- target OS, architecture, hosting, protocol, driver, or SDK change
- new workload shape, performance objective, compliance scope, or operational constraint
- upgrade failure, repeated incident friction, dependency compromise, or maintainer decline
