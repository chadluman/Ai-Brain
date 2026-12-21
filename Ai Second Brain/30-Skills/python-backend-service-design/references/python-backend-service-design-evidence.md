---
status: draft
owner: vault-owner
created: 2026-12-21
last_verified: 2026-12-21
review_by: 2027-03-21
risk: R0
tags: [evidence, python, backend, fastapi, pydantic, sqlalchemy]
sources:
  - https://docs.python.org/3/
  - https://docs.astral.sh/uv/
  - https://fastapi.tiangolo.com/async/
  - https://docs.pydantic.dev/latest/
  - https://docs.sqlalchemy.org/en/20/orm/extensions/asyncio.html
  - https://opentelemetry.io/docs/languages/python/
  - https://docs.astral.sh/ruff/
---

# Python Backend Service Design — Evidence Notes

Verified against official primary documentation on **2026-12-21**.

## Verified Primary-Source Facts

- [Python 3 Documentation](https://docs.python.org/3/) (Python 3.15.3 documentation active on 2026-12-21) provides the canonical standard library, typing, and packaging references.
- [uv Documentation](https://docs.astral.sh/uv/) documents `uv` as a Rust-based Python package and project manager with `pyproject.toml` project management, a universal lockfile, Python version management, Cargo-style workspaces, and a `pip`-compatible CLI.
- [FastAPI Concurrency and async / await](https://fastapi.tiangolo.com/async/) explicitly documents using `async def` for path operation functions calling `await`-compatible async libraries, and using normal `def` for path operation functions calling synchronous blocking I/O libraries (so FastAPI runs them in an external threadpool rather than blocking the event loop).
- [Pydantic Validation Documentation](https://docs.pydantic.dev/latest/) (v2.14.4 active on 2026-12-21) documents Python 3.10+ support, Rust-powered core validation, strict vs. lax validation modes, JSON Schema emission, `dataclass`/`TypedDict` validation, and custom validators/serializers.
- [SQLAlchemy 2.0 Asyncio Extension](https://docs.sqlalchemy.org/en/20/orm/extensions/asyncio.html) documents asyncio Core and ORM support via asyncio-compatible dialects (such as `asyncpg`) and the `sqlalchemy[asyncio]` extra (which installs the required `greenlet` dependency).
- [OpenTelemetry Python Documentation](https://opentelemetry.io/docs/languages/python/) documents Python 3.10+ support and component maturity as of 2026-12-21: **Traces = Stable**, **Metrics = Stable**, **Logs = Development**.
- [Ruff Documentation](https://docs.astral.sh/ruff/) documents `pyproject.toml` configuration, Python 3.15 compatibility, >900 built-in lint rules, and drop-in linting/formatting parity with Flake8, isort, and Black.

## Engineering Recommendations vs. Verified Facts

- **Verified facts:** The library APIs, FastAPI `async def` vs. `def` execution semantics, Pydantic v2 strict/lax modes, SQLAlchemy 2.0 asyncio + `greenlet` requirements, and OpenTelemetry Python component maturity levels are documented directly by the upstream projects above.
- **Production recommendations:** Enforcing `uv sync --locked` in CI/Docker, keeping Pydantic DTOs separate from ORM models, bounding SQLAlchemy pool sizes relative to worker count and DB limits, avoiding shared `AsyncSession` across concurrent tasks, and pairing `ruff` with `mypy`/`pyright` and `pytest` in CI are engineering recommendations built on those primitives.
