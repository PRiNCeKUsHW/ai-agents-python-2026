# Module 7 question bank: Reliable and Efficient Agents

Every question asked in the Module 7 videos, with answers. **77 questions.**

How to use it: read the question, answer it out loud or on paper, *then* click **Show answer**. Getting one wrong is useful: rewatch that lesson's chapter.

Short answer key, practice answers and the extension challenge: [quiz.md](quiz.md) · Module guide: [README.md](README.md)

## Lesson 1: Why Agents Fail in Production: Errors, Slow Calls and Rate Limits (429)

### Module quiz

**Q1. A call fails with HTTP 401. What should your code do?**

- A) Retry after 1 second
- B) Retry with exponential backoff
- C) Stop and report the error: the key is wrong
- D) Switch to streaming

<details>
<summary>Show answer</summary>

**C) Stop and report the error: the key is wrong**

401 means the credentials are missing or invalid. The same request will always fail, so retrying only wastes time.

</details>

**Q2. Each call succeeds 95% of the time. Roughly how often does a 10-step agent task succeed?**

- A) 95%
- B) About 85%
- C) About 60%
- D) About 10%

<details>
<summary>Show answer</summary>

**C) About 60%**

0.95 ** 10 ≈ 0.60. Ten links, each 95% strong, make a chain that holds only about 60% of the time.

</details>

### Try these before the next lesson

Easy to hard.

**1. Classify: 429, 401, 503, timeout, 404, 529. Retry or not?**

**2. In `agent_steps.py`, how many steps can a 95%-per-call agent take and still succeed 50% of the time?**

**3. Change `flaky_api.py` so it also counts how many calls were *worth* retrying**

**4. Scenario: your agent works all morning, then fails every request for 10 minutes at lunchtime. List three possible causes.**

_Answers: see [quiz.md](quiz.md)._

### Interview corner

**Interviewer:** Which HTTP errors should an LLM client retry?

<details>
<summary>Show answer</summary>

**A good answer:** **429** (after waiting, respecting `retry-after`), **5xx** server errors, timeouts and connection errors. **Not** 400, 401, 403 or 404: the same request will fail the same way.

**Trap to avoid:** Retrying everything, including 401s, which hides a broken API key and burns your rate limit.

</details>

**Interviewer:** Why do agents fail more often than single LLM calls?

<details>
<summary>Show answer</summary>

**A good answer:** An agent task is a **chain** of calls. If each must succeed, task success is roughly `p ** steps`: 99% per call over 20 steps is only about 82%.

**Trap to avoid:** Blaming the prompt when the real cause is compounding infrastructure failures.

</details>

**Interviewer:** What does a 429 mean, and what should the client do?

<details>
<summary>Show answer</summary>

**A good answer:** The client sent too many requests or tokens for its rate limit. Wait (use `retry-after` when present), then retry with backoff, and reduce how many calls run at once.

**Trap to avoid:** Retrying a 429 immediately, in a loop, which keeps you rate limited.

</details>

## Lesson 2: Retries Done Right: Exponential Backoff, Jitter and Timeouts

### Module quiz

**Q1. Why add jitter to exponential backoff?**

- A) To make each retry faster
- B) So clients that failed together don't all retry at the same moment
- C) To retry permanent errors safely
- D) Because providers require it

<details>
<summary>Show answer</summary>

**B) So clients that failed together don't all retry at the same moment**

Jitter spreads retries out in time, so a crowd of clients doesn't hit a recovering service in synchronized spikes.

</details>

**Q2. With base 0.5 s and cap 8 s, what is the longest possible wait before the 6th retry (attempt index 5)?**

- A) 2.5 s
- B) 8 s
- C) 16 s
- D) 32 s

<details>
<summary>Show answer</summary>

**B) 8 s**

0.5 × 2^5 = 16 s, but the cap limits it to 8 s. With full jitter, the actual wait is anywhere from 0 to 8 s.

</details>

### Try these before the next lesson

Easy to hard.

**1. With base 1 s and cap 20 s, list the max waits before retries 1-6**

**2. Add a `max_total_wait` to `with_retry`: stop when the waits so far would exceed it**

**3. Make `with_retry` print the total time spent**

**4. Scenario: an agent tool charges a customer's card and the call times out. Should you retry? What would make it safe?**

_Answers: see [quiz.md](quiz.md)._

### Interview corner

**Interviewer:** What is exponential backoff with jitter, and why both?

<details>
<summary>Show answer</summary>

**A good answer:** Backoff: wait `base × 2^attempt`, capped, so a struggling service gets more room after each failure. Jitter: randomise the wait, so many clients that failed together **don't retry together** (the thundering herd).

**Trap to avoid:** Exponential backoff without jitter: everyone retries in lockstep.

</details>

**Interviewer:** Why must retries have a limit?

<details>
<summary>Show answer</summary>

**A good answer:** Without one, a long outage turns every request into an endless wait and endless load. After the limit, **fail fast** or **fall back** to another provider.

**Trap to avoid:** Unlimited retries inside an agent loop that is itself retried: retries multiply.

</details>

**Interviewer:** Is it safe to retry every request?

<details>
<summary>Show answer</summary>

**A good answer:** Only if it is **idempotent**: repeating it has no extra effect. Asking a model is safe. A tool that sends an email or charges a card may not be: use an idempotency key, or don't retry it automatically.

**Trap to avoid:** Retrying a tool call that already succeeded but timed out on the way back.

</details>

## Lesson 3: Rate-Limit-Aware Concurrency: Many Calls Without Getting Blocked

### Module quiz

**Q1. 10 calls of 0.2 s each, `Semaphore(5)`. About how long in total?**

- A) 0.2 s
- B) 0.4 s
- C) 1.0 s
- D) 2.0 s

<details>
<summary>Show answer</summary>

**B) 0.4 s**

Two rounds of 5 calls, 0.2 s each: about 0.4 s.

</details>

**Q2. A 429 arrives with `retry-after: 20`. Your backoff formula says wait 1.3 s. What do you do?**

- A) Wait 1.3 s
- B) Wait at least 20 s (or fail over)
- C) Retry immediately
- D) Give up: 429 is permanent

<details>
<summary>Show answer</summary>

**B) Wait at least 20 s (or fail over)**

The provider's retry-after wins over your own estimate. If 20 s is too long for this request, fall back to another provider.

</details>

### Try these before the next lesson

Easy to hard.

**1. 20 calls of 0.5 s with `Semaphore(4)`: how long in total?**

**2. Make `retry_after_seconds` reject negative or non-numeric junk safely**

**3. Add a requests-per-minute limit: at most N `starts` per 60 s window**

**4. Scenario: 10 users each start an agent that makes 30 calls. Your limit is 50 requests/min. Design the limits.**

_Answers: see [quiz.md](quiz.md)._

### Interview corner

**Interviewer:** How do you send 1,000 LLM requests quickly without hitting rate limits?

<details>
<summary>Show answer</summary>

**A good answer:** Run them concurrently with **asyncio** but cap in-flight calls with a **Semaphore** sized to your limit; retry 429s with backoff, jitter and `retry-after`; for big jobs, use the provider's **batch API** if it has one.

**Trap to avoid:** `asyncio.gather` on all 1,000 at once.

</details>

**Interviewer:** What's the difference between a concurrency limit and a rate limit?

<details>
<summary>Show answer</summary>

**A good answer:** Concurrency = how many calls run **at the same moment**. Rate = how many calls (or tokens) **per time window**. Short calls can hit the rate limit with low concurrency; long calls can hit concurrency limits at a low rate.

**Trap to avoid:** Assuming a semaphore alone guarantees you stay under a per-minute limit.

</details>

**Interviewer:** What should you do with a `retry-after` header?

<details>
<summary>Show answer</summary>

**A good answer:** Wait at least that long before retrying; it may be seconds or an HTTP date. If it's longer than your request can afford, **fail over** to another provider instead of waiting.

**Trap to avoid:** Ignoring it and retrying with your own short backoff.

</details>

## Lesson 4: Circuit Breakers: Stop Calling a Service That Is Down

### Module quiz

**Q1. The breaker is OPEN. A new request arrives. What happens?**

- A) It waits until the breaker closes
- B) It calls the service anyway
- C) It fails fast (or goes to a fallback) without calling
- D) The breaker resets

<details>
<summary>Show answer</summary>

**C) It fails fast (or goes to a fallback) without calling**

Open means: don't touch the service. Fail fast, or use a fallback provider.

</details>

**Q2. In HALF-OPEN, the trial call fails. What is the new state?**

- A) CLOSED
- B) OPEN
- C) HALF-OPEN
- D) It depends on the threshold

<details>
<summary>Show answer</summary>

**B) OPEN**

A failed trial means the service is still down, so the breaker opens again for another reset period.

</details>

### Try these before the next lesson

Easy to hard.

**1. Add a counter of skipped calls and print it at the end**

**2. Make `record` ignore failures with status 400-499 except 429**

**3. Make the reset time double each time a half-open trial fails (with a cap)**

**4. Scenario: one provider is slow (8 s per answer) but never fails. Will the breaker help? What would?**

_Answers: see [quiz.md](quiz.md)._

### Interview corner

**Interviewer:** Explain the circuit breaker pattern.

<details>
<summary>Show answer</summary>

**A good answer:** Wrap calls to a dependency. **Closed**: pass calls, count failures. After N consecutive failures, **open**: fail fast without calling. After a reset time, **half-open**: allow one trial; success closes it, failure re-opens it.

**Trap to avoid:** Forgetting half-open, so the breaker never recovers, or recovers by sending full traffic at once.

</details>

**Interviewer:** Why is a 400 not counted as a breaker failure?

<details>
<summary>Show answer</summary>

**A good answer:** A 400 means **our** request is wrong; the service is healthy. Counting it would open the breaker for a healthy provider because of one bad request.

**Trap to avoid:** Treating every exception as a sign of an outage.

</details>

**Interviewer:** How do you test a circuit breaker without waiting 30 seconds?

<details>
<summary>Show answer</summary>

**A good answer:** Inject the clock: pass `now` in, or give the breaker a clock object you control in tests (a **fake clock**). Then you can jump time forward instantly.

**Trap to avoid:** Calling `time.sleep(30)` in tests.

</details>

## Lesson 5: Fallbacks and Other Providers: OpenAI, Gemini and a Local Model with Ollama

### Module quiz

**Q1. Provider A returns HTTP 200, but the JSON is missing a required key. What should the chain do?**

- A) Return it anyway: the call succeeded
- B) Treat it as a failure and try the next provider
- C) Retry provider A forever
- D) Raise immediately

<details>
<summary>Show answer</summary>

**B) Treat it as a failure and try the next provider**

An answer you can't use is a failure. The chain validates the output and moves on.

</details>

**Q2. Why map every SDK's exceptions to your own small set of errors?**

- A) It makes calls faster
- B) So retry, breaker and fallback logic is written once and works for every provider
- C) Providers require it
- D) To hide errors from the logs

<details>
<summary>Show answer</summary>

**B) So retry, breaker and fallback logic is written once and works for every provider**

With one error set, the reliability logic doesn't care which provider failed.

</details>

### Try these before the next lesson

Easy to hard.

**1. Add a `latency_ms` field to the output of `ask` (time each attempt)**

**2. Make `ask` return which provider answered, together with the data**

**3. Write a `FakeClient` that is up only every second call; use it in the chain**

**4. Scenario: your fallback provider is 3x more expensive. When should you NOT fall back?**

_Answers: see [quiz.md](quiz.md)._

### Interview corner

**Interviewer:** How would you make an LLM app resilient to one provider going down?

<details>
<summary>Show answer</summary>

**A good answer:** Put providers behind one **interface** (adapters), map their errors to **one error set**, and use a **fallback chain** with a circuit breaker per provider; validate outputs from every provider; log which one answered.

**Trap to avoid:** Scattering provider-specific SDK calls and exceptions throughout the codebase.

</details>

**Interviewer:** What is a Python Protocol, and why use it here?

<details>
<summary>Show answer</summary>

**A good answer:** `typing.Protocol` defines an interface by **shape** (structural typing): any class with matching attributes and methods fits, with no inheritance. Adapters and test fakes both satisfy it, and mypy checks them.

**Trap to avoid:** Making every adapter inherit from a big base class with provider logic in it.

</details>

**Interviewer:** When is a local model a good fallback?

<details>
<summary>Show answer</summary>

**A good answer:** When availability or privacy matters more than top quality: it has no rate limits from a provider and no per-token cost, but needs hardware and is usually weaker, so use it for simpler tasks or as a last resort.

**Trap to avoid:** Assuming the local model gives the same quality as the hosted one.

</details>

## Lesson 6: Choosing and Routing Models: Small vs Large, Cost vs Quality

### Module quiz

**Q1. When should a request be escalated to the large model?**

- A) Always, to be safe
- B) Never: it's too expensive
- C) When the router says it's hard, or the small model's answer fails a check
- D) Only on weekends

<details>
<summary>Show answer</summary>

**C) When the router says it's hard, or the small model's answer fails a check**

Escalate when the task is clearly hard, or when the cheap answer fails a validation check.

</details>

**Q2. What is the best way to decide if a smaller model is good enough for your app?**

- A) A public leaderboard
- B) The model's size
- C) Run it on your own test cases and compare quality and cost
- D) Ask the model

<details>
<summary>Show answer</summary>

**C) Run it on your own test cases and compare quality and cost**

Your own cases measure the tasks your users actually send.

</details>

### Try these before the next lesson

Easy to hard.

**1. Add `"explain"` to the hard words. Which tasks change route?**

**2. Make the check also require the key `summary` in the JSON**

**3. In `compare_models.py`, print the cost of routing: small for its passes, large for the rest**

**4. Scenario: escalation happens on 70% of requests. What does that tell you, and what would you change?**

_Answers: see [quiz.md](quiz.md)._

### Interview corner

**Interviewer:** How do you reduce LLM cost without losing quality?

<details>
<summary>Show answer</summary>

**A good answer:** Route easy requests to a smaller model, **escalate** to a large model only when a cheap check fails, cache repeated answers, and trim context. Prove quality holds with your own **evaluation set**.

**Trap to avoid:** Switching everything to the cheapest model and hoping.

</details>

**Interviewer:** Why not use another LLM call as the router?

<details>
<summary>Show answer</summary>

**A good answer:** You can, for hard cases, but it adds latency and cost to **every** request. Start with cheap rules (length, keywords, task type); use a small classifier model only if the rules aren't good enough.

**Trap to avoid:** A router that costs more than the savings it produces.

</details>

**Interviewer:** What is an escalation check, and what makes a good one?

<details>
<summary>Show answer</summary>

**A good answer:** A fast, deterministic test of the small model's answer: valid JSON, required fields present, values in range, answer cites a source. It must be **cheap** and catch the **common** failures.

**Trap to avoid:** A check that always passes, so nothing is ever escalated.

</details>

## Lesson 7: Caching: Response Caches and Prompt Caching

### Module quiz

**Q1. Which answer should NOT be stored in a response cache?**

- A) "What is HTTP 429?"
- B) The summary of an unchanged PDF
- C) "What is the stock price right now?"
- D) An embedding of a product description

<details>
<summary>Show answer</summary>

**C) "What is the stock price right now?"**

Live data changes every minute; a cached answer would be wrong.

</details>

**Q2. For prompt caching, where should the parts of a prompt that change go?**

- A) At the start
- B) At the end, after the stable prefix
- C) In the middle
- D) It doesn't matter

<details>
<summary>Show answer</summary>

**B) At the end, after the stable prefix**

Only an identical prefix is reused, so stable content first, changing content last.

</details>

### Try these before the next lesson

Easy to hard.

**1. Print the hit rate at the end of `cache_demo.py`**

**2. Add a `max_items` limit that drops the oldest entry**

**3. Add `user_id` to the key. Two users ask the same question: how many paid calls?**

**4. Scenario: an agent answers "What is our refund policy?" from a 20-page handbook. Where would you use each cache?**

_Answers: see [quiz.md](quiz.md)._

### Interview corner

**Interviewer:** What goes into a response-cache key?

<details>
<summary>Show answer</summary>

**A good answer:** Everything that changes the answer: model, full prompt (system + messages), temperature and other parameters, tool definitions, and the user or tenant if answers are private. Hash it for a fixed-length key.

**Trap to avoid:** Keying only on the user's question, so different models or users share answers.

</details>

**Interviewer:** How does provider prompt caching differ from a response cache?

<details>
<summary>Show answer</summary>

**A good answer:** Prompt caching reuses the provider's processing of an identical **prefix**, so different questions after the same long system prompt get cheaper and faster. A response cache returns a stored **answer** for an identical **request**.

**Trap to avoid:** Putting a timestamp or user name at the start of the system prompt, which changes the prefix and defeats the cache.

</details>

**Interviewer:** How do you know a cache is helping?

<details>
<summary>Show answer</summary>

**A good answer:** Measure the **hit rate** (hits / lookups), saved cost and latency, and watch for stale answers. A cache with a 2% hit rate adds complexity for nothing.

**Trap to avoid:** Adding a cache without measuring it.

</details>

## Lesson 8: Context Engineering: What Goes In, What Stays Out

### Module quiz

**Q1. Where should the user's question go in a long prompt with documents?**

- A) First
- B) In the middle
- C) Last, after the documents
- D) In a separate request

<details>
<summary>Show answer</summary>

**C) Last, after the documents**

Instructions first, documents next, question last: the model reads the question right before it answers.

</details>

**Q2. What is the worst-case cost of a call?**

- A) Input tokens × input price
- B) Output tokens × output price
- C) Input tokens × input price + max output tokens × output price
- D) The average of past calls

<details>
<summary>Show answer</summary>

**C) Input tokens × input price + max output tokens × output price**

You don't know the output length in advance, so budget for the maximum you allow.

</details>

### Try these before the next lesson

Easy to hard.

**1. How many tokens is 10,000 characters of English, roughly? And the cost at $3 per million input tokens?**

**2. Write `errors_only(log)` that keeps only lines containing `ERROR`**

**3. Add a running total: refuse once 3 calls together would pass $0.02**

**4. Scenario: answers got worse after you added 30 documents to every prompt. Why, and what would you change?**

_Answers: see [quiz.md](quiz.md)._

### Interview corner

**Interviewer:** What is context engineering?

<details>
<summary>Show answer</summary>

**A good answer:** Deciding **what** goes into the model's input, in **what order**, and **what is left out**: instructions, retrieved documents, memory, tool results, all within a token and cost budget.

**Trap to avoid:** Thinking it's just prompt wording. Most of it is selecting and trimming content.

</details>

**Interviewer:** A tool returns 50,000 tokens of logs. What do you do?

<details>
<summary>Show answer</summary>

**A good answer:** Never pass it whole. Filter it in code (errors only, last N lines), trim with head and tail, or summarise it; tell the model what was removed; cap tool output size.

**Trap to avoid:** Relying on the model's large context window to absorb it, paying for it on every loop step.

</details>

**Interviewer:** How do you stop an agent run from costing too much?

<details>
<summary>Show answer</summary>

**A good answer:** Estimate the worst-case cost before each call (input + max output tokens × price), keep a running total, and refuse or downgrade calls that would exceed the **per-run budget**.

**Trap to avoid:** Only checking the bill at the end of the month.

</details>

## Lesson 10: Project, Part 2: Budgets, Logging, Tracing, Tests and Wrap-up

### Module quiz

**Q1. Which of these errors should the client retry?**

- A) 401 Unauthorized
- B) 404 model not found
- C) 503 Service Unavailable
- D) 400 invalid parameter

<details>
<summary>Show answer</summary>

**C) 503 Service Unavailable**

503 is a temporary server problem. 4xx errors (except 429) mean the request itself is wrong.

</details>

**Q2. Why add random jitter to exponential backoff?**

- A) To make retries faster
- B) To stop many clients retrying at the same moment
- C) To retry permanent errors
- D) To use less memory

<details>
<summary>Show answer</summary>

**B) To stop many clients retrying at the same moment**

Jitter spreads retries out, preventing the thundering herd.

</details>

**Q3. A provider's breaker is OPEN. What does the client do with the next request?**

- A) Waits for it to close
- B) Skips that provider and tries the next one in the chain
- C) Retries it 4 times
- D) Raises immediately

<details>
<summary>Show answer</summary>

**B) Skips that provider and tries the next one in the chain**

Open means: don't call it. The fallback chain moves on instantly.

</details>

**Q4. When does the client escalate to the large model?**

- A) On every request
- B) When the router says the task is hard, or the small model's answer fails the check
- C) When the cache is empty
- D) When the budget is low

<details>
<summary>Show answer</summary>

**B) When the router says the task is hard, or the small model's answer fails the check**

Hard tasks go straight to large; others start small and escalate only when the cheap check fails.

</details>

**Q5. How does the client make sure a call can't break the budget?**

- A) It checks the bill at the end of the month
- B) It reserves the worst-case cost (input + max output tokens) before each call
- C) It uses only the local model
- D) It caches everything

<details>
<summary>Show answer</summary>

**B) It reserves the worst-case cost (input + max output tokens) before each call**

Before paying, it estimates the maximum this call can cost and refuses if that could pass the budget.

</details>
