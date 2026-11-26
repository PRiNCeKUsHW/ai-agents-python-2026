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

