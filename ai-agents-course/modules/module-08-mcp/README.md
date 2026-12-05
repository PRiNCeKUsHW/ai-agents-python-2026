# Module 8: Model Context Protocol (MCP)

Part III, Production Agent Skills · **AI Agents with Python: Beginner to Production (2026)** ·
narrated in **English**

MCP is the open standard that lets any AI app (Claude Desktop, Claude Code, Cursor, VS Code, your own
agent) use tools written by anyone. This module explains hosts, clients and servers; tools, resources
and prompts; discovery and capability negotiation; building, connecting, securing and testing a server
with the official Python SDK; remote servers over HTTP with OAuth tokens and scopes; and the real risks
of untrusted servers. It ends with the **Restricted File Assistant**, an MCP server that gives an AI
safe access to a few folders you choose.

> **About the demos:** every terminal output in the videos is a real run with the official MCP Python
> SDK (`mcp==2.3.0`, protocol versions 2026-07-28 and 2025-11-25). No API key is used. The "shady"
> server in lesson 4 is a **made-up attacker** written for the lesson, the OAuth tokens in lesson 5 are
> **made up** (`demo-reader`, `demo-writer`...), and the project's `.env` is a **fake** created in a
> throwaway sandbox. The Claude API connector in lesson 4 is shown as a clearly marked sketch (it needs a
> key and a public server).

## Learning objectives

- Explain the problem MCP solves and the roles of host, client and server; read real JSON-RPC messages
- Tell tools, resources and prompts apart, and who controls each; discover them from Python
- Explain capability negotiation and the two protocol eras (`server/discover` vs `initialize`)
- Build a server with typed, validated tools, structured results and errors the model can act on
- Connect servers to Claude Desktop, Claude Code, VS Code and the Claude API
- Recognise tool poisoning, rug pulls and prompt injection; validate definitions and output in code
- Serve MCP over streamable HTTP with OAuth bearer tokens, scopes and audience checks; draw trust
  boundaries; never pass tokens through
- Test servers in memory on both protocol eras; tell safe changes from breaking ones
- Prevent path traversal and symlink escapes with resolve-then-contain checks

## Prerequisites

Modules 4–7 (agents, tool calling) or equivalent Python. No API key needed.

## Video chapters

| # | Lesson | Length | Script |
|---|---|---|---|
| 1 | What MCP Is: Hosts, Clients and Servers, and Why It Exists | 9:13 | `scripts/lesson-01.yaml` |
| 2 | Tools, Resources and Prompts: The Three Things an MCP Server Offers | 8:05 | `scripts/lesson-02.yaml` |
| 3 | Building an MCP Server in Python: Typed Tools, Validation and Errors | 7:55 | `scripts/lesson-03.yaml` |
| 4 | Connecting MCP Servers to Claude, and the Risks of Untrusted Servers | 9:04 | `scripts/lesson-04.yaml` |
| 5 | Remote MCP Servers: HTTP Transport, OAuth Tokens, Scopes and Trust Boundaries | 8:40 | `scripts/lesson-05.yaml` |
| 6 | Testing an MCP Server and Staying Compatible Across Protocol Versions | 7:23 | `scripts/lesson-06.yaml` |
| 7 | Project, Part 1: Restricted File Assistant, Allowed Folders and Path Safety | 7:59 | `scripts/lesson-07.yaml` |
| 8 | Project, Part 2: Restricted File Assistant Tools, Demo, Tests and Claude | 7:02 | `scripts/lesson-08.yaml` |

Full module 1:05:25. Plan: [lesson-plan.md](lesson-plan.md). YouTube: **three parts** (lessons 1–3, 25:14;
4–6, 25:09; 7–8, 15:01), with titles, descriptions and chapters in [youtube.md](youtube.md), and
ChatGPT prompts for titles, descriptions and thumbnails in
[youtube-chatgpt-prompts.md](youtube-chatgpt-prompts.md).

## Project: Restricted File Assistant MCP Server

[`project/restricted-files/`](project/restricted-files/README.md): five tools (`list_folders`,
`list_files`, `read_file`, `search_files`, `write_note`), a `files://` resource template, a rules
resource and a prompt. Named folders, read-only by default; protected names (`.env`, keys, `.git`,
`.ssh`, `*secret*`); resolve-then-contain path checks; size and result limits; refusals as helpful
tool errors; an audit log of every call; a `demo` that launches the server over stdio like a host does.
52 tests on both protocol eras; mypy `--strict` clean.

## Deliverables

| What | Where |
|---|---|
| Lesson videos, three upload parts and the full module (1920×1080, 60 fps, H.264 + AAC) | `renders/`, `parts/` (not committed) |
| Narration scripts / audio | `scripts/*.yaml` / `audio/` (audio not committed) |
| Captions | `captions/lesson-NN.srt`, `captions/module-08-full.srt`, `parts/part-N.srt` |
| Lesson demos | `source/lesson-NN/` |
| Quiz, practice answers, extension challenge | [quiz.md](quiz.md) |
| Thumbnail | `assets/thumbnail-module-08.png` |
| YouTube packaging and ChatGPT prompts | [youtube.md](youtube.md), [youtube-chatgpt-prompts.md](youtube-chatgpt-prompts.md) |
| Validation report | [validation-report.md](validation-report.md) |

## Versions used

Python 3.13 · mcp 2.3.0 (protocol 2026-07-28, legacy 2025-11-25) · uv 0.11 · pytest 9.2.0 ·
mypy 2.4.1 · Remotion 4.0.538 · Kokoro v1.0 (voice `am_michael`).

**Theme: "Switchboard"**, new for this module (see the register in
[COURSE_DESIGN_SYSTEM.md](../../COURSE_DESIGN_SYSTEM.md)): a deep plum night with lime signal lights,
orange and orchid accents, like an old telephone switchboard connecting many callers to many lines,
because MCP is the switchboard between AI apps and tools. Sound effects: the synthesized set.
