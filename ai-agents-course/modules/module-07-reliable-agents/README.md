# Module 7: Reliable and Efficient Agents

Part II, Build Agents from Scratch · **AI Agents with Python: Beginner to Production (2026)** ·
narrated in **English**

Agents call model APIs many times per task, and in production those APIs are sometimes slow,
rate-limited or down. This module makes agents survive that, and spend less while they do it:
retries with backoff and jitter, rate-limit-aware concurrency, circuit breakers, fallbacks across
providers (OpenAI, Gemini, Anthropic and a local model with Ollama), model routing, caching and context
engineering. It ends with the **Resilient API Agent**, a tested client that puts all of it together.

> **About the demos:** every terminal output in the videos is a real run. No API key is used: the
> providers in the demos and the project are **scripted fakes** (labelled as such), and long waits use a
> simulated clock. Real-provider code (adapters, prompt caching, token counting) is shown as clearly
> marked sketches. Prices are examples for fictional models, not real price lists.

## Learning objectives

- Tell temporary failures (429, 5xx, timeouts) from permanent ones (4xx) and explain why agents fail more
  often than single calls
- Retry correctly: exponential backoff, full jitter, a cap, an attempt limit and a timeout per call
- Run many calls with `asyncio.Semaphore`; read `retry-after` and rate-limit headers
- Build and test a circuit breaker (closed, open, half-open) with an injected clock
- Put providers behind one `ModelClient` interface with one error set and a fallback chain
- Route between small and large models, escalate on failed checks, and compare models on your own cases
- Use response caches and provider prompt caching; count tokens, trim context and enforce budgets
- Set up a project with uv; trace every attempt; test failures offline

## Prerequisites

Modules 4–6 (agents, tools, memory) or equivalent Python with `asyncio`. No API key needed.

## Video chapters

| # | Lesson | Length | Script |
|---|---|---|---|
| 1 | Why Agents Fail in Production: Errors, Slow Calls and Rate Limits (429) | 9:22 | `scripts/lesson-01.yaml` |
| 2 | Retries Done Right: Exponential Backoff, Jitter and Timeouts | 8:47 | `scripts/lesson-02.yaml` |
| 3 | Rate-Limit-Aware Concurrency: Many Calls Without Getting Blocked | 7:52 | `scripts/lesson-03.yaml` |
| 4 | Circuit Breakers: Stop Calling a Service That Is Down | 7:59 | `scripts/lesson-04.yaml` |
| 5 | Fallbacks and Other Providers: OpenAI, Gemini and a Local Model with Ollama | 9:27 | `scripts/lesson-05.yaml` |
| 6 | Choosing and Routing Models: Small vs Large, Cost vs Quality | 7:46 | `scripts/lesson-06.yaml` |
| 7 | Caching: Response Caches and Prompt Caching | 8:03 | `scripts/lesson-07.yaml` |
| 8 | Context Engineering: What Goes In, What Stays Out | 8:15 | `scripts/lesson-08.yaml` |
| 9 | Project, Part 1: Resilient API Agent, Retry, Breaker and Fallback Chain (setup with uv) | 9:14 | `scripts/lesson-09.yaml` |
| 10 | Project, Part 2: Budgets, Logging, Tracing, Tests and Wrap-up | 9:42 | `scripts/lesson-10.yaml` |

Full module 1:26:31. Plan: [lesson-plan.md](lesson-plan.md). YouTube: **four parts** (lessons 1–3, 26:02; 4–6, 25:12; 7–8, 16:18; 9–10, 18:58), with
titles, descriptions and chapters in [youtube.md](youtube.md), and ChatGPT prompts for titles,
descriptions and thumbnails in [youtube-chatgpt-prompts.md](youtube-chatgpt-prompts.md).

## Project: Resilient API Agent

[`project/resilient-agent/`](project/resilient-agent/README.md): routing, a response cache, retries with
backoff and jitter, a circuit breaker per provider, a fallback chain ending in a local model, escalation
on failed checks, a cost budget reserved before every call, and a trace of every attempt. Plain Python,
set up with uv; 51 offline tests; mypy `--strict` clean.

## Deliverables

| What | Where |
|---|---|
| Lesson videos, four upload parts and the full module (1920×1080, 60 fps, H.264 + AAC) | `renders/` (not committed) |
| Narration scripts / audio | `scripts/*.yaml` / `audio/` (audio not committed) |
| Captions | `captions/lesson-NN.srt`, `captions/module-07-full.srt` |
| Lesson demos | `source/lesson-NN/` |
| Quiz, practice answers, extension challenge | [quiz.md](quiz.md) |
| Thumbnail | `assets/thumbnail-module-07.png` |
| YouTube packaging and ChatGPT prompts | [youtube.md](youtube.md), [youtube-chatgpt-prompts.md](youtube-chatgpt-prompts.md) |
| Validation report | [validation-report.md](validation-report.md) |

## Versions used

Python 3.13 · uv 0.11 · pytest 9.2.0 · mypy 2.4.1 · Remotion 4.0.538 · Kokoro v1.0 (voice `am_michael`).

**Theme: "Blueprint"**, new for this module (see the register in
[COURSE_DESIGN_SYSTEM.md](../../COURSE_DESIGN_SYSTEM.md)): deep navy engineering paper with a white grid,
cyan lines and amber highlights, because the module is about engineering agents to survive failures.
Sound effects: the synthesized set (the recorded set from Module 6 wasn't available on this machine).
