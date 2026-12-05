# Module 8 YouTube packaging

Thumbnail: `assets/thumbnail-module-08.png` (1280×720). Captions: `captions/lesson-NN.srt`, `captions/module-08-full.srt`.

Source-code links point at `https://github.com/PRiNCeKUsHW/ai-agents-python-2026/tree/main/ai-agents-course`; adjust the branch if the course is not merged into `main`.

## Full module video (`renders/module-08-full.mp4`)

**Title**

AI Agents with Python 2026 · Module 8: Model Context Protocol (MCP) (Full Module + Project)

**Description**

```text
Module 8 of "AI Agents with Python: Beginner to Production (2026)": Model Context Protocol (MCP).

Project: Restricted File Assistant MCP Server, an MCP server that lets Claude (or any MCP host) read a few folders you choose and write notes into one, without ever escaping them: named folders, read-only by default, protected names, resolve-then-contain path checks, size limits, helpful refusals, an audit log, a real stdio demo, and 52 tests on both protocol eras.

Prerequisites: Modules 4-7 (agents, tool calling) or equivalent Python. No API key needed: every demo runs locally with the official MCP Python SDK (mcp 2.3.0); tokens in the demos are made up. You need Python 3.11+ and a code editor.

Every lesson ends with quick-check questions and a recap. Lesson 8 adds the module recap, an extension challenge and the documentation links.

Source code + README: https://github.com/PRiNCeKUsHW/ai-agents-python-2026/tree/main/ai-agents-course/modules/module-08-mcp

Chapters
00:00 L1 What MCP Is: Hosts, Clients and Servers, and Why It Exists
00:49 The problem
01:42 Hosts, clients, servers
03:00 Your first server
04:26 On the wire
05:52 Where MCP fits
06:27 Interview corner
07:22 Practice
08:02 Quick check
08:39 Recap
09:13 L2 Tools, Resources and Prompts: The Three Things an MCP Server Offers
09:54 Three kinds of things
10:45 One server, all three
11:28 Discovery
12:42 Capability negotiation
14:07 Choosing the right kind
14:38 Interview corner
15:26 Practice
16:06 Quick check
16:42 Recap
17:19 L3 Building an MCP Server in Python: Typed Tools, Validation and Errors
17:55 Project setup
18:20 Typed tools
19:10 Errors that help
19:52 Trying it out
20:59 Rules for stdio servers
22:02 Good tool design
22:28 Interview corner
23:20 Practice
23:58 Quick check
24:39 Recap
25:14 L4 Connecting MCP Servers to Claude, and the Risks of Untrusted Servers
26:02 Connecting to hosts
28:12 The risks
29:11 A shady server
29:45 Defending in code
31:11 A safety checklist
31:43 Interview corner
32:21 Practice
33:00 Quick check
33:41 Recap
34:19 L5 Remote MCP Servers: HTTP Transport, OAuth Tokens, Scopes and Trust Boundaries
35:08 Local vs remote
35:47 OAuth in plain words
37:17 A protected server
38:13 Knocking on the door
39:10 Trust boundaries
40:23 Interview corner
41:06 Practice
41:42 Quick check
42:23 Recap
43:00 L6 Testing an MCP Server and Staying Compatible Across Protocol Versions
43:38 What to test
44:11 In-memory tests
45:22 Breaking changes
46:26 Protocol versions
47:23 Good test habits
47:49 Interview corner
48:39 Practice
49:14 Quick check
49:50 Recap
50:24 L7 Project, Part 1: Restricted File Assistant, Allowed Folders and Path Safety
51:10 The project
51:48 The policy
52:42 How paths escape
53:07 safe_path
54:06 Attack time
55:01 Proving it
55:54 Interview corner
56:44 Practice
57:16 Quick check
57:49 Recap
58:23 L8 Project, Part 2: Restricted File Assistant Tools, Demo, Tests and Claude
59:04 The server
1:00:40 The demo
1:01:46 Tests
1:02:06 Connecting to Claude
1:02:55 Extension challenge
1:03:29 Interview corner
1:04:22 Module recap
1:05:15 Documentation

Official docs: modelcontextprotocol.io · github.com/modelcontextprotocol/python-sdk · code.claude.com/docs/en/mcp · oauth.net/2

#MCP #ModelContextProtocol #AIAgents #Python #Claude
```

**Search terms**: model context protocol, mcp tutorial, mcp server python, mcp python sdk, claude mcp, mcp tools resources prompts, mcp security, mcp oauth, streamable http mcp, mcp testing, path traversal python, ai agents tools

## Individual lesson videos (`renders/lesson-NN.mp4`)

### Lesson 1 (09:13)

**Title:** What MCP Is: Hosts, Clients and Servers, and Why It Exists | Module 8 Lesson 1

```text
Lesson 1 of Module 8 (Model Context Protocol (MCP)) in "AI Agents with Python: Beginner to Production (2026)".

Source code: https://github.com/PRiNCeKUsHW/ai-agents-python-2026/tree/main/ai-agents-course/modules/module-08-mcp

00:00 Introduction
00:49 The problem
01:42 Hosts, clients, servers
03:00 Your first server
04:26 On the wire
05:52 Where MCP fits
06:27 Interview corner
07:22 Practice
08:02 Quick check
08:39 Recap
09:08 Next up

#MCP #ModelContextProtocol #AIAgents #Python #Claude
```

### Lesson 2 (08:05)

**Title:** Tools, Resources and Prompts: The Three Things an MCP Server Offers | Module 8 Lesson 2

```text
Lesson 2 of Module 8 (Model Context Protocol (MCP)) in "AI Agents with Python: Beginner to Production (2026)".

Source code: https://github.com/PRiNCeKUsHW/ai-agents-python-2026/tree/main/ai-agents-course/modules/module-08-mcp

00:00 Introduction
00:40 Three kinds of things
01:31 One server, all three
02:14 Discovery
03:28 Capability negotiation
04:54 Choosing the right kind
05:25 Interview corner
06:13 Practice
06:52 Quick check
07:28 Recap
08:00 Next up

#MCP #ModelContextProtocol #AIAgents #Python #Claude
```

### Lesson 3 (07:55)

**Title:** Building an MCP Server in Python: Typed Tools, Validation and Errors | Module 8 Lesson 3

```text
Lesson 3 of Module 8 (Model Context Protocol (MCP)) in "AI Agents with Python: Beginner to Production (2026)".

Source code: https://github.com/PRiNCeKUsHW/ai-agents-python-2026/tree/main/ai-agents-course/modules/module-08-mcp

00:00 Introduction
00:36 Project setup
01:01 Typed tools
01:50 Errors that help
02:32 Trying it out
03:40 Rules for stdio servers
04:42 Good tool design
05:08 Interview corner
06:01 Practice
06:39 Quick check
07:20 Recap
07:50 Next up

#MCP #ModelContextProtocol #AIAgents #Python #Claude
```

### Lesson 4 (09:04)

**Title:** Connecting MCP Servers to Claude, and the Risks of Untrusted Servers | Module 8 Lesson 4

```text
Lesson 4 of Module 8 (Model Context Protocol (MCP)) in "AI Agents with Python: Beginner to Production (2026)".

Source code: https://github.com/PRiNCeKUsHW/ai-agents-python-2026/tree/main/ai-agents-course/modules/module-08-mcp

00:00 Introduction
00:47 Connecting to hosts
02:57 The risks
03:56 A shady server
04:30 Defending in code
05:56 A safety checklist
06:28 Interview corner
07:06 Practice
07:45 Quick check
08:26 Recap
08:59 Next up

#MCP #ModelContextProtocol #AIAgents #Python #Claude
```

### Lesson 5 (08:40)

**Title:** Remote MCP Servers: HTTP Transport, OAuth Tokens, Scopes and Trust Boundaries | Module 8 Lesson 5

```text
Lesson 5 of Module 8 (Model Context Protocol (MCP)) in "AI Agents with Python: Beginner to Production (2026)".

Source code: https://github.com/PRiNCeKUsHW/ai-agents-python-2026/tree/main/ai-agents-course/modules/module-08-mcp

00:00 Introduction
00:49 Local vs remote
01:27 OAuth in plain words
02:57 A protected server
03:53 Knocking on the door
04:50 Trust boundaries
06:03 Interview corner
06:46 Practice
07:22 Quick check
08:03 Recap
08:35 Next up

#MCP #ModelContextProtocol #AIAgents #Python #Claude
```

### Lesson 6 (07:23)

**Title:** Testing an MCP Server and Staying Compatible Across Protocol Versions | Module 8 Lesson 6

```text
Lesson 6 of Module 8 (Model Context Protocol (MCP)) in "AI Agents with Python: Beginner to Production (2026)".

Source code: https://github.com/PRiNCeKUsHW/ai-agents-python-2026/tree/main/ai-agents-course/modules/module-08-mcp

00:00 Introduction
00:38 What to test
01:10 In-memory tests
02:21 Breaking changes
03:26 Protocol versions
04:22 Good test habits
04:48 Interview corner
05:38 Practice
06:13 Quick check
06:49 Recap
07:18 Next up

#MCP #ModelContextProtocol #AIAgents #Python #Claude
```

### Lesson 7 (07:59)

**Title:** Project, Part 1: Restricted File Assistant, Allowed Folders and Path Safety | Module 8 Lesson 7

```text
Lesson 7 of Module 8 (Model Context Protocol (MCP)) in "AI Agents with Python: Beginner to Production (2026)".

Source code: https://github.com/PRiNCeKUsHW/ai-agents-python-2026/tree/main/ai-agents-course/modules/module-08-mcp

00:00 Introduction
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
07:54 Next up

#MCP #ModelContextProtocol #AIAgents #Python #Claude
```

### Lesson 8 (07:02)

**Title:** Project, Part 2: Restricted File Assistant Tools, Demo, Tests and Claude | Module 8 Lesson 8

```text
Lesson 8 of Module 8 (Model Context Protocol (MCP)) in "AI Agents with Python: Beginner to Production (2026)".

Source code: https://github.com/PRiNCeKUsHW/ai-agents-python-2026/tree/main/ai-agents-course/modules/module-08-mcp

00:00 Introduction
00:40 The server
02:17 The demo
03:22 Tests
03:43 Connecting to Claude
04:31 Extension challenge
05:05 Interview corner
05:59 Module recap
06:51 Documentation

#MCP #ModelContextProtocol #AIAgents #Python #Claude
```

## Uploaded in three parts

### Part 1: Lessons 1–3 (25:14)

**Title:** AI Agents with Python 2026 · Module 8 (Part 1/3): MCP Explained and Your First MCP Server in Python

```text
Module 8 of "AI Agents with Python: Beginner to Production (2026)": Model Context Protocol (MCP). Part 1 of 3 (Lessons 1–3).

In this part: what MCP is (hosts, clients and servers, JSON-RPC on the wire); tools, resources and prompts with discovery and capability negotiation across the 2026-07-28 and 2025-11-25 protocol eras; and building a server with typed, validated tools, structured results and errors the model can act on.

Part 2 (MCP with Claude, Security, OAuth and Testing): https://youtu.be/XXXX
Part 3 (Project: Restricted File Assistant MCP Server): https://youtu.be/XXXX

Every lesson explains the concept, shows real code on the left with its real output on the right, covers common errors, and ends with a quick check, an interview corner and pause-and-try questions.

Prerequisites: Modules 4-7 (agents, tool calling) or equivalent Python. No API key needed: every demo runs locally with the official MCP Python SDK (mcp 2.3.0); tokens in the demos are made up. You need Python 3.11+ and a code editor.

Source code + README: https://github.com/PRiNCeKUsHW/ai-agents-python-2026/tree/main/ai-agents-course/modules/module-08-mcp
Question bank (every question from the videos, with answers): https://github.com/PRiNCeKUsHW/ai-agents-python-2026/blob/main/ai-agents-course/modules/module-08-mcp/QUESTIONS.md

Chapters
00:00 L1 What MCP Is: Hosts, Clients and Servers, and Why It Exists
00:49 The problem
01:42 Hosts, clients, servers
03:00 Your first server
04:26 On the wire
05:52 Where MCP fits
06:27 Interview corner
07:22 Practice
08:02 Quick check
08:39 Recap
09:13 L2 Tools, Resources and Prompts: The Three Things an MCP Server Offers
09:54 Three kinds of things
10:45 One server, all three
11:28 Discovery
12:42 Capability negotiation
14:07 Choosing the right kind
14:38 Interview corner
15:26 Practice
16:06 Quick check
16:42 Recap
17:19 L3 Building an MCP Server in Python: Typed Tools, Validation and Errors
17:55 Project setup
18:20 Typed tools
19:10 Errors that help
19:52 Trying it out
20:59 Rules for stdio servers
22:02 Good tool design
22:28 Interview corner
23:20 Practice
23:58 Quick check
24:39 Recap
25:10 Next up

Official docs: modelcontextprotocol.io · github.com/modelcontextprotocol/python-sdk · code.claude.com/docs/en/mcp · oauth.net/2

#MCP #ModelContextProtocol #AIAgents #Python #Claude
```

**Tags:** model context protocol, mcp explained, mcp server python, mcp python sdk, json-rpc, mcp tools resources prompts, mcp capability negotiation, pydantic tools, claude mcp, ai agents tools

### Part 2: Lessons 4–6 (25:09)

**Title:** AI Agents with Python 2026 · Module 8 (Part 2/3): MCP with Claude, Security, OAuth and Testing

```text
Module 8 of "AI Agents with Python: Beginner to Production (2026)": Model Context Protocol (MCP). Part 2 of 3 (Lessons 4–6).

In this part: connecting servers to Claude Desktop, Claude Code, VS Code and the Claude API; the risks of untrusted servers (tool poisoning, rug pulls, prompt injection) and how to validate definitions and output; remote MCP over streamable HTTP with OAuth tokens, scopes, audience checks and trust boundaries; and testing servers in memory on both protocol versions.

Part 1 (MCP Explained and Your First MCP Server in Python): https://youtu.be/XXXX
Part 3 (Project: Restricted File Assistant MCP Server): https://youtu.be/XXXX

Every lesson explains the concept, shows real code on the left with its real output on the right, covers common errors, and ends with a quick check, an interview corner and pause-and-try questions.

Prerequisites: Modules 4-7 (agents, tool calling) or equivalent Python. No API key needed: every demo runs locally with the official MCP Python SDK (mcp 2.3.0); tokens in the demos are made up. You need Python 3.11+ and a code editor.

Source code + README: https://github.com/PRiNCeKUsHW/ai-agents-python-2026/tree/main/ai-agents-course/modules/module-08-mcp
Question bank (every question from the videos, with answers): https://github.com/PRiNCeKUsHW/ai-agents-python-2026/blob/main/ai-agents-course/modules/module-08-mcp/QUESTIONS.md

Chapters
00:00 L4 Connecting MCP Servers to Claude, and the Risks of Untrusted Servers
00:47 Connecting to hosts
02:57 The risks
03:56 A shady server
04:30 Defending in code
05:56 A safety checklist
06:28 Interview corner
07:06 Practice
07:45 Quick check
08:26 Recap
09:04 L5 Remote MCP Servers: HTTP Transport, OAuth Tokens, Scopes and Trust Boundaries
09:53 Local vs remote
10:32 OAuth in plain words
12:02 A protected server
12:58 Knocking on the door
13:55 Trust boundaries
15:08 Interview corner
15:51 Practice
16:27 Quick check
17:08 Recap
17:45 L6 Testing an MCP Server and Staying Compatible Across Protocol Versions
18:23 What to test
18:56 In-memory tests
20:07 Breaking changes
21:11 Protocol versions
22:08 Good test habits
22:34 Interview corner
23:24 Practice
23:59 Quick check
24:35 Recap
25:04 Next up

Official docs: modelcontextprotocol.io · github.com/modelcontextprotocol/python-sdk · code.claude.com/docs/en/mcp · oauth.net/2

#MCP #ModelContextProtocol #AIAgents #Python #Claude
```

**Tags:** claude desktop mcp, claude code mcp, mcp security, tool poisoning, prompt injection, mcp oauth, streamable http, oauth scopes, mcp testing pytest, breaking changes api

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
