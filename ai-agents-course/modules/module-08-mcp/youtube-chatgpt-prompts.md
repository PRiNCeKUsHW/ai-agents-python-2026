# Module 8: ChatGPT prompts for YouTube titles, descriptions and thumbnails

Module 8 of **AI Agents with Python: Beginner to Production (2026)**, "Model Context Protocol (MCP)",
is narrated in **English** and uploaded in **three parts** (whole lessons only, in order).
Copy one prompt at a time into ChatGPT. Replace `[LINKS]` with your real playlist and part links.
The chapter timestamps for every part are in [youtube.md](youtube.md).

| Part | Lessons | Length | Topic |
|---|---|---|---|
| 1 | 1–3 | 25:14 | What MCP is, tools/resources/prompts, discovery and negotiation, building a server in Python |
| 2 | 4–6 | 25:09 | Connecting to Claude, untrusted-server risks, remote MCP with OAuth, testing and compatibility |
| 3 | 7–8 | 15:01 | Project: the Restricted File Assistant MCP server (path safety, tools, demo, tests, Claude) |

---

## 1. One prompt for all titles

```text
You are a YouTube strategist for a technical programming channel. Write 5 title options for EACH of
the 3 videos below. They are parts of one course module: "AI Agents with Python: Beginner to
Production (2026)", Module 8: Model Context Protocol (MCP). Audience: college students and working
developers in India and worldwide who want to become AI engineers. The videos are in English.

Rules:
- Max 70 characters per title, so it is not cut off in search results.
- Start with the strongest keyword (for example "MCP", "Model Context Protocol", "Claude", "Python").
- Each title must say what the viewer can DO after watching. No clickbait, no false promises,
  no ALL-CAPS words except acronyms (MCP, AI, API, HTTP, OAuth).
- Add "| Part X" at the end of each title.
- After the options, pick the best one per video and explain why in one sentence.

Video 1 (Part 1, lessons 1-3): what the Model Context Protocol is and why it exists (hosts, clients,
servers, JSON-RPC messages); the three things a server offers (tools, resources, prompts); how
clients discover them and negotiate capabilities and protocol versions; building an MCP server in
Python with the official SDK: typed tools, validation, structured results, good error messages.

Video 2 (Part 2, lessons 4-6): connecting MCP servers to Claude Desktop, Claude Code, VS Code and
the Claude API; the risks of installing untrusted third-party servers (tool poisoning, rug pulls,
prompt injection) and how to validate tool definitions and output; remote MCP over HTTP with OAuth
tokens, scopes and trust boundaries; testing MCP servers and staying compatible across versions.

Video 3 (Part 3, lessons 7-8): build a Restricted File Assistant MCP server in Python that lets an
AI read only the folders you choose: allowed folders, protected secret files, path traversal and
symlink attacks blocked, five tools, an audit log, a real demo, 52 tests, and connecting it to
Claude.
```

---

## 2. Description prompt (run once per part)

Run it three times, changing the part block at the bottom.

```text
Write a YouTube video description for a programming tutorial. Follow this structure exactly:

1. Hook: 2 short sentences on the problem this video solves for someone building AI agents.
2. "In this video you will learn:" followed by 5-7 bullet points (plain, specific, no hype).
3. "Who this is for:" one line (Python developers and students building AI agents; basic Python
   and tool calling are enough; earlier modules of the course cover them).
4. "Code:" one line saying the full source code and tests are in the course GitHub repository,
   followed by [LINKS].
5. "Course:" one line: part of "AI Agents with Python: Beginner to Production (2026)",
   Module 8 of 20, Part X of 3, with a placeholder for the playlist link [LINKS].
6. "Chapters:" write the word CHAPTERS on its own line (I will paste the timestamps there).
7. 3-5 hashtags at the very end, for example #MCP #ModelContextProtocol #Python.

Rules: English, friendly and clear, no emojis in the first two lines, no invented statistics,
no promises of jobs or salaries, under 1,500 characters before the chapters. Mention that every
demo runs locally with the official MCP Python SDK, so viewers need no paid API key to follow along.

Video details:
[PASTE ONE PART BLOCK FROM BELOW]
```

**Part 1 block**
```text
Part 1 of 3 (lessons 1-3). Topics: what MCP is and the problem it solves (N x M integrations become
N + M); hosts, clients and servers; a first server and client in Python; reading the real JSON-RPC
messages (server/discover, tools/list, tools/call); tools vs resources vs prompts and who controls
each; discovery with JSON schemas; capability negotiation and the two protocol versions
(2026-07-28 stateless discovery and the older initialize handshake); building a notes server with
uv, typed and validated arguments, Pydantic results, ToolError messages the model can act on, and
why print() breaks a stdio server.
```

**Part 2 block**
```text
Part 2 of 3 (lessons 4-6). Topics: adding MCP servers to Claude Desktop, Claude Code (claude mcp
add), Cursor and VS Code, and the Claude API MCP connector; ready-made servers; three attacks from
untrusted servers (tool poisoning in descriptions, rug pulls after an update, prompt injection in
results) and defenses in code (allowlist, fingerprinting tool definitions, output checks and size
caps); remote MCP over streamable HTTP; OAuth explained simply (authorization server, access
tokens, scopes, audience), 401 vs 403, per-tool scope checks, trust boundaries and why tokens must
never be passed through; testing a server in memory with pytest on both protocol versions,
contract tests, and safe vs breaking changes.
```

**Part 3 block**
```text
Part 3 of 3 (lessons 7-8), project lessons. Build the Restricted File Assistant, an MCP server in
Python that gives an AI access only to folders you name: read-only by default, protected names
(.env, keys, .git, .ssh), a path check that resolves symlinks and then checks containment, attacks
compared against a naive check, five tools (list folders, list files, read, search, write a note),
helpful refusals, an audit log of every call, a demo that launches the server like a real host,
52 tests and a strict type check, connecting it to Claude Code and Claude Desktop, and an
extension challenge (make it remote with OAuth scopes).
```

---

## 3. Thumbnail image prompts (one per part)

Paste into ChatGPT (image generation). All three share one style so the playlist looks consistent.
After generating, check that the text is spelled exactly right; if not, ask ChatGPT to fix only
the text, or add the text yourself in Canva.

**Shared style (put it before every thumbnail prompt)**
```text
Create a YouTube thumbnail, 16:9, 1280x720. Style: "switchboard at night": deep plum-purple
background (#1D1428) with a soft glow, thin glowing patch cables and small round signal lights in
lime green (#B6F25E), with one orange (#FFA94D) accent and a touch of orchid pink (#E59BFF).
Big, bold, sans-serif white headline text on the LEFT half, maximum 4 words, very easy to read on
a phone. A small rounded label in the top-left corner reading "MODULE 8". On the RIGHT half, one
simple, clear illustration (described below). No real company logos, no real people, no faces, no
small unreadable text, no clutter, high contrast, flat vector style, not photorealistic.
```

**Part 1: MCP explained + first server**
```text
Headline text (2 lines): "MCP" / "EXPLAINED". Small lime tag under it: "BUILD A SERVER".
Illustration on the right: an old-style telephone switchboard panel with three plug sockets on the
left labelled "APP" and three on the right labelled "TOOL"; glowing lime patch cables connect them
all through one central round plug labelled "MCP". Below it, three small icons in a row: a wrench
(tools), a document (resources), a speech bubble (prompts).
```

**Part 2: Claude, security and OAuth**
```text
Headline text (2 lines): "SAFE MCP" / "SERVERS". Small orange tag under it: "CLAUDE + OAUTH".
Illustration on the right: a generic chat window icon connected by a cable to a server box; a key
card with a lime check mark plugs into the server; on a second, shady-looking server box a red
warning triangle and a hidden note peeking out from behind a tool icon. No real logos.
```

**Part 3: Project**
```text
Headline text (2 lines): "SAFE FILE" / "ASSISTANT". Small lime tag under it: "PYTHON PROJECT".
Illustration on the right: two folder icons labelled "docs" (with a small lock reading "read-only")
and "notes" (with a pencil), inside a glowing lime fence; outside the fence, a key file labelled
".env" and an arrow labelled "../" bouncing off the fence with a red "REFUSED" stamp.
```

---

## 4. Pinned comment prompt (optional)

```text
Write a short pinned YouTube comment (under 400 characters) for Part X of Module 8, "Model Context
Protocol (MCP)", of my course "AI Agents with Python: Beginner to Production (2026)". Ask viewers
one practical question (for example: which MCP server would you build first for your own work?),
point to the practice questions in the description, and link the next part [LINKS]. Friendly, no
emojis except one at the end.
```
