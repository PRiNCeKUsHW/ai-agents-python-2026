### Part 3: Lessons 7–8 (15:01)

**Title:** AI Agents with Python 2026 · Module 8 (Part 3/3): Project: Restricted File Assistant MCP Server

```text
Module 8 of "AI Agents with Python: Beginner to Production (2026)": Model Context Protocol (MCP). Part 3 of 3 (Lessons 7–8).

In this part: the project: an MCP server that lets Claude (or any MCP host) read a few folders you choose and write notes into one, without ever escaping them: named folders, read-only by default, protected names, resolve-then-contain path checks, size limits, helpful refusals, an audit log, a real stdio demo, and 52 tests on both protocol eras. Ends with connecting it to Claude, the module recap and an extension challenge.

Part 1 (MCP Explained and Your First MCP Server in Python): https://youtu.be/XXXX
Part 2 (MCP with Claude, Security, OAuth and Testing): https://youtu.be/XXXX

Every lesson explains the concept, shows real code on the left with its real output on the right, covers common errors, and ends with a quick check, an interview corner and pause-and-try questions.

Prerequisites: Modules 4-7 (agents, tool calling) or equivalent Python. No API key needed: every demo runs locally with the official MCP Python SDK (mcp 2.3.0); tokens in the demos are made up. You need Python 3.11+ and a code editor.

Source code + README: https://github.com/PRiNCeKUsHW/ai-agents-python-2026/tree/main/ai-agents-course/modules/module-08-mcp
Question bank (every question from the videos, with answers): https://github.com/PRiNCeKUsHW/ai-agents-python-2026/blob/main/ai-agents-course/modules/module-08-mcp/QUESTIONS.md

Chapters
00:00 L7 Project, Part 1: Restricted File Assistant, Allowed Folders and Path Safety
00:46 The project
01:24 The policy
02:18 How paths escape
02:42 safe_path
03:41 Attack time
04:37 Proving it
05:30 Interview corner
06:19 Practice
06:51 Quick check
07:24 Recap
07:59 L8 Project, Part 2: Restricted File Assistant Tools, Demo, Tests and Claude
08:39 The server
10:16 The demo
11:22 Tests
11:42 Connecting to Claude
12:30 Extension challenge
13:04 Interview corner
13:58 Module recap
14:50 Documentation

Official docs: modelcontextprotocol.io · github.com/modelcontextprotocol/python-sdk · code.claude.com/docs/en/mcp · oauth.net/2

#MCP #ModelContextProtocol #AIAgents #Python #Claude
```

**Tags:** mcp project, mcp file server, path traversal, symlink security python, least privilege, audit log, pytest, claude code mcp add, ai agent project, ai engineering portfolio
