# Module 8 lesson plan: Model Context Protocol (MCP)

Language: English narration (voice `am_michael`, beginner pacing). Theme: **Switchboard** (new for this
module). Every lesson: objectives, a real-life analogy, What → Why → How → Where, code next to its real
output, a table or comparison, a "Pause and try", an interview corner, practice questions (answers in
[quiz.md](quiz.md)), two quick checks, a recap and a "coming next" card. All demos run locally with the
official MCP Python SDK (`mcp==2.3.0`); no API key; the attacker server and the OAuth tokens are made up
and labelled as such.

| # | Lesson | Ideas | Analogy | Demo (real output) |
|---|---|---|---|---|
| 1 | What MCP is | N×M → N+M; host, client, server; the model decides, never runs tools; stdio; JSON-RPC 2.0; MCP vs tool calling, REST and plugins | USB, one plug for every device | `first_client.py` (discover + call), `peek_wire.py` (discover, list, call), `show_message.py` |
| 2 | Tools, resources, prompts | who controls each (model / app / user); URI templates; discovery with schemas; capability negotiation; 2026-07-28 stateless discovery vs 2025-11-25 `initialize` | a library desk: services, books, request forms | `explore.py`, `eras.py` |
| 3 | Building a server | `uv init` + `uv add mcp==2.3.0`; `Annotated` + `Field` schemas; Pydantic results; `ToolError` vs crashes vs validation; no `print()` on stdio; MCP Inspector; tool design | | `uv` setup, `try_notes.py` (crash, saved, found, ToolError, validation) |
| 4 | Connecting to Claude, safely | Claude Desktop / Claude Code / Cursor / VS Code configs; Claude API MCP connector (sketch); ready-made servers; tool poisoning, rug pulls, injection via output, context floods; red flags, fingerprints, allowlist, output caps | | `check_server.py` against the made-up `shady_server.py` (day 1 vs day 9) |
| 5 | Remote MCP | stdio vs streamable HTTP; OAuth roles, access tokens, scopes, audience; 401 + protected-resource metadata; `TokenVerifier`, `AuthSettings`, per-tool scopes; trust boundaries; no token passthrough | a hotel key card | `http_demo.py`: no token 401, metadata, reader refused, writer saves, wrong audience 401, made-up 401 |
| 6 | Testing and compatibility | three test layers; in-memory `Client(server)`; parametrize both eras; contract tests; safe vs breaking changes; pin the SDK; deprecations | | pytest (9 passed); rename `body` → 4 failures |
| 7 | Project part 1 | the policy (named folders, read-only default, protected names, limits); `..`, absolute paths, symlinks; `safe_path` (text checks, resolve + contain, re-check names); attacks as tests | a building pass for one floor | `attack_paths.py` (naive leaks vs safe_path), pytest `test_paths.py` (15) |
| 8 | Project part 2 + wrap-up | `read_text`, `allow`/`refuse` + audit log, the five tools, the demo, tests, mypy, `claude mcp add`, host approval, extension challenge, module recap, docs | | `demo` (6 refused, note saved, audit log), pytest (52), mypy --strict |

YouTube: three parts, whole lessons only: lessons 1–3, 4–6, 7–8 (see [youtube.md](youtube.md) and
[youtube-chatgpt-prompts.md](youtube-chatgpt-prompts.md)).
