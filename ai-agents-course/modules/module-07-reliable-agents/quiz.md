# Module 7 quiz with answers

Every lesson ends with practice questions and one or two quick checks; the five module questions
close lesson 10. Answers that involve running code were checked by running it.

## Lesson quick checks

**L1 Q1.** A call fails with HTTP 401. **Answer:** stop and report it: the key is missing or invalid,
and the same request will always fail. **L1 Q2.** 95% per call, 10 steps: about **60%** (0.95¹⁰ ≈ 0.60).

**L2 Q1.** Why jitter? So clients that failed together don't retry at the same moment (the thundering
herd). **L2 Q2.** Base 0.5 s, cap 8 s, before the 6th retry: at most **8 s** (0.5 × 2⁵ = 16, capped).

**L3 Q1.** 10 calls of 0.2 s with `Semaphore(5)`: about **0.4 s** (two rounds). **L3 Q2.** A 429 with
`retry-after: 20`: wait at least 20 s, or fail over to another provider.

**L4 Q1.** Breaker OPEN: fail fast, or use the fallback, without calling. **L4 Q2.** A failed half-open
trial: back to **OPEN** for another reset period.

**L5 Q1.** HTTP 200 but missing JSON keys: treat it as a failure and try the next provider.
**L5 Q2.** One error set means retry, breaker and fallback logic is written once, for every provider.

**L6 Q1.** Escalate when the router says the task is hard, or the small model's answer fails a check.
**L6 Q2.** Decide with your own test cases, comparing quality and cost.

**L7 Q1.** Never cache live data such as the current stock price. **L7 Q2.** For prompt caching, the
changing parts go **last**, after the stable prefix.

**L8 Q1.** The question goes last, after the documents. **L8 Q2.** Worst-case cost = input tokens × input
price + **max** output tokens × output price.

## Practice answers

**Lesson 1**
1. Retry: 429 (after waiting), 503, the timeout, 529. Don't retry: 401, 404.
2. 0.95ⁿ = 0.5 → n = ln 0.5 / ln 0.95 ≈ 13.5, so about **13 steps** (0.95¹³ ≈ 51%, 0.95¹⁴ ≈ 49%).
3. Keep a set `RETRYABLE = {"429 rate limited", "503 unavailable", "timeout"}` and count results in it.
   With the lesson's seed: 4 of the 6 failures (3 timeouts + 1 rate limit) were worth retrying.
4. A provider outage or overload at a busy hour; hitting your rate limit when traffic peaks (lunch-time
   users); an expired key or a quota/billing limit reached; a network or DNS problem on your side.
   Look at the status codes in your logs to tell them apart.
- Pause and try (100 calls, seed 1): with 4 failure outcomes out of 10 you'd expect about 40; this run
  printed `48 of 100 calls failed (48%)`. Random runs vary around the expected value.

**Lesson 2**
1. Base 1 s, cap 20 s: 1, 2, 4, 8, 16, 20 seconds (maximum waits; with full jitter each is a random
   value from 0 up to that).
2. Keep `waited = 0.0`; before sleeping, `if waited + wait > max_total_wait: raise`; then
   `waited += wait`.
3. `start = time.perf_counter()` before the loop and print `time.perf_counter() - start` before returning
   or raising (use `try/finally` so it prints in both cases).
4. Don't retry it blindly: the charge may have succeeded and only the reply was lost. Make it safe with an
   **idempotency key** (the payment API then ignores a repeated request with the same key), or check the
   payment's status before trying again.
- Pause and try: with `[503, 503, 503, 503, 200]` and `attempts=4`, all four tries fail and the 503 is
  raised. `attempts=5` is the smallest value that succeeds.

**Lesson 3**
1. 20 calls / 4 slots = 5 rounds × 0.5 s = **2.5 s**.
2. Wrap the conversion: return `None` for anything that is not a non-negative number or a valid date,
   for example `try: v = float(value) except ValueError: ...` and `if v < 0: return None`.
3. Keep a `deque` of start times; before each call, drop times older than 60 s; if `len(times) >= N`,
   sleep until the oldest is 60 s old; then record the new start time.
4. Total demand is 300 calls against 50 requests/min, so the job takes at least 6 minutes, whatever you
   do. Use one shared limiter for all users (not one per user): a requests-per-minute limiter at about
   45/min (some headroom) plus a small semaphore (for example 5), a fair queue so one user can't take
   every slot, retries with backoff and retry-after, and a fallback provider for overflow.
- Pause and try: `Semaphore(10)` → peak 10, about 0.2 s; `Semaphore(1)` → peak 1, about 2 s (2.1 s in our run).

**Lesson 4**
1. Add `skipped = 0`; in the `if not breaker.allow(now)` branch, `skipped += 1`; print it after the loop
   (4 with the lesson's times).
2. Pass the status to `record` and return early for `400 <= status < 500 and status != 429`.
3. Store `self.current_reset = reset_after`; when a half-open trial fails, set
   `self.current_reset = min(cap, self.current_reset * 2)`; reset it on success.
4. No: the breaker only counts failures, and slow answers aren't failures. Use a per-call **timeout**
   (so a too-slow answer becomes a failure, which the breaker can count), stream the answer to the user,
   or route to a faster model.
- Pause and try (`threshold=2`, `reset_after=20`): t=0 closed FAILED → closed; t=5 FAILED → open;
  t=10 and t=15 skipped; t=25 half-open FAILED → open; t=40 skipped; t=45 half-open FAILED → open;
  t=75 half-open ok → closed; t=80 ok.

**Lesson 5**
1. `start = time.perf_counter()` before each `complete`, and print
   `int((time.perf_counter() - start) * 1000)` next to the provider name.
2. `return client.name, data` (and update the type hint to `tuple[str, dict[str, object]]`).
3. Keep a counter: `self.calls += 1` and raise `ProviderDown` when `self.calls % 2 == 1`.
4. When the request isn't worth the extra cost (low-value or bulk work: queue it and retry later), when
   the budget would be exceeded, or when the wait is short (respect retry-after on the cheap provider
   instead). Fall back for user-facing, time-sensitive requests.
- Pause and try: with only `fake-ollama` up, the user gets the local model's answer. With all four down,
  `ask` raises `RuntimeError("all providers failed")`; a real agent should show a clear, friendly message
  ("the service is busy, please try again in a minute") and log the details.

**Lesson 6**
1. With `"explain"` in `HARD`, none of the four lesson tasks changes route; a task like "Explain DNS"
   would now go to the large model.
2. In `looks_valid`, `json.loads(answer)` inside `try/except json.JSONDecodeError`, then check
   `"summary" in data`.
3. For each case: small's price if small passes it, otherwise large's price. With the lesson's numbers:
   4 × $0.0002 + 4 × $0.0030 = $0.0128 per 8 calls (vs $0.0240 all-large), at large-model quality.
4. The router sends too much to small, or the check is too strict, so you pay twice for most requests.
   Look at which tasks escalate, route those straight to the large model, and test the check on known
   good answers.
- Pause and try: "Plan a 5-day trip" → large ($0.0030); "Return the order as JSON" → small, check fails,
  escalated: small->large ($0.0032).

**Lesson 7**
1. `hits / (hits + misses)`. In the lesson's run: 2 hits out of 4 lookups = 50%.
2. Before storing, `if len(cache) >= MAX: cache.pop(next(iter(cache)))` (dicts keep insertion order).
3. Two paid calls: each user gets their own entry. That is right when answers are personal or private;
   for public FAQ answers, leave the user out of the key.
4. Prompt caching for the long handbook in the system prompt (the same prefix on every call); a response
   cache for repeated questions such as "What is your refund policy?" (with a TTL so handbook updates
   reach users).
- Pause and try: normalising the prompt → 1 paid call; `TTL = 0` → 4 paid calls.

**Lesson 8**
1. About 2,500 tokens; 2,500 × $3 / 1,000,000 = **$0.0075**.
2. `"\n".join(line for line in log.splitlines() if "ERROR" in line)`.
3. Keep `spent`; before each call compute the worst case; refuse if `spent + worst > 0.02`; after the
   call add the actual cost.
4. Too much loosely related text hides the important parts and raises cost. Retrieve fewer, more
   relevant documents (most relevant first), and measure answer quality with your test cases.
- Pause and try: `max_tokens=20` keeps only a few characters at each end (much cheaper, but the error
  line may be cut short); `2000` keeps far more text and costs more, and the error line is still at the
  end.

**Lessons 9 and 10**
- Pause and try (`--seed 1`): the jittered waits and the simulated times change; the events, the order of
  providers, the breaker opening on the third request and the answers stay the same.

## Module quiz

1. Which error should the client retry? **503** (temporary). 401, 404 and 400 mean the request is wrong.
2. Why jitter? To stop many clients retrying at the same moment (the thundering herd).
3. A provider's breaker is OPEN: the client **skips it** and tries the next provider in the chain.
4. When is the large model used? When the router says the task is hard, **or** the small model's answer
   fails the check.
5. How can't a call break the budget? The client **reserves the worst-case cost** (input + max output
   tokens × price) before each call and refuses if it could pass the budget.

## Extension challenge (code + a test for each)

- **A real adapter:** wrap one provider SDK in a class with `name`, `model` and
  `async complete(request) -> Reply`; catch the SDK's exceptions and convert them with
  `error_from_status(name, status, retry_after)`; map timeouts to `Timeout`. Test it with the SDK's
  mock transport or by raising its exceptions from a fake.
- **`ask_many(requests, max_concurrent=5)`:** `asyncio.Semaphore` + `asyncio.gather`; test that the peak
  number of calls in flight never exceeds the limit.
- **Trim long prompts:** in `ask`, if `count_tokens(prompt)` is over a limit, use `trim_tool_result`
  first; test that the provider receives a shorter prompt.
- **Metrics:** count calls, retries, fallbacks and cache hits per provider from the tracer's events;
  test the counts after the `outage` scenario.
