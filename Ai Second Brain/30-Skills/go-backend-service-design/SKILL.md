---
name: go-backend-service-design
description: Design idiomatic Go backend services: module layout, context propagation, log/slog, %w error wrapping, bounded errgroup concurrency, net/http timeouts/shutdown, DB pooling, and table/fuzz tests.
---

# Go Backend Service Design

## Outcome

Build maintainable, production-ready Go backend services that use idiomatic Go package structure, disciplined cancellation and timeouts, bounded concurrency, structured logging, explicit error handling, safe connection pooling, and race-checked testing without over-engineered abstractions.

## Required Inputs

- service responsibilities, API surface (HTTP/JSON, gRPC, workers), and SLOs (latency, availability, concurrency targets)
- Go toolchain version policy (aligning with Go's two-release support window) and target deployment runtime (containers, Kubernetes, serverless)
- data stores, external downstream dependencies, and timeout/retry budgets from [Service Resilience Design](../service-resilience-design/Service%20Resilience%20Design.md)
- observability requirements (structured log sink, OpenTelemetry metrics/traces) and database workload characteristics from [Database Performance Tuning](../database-performance-tuning/Database%20Performance%20Tuning.md)
- runtime selection rationale confirming Go fits the workload from [Backend Runtime and Framework Selection](../backend-runtime-framework-selection/Backend%20Runtime%20and%20Framework%20Selection.md)

## Safety and Permission Constraints

- Treat every HTTP request body, header, query parameter, and RPC payload as untrusted input: cap request body sizes (`http.MaxBytesReader`), validate inputs before processing, and avoid passing raw user strings into SQL or shell commands.
- Never log secrets, bearer tokens, session cookies, or unredacted PII via `log/slog`; implement `slog.LogValuer` or redaction wrappers on sensitive structs so secrets cannot leak into structured attributes.
- Adopting new third-party Go modules, enabling external telemetry exporters, or modifying CI/deployment configs are R2 actions requiring supply-chain review (`go.sum` verification, license/maintenance check); deploying service configuration changes, changing production DB pool ceilings, or rotating runtime credentials are R3 actions requiring explicit authorization and rollback steps.
- Never spawn unbounded goroutines per request or per queue item without a concurrency bound and cancellation path—unbounded goroutines cause memory exhaustion and cascading outages under load.

## Workflow

1. **Keep module and package layout flat and idiomatic:** Follow Go's official module layout guidance: place entrypoints under `cmd/<service>/main.go`, private application packages under `internal/` (enforced by the Go compiler), and keep packages grouped by domain responsibility rather than Java-style `controllers/`, `services/`, `models/`, `interfaces/` layers. Define small interfaces at the consumer side, not preemptively next to every struct.
2. **Propagate `context.Context` everywhere:** Pass `ctx context.Context` as the first parameter of every I/O, DB, RPC, and long-running function—never store a `Context` inside a struct. Derive request-scoped deadlines (`context.WithTimeout`) for downstream calls and always `defer cancel()` so timers and resources are released promptly.
3. **Standardize structured logging with `log/slog`:** Configure a single JSON `slog.Handler` at startup (writing to `os.Stdout`/`os.Stderr` as required by the runtime), attach request/trace correlation attributes via `slog.Logger.With` or context-aware handlers, and use explicit log levels (`Debug`, `Info`, `Warn`, `Error`) without noisy per-request debug dumps in production.
4. **Handle and wrap errors explicitly:** Wrap errors with context using `fmt.Errorf("action context: %w", err)` so callers can inspect chains with `errors.Is` and `errors.As` rather than string matching. Return errors up the call stack and log them once at the boundary (HTTP handler, RPC interceptor, or worker loop) to avoid duplicate log storms.
5. **Bound concurrency and eliminate data races:** Give every goroutine a clear owner, shutdown signal (`ctx.Done()`), and wait barrier. Use `golang.org/x/sync/errgroup` (`errgroup.WithContext` plus `SetLimit`) or worker pools to cap concurrent fan-out and propagate the first failure cleanly. Run `go test -race ./...` in CI on every change.
6. **Harden `net/http` servers and graceful shutdown:** Never use `http.ListenAndServe` with the default server in production—instantiate an explicit `http.Server` with `ReadHeaderTimeout`, `ReadTimeout`, `WriteTimeout`, and `IdleTimeout` (and `http.TimeoutHandler` or per-request contexts where appropriate). Listen for `SIGINT`/`SIGTERM` via `signal.NotifyContext`, stop accepting new connections, drain in-flight requests with `srv.Shutdown(shutdownCtx)`, and close DB pools and background workers cleanly.
7. **Configure database connection pools deliberately:** Whether using `database/sql` (`SetMaxOpenConns`, `SetMaxIdleConns`, `SetConnMaxLifetime`, `SetConnMaxIdleTime`) or PostgreSQL-native `pgxpool` (`MaxConns`, `MinConns`, `MaxConnLifetime`, `MaxConnIdleTime`), bound per-instance pool size against total database connection limits and server-side poolers (e.g., PgBouncer), always pass `ctx` to queries (`QueryContext`/`ExecContext`), and close `rows` immediately.
8. **Write table-driven tests, benchmarks, and fuzz tests:** Structure unit tests as table-driven subtests (`t.Run`) covering normal, boundary, cancellation, and error-wrapping paths. Add `testing.F` fuzz tests (`go test -fuzz=...`) for parsers, decoders, validators, and untrusted-input handlers, and use `httptest` for handler contract tests.

## Stopping Conditions

- Stop if a proposed architecture introduces a heavy framework or deep multi-layer abstraction where standard library `net/http` plus focused packages suffice, without a documented rationale.
- Stop if production `http.Server` timeouts, graceful shutdown handling, or database pool bounds are missing from the service design.
- Stop before adding unreviewed third-party Go modules (R2) or applying production pool/runtime/deployment changes (R3) without required review and approval.

## Required Outputs and Evidence

- Service package layout diagram (`cmd/`, `internal/`) and dependency boundary notes
- HTTP/RPC server configuration checklist (explicit timeouts, body limits, `SIGINT`/`SIGTERM` graceful shutdown)
- Concurrency and error-handling design (bounded `errgroup`/worker limits, `%w` wrapping, single-boundary `log/slog` logging)
- Database pool sizing table (`MaxOpenConns`/`MaxConns`, lifetimes, and alignment with DB/PgBouncer limits)
- Verification output: `go vet ./...`, `go test -race ./...`, and fuzz-test seed/run summary for untrusted-input parsers

## References

- [Go Backend Service Design Evidence](references/go-backend-service-design-evidence.md)
- [Backend Runtime and Framework Selection](../backend-runtime-framework-selection/Backend%20Runtime%20and%20Framework%20Selection.md)
- [Service Resilience Design](../service-resilience-design/Service%20Resilience%20Design.md)
- [Database Performance Tuning](../database-performance-tuning/Database%20Performance%20Tuning.md)
- [Observability and SLO Design](../observability-slo-design/Observability%20and%20SLO%20Design.md)
