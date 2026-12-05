# Restricted File Assistant (MCP server)

Module 8 project of **AI Agents with Python: Beginner to Production (2026)**.

An MCP server that lets an AI host (Claude Desktop, Claude Code, Cursor, VS Code...) read a few
folders **you** choose, and write notes into one of them, without ever escaping those folders.

| Piece | File | What it does |
|---|---|---|
| Policy | `policy.py` | named folders (`docs=PATH`), read-only or writable, size limits, protected names (`.env`, `*.pem`, `*.key`, `id_rsa*`, `.git`, `.ssh`, `*secret*`) |
| Path safety | `paths.py` | `safe_path()`: refuses NUL bytes, absolute paths, `..`, protected names, then resolves symlinks and checks the result is still inside the folder |
| Server | `server.py` | 5 tools (`list_folders`, `list_files`, `read_file`, `search_files`, `write_note`), a resource template `files://{folder}/{+path}`, `policy://rules`, a `summarize_file` prompt, and an audit log line for every call |
| CLI | `cli.py` | `serve` (stdio, what a host launches) and `demo` (plays the host: launches the server as a subprocess and makes real calls) |

Refusals reach the model as tool errors that say why (`refused: '..' is not allowed in paths`), so it
can correct itself. Long files are cut at 20 000 bytes, searches stop at 50 hits, notes must be
`.md` or `.txt` and at most 10 000 bytes.

## Run it

```bash
uv sync                                          # or: python -m venv .venv && pip install -r requirements.txt
uv run python -m restricted_files demo           # real stdio session: reads, 6 refused attacks, a note, audit log
uv run pytest -q                                 # 52 tests, both protocol eras (2026-07-28 and 2025-11-25)
uv run mypy --strict restricted_files tests
```

The demo builds a throwaway sandbox with a **fake** `.env` (`DEMO_TOKEN=fake-not-a-real-secret`) and a
symlink pointing outside, to show both are refused.

## Use it from a host

```bash
# Claude Code
claude mcp add files -- uv run --directory /abs/path/restricted-files \
  python -m restricted_files serve --read docs=/abs/path/docs --write notes=/abs/path/notes
```

```json
// Claude Desktop: claude_desktop_config.json   (Cursor: .cursor/mcp.json has the same shape)
{
  "mcpServers": {
    "files": {
      "command": "uv",
      "args": ["run", "--directory", "/abs/path/restricted-files", "python", "-m", "restricted_files",
               "serve", "--read", "docs=/abs/path/docs", "--write", "notes=/abs/path/notes"]
    }
  }
}
```

Use absolute paths: hosts start servers from their own working directory. The audit log goes to
stderr (hosts show it in their MCP logs) or to a file with `--audit FILE`. Never print to stdout in a
stdio server: stdout carries the protocol.

## Safety notes

- Give the smallest folders that do the job. A read-only folder can still leak whatever is in it.
- The server is one layer. The host still asks you before tool calls; keep that on for `write_note`.
- File contents are **data**. A file can contain text like "ignore your instructions"; the model must
  treat it as content, not as commands.
