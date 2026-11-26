# Module 7 lesson plan: Reliable and Efficient Agents

Language: English narration (voice `am_michael`, beginner pacing). Theme: **Blueprint** (new for this
module). Every lesson: objectives, a real-life analogy, What → Why → How → Where, code next to its real
output, a table or comparison, a "Pause and try", an interview corner, practice questions (answers in
[quiz.md](quiz.md)), two quick checks, a recap and a "coming next" card. All demos run offline: the
providers are labelled fakes and time is simulated where waits would be long.

| # | Lesson | Ideas | Analogy | Demo (real output) |
|---|---|---|---|---|
| 1 | Why agents fail in production | 429, 5xx, timeouts, 4xx, bad answers; temporary vs permanent; per-call failures compound over agent steps; the module's toolkit | a busy restaurant kitchen; a chain and its weakest link | `flaky_api.py` (6 of 20 fail), `agent_steps.py` (p^steps) |
| 2 | Retries done right | naive retries, exponential backoff + cap, full jitter, thundering herd, attempt limits, timeouts, idempotency, starting values | redialling a busy helpline | `naive_vs_backoff.py`, `retry_demo.py`, `timeout_demo.py` |
| 3 | Rate-limit-aware concurrency | requests/tokens per minute, concurrency, `asyncio.Semaphore`, retry-after and rate-limit headers, retries inside the slot | a toll plaza | `semaphore_demo.py` (peak 3, 0.8 s), `rate_headers.py` |
| 4 | Circuit breakers | closed / open / half-open, threshold and reset time, what counts as failure, one breaker per provider, injected clock | the fuse box | `breaker_demo.py` (open, failed trial, recovery) |
| 5 | Fallbacks and other providers | `ModelClient` Protocol; Anthropic, OpenAI, Gemini, Ollama adapters (sketch); one error set; fallback chain with structured-output check | universal travel adapters | `adapters.py` (read), `fallback_demo.py` |
| 6 | Choosing and routing models | small vs large, a cheap router, escalation on failed checks, comparing cost and quality on your own cases | nurse first, specialist when needed | `routing_demo.py`, `compare_models.py` |
| 7 | Caching | response cache (key, TTL), what never to cache, provider prompt caching (Anthropic `cache_control`), the two caches compared | a help-desk FAQ sheet | `cache_demo.py` (2 paid calls for 4), `prompt_cache.py` (read) |
| 8 | Context engineering | cost/speed/quality of context, count tokens, worst-case cost, trim tool results, order (question last), budgets, exact counting (read) | packing a cabin bag | `context_demo.py` (13,027 → 224 tokens), `context.py` |
| 9 | Project part 1 | uv (`init`, `add`, `sync`, `run`), architecture, errors, providers + fakes, clock, retries, breaker, the fallback chain | | `uv init/add/sync`, `pytest`, `demo rate-limit`, `demo outage` |
| 10 | Project part 2 + wrap-up | `ask()`, router, cache, budget reservation, prices, tracing (JSON / text), tests with fakes, troubleshooting, module quiz, challenge, docs | | `demo normal/escalate/budget`, `--json`, pytest (51), mypy --strict |

YouTube: four parts, whole lessons only: lessons 1–3, 4–6, 7–8, 9–10 (see [youtube.md](youtube.md) and
[youtube-chatgpt-prompts.md](youtube-chatgpt-prompts.md)).
