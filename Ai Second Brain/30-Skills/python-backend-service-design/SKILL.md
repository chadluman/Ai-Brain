---
name: python-backend-service-design
description: Use when designing or hardening Python backend services with uv/pyproject.toml lockfiles, FastAPI/ASGI concurrency, Pydantic v2 validation, SQLAlchemy 2.0 pooling, OpenTelemetry, and pytest/ruff/typing gates.
---

# Python Backend Service Design

## Purpose

Design and operate maintainable, high-throughput Python backend services and operational tooling with reproducible dependency locking, safe ASGI concurrency, strict boundary validation, pooled database access, and automated static and runtime quality gates.

## When To Use

- Building or hardening HTTP/JSON APIs, background workers, or platform/DevOps services in Python 3.10+.
- Choosing between `async def` and synchronous `def` endpoints in FastAPI/ASGI or diagnosing event-loop stalls.
- Standardizing `pyproject.toml`, lockfiles, Pydantic v2 schemas, SQLAlchemy 2.0 pooling, and CI quality gates.

## Pair With

- [Backend Runtime and Framework Selection](../backend-runtime-framework-selection/SKILL.md) before committing to Python over other runtimes.
- [ORM and Data-Access Layer Design](../orm-data-access-design/SKILL.md) and [Database Performance Tuning](../database-performance-tuning/SKILL.md) for schema migrations, N+1 prevention, and query plans.
- [Observability and SLO Design](../observability-slo-design/SKILL.md) for SLI/SLO budgets and alerting strategy.

## Core Engineering Rules

1. **Reproducible packaging (`pyproject.toml` + lockfile):** Declare project metadata, supported Python version range, and dependency groups in `pyproject.toml`, and commit a universal lockfile (e.g., `uv.lock` via `uv sync --locked` in CI/Docker). Pin exact transitive versions for deployable services; never run unpinned `pip install` in production builds.
2. **Never block the ASGI event loop:** In FastAPI/ASGI, use `async def` only when all I/O inside the handler uses `await`-compatible async drivers (`httpx.AsyncClient`, `asyncpg`, `sqlalchemy.ext.asyncio`). If a handler calls synchronous blocking I/O (blocking DB drivers, SDKs, or file I/O), declare it as plain `def` so FastAPI dispatches it to the worker threadpool instead of stalling concurrent requests; offload CPU-bound work to a process pool or background queue.
3. **Pydantic v2 boundary validation:** Validate all external inputs (HTTP payloads, query params, env config via `pydantic-settings`, queue messages) at service boundaries with Pydantic v2 models. Use strict mode where silent type coercion creates correctness or financial risk, and keep domain models decoupled from ORM table models to avoid accidental field exposure.
4. **SQLAlchemy 2.0 & `asyncpg` connection pooling:** Use explicit session-per-request lifecycles with context managers, `expire_on_commit=False` when returning detached DTOs in async flows, and bounded pool sizing (`pool_size`, `max_overflow`, `pool_pre_ping=True`, `pool_recycle`) matched to worker count and database connection limits. Never share one `AsyncSession` across concurrent tasks.
5. **Structured logging & OpenTelemetry:** Emit JSON structured logs (e.g., `structlog` or JSON-formatted `logging`) carrying correlation/trace IDs and never log secrets or raw PII. Instrument HTTP, DB, and outbound clients with OpenTelemetry Python (traces and metrics are Stable; verify current Logs SDK maturity before adopting OTel log pipelines).
6. **CI quality gates:** Enforce `ruff check` + `ruff format --check`, static type checking (`mypy` or `pyright` in strict/standard mode), and `pytest` (with `pytest-asyncio` and isolated test DB fixtures) on every pull request.

## Safety & Risk Boundaries

- This skill is `R0` documentation. Installing packages, running migrations, or executing services locally is `R2` (verify lockfiles, dependency provenance, and isolated test databases).
- Running production schema migrations, rotating credentials, or deploying service changes is `R3` and requires explicit user authorization and a verified rollback plan.

## Evidence & References

- See [evidence notes](references/python-backend-service-design-evidence.md) for verified primary documentation (checked 2026-12-21) and the separation between documented library guarantees and engineering recommendations.
