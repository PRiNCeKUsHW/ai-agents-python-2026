# Module 7 YouTube packaging

Thumbnail: `assets/thumbnail-module-07.png` (1280×720). Captions: `captions/lesson-NN.srt`, `captions/module-07-full.srt`.

Source-code links point at `https://github.com/PRiNCeKUsHW/ai-agents-python-2026/tree/main/ai-agents-course`; adjust the branch if the course is not merged into `main`.

## Full module video (`renders/module-07-full.mp4`)

**Title**

AI Agents with Python 2026 · Module 7: Reliable and Efficient Agents (Full Module + Project)

**Description**

```text
Module 7 of "AI Agents with Python: Beginner to Production (2026)": Reliable and Efficient Agents.

Project: Resilient API Agent, a model client that survives rate limits and outages and keeps costs down: retries with backoff and jitter, a circuit breaker per provider, a fallback chain ending in a local model, small/large routing with escalation, a response cache, a hard cost budget and a trace of every attempt, set up with uv and covered by 51 offline tests.

Prerequisites: Modules 4-6 (agents, tools, memory) or equivalent Python with asyncio. No API key needed: every demo runs offline with scripted fake providers (not models). You need Python 3.11+ and a code editor.

Every lesson ends with quick-check questions and a recap. Lesson 10 adds the module quiz, an extension challenge and the documentation links.

Source code + README: https://github.com/PRiNCeKUsHW/ai-agents-python-2026/tree/main/ai-agents-course/modules/module-07-reliable-agents

Chapters
00:00 L1 Why Agents Fail in Production: Errors, Slow Calls and Rate Limits (429)
00:52 The problem
02:13 A bad day, simulated
03:11 Why agents suffer most
04:35 Retry or not?
05:08 The plan for this module
05:53 Interview corner
07:12 Practice
08:03 Quick check
08:46 Recap
09:22 L2 Retries Done Right: Exponential Backoff, Jitter and Timeouts
10:00 Why retries go wrong
10:52 Exponential backoff
11:53 Jitter
12:37 A real retry loop
13:34 Timeouts
14:11 Good defaults
15:05 Interview corner
16:24 Practice
17:02 Quick check
17:40 Recap
18:09 L3 Rate-Limit-Aware Concurrency: Many Calls Without Getting Blocked
18:50 Rate limits
20:00 Concurrency
21:28 Reading the provider's headers
22:18 Putting it together
22:49 Interview corner
24:07 Practice
24:47 Quick check
25:30 Recap
26:02 L4 Circuit Breakers: Stop Calling a Service That Is Down
26:46 The idea
27:35 Three states
28:15 Build one
30:01 Choosing the numbers
31:03 Interview corner
32:19 Practice
32:55 Quick check
33:28 Recap
34:02 L5 Fallbacks and Other Providers: OpenAI, Gemini and a Local Model with Ollama
34:43 Why more than one provider?
35:40 One interface
37:29 One set of errors
38:14 The fallback chain
39:48 Things to watch
40:21 Interview corner
41:44 Practice
42:18 Quick check
42:57 Recap
43:29 L6 Choosing and Routing Models: Small vs Large, Cost vs Quality
44:12 Small vs large
45:12 Routing
47:14 Measure with your own tests
48:19 Interview corner
49:36 Practice
50:12 Quick check
50:47 Recap
51:15 L7 Caching: Response Caches and Prompt Caching
51:48 Response caching
53:28 What to cache
54:01 Prompt caching
56:18 Interview corner
57:35 Practice
58:10 Quick check
58:44 Recap
59:18 L8 Context Engineering: What Goes In, What Stays Out
1:00:00 Why context matters
1:00:52 Measure, then trim
1:02:51 Ordering content
1:04:02 A checklist
1:04:34 Interview corner
1:05:47 Practice
1:06:27 Quick check
1:07:01 Recap
1:07:34 L9 Project, Part 1: Resilient API Agent, Retry, Breaker and Fallback Chain (setup with uv)
1:07:59 What we are building
1:08:34 Architecture
1:09:17 Setup with uv
1:11:21 The building blocks
1:13:10 Retries
1:13:54 The breaker and the chain
1:15:12 Demo
1:16:14 Recap
1:16:48 L10 Project, Part 2: Budgets, Logging, Tracing, Tests and Wrap-up
1:17:10 The ask() method
1:17:50 Routing and caching
1:18:31 The budget
1:19:23 Tracing
1:19:56 Demo
1:21:00 Testing
1:22:28 Troubleshooting
1:23:02 Module recap
1:23:38 Module quiz
1:25:12 Extension challenge
1:25:44 Documentation
1:26:07 Next up

Official docs: docs.astral.sh/uv · docs.python.org/3/library/asyncio.html · docs.anthropic.com · platform.openai.com/docs · ai.google.dev/gemini-api/docs · ollama.com

#AIAgents #Python #LLM #AIEngineering #Reliability
```

**Search terms**: ai agents production, llm rate limit 429, exponential backoff jitter python, circuit breaker pattern python, llm fallback openai gemini ollama, model routing llm, prompt caching, llm response cache, context engineering, llm cost optimization, uv python tutorial, resilient api client

## Individual lesson videos (`renders/lesson-NN.mp4`)

### Lesson 1 (09:22)

**Title:** Why Agents Fail in Production: Errors, Slow Calls and Rate Limits (429) | Module 7 Lesson 1

```text
Lesson 1 of Module 7 (Reliable and Efficient Agents) in "AI Agents with Python: Beginner to Production (2026)".

Source code: https://github.com/PRiNCeKUsHW/ai-agents-python-2026/tree/main/ai-agents-course/modules/module-07-reliable-agents

00:00 Introduction
00:52 The problem
02:13 A bad day, simulated
03:11 Why agents suffer most
04:35 Retry or not?
05:08 The plan for this module
05:53 Interview corner
07:12 Practice
08:03 Quick check
08:46 Recap
09:17 Next up

#AIAgents #Python #LLM #AIEngineering #Reliability
```

### Lesson 2 (08:47)

**Title:** Retries Done Right: Exponential Backoff, Jitter and Timeouts | Module 7 Lesson 2

```text
Lesson 2 of Module 7 (Reliable and Efficient Agents) in "AI Agents with Python: Beginner to Production (2026)".

Source code: https://github.com/PRiNCeKUsHW/ai-agents-python-2026/tree/main/ai-agents-course/modules/module-07-reliable-agents

00:00 Introduction
00:37 Why retries go wrong
01:29 Exponential backoff
02:30 Jitter
03:14 A real retry loop
04:11 Timeouts
04:48 Good defaults
05:42 Interview corner
07:01 Practice
07:39 Quick check
08:17 Recap
08:42 Next up

#AIAgents #Python #LLM #AIEngineering #Reliability
```

### Lesson 3 (07:52)

**Title:** Rate-Limit-Aware Concurrency: Many Calls Without Getting Blocked | Module 7 Lesson 3

```text
Lesson 3 of Module 7 (Reliable and Efficient Agents) in "AI Agents with Python: Beginner to Production (2026)".

Source code: https://github.com/PRiNCeKUsHW/ai-agents-python-2026/tree/main/ai-agents-course/modules/module-07-reliable-agents

00:00 Introduction
00:40 Rate limits
01:50 Concurrency
03:18 Reading the provider's headers
04:09 Putting it together
04:39 Interview corner
05:57 Practice
06:37 Quick check
07:20 Recap
07:47 Next up

#AIAgents #Python #LLM #AIEngineering #Reliability
```

### Lesson 4 (07:59)

**Title:** Circuit Breakers: Stop Calling a Service That Is Down | AI Agents with Python, Module 7 Lesson 4

```text
Lesson 4 of Module 7 (Reliable and Efficient Agents) in "AI Agents with Python: Beginner to Production (2026)".

Source code: https://github.com/PRiNCeKUsHW/ai-agents-python-2026/tree/main/ai-agents-course/modules/module-07-reliable-agents

00:00 Introduction
00:43 The idea
01:33 Three states
02:12 Build one
03:58 Choosing the numbers
05:00 Interview corner
06:16 Practice
06:52 Quick check
07:26 Recap
07:54 Next up

#AIAgents #Python #LLM #AIEngineering #Reliability
```

### Lesson 5 (09:27)

**Title:** Fallbacks and Other Providers: OpenAI, Gemini and a Local Model with Ollama | Module 7 Lesson 5

```text
Lesson 5 of Module 7 (Reliable and Efficient Agents) in "AI Agents with Python: Beginner to Production (2026)".

Source code: https://github.com/PRiNCeKUsHW/ai-agents-python-2026/tree/main/ai-agents-course/modules/module-07-reliable-agents

00:00 Introduction
00:41 Why more than one provider?
01:38 One interface
03:26 One set of errors
04:11 The fallback chain
05:45 Things to watch
06:18 Interview corner
07:41 Practice
08:15 Quick check
08:54 Recap
09:22 Next up

#AIAgents #Python #LLM #AIEngineering #Reliability
```

### Lesson 6 (07:46)

**Title:** Choosing and Routing Models: Small vs Large, Cost vs Quality | Module 7 Lesson 6

```text
Lesson 6 of Module 7 (Reliable and Efficient Agents) in "AI Agents with Python: Beginner to Production (2026)".

Source code: https://github.com/PRiNCeKUsHW/ai-agents-python-2026/tree/main/ai-agents-course/modules/module-07-reliable-agents

00:00 Introduction
00:43 Small vs large
01:43 Routing
03:44 Measure with your own tests
04:50 Interview corner
06:07 Practice
06:42 Quick check
07:17 Recap
07:41 Next up

#AIAgents #Python #LLM #AIEngineering #Reliability
```

### Lesson 7 (08:03)

**Title:** Caching: Response Caches and Prompt Caching | AI Agents with Python, Module 7 Lesson 7

```text
Lesson 7 of Module 7 (Reliable and Efficient Agents) in "AI Agents with Python: Beginner to Production (2026)".

Source code: https://github.com/PRiNCeKUsHW/ai-agents-python-2026/tree/main/ai-agents-course/modules/module-07-reliable-agents

00:00 Introduction
00:33 Response caching
02:12 What to cache
02:46 Prompt caching
05:03 Interview corner
06:19 Practice
06:55 Quick check
07:29 Recap
07:58 Next up

#AIAgents #Python #LLM #AIEngineering #Reliability
```

### Lesson 8 (08:15)

**Title:** Context Engineering: What Goes In, What Stays Out | AI Agents with Python, Module 7 Lesson 8

```text
Lesson 8 of Module 7 (Reliable and Efficient Agents) in "AI Agents with Python: Beginner to Production (2026)".

Source code: https://github.com/PRiNCeKUsHW/ai-agents-python-2026/tree/main/ai-agents-course/modules/module-07-reliable-agents

00:00 Introduction
00:41 Why context matters
01:33 Measure, then trim
03:32 Ordering content
04:43 A checklist
05:16 Interview corner
06:29 Practice
07:09 Quick check
07:42 Recap
08:10 Next up

#AIAgents #Python #LLM #AIEngineering #Reliability
```

### Lesson 9 (09:14)

**Title:** Project, Part 1 | AI Agents with Python, Module 7 Lesson 9

```text
Lesson 9 of Module 7 (Reliable and Efficient Agents) in "AI Agents with Python: Beginner to Production (2026)".

Source code: https://github.com/PRiNCeKUsHW/ai-agents-python-2026/tree/main/ai-agents-course/modules/module-07-reliable-agents

00:00 Introduction
00:25 What we are building
01:00 Architecture
01:43 Setup with uv
03:47 The building blocks
05:36 Retries
06:20 The breaker and the chain
07:38 Demo
08:40 Recap
09:10 Next up

#AIAgents #Python #LLM #AIEngineering #Reliability
```

### Lesson 10 (09:42)

**Title:** Project, Part 2: Budgets, Logging, Tracing, Tests and Wrap-up | Module 7 Lesson 10

```text
Lesson 10 of Module 7 (Reliable and Efficient Agents) in "AI Agents with Python: Beginner to Production (2026)".

Source code: https://github.com/PRiNCeKUsHW/ai-agents-python-2026/tree/main/ai-agents-course/modules/module-07-reliable-agents

00:00 Introduction
00:21 The ask() method
01:01 Routing and caching
01:42 The budget
02:34 Tracing
03:08 Demo
04:11 Testing
05:39 Troubleshooting
06:14 Module recap
06:49 Module quiz
08:23 Extension challenge
08:55 Documentation
09:18 Next up

#AIAgents #Python #LLM #AIEngineering #Reliability
```

## Uploaded in four parts

### Part 1: Lessons 1–3 (26:02)

**Title:** AI Agents with Python 2026 · Module 7 (Part 1/4): Why Agents Fail, Retries and Rate Limits

```text
Module 7 of "AI Agents with Python: Beginner to Production (2026)": Reliable and Efficient Agents. Part 1 of 4 (Lessons 1–3).

In this part: how model API calls fail (429, 5xx, timeouts, bad requests) and why multi-step agents fail far more often; retries done right with exponential backoff, jitter, limits and timeouts; rate-limit-aware concurrency with asyncio.Semaphore and retry-after headers.

Part 2 (Circuit Breakers, Fallbacks and Model Routing): https://youtu.be/XXXX
Part 3 (Caching and Context Engineering): https://youtu.be/XXXX
Part 4 (Project: Resilient API Agent in Python): https://youtu.be/XXXX

Every lesson explains the concept, shows real code on the left with its real output on the right, covers common errors, and ends with a quick check, an interview corner and pause-and-try questions.

Prerequisites: Modules 4-6 (agents, tools, memory) or equivalent Python with asyncio. No API key needed: every demo runs offline with scripted fake providers (not models). You need Python 3.11+ and a code editor.

Source code + README: https://github.com/PRiNCeKUsHW/ai-agents-python-2026/tree/main/ai-agents-course/modules/module-07-reliable-agents
Question bank (every question from the videos, with answers): https://github.com/PRiNCeKUsHW/ai-agents-python-2026/blob/main/ai-agents-course/modules/module-07-reliable-agents/QUESTIONS.md

Chapters
00:00 L1 Why Agents Fail in Production: Errors, Slow Calls and Rate Limits (429)
00:52 The problem
02:13 A bad day, simulated
03:11 Why agents suffer most
04:35 Retry or not?
05:08 The plan for this module
05:53 Interview corner
07:12 Practice
08:03 Quick check
08:46 Recap
09:22 L2 Retries Done Right: Exponential Backoff, Jitter and Timeouts
10:00 Why retries go wrong
10:52 Exponential backoff
11:53 Jitter
12:37 A real retry loop
13:34 Timeouts
14:11 Good defaults
15:05 Interview corner
16:24 Practice
17:02 Quick check
17:40 Recap
18:09 L3 Rate-Limit-Aware Concurrency: Many Calls Without Getting Blocked
18:50 Rate limits
20:00 Concurrency
21:28 Reading the provider's headers
22:18 Putting it together
22:49 Interview corner
24:07 Practice
24:47 Quick check
25:30 Recap
25:57 Next up

Official docs: docs.astral.sh/uv · docs.python.org/3/library/asyncio.html · docs.anthropic.com · platform.openai.com/docs · ai.google.dev/gemini-api/docs · ollama.com

#AIAgents #Python #LLM #AIEngineering #Reliability
```

**Tags:** ai agents production, llm api errors, http 429 rate limit, exponential backoff, retry with jitter python, asyncio semaphore, retry-after header, python timeouts asyncio, llm reliability, ai engineering

### Part 2: Lessons 4–6 (25:12)

**Title:** AI Agents with Python 2026 · Module 7 (Part 2/4): Circuit Breakers, Fallbacks and Model Routing

```text
Module 7 of "AI Agents with Python: Beginner to Production (2026)": Reliable and Efficient Agents. Part 2 of 4 (Lessons 4–6).

In this part: the circuit breaker pattern (closed, open, half-open); one ModelClient interface with OpenAI, Gemini, Anthropic and a local Ollama model behind it, one set of errors and a fallback chain with structured-output checks; routing small vs large models, escalation on failed checks, and choosing models with your own test cases.

Part 1 (Why Agents Fail, Retries and Rate Limits): https://youtu.be/XXXX
Part 3 (Caching and Context Engineering): https://youtu.be/XXXX
Part 4 (Project: Resilient API Agent in Python): https://youtu.be/XXXX

Every lesson explains the concept, shows real code on the left with its real output on the right, covers common errors, and ends with a quick check, an interview corner and pause-and-try questions.

Prerequisites: Modules 4-6 (agents, tools, memory) or equivalent Python with asyncio. No API key needed: every demo runs offline with scripted fake providers (not models). You need Python 3.11+ and a code editor.

Source code + README: https://github.com/PRiNCeKUsHW/ai-agents-python-2026/tree/main/ai-agents-course/modules/module-07-reliable-agents
Question bank (every question from the videos, with answers): https://github.com/PRiNCeKUsHW/ai-agents-python-2026/blob/main/ai-agents-course/modules/module-07-reliable-agents/QUESTIONS.md

Chapters
00:00 L4 Circuit Breakers: Stop Calling a Service That Is Down
00:43 The idea
01:33 Three states
02:12 Build one
03:58 Choosing the numbers
05:00 Interview corner
06:16 Practice
06:52 Quick check
07:26 Recap
07:59 L5 Fallbacks and Other Providers: OpenAI, Gemini and a Local Model with Ollama
08:41 Why more than one provider?
09:37 One interface
11:26 One set of errors
12:11 The fallback chain
13:45 Things to watch
14:18 Interview corner
15:41 Practice
16:15 Quick check
16:54 Recap
17:26 L6 Choosing and Routing Models: Small vs Large, Cost vs Quality
18:10 Small vs large
19:09 Routing
21:11 Measure with your own tests
22:17 Interview corner
23:34 Practice
24:09 Quick check
24:44 Recap
25:07 Next up

Official docs: docs.astral.sh/uv · docs.python.org/3/library/asyncio.html · docs.anthropic.com · platform.openai.com/docs · ai.google.dev/gemini-api/docs · ollama.com

#AIAgents #Python #LLM #AIEngineering #Reliability
```

**Tags:** circuit breaker pattern, llm fallback, openai gemini ollama python, local llm ollama, multi provider llm, model routing, small vs large llm, llm cost vs quality, structured output json, python protocol

### Part 3: Lessons 7–8 (16:18)

**Title:** AI Agents with Python 2026 · Module 7 (Part 3/4): Caching and Context Engineering

```text
Module 7 of "AI Agents with Python: Beginner to Production (2026)": Reliable and Efficient Agents. Part 3 of 4 (Lessons 7–8).

In this part: a response cache (stable keys, TTL, what never to cache), provider prompt caching for long repeated prompts, and context engineering: counting tokens, estimating cost, trimming tool results, ordering content and per-request budgets.

Part 1 (Why Agents Fail, Retries and Rate Limits): https://youtu.be/XXXX
Part 2 (Circuit Breakers, Fallbacks and Model Routing): https://youtu.be/XXXX
Part 4 (Project: Resilient API Agent in Python): https://youtu.be/XXXX

Every lesson explains the concept, shows real code on the left with its real output on the right, covers common errors, and ends with a quick check, an interview corner and pause-and-try questions.

Prerequisites: Modules 4-6 (agents, tools, memory) or equivalent Python with asyncio. No API key needed: every demo runs offline with scripted fake providers (not models). You need Python 3.11+ and a code editor.

Source code + README: https://github.com/PRiNCeKUsHW/ai-agents-python-2026/tree/main/ai-agents-course/modules/module-07-reliable-agents
Question bank (every question from the videos, with answers): https://github.com/PRiNCeKUsHW/ai-agents-python-2026/blob/main/ai-agents-course/modules/module-07-reliable-agents/QUESTIONS.md

Chapters
00:00 L7 Caching: Response Caches and Prompt Caching
00:33 Response caching
02:12 What to cache
02:46 Prompt caching
05:03 Interview corner
06:19 Practice
06:55 Quick check
07:29 Recap
08:03 L8 Context Engineering: What Goes In, What Stays Out
08:44 Why context matters
09:36 Measure, then trim
11:35 Ordering content
12:46 A checklist
13:19 Interview corner
14:32 Practice
15:12 Quick check
15:45 Recap
16:13 Next up

Official docs: docs.astral.sh/uv · docs.python.org/3/library/asyncio.html · docs.anthropic.com · platform.openai.com/docs · ai.google.dev/gemini-api/docs · ollama.com

#AIAgents #Python #LLM #AIEngineering #Reliability
```

**Tags:** llm caching, prompt caching, response cache python, context engineering, token counting, llm cost optimization, context window, trim tool results, llm token budget, ai agents efficiency

### Part 4: Lessons 9–10 (18:57)

**Title:** AI Agents with Python 2026 · Module 7 (Part 4/4): Project: Resilient API Agent in Python

```text
Module 7 of "AI Agents with Python: Beginner to Production (2026)": Reliable and Efficient Agents. Part 4 of 4 (Lessons 9–10).

In this part: the project, with uv: a model client that survives rate limits and outages and keeps costs down: retries with backoff and jitter, a circuit breaker per provider, a fallback chain ending in a local model, small/large routing with escalation, a response cache, a hard cost budget and a trace of every attempt, set up with uv and covered by 51 offline tests. Ends with troubleshooting, the module quiz and an extension challenge.

Part 1 (Why Agents Fail, Retries and Rate Limits): https://youtu.be/XXXX
Part 2 (Circuit Breakers, Fallbacks and Model Routing): https://youtu.be/XXXX
Part 3 (Caching and Context Engineering): https://youtu.be/XXXX

Every lesson explains the concept, shows real code on the left with its real output on the right, covers common errors, and ends with a quick check, an interview corner and pause-and-try questions.

Prerequisites: Modules 4-6 (agents, tools, memory) or equivalent Python with asyncio. No API key needed: every demo runs offline with scripted fake providers (not models). You need Python 3.11+ and a code editor.

Source code + README: https://github.com/PRiNCeKUsHW/ai-agents-python-2026/tree/main/ai-agents-course/modules/module-07-reliable-agents
Question bank (every question from the videos, with answers): https://github.com/PRiNCeKUsHW/ai-agents-python-2026/blob/main/ai-agents-course/modules/module-07-reliable-agents/QUESTIONS.md

Chapters
00:00 L9 Project, Part 1: Resilient API Agent, Retry, Breaker and Fallback Chain (setup with uv)
00:25 What we are building
01:00 Architecture
01:43 Setup with uv
03:47 The building blocks
05:36 Retries
06:20 The breaker and the chain
07:38 Demo
08:40 Recap
09:14 L10 Project, Part 2: Budgets, Logging, Tracing, Tests and Wrap-up
09:36 The ask() method
10:16 Routing and caching
10:57 The budget
11:49 Tracing
12:22 Demo
13:26 Testing
14:54 Troubleshooting
15:28 Module recap
16:04 Module quiz
17:38 Extension challenge
18:10 Documentation
18:33 Next up

Official docs: docs.astral.sh/uv · docs.python.org/3/library/asyncio.html · docs.anthropic.com · platform.openai.com/docs · ai.google.dev/gemini-api/docs · ollama.com

#AIAgents #Python #LLM #AIEngineering #Reliability
```

**Tags:** python project, resilient api client, uv python, pytest asyncio, llm tracing logging, llm budget, fallback chain, circuit breaker python, ai agent project, ai engineering portfolio
