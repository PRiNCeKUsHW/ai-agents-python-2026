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
