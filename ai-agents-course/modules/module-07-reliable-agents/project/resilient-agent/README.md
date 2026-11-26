# Resilient API Agent

Module 7 project of **AI Agents with Python: Beginner to Production (2026)**.

A model client that keeps answering when providers fail, and keeps costs under control:

| Piece | File | What it does |
|---|---|---|
| One error set | `errors.py` | `RateLimited`, `ServerError`, `Timeout` (retryable), `BadRequest`, `CircuitOpen`, `AllProvidersFailed`, `BudgetExceeded` |
| Providers | `providers.py` | the `ModelClient` Protocol, `error_from_status()`, and `FakeProvider`: scripted outcomes (`"429"`, `"503"`, `"timeout"`, `"bad-json"`...), **not a model** |
| Retries | `retry.py` | only retryable errors, exponential backoff with full jitter, a cap, an attempt limit, `retry-after` respected (too long: fall back) |
| Circuit breaker | `breaker.py` | closed → open after 3 failures → half-open trial after 30 s, one per provider |
| Routing | `router.py` | a cheap rule picks the small or large tier; a check (valid JSON with the required keys) decides escalation |
| Cache | `cache.py` | stable keys, TTL, size limit, hit and miss counts |
| Context | `context.py` | trim large tool results; build a prompt within a token budget (instructions first, question last) |
| Tracing | `tracing.py` | one event per step, as JSON lines or compact text |
| The client | `agent.py` | `ResilientClient.ask()`: route → cache → fallback chain (breaker + retries per provider) → check/escalate → budget reservation before every call |
| Time | `clock.py` | `Clock` and `FakeClock`, so a 30 s backoff takes 0 s in demos and tests |

No runtime dependencies (plain Python 3.11+). Prices in `models.py` are **examples for fictional
models**, not real provider prices. Real providers plug in through adapters like the sketch in
`../../source/lesson-05/adapters.py`.

## Run it

```bash
uv sync                                         # or: python -m venv .venv && pip install pytest==9.2.0 mypy==2.4.1
uv run python -m resilient_agent demo --list    # normal, rate-limit, outage, escalate, budget
uv run python -m resilient_agent demo outage    # retries, fallback, breaker opens, provider skipped
uv run python -m resilient_agent demo rate-limit --json
uv run pytest -q                                # 51 tests, offline, < 1 s
uv run mypy --strict resilient_agent
```

Every demo runs offline: the providers are scripted fakes and time is simulated, so the output is the
same on every run (change `--seed` to change the jitter).
