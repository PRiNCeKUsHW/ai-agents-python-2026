# Module 7: ChatGPT prompts for YouTube titles, descriptions and thumbnails

Module 7 of **AI Agents with Python: Beginner to Production (2026)**, "Reliable and Efficient
Agents", is narrated in **English** and uploaded in **four parts** (whole lessons only, in order).
Copy one prompt at a time into ChatGPT. Replace `[LINKS]` with your real playlist and part links.
The chapter timestamps for every part are in [youtube.md](youtube.md) once the videos are rendered.

| Part | Lessons | Topic |
|---|---|---|
| 1 | 1–3 | Why agents fail, retries with backoff and jitter, rate-limit-aware concurrency |
| 2 | 4–6 | Circuit breakers, fallback providers (OpenAI, Gemini, Ollama), model routing |
| 3 | 7–8 | Response caching, prompt caching, context engineering and token budgets |
| 4 | 9–10 | Project: the Resilient API Agent (uv setup, fallback chain, budgets, logging, tracing, tests) |

---

## 1. One prompt for all titles

```text
You are a YouTube strategist for a technical programming channel. Write 5 title options for EACH of
the 4 videos below. They are parts of one course module: "AI Agents with Python: Beginner to
Production (2026)", Module 7: Reliable and Efficient Agents. Audience: college students and working
developers in India and worldwide who want to become AI engineers. The videos are in English.

Rules:
- Max 70 characters per title, so it is not cut off in search results.
- Start with the strongest keyword (for example "AI Agents", "Python", "Retries", "Rate Limits").
- Each title must say what the viewer can DO after watching. No clickbait, no false promises,
  no ALL-CAPS words except acronyms (AI, API, LLM).
- Add "| Part X" at the end of each title.
- After the options, pick the best one per video and explain why in one sentence.

Video 1 (Part 1, lessons 1-3): why AI agents fail in production (timeouts, 5xx errors, 429 rate
limits), retries done right (exponential backoff, jitter, timeouts, which errors to retry),
rate-limit-aware concurrency (asyncio semaphore, reading retry-after and rate-limit headers).

Video 2 (Part 2, lessons 4-6): circuit breakers (closed, open, half-open), fallbacks across
providers (one ModelClient interface for OpenAI, Gemini, a local model with Ollama, and Anthropic),
provider-independent errors, model routing (small vs large models, escalate only when a check
fails, compare cost and quality on your own test cases).

Video 3 (Part 3, lessons 7-8): response caching (cache keys, TTL, what not to cache), provider
prompt caching, context engineering (count tokens before a call, estimate cost, trim large tool
results, order content, token and cost budgets).

Video 4 (Part 4, lessons 9-10): build the Resilient API Agent project in Python: setup with uv,
retry + circuit breaker + fallback chain, cost budgets, structured logging, tracing every call,
pytest tests that run offline, and a module wrap-up with a quiz and challenge.
```

---

## 2. Description prompt (run once per part)

Run it four times, changing the part block at the bottom.

```text
Write a YouTube video description for a programming tutorial. Follow this structure exactly:

1. Hook: 2 short sentences on the problem this video solves for someone building AI agents.
2. "In this video you will learn:" followed by 5-7 bullet points (plain, specific, no hype).
3. "Who this is for:" one line (Python developers and students who are new to AI agents; basic
   Python is enough; Module 1 of the course covers it).
4. "Code:" one line saying the full source code and tests are in the course GitHub repository,
   followed by [LINKS].
5. "Course:" one line: part of "AI Agents with Python: Beginner to Production (2026)",
   Module 7 of 20, Part X of 4, with a placeholder for the playlist link [LINKS].
6. "Chapters:" write the word CHAPTERS on its own line (I will paste the timestamps there).
7. 3-5 hashtags at the very end, for example #AIAgents #Python #LLM.

Rules: English, friendly and clear, no emojis in the first two lines, no invented statistics,
no promises of jobs or salaries, under 1,500 characters before the chapters. Mention that all
demos run offline with fake providers, so viewers need no paid API key to follow along.

Video details:
[PASTE ONE PART BLOCK FROM BELOW]
```

**Part 1 block**
```text
Part 1 of 4 (lessons 1-3). Topics: why AI agents fail in production (timeouts, server errors,
429 rate limits, bad requests that must not be retried); retries with exponential backoff, full
jitter and per-call timeouts; which errors are safe to retry; rate-limit-aware concurrency with an
asyncio.Semaphore; reading retry-after and rate-limit headers; a request budget per minute.
```

**Part 2 block**
```text
Part 2 of 4 (lessons 4-6). Topics: the circuit breaker pattern (closed, open, half-open) to stop
calling a service that is down; a single ModelClient interface with providers behind it (OpenAI,
Gemini, Anthropic, and a local model with Ollama); turning each provider's errors into one set of
errors; a fallback chain; checking structured (JSON) output from any provider; routing between a
small and a large model by task complexity; escalating to the large model only when a check fails;
comparing cost and quality on your own test cases.
```

**Part 3 block**
```text
Part 3 of 4 (lessons 7-8). Topics: response caching (stable cache keys, time-to-live, what never to
cache), provider prompt caching for long, repeated system prompts; context engineering: counting
tokens before a call, estimating its cost, trimming large tool results, putting the most important
content first and last, and token and cost budgets per request.
```

**Part 4 block**
```text
Part 4 of 4 (lessons 9-10), project lessons. Build the Resilient API Agent in Python: project setup
with uv; a client that combines a response cache, model routing, retries with backoff, a circuit
breaker per provider and a fallback chain; a cost budget that stops runaway spending; structured
JSON logs; a trace of every attempt; a command-line demo of an outage; pytest tests that run offline
in under a second; troubleshooting, module quiz and extension challenge.
```

---

## 3. Thumbnail image prompts (one per part)

Paste into ChatGPT (image generation). All four share one style so the playlist looks consistent.
After generating, check that the text is spelled exactly right; if not, ask ChatGPT to fix only
the text, or add the text yourself in Canva.

**Shared style (put it before every thumbnail prompt)**
```text
Create a YouTube thumbnail, 16:9, 1280x720. Style: clean "engineering blueprint" look: deep navy
blue background (#0E2A47) with a faint white grid like blueprint paper, thin cyan (#5FD3F3)
technical lines, one warm amber (#FFC857) accent. Big, bold, sans-serif white headline text on the
LEFT half, maximum 4 words, very easy to read on a phone. A small rounded label in the top-left
corner reading "MODULE 7". On the RIGHT half, one simple, clear illustration (described below).
No real company logos, no real people, no faces, no small unreadable text, no clutter, high
contrast, flat vector style, not photorealistic.
```

**Part 1: Retries and rate limits**
```text
Headline text (2 lines): "AGENTS THAT" / "DON'T BREAK". Small amber tag under it: "RETRIES + 429".
Illustration on the right: a robot-like agent icon sending arrows to a server box; one arrow
bounces back with a red "429" badge, then three arrows with growing gaps between them (1s, 2s, 4s)
reach the server and a green check mark appears.
```

**Part 2: Circuit breakers and fallbacks**
```text
Headline text (2 lines): "NEVER" / "GO DOWN". Small amber tag under it: "BREAKER + FALLBACK".
Illustration on the right: an electrical circuit-breaker switch in the OPEN position next to a
server with a red X; a cyan arrow detours around it to a second and a third generic cloud/server
box labelled "B" and "C", ending in a green check mark. Below, two model boxes labelled "SMALL" and
"LARGE" with a router diamond choosing between them.
```

**Part 3: Caching and context**
```text
Headline text (2 lines): "PAY LESS" / "PER AI CALL". Small amber tag under it: "CACHE + CONTEXT".
Illustration on the right: a stack of document cards being trimmed by scissors into a short neat
stack, feeding into a box labelled "LLM"; next to it a lightning-bolt "CACHE HIT" badge and a
small coin counter going down. Do not show any percentage or exact saving.
```

**Part 4: Project**
```text
Headline text (2 lines): "BUILD A" / "RESILIENT AGENT". Small amber tag under it: "PYTHON PROJECT".
Illustration on the right: a terminal window (dark panel, monospace text) showing three lines:
"retry 1/3 ... 429", "breaker OPEN -> fallback", "answer ready  cost $0.0021", with a shield icon
around an agent icon in front of it.
```

---

## 4. Pinned comment prompt (optional)

```text
Write a short pinned YouTube comment (under 400 characters) for Part X of Module 7, "Reliable and
Efficient Agents", of my course "AI Agents with Python: Beginner to Production (2026)". Ask
viewers one practical question about their own agent (for example: which error do your API calls
hit most: timeouts, 429s or 5xx?), point to the practice questions in the description, and link
the next part [LINKS]. Friendly, no emojis except one at the end.
```
