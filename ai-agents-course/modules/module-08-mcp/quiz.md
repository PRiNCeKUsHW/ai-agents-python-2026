# Module 8 quiz with answers

Every lesson ends with practice questions and two quick checks. Answers that involve running code
were checked by running it with `mcp==2.3.0`.

## Lesson quick checks

**L1 Q1.** Who decides which tool to call? **The model, inside the host**; the host sends the call
through a client and the server runs it. **L1 Q2.** MCP messages are **JSON-RPC 2.0** (method, params, id).

**L2 Q1.** "/summarize_file" picked from a menu is a **prompt** (user-controlled). **L2 Q2.**
Capabilities tell a client **which kinds of features** the server supports, so it never calls what isn't there.

**L3 Q1.** A tool raising `ZeroDivisionError`: the model sees only **"Error executing tool X"**. Use
`ToolError` for messages it should read. **L3 Q2.** `print()` breaks a stdio server because **stdout
carries the JSON-RPC messages**.

**L4 Q1.** **Fingerprinting tool definitions** catches a server that changes its descriptions after
approval. **L4 Q2.** "Ignore all previous instructions" inside a result is **prompt injection through
tool output**.

**L5 Q1.** A valid reader token calling a write tool: **refuse for insufficient scope** (403 or a tool
error), not 401. **L5 Q2.** Calling another API: use **the server's own credentials**, never the
client's token (no token passthrough).

**L6 Q1.** Safe change: **adding an optional argument with a default**. **L6 Q2.** Test both
`auto` and `legacy` because **hosts may speak either protocol era**.

**L7 Q1.** Only **`path.resolve().is_relative_to(root)`** catches a symlink pointing outside.
**L7 Q2.** Default deny: **anything not explicitly allowed is refused**.

## Practice answers

**Lesson 1**
1. Host: Claude Desktop. Inside it, two clients: one connected to the files server, one to the calendar
   server. The model lives in the host; it never talks to a server directly.
2. `def greet(name: str, language: str = "en") -> str:` and pick the greeting from a dict. The schema now
   shows `language` as optional with default `"en"`; the client needs no change.
3. Each extra `tools/call` adds **two** messages (request + reply), each with a new id.
4. Without MCP 5 × 10 = **50** integrations; with MCP 5 + 10 = **15** pieces.

**Lesson 2**
1. Send an email: tool (an action). Today's menu: resource (data with an address). Write a code review:
   prompt (a repeated task the user picks). Convert currency: tool (needs arguments, computes).
2. `@mcp.prompt()` `def explain(term: str, level: str = "beginner") -> str: return f"Explain {term} for a {level}."`
3. `print(json.dumps(tool.input_schema, indent=2))` shows `properties` with `term` (string) and `short`
   (boolean, default true) and `"required": ["term"]`.
4. Don't call `prompts/list` or `prompts/get`: the server didn't announce prompts. Use its tools only.

**Lesson 3**
1. `tags: Annotated[list[str], Field(max_length=5)] = []`: six tags are now rejected by validation.
2. `if note_id not in NOTES: raise ToolError(f"no note {note_id}; call find_notes for ids")`, then delete
   from both dicts and return a confirmation.
3. `logging.basicConfig(level=logging.INFO)` logs to stderr (safe). A `print()` writes to stdout and the
   host fails to parse it as JSON-RPC: the connection breaks.
4. Make the contract clearer: a docstring that says "note_id is the number from find_notes, not the title",
   a field description, and a `ToolError` that says "use an id from find_notes". Or add `read_note_by_title`.

**Lesson 4**
1. Use the absolute path to `notes_server.py`; restart Claude Desktop (or `claude mcp list` in Claude
   Code), then ask "save a note titled MCP" and approve the call.
2. Find URLs with `re.findall(r"https?://([\w.-]+)", text)` and flag any domain not in an allowed set.
3. `json.dump(approved, open("approved.json", "w"))` after each approval; load it at start.
4. Treat it as a new, unapproved tool: keep it off the allowlist, show the user its full description and
   ask; a tool that runs shell commands should normally be refused.

**Lesson 5**
1. Front desk: authorization server. Card: access token. Door: MCP server (resource server). The list of
   doors a card opens: scopes. The hotel it works in: audience.
2. `@mcp.tool() def list_notes() -> list[str]:` check `"notes:read" in token.scopes`, else `ToolError`.
3. Add `expires_at` to each fake `AccessToken` (Unix time) and return `None` from `verify_token` when
   `expires_at < time.time()`: the request then gets 401.
4. Its **own** GitHub credentials (a GitHub App or an OAuth token issued **for GitHub**, for that user),
   never the token the MCP client sent: that token's audience is your server.

**Lesson 6**
1. `result = await client.call_tool("find_notes", {"tag": "nope"})`; assert `result.structured_content == {"result": []}`.
2. `await client.read_resource("notes://1")` after adding a note; `await client.get_prompt("revise", {"tag": "mcp"})`
   and assert `find_notes` appears in the message text.
3. `Client(StdioServerParameters(command=sys.executable, args=["notes_server.py"]))` in a test, then list tools.
4. Add `text` as a new optional argument, keep `body` working (accept either, prefer `text`), mark `body`
   deprecated in the description, update clients, and remove `body` only in a later major version.

**Lesson 7**
1. `if len(rel.parts) > 8: raise Refused("path is too deep (max 8 parts)")`, plus a test with nine parts.
2. Add `--max-read-bytes` to `serve` and pass it into `Policy(..., max_read_bytes=...)`.
3. For example `*.sqlite`, `*.db`, `*.p12`, `credentials*.json`, `.npmrc`, `.aws`.
4. A time-of-check/time-of-use race. Open the file once and check the opened file (`os.open` with
   `O_NOFOLLOW` where available, then `os.fstat` and compare), or run the server on a folder only it
   can write to.

## Extension challenge (lesson 8)

Serve the Restricted File Assistant over **streamable HTTP** with bearer tokens: `files:read` for the
reading tools, `files:write` for `write_note`, `validate_token_resource=True`, and tests for no token
(401), a reader calling `write_note` (refused: scope), and a token issued for another server (401).
Bonus: an `undo_last_note` tool and a contract test that pins every tool's name and required arguments.
