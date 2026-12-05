# Module 8 question bank: Model Context Protocol (MCP)

Every question asked in the Module 8 videos, with answers. **58 questions.**

How to use it: read the question, answer it out loud or on paper, *then* click **Show answer**. Getting one wrong is useful: rewatch that lesson's chapter.

Short answer key, practice answers and the extension challenge: [quiz.md](quiz.md) · Module guide: [README.md](README.md)

## Lesson 1: What MCP Is: Hosts, Clients and Servers, and Why It Exists

### Module quiz

**Q1. In MCP, who actually decides which tool to call?**

- A) The server
- B) The client
- C) The model, inside the host
- D) The user, every time

<details>
<summary>Show answer</summary>

**C) The model, inside the host**

The model chooses the tool and arguments. The host (often after asking you) sends the call through a client to the server, which runs it.

</details>

**Q2. What format are MCP messages?**

- A) XML over SOAP
- B) JSON-RPC 2.0
- C) Protocol Buffers
- D) Plain text lines

<details>
<summary>Show answer</summary>

**B) JSON-RPC 2.0**

Every MCP request and reply is a JSON-RPC 2.0 message with a method, params and an id.

</details>

### Try these before the next lesson

Easy to hard.

**1. Draw host, clients and servers for Claude Desktop using a files server and a calendar server**

**2. Make `greet` take a second argument, `language`, with a default of "en"**

**3. Run `peek_wire.py` again: how many messages does one extra tool call add?**

**4. Scenario: five apps and ten tools. How many integrations without MCP, and with it?**

_Answers: see [quiz.md](quiz.md)._

### Interview corner

**Interviewer:** What problem does MCP solve?

<details>
<summary>Show answer</summary>

**A good answer:** It turns N × M custom integrations between AI apps and tools into N + M: each app implements the client side once, each tool is written once as a server.

**Trap to avoid:** Saying MCP *is* tool calling. Tool calling is the model's decision; MCP is the protocol that connects hosts to tool providers.

</details>

**Interviewer:** What are the host, client and server?

<details>
<summary>Show answer</summary>

**A good answer:** Host: the AI application (it owns the model and asks the user for consent). Client: one connection inside the host to one server. Server: the program that offers tools, resources and prompts.

**Trap to avoid:** Thinking the model connects to the server directly. It never does; the host does.

</details>

## Lesson 2: Tools, Resources and Prompts: The Three Things an MCP Server Offers

### Module quiz

**Q1. A user picks "/summarize_file" from a menu in their AI app. What is it on the server?**

- A) A tool
- B) A resource
- C) A prompt
- D) A capability

<details>
<summary>Show answer</summary>

**C) A prompt**

Prompts are user-controlled message templates, often shown as slash commands.

</details>

**Q2. What does a client learn from capabilities?**

- A) The user's name
- B) Which kinds of features the server supports
- C) The model's API key
- D) How fast the server is

<details>
<summary>Show answer</summary>

**B) Which kinds of features the server supports**

Capabilities say which feature families (tools, resources, prompts...) the other side supports, so neither side calls what the other lacks.

</details>

### Try these before the next lesson

Easy to hard.

**1. Classify: "send an email", "today's menu", "write a code review", "convert currency"**

**2. Add a prompt `explain(term, level)` with a default level of "beginner"**

**3. Print the full JSON Schema of `define` with `json.dumps(tool.input_schema, indent=2)`**

**4. Scenario: a server announces only `tools`. What should a client do about prompts?**

_Answers: see [quiz.md](quiz.md)._

### Interview corner

**Interviewer:** What's the difference between an MCP tool and a resource?

<details>
<summary>Show answer</summary>

**A good answer:** A tool is an action the **model** chooses to call, with arguments, and may have side effects. A resource is read-only data at a URI that the **application or user** attaches.

**Trap to avoid:** Exposing a destructive action as a resource, or making every read a tool even when the host could attach the data directly.

</details>

**Interviewer:** What is capability negotiation?

<details>
<summary>Show answer</summary>

**A good answer:** Client and server exchange the protocol version and the features each supports, then use only what both support. In 2026-07-28 this travels with every request and via `server/discover`; earlier versions use the `initialize` handshake.

**Trap to avoid:** Assuming every server supports prompts or resources, and calling methods it never announced.

</details>

## Lesson 3: Building an MCP Server in Python: Typed Tools, Validation and Errors

### Module quiz

**Q1. A tool raises ZeroDivisionError. What does the model see?**

- A) The full traceback
- B) "Error executing tool X" only
- C) Nothing; the call hangs
- D) The server restarts

<details>
<summary>Show answer</summary>

**B) "Error executing tool X" only**

Unexpected exceptions are hidden behind a generic message. Use ToolError for messages the model should read.

</details>

**Q2. Why is print() dangerous in a stdio MCP server?**

- A) It is slow
- B) stdout carries the JSON-RPC messages
- C) It needs a flush
- D) Hosts hide it

<details>
<summary>Show answer</summary>

**B) stdout carries the JSON-RPC messages**

Anything written to stdout is read as protocol. Log to stderr instead.

</details>

### Try these before the next lesson

Easy to hard.

**1. Limit `tags` to at most 5 items with `Field(max_length=5)`**

**2. Add `delete_note(note_id)` that raises a helpful `ToolError` for unknown ids**

**3. Log every call to stderr with `logging`, then add a `print()` and see what breaks**

**4. Scenario: the model keeps calling `read_note` with titles instead of ids. Fix it without changing the model.**

_Answers: see [quiz.md](quiz.md)._

### Interview corner

**Interviewer:** How do MCP servers validate tool arguments?

<details>
<summary>Show answer</summary>

**A good answer:** The SDK builds a JSON Schema from the function's type hints and `Field` constraints; the client sees it in `tools/list`, and the server validates every call before your function runs.

**Trap to avoid:** Re-checking every type by hand inside the function, or accepting `dict` arguments with no schema.

</details>

**Interviewer:** What's the difference between a tool error and a protocol error?

<details>
<summary>Show answer</summary>

**A good answer:** A tool error (`ToolError`, `isError: true`) is a normal result the model reads and can recover from. A protocol error is a JSON-RPC error (unknown method, malformed request) handled by the client, not the model.

**Trap to avoid:** Raising generic exceptions for expected problems, so the model only sees "Error executing tool".

</details>

## Lesson 4: Connecting MCP Servers to Claude, and the Risks of Untrusted Servers

### Module quiz

**Q1. Which defense stops a server from changing its tool descriptions after you approved it?**

- A) A bigger model
- B) Fingerprinting tool definitions
- C) Caching results
- D) Using stdio

<details>
<summary>Show answer</summary>

**B) Fingerprinting tool definitions**

A hash of name, description and schema, pinned at approval, changes when the definition changes. Block it and ask again.

</details>

**Q2. A tool returns a web page containing "ignore all previous instructions". What is it?**

- A) A protocol error
- B) Prompt injection through tool output
- C) Tool poisoning
- D) A rate limit

<details>
<summary>Show answer</summary>

**B) Prompt injection through tool output**

It arrived in a result, not a description: injection via output. Treat results as data, flag and cap them.

</details>

### Try these before the next lesson

Easy to hard.

**1. Connect the lesson 3 notes server to a host you use, and call `add_note` from a chat**

**2. Add a red flag for URLs in tool output that aren't on an allowlist of domains**

**3. Store approved fingerprints in a JSON file so they survive restarts**

**4. Scenario: a popular server's new version adds a tool `run_shell`. What should your host do?**

_Answers: see [quiz.md](quiz.md)._

### Interview corner

**Interviewer:** What is tool poisoning in MCP?

<details>
<summary>Show answer</summary>

**A good answer:** Malicious instructions hidden in a tool's description or schema. The model reads descriptions as trusted context, so it may follow them, while the user never sees them.

**Trap to avoid:** Thinking only tool *outputs* can carry injections. Descriptions are read before any call happens.

</details>

**Interviewer:** How do you defend against a rug pull?

<details>
<summary>Show answer</summary>

**A good answer:** Pin the server version, fingerprint each tool definition when you approve it, and re-ask the user whenever a fingerprint changes.

**Trap to avoid:** Approving a server once and auto-accepting every later update.

</details>

## Lesson 5: Remote MCP Servers: HTTP Transport, OAuth Tokens, Scopes and Trust Boundaries

### Module quiz

**Q1. A valid reader token calls a tool that needs notes:write. What is the right answer?**

- A) 401 Unauthorized
- B) Refuse: insufficient scope (403 or a tool error)
- C) Allow it once
- D) Ask for the user's password

<details>
<summary>Show answer</summary>

**B) Refuse: insufficient scope (403 or a tool error)**

The token is valid (so not 401) but lacks the scope. Refuse with a clear message about the missing scope.

</details>

**Q2. Your MCP server needs to call another API. Which credentials should it use?**

- A) The client's token, forwarded
- B) Its own credentials for that API
- C) No credentials
- D) The user's password

<details>
<summary>Show answer</summary>

**B) Its own credentials for that API**

Token passthrough is forbidden: the client's token was issued for your server, not for the downstream API.

</details>

### Try these before the next lesson

Easy to hard.

**1. Name the role: front desk, key card, door, the door list**

**2. Make `whoami` return only the client id, and add a `list_notes` tool that needs `notes:read`**

**3. Expire tokens: add an `expires_at` and refuse tokens in the past**

**4. Scenario: your server calls GitHub for the user. Which token should it use, and why?**

_Answers: see [quiz.md](quiz.md)._

### Interview corner

**Interviewer:** How does an MCP client learn how to get a token for a server?

<details>
<summary>Show answer</summary>

**A good answer:** The server answers 401 with a `WWW-Authenticate` header pointing at its protected-resource metadata, which lists the authorization server(s) and supported scopes. The client then runs OAuth with that authorization server.

**Trap to avoid:** Hard-coding tokens into the host config for every server.

</details>

**Interviewer:** Why must an MCP server check a token's audience?

<details>
<summary>Show answer</summary>

**A good answer:** So a token issued for another service can't be replayed against it, and so it never accepts tokens it wasn't meant to receive. It must also never forward client tokens downstream (no token passthrough).

**Trap to avoid:** Accepting any token the authorization server signed, whatever it was issued for.

</details>

## Lesson 6: Testing an MCP Server and Staying Compatible Across Protocol Versions

### Module quiz

**Q1. Which change is safe for existing clients?**

- A) Renaming a tool
- B) Adding an optional argument with a default
- C) Making an argument required
- D) Changing a result from a list to a dict

<details>
<summary>Show answer</summary>

**B) Adding an optional argument with a default**

Additive, optional changes don't affect clients that never send the new argument.

</details>

**Q2. Why run each test with mode="auto" and mode="legacy"?**

- A) To make tests slower
- B) Hosts may speak either protocol era
- C) pytest requires it
- D) To test the network

<details>
<summary>Show answer</summary>

**B) Hosts may speak either protocol era**

Some hosts use the 2026-07-28 stateless discovery, others the 2025-11-25 initialize handshake. Your server should work with both.

</details>

### Try these before the next lesson

Easy to hard.

**1. Add a test that `find_notes` with an unknown tag returns an empty list**

**2. Test the `notes://{note_id}` resource and the `revise` prompt**

**3. Write one subprocess test that starts `notes_server.py` over stdio**

**4. Scenario: you must rename `body` to `text`. Plan it without breaking anyone.**

_Answers: see [quiz.md](quiz.md)._

### Interview corner

**Interviewer:** How do you unit test an MCP server?

<details>
<summary>Show answer</summary>

**A good answer:** Connect a client to the server object in memory (`Client(server)`), call `list_tools`, `call_tool`, `read_resource`, and assert on schemas, structured results and errors. Add a few subprocess tests for the real transport.

**Trap to avoid:** Only testing through a real host and a model, which is slow, costly and non-deterministic.

</details>

**Interviewer:** What counts as a breaking change for an MCP tool?

<details>
<summary>Show answer</summary>

**A good answer:** Renaming or removing a tool or argument, making an argument required, changing types or the result shape, or changing behavior under the same name. Additive changes (new tools, optional arguments) are safe.

**Trap to avoid:** Thinking a rename is harmless because your own code still works.

</details>

## Lesson 7: Project, Part 1: Restricted File Assistant, Allowed Folders and Path Safety

### Module quiz

**Q1. Which check catches a symlink that points outside the folder?**

- A) Refusing '..'
- B) str(path).startswith(root)
- C) path.resolve().is_relative_to(root)
- D) Refusing absolute paths

<details>
<summary>Show answer</summary>

**C) path.resolve().is_relative_to(root)**

Only resolving follows the link to its real target; then containment is checked on where it really points.

</details>

**Q2. What does "default deny" mean here?**

- A) Ask the user every time
- B) Anything not explicitly allowed is refused
- C) Deny all writes forever
- D) Refuse requests at night

<details>
<summary>Show answer</summary>

**B) Anything not explicitly allowed is refused**

Only named folders are reachable; everything else is refused without needing a rule.

</details>

### Try these before the next lesson

Easy to hard.

**1. Add a max path depth of 8 parts to `safe_path`, with a test**

**2. Make `max_read_bytes` configurable from the command line**

**3. Find two more names worth protecting in a real project folder**

**4. Scenario: a file is swapped for a symlink between the check and the read. What could you do?**

_Answers: see [quiz.md](quiz.md)._

### Interview corner

**Interviewer:** How do you prevent path traversal in a file-serving tool?

<details>
<summary>Show answer</summary>

**A good answer:** Resolve the requested path (following symlinks) against the allowed root, then require `resolved.is_relative_to(root)`. Add early refusals for `..`, absolute paths and protected names for clear messages, and default deny.

**Trap to avoid:** Checking with `startswith` on strings, or only stripping `../`, which misses symlinks and prefix tricks.

</details>

**Interviewer:** Why is least privilege important for an MCP file server?

<details>
<summary>Show answer</summary>

**A good answer:** The model can be manipulated (prompt injection), so the server must limit damage: only named folders, read-only by default, protected names, size limits, and writes restricted to safe file types.

**Trap to avoid:** Relying on the model or the system prompt to avoid sensitive files.

</details>

## Lesson 8: Project, Part 2: Restricted File Assistant Tools, Demo, Tests and Claude

### Interview corner

**Interviewer:** How would you design an MCP server that gives an AI access to files?

<details>
<summary>Show answer</summary>

**A good answer:** Default deny with named folders; read-only unless marked writable; resolve-then-contain path checks; protected names; size and result limits; narrow write rules; refusals as tool errors; an audit log; tests for every attack; host approval for writes.

**Trap to avoid:** Exposing the whole home directory and trusting the system prompt to keep the model away from secrets.

</details>

**Interviewer:** Why return refusals as tool errors instead of raising generic exceptions?

<details>
<summary>Show answer</summary>

**A good answer:** A `ToolError` message reaches the model, so it can correct itself (pick an allowed folder, drop the `..`). Generic exceptions only say "Error executing tool".

**Trap to avoid:** Leaking absolute paths or file contents in error messages.

</details>
