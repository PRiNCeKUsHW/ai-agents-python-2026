# Glossary

Every technical term used in the course, in plain words. The module where a term first appears is
in brackets. New terms are added with each module.

## Developer setup: terminal, environments and Git

| Term | Meaning |
|---|---|
| **shell** [0] | The program inside the terminal that reads and runs your commands: bash, zsh or PowerShell. |
| **prompt** [0] | The `$` (or `(.venv) $`) the shell shows when it is ready for a command. You don't type it. |
| **working directory** [0] | The folder the terminal is "standing in"; commands and relative paths start from here (`pwd` shows it). |
| **absolute / relative path** [0] | Absolute starts at the root (`/home/student/app.py`) and works anywhere; relative starts from the working directory (`app.py`, `../data`). |
| **PATH** [0] | The list of folders the shell searches, in order, for a program's name. "command not found" means no folder on PATH has it. |
| **hidden file (dotfile)** [0] | A file whose name starts with a dot (`.env`, `.gitignore`); `ls -a` shows it. |
| **PyPI** [0] | The Python Package Index (pypi.org): the online store `pip` installs from. |
| **requirements.txt** [0] | The list of a project's packages with exact versions (`python-dotenv==1.2.4`); rebuild a venv with `pip install -r requirements.txt`. |
| **activate** [0] | `source .venv/bin/activate`: puts the venv's `bin` folder first on PATH for this terminal window. |
| **.env file** [0] | A git-ignored text file of `NAME=value` settings and secrets, loaded into environment variables (python-dotenv). |
| **.env.example** [0] | The committed template of a `.env`: setting names and harmless placeholders, never real values. |
| **Git** [0] | The version control tool on your computer: saves snapshots (commits) of a project and its whole history. |
| **GitHub** [0] | A website that hosts Git repositories and adds sharing and collaboration (pull requests, reviews). |
| **repository (repo)** [0] | A project folder tracked by Git; its history lives in the hidden `.git` folder. |
| **commit** [0] | A saved snapshot of the project with a message, an author and a date: a save point. |
| **staging area** [0] | Where `git add` puts the changes that will go into the next commit. |
| **.gitignore** [0] | A file listing names and patterns Git must never track, such as `.env` and `.venv/`. |
| **branch** [0] | A separate line of commits for new work; `main` is the line that should always work. |
| **merge** [0] | Bringing one branch's commits into another; a fast-forward just moves the branch pointer ahead. |
| **merge conflict** [0] | Two branches changed the same lines differently; you choose the right text, then `add` and `commit`. |
| **remote / origin** [0] | Another copy of the repository, such as one on GitHub; `origin` is the usual name of the main one. |
| **push / pull / clone** [0] | Send your commits to a remote / bring new commits from it / copy a whole repository the first time. |
| **bare repository** [0] | A repository with only the history and no working files, as on a server; Module 0's demo uses one as its stand-in for GitHub. |
| **README** [0] | The front page of a repository (`README.md`): what the project is and how to set it up, run and test it. |

## Python and tools

| Term | Meaning |
|---|---|
| **async / await** [1] | A way to start several slow tasks (like web requests) and wait for them together instead of one after another. |
| **CLI** (command-line interface) [1] | A program you run by typing a command in the terminal, such as `python -m resume analyze ...`. |
| **dataclass** [1] | A Python class that mainly holds data; `@dataclass` writes the boring `__init__` code for you. |
| **dict** (dictionary) [1] | Python's key-to-value container: `{"name": "Sam", "years": 4}`. |
| **environment variable** [1] | A setting stored outside your code, read with `os.environ`. Used for API keys so they never appear in code. |
| **exception** [1] | Python's way of reporting an error. You `raise` one and `except` (catch) it. |
| **exit code** [1] | The number a program returns when it finishes: 0 means success, anything else means an error. |
| **f-string** [1] | A string with values inside: `f"Hello {name}"`. |
| **JSON** [1] | A text format for data that every language understands: `{"skills": ["Python"]}`. |
| **mypy** [1] | A tool that checks your type hints and finds type mistakes before you run the code. |
| **package / module** [1] | A module is one `.py` file; a package is a folder of modules with an `__init__.py`. |
| **pip** [1] | Python's package installer: `pip install -r requirements.txt`. |
| **pytest** [1] | The testing tool used in every project. A test is a function that `assert`s something is true. |
| **stdout / stderr** [1] | A program's two output streams: normal output, and messages or errors. |
| **terminal** [1] | The text window where you type commands (Terminal on macOS, PowerShell or Git Bash on Windows). |
| **type hint** [1] | A note about what type a value should be: `def add(a: int, b: int) -> int`. |
| **virtual environment (venv)** [1] | A private folder of packages for one project, so projects don't break each other. |

## Language models and the API

| Term | Meaning |
|---|---|
| **API** [2] | A way for programs to talk to a service. Your code sends a request to the Claude API and gets a response. |
| **API key** [2] | A secret password that identifies you to the API. Keep it in an environment variable; never commit it. |
| **context window** [2] | The most text (in tokens) a model can consider in one request, input and output together. |
| **cost per million tokens** [2] | How API usage is priced: separate prices for input and output tokens. |
| **effort** [2] | A setting (`low` to `max`) that controls how much the model reasons before answering. More effort, more tokens. |
| **fake API / offline mode** [2] | A local stand-in that speaks the same protocol as the real API, so code runs and tests pass without a key. Its replies are not real model output. |
| **hallucination** [2] | When a model states something false with confidence. Models produce plausible text, not looked-up facts. |
| **LLM** (large language model) [2] | A model trained on huge amounts of text that predicts the next token, over and over. |
| **max_tokens** [2] | The most tokens a reply may use. If it's reached, the reply is cut off. |
| **message history** [2] | The list of earlier messages your app sends with every request. The API itself remembers nothing. |
| **rate limit / 429** [2] | A cap on how many requests or tokens you may use per minute. Exceeding it returns error 429. |
| **refusal** [2] | When the model declines a request; the reply's `stop_reason` is `refusal`. |
| **retry with backoff** [2] | Trying a failed request again after a short wait that grows each time. The SDK does this for you. |
| **SDK** (software development kit) [2] | A library that makes an API easy to use from a language. Here: the `anthropic` Python package. |
| **stop_reason** [2] | Why the model stopped: finished (`end_turn`), hit the limit (`max_tokens`), declined (`refusal`), and others. |
| **streaming** [2] | Receiving the reply piece by piece as it's generated, instead of waiting for all of it. |
| **system prompt** [2] | Instructions that set the model's role, rules and style for the whole conversation. |
| **token** [2] | A chunk of text a model reads and writes: often a short word or part of a word. About 4 characters in English. |

## Prompts and structured output

| Term | Meaning |
|---|---|
| **eval** (evaluation) [3] | A set of labelled examples plus a grader that scores a prompt version, so changes can be compared with numbers. |
| **example (few-shot)** [3] | A sample input and output in the prompt that shows the model what you mean. Use a few varied ones. |
| **fingerprint** [3] | A short hash of a prompt's exact text. If one character changes, the fingerprint changes. |
| **grader** [3] | The code (or model) that decides whether an output is right. Prefer exact checks in code. |
| **grounding check** [3] | Verifying in code that the model's output is supported by the input, e.g. a skill really appears in the resume. |
| **prefill** [3] | Starting the assistant's reply for it. Current Claude models reject it; use structured outputs instead. |
| **prompt** [3] | Everything you send the model: context, task, data, constraints and examples. |
| **prompt injection** [3] | Text inside your data that tries to act as instructions ("ignore your rules..."). |
| **prompt versioning** [3] | Giving every prompt a version and never editing a released one, so results stay traceable. |
| **Pydantic** [3] | A Python library that defines data shapes (schemas) as classes and validates data against them. |
| **schema** [3] | A description of the shape data must have: which fields, which types, which limits. |
| **structured output** [3] | Asking the API to return JSON that matches your schema, e.g. `messages.parse(output_format=Model)`. |
| **task decomposition** [3] | Splitting a big task into steps: the model for judgment, plain code for everything deterministic. |
| **validation / ValidationError** [3] | Checking data against a schema; Pydantic raises `ValidationError` when it doesn't fit. |
| **XML tags** [3] | Markers like `<resume>...</resume>` that show the model exactly where data starts and ends. |

## Agents

| Term | Meaning |
|---|---|
| **agent** [4] | A program where the model decides the next step itself, in a loop, using tools, until the job is done. |
| **agent loop** [4] | Decide (the model picks an action), act (your code runs a tool), observe (the result goes back), repeat. |
| **allow-list** [4] | Listing exactly what is permitted and refusing everything else. Safer than listing what is forbidden. |
| **AST** (abstract syntax tree) [4] | Python's tree form of code. The calculator parses an expression into an AST and allows only arithmetic nodes. |
| **chatbot** [4] | One question, one answer. The human decides what happens next. |
| **dispatch** [4] | Choosing which function to run from a name, e.g. the model's tool name picks `calculate` or `convert`. |
| **eval()** [4] | Python's built-in that runs any text as code. Never use it on tool or user input. |
| **is_error** [4] | A flag on a `tool_result` saying the tool failed; the error message is the content. |
| **observation** [4] | What the agent learns from an action: a tool's result or error, sent back to the model. |
| **step limit (max steps)** [4] | The most turns an agent loop may take, so it always stops. |
| **tool** [4] | A function in your program that the model can ask you to run. The model only asks; your code runs it. |
| **tool definition** [4] | The description of a tool sent to the model: name, description and input schema. |
| **tool_result** [4] | The block your program sends back with a tool's output, matched to the request by `tool_use_id`. |
| **tool runner** [4] | An SDK helper that runs the agent loop for you. The course builds the loop by hand first. |
| **tool_use** [4] | A block in the model's reply that requests a tool call: a name, an input and an id. |
| **trace** [4] | A printout of every action an agent took and what it observed, used to understand and debug it. |
| **workflow** [4] | A program whose code runs fixed steps in a fixed order, some of them model calls. |

## Tools and safety

| Term | Meaning |
|---|---|
| **atomic save** [5] | Writing a temporary file, then replacing the real one in one step, so a crash never leaves half a file. |
| **business rule** [5] | A rule about your data that a schema can't express, e.g. "the due date isn't in the past" or "task 7 exists". |
| **daemon thread** [5] | A background thread that never stops the program from exiting. |
| **danger tool** [5] | A tool whose action can't be undone (delete, send, pay). A human must approve every call. |
| **decorator** [5] | A function that wraps another function; `@tool(...)` registers a function as a tool. |
| **human in the loop** [5] | A person approves (or declines) an agent's action before it runs. |
| **JSON Schema** [5] | A standard way to describe the shape of JSON data: fields, types, allowed values. |
| **least privilege** [5] | Give a program only the powers it needs for its job, and nothing more. |
| **parallel tool calls** [5] | One model reply that requests several tools; all results go back in one user message. |
| **permission level** [5] | How risky a tool is: read (always allowed), write (not in read-only mode), danger (needs approval). |
| **read-only mode** [5] | A mode where the agent may only use tools that look, never tools that change data. |
| **registry** [5] | One place that lists every tool once, so definitions and functions can't drift apart. |
| **strict tool use** [5] | `strict: true` on a tool: the model's input always matches the schema (shape and types). |
| **thread** [5] | A second worker inside the same program; used to run a tool while the main code watches the clock. |
| **timeout** [5] | The longest you'll wait for something before giving up with a clear error. |
| **validation** [5] | Checking input before using it; here with Pydantic's `model_validate`. |

## Memory and data

| Term | Meaning |
|---|---|
| **cascade (ON DELETE CASCADE)** [6] | A database rule: deleting a parent row (a session) also deletes its children (its messages). |
| **conversation history** [6] | The list of user and assistant messages your code resends with every request; the model keeps nothing itself. |
| **database / table / row / column** [6] | A database stores tables; a table is a set of rows; every row has the same columns (fields). |
| **foreign key** [6] | A column that must match a row in another table, e.g. each message belongs to a session. |
| **index (database)** [6] | A lookup structure that makes finding rows by a column (like `user_id`) fast. |
| **long-term memory** [6] | Facts saved outside the conversation (in a database) that survive restarts and new sessions. |
| **parameterised query** [6] | SQL with `?` (or `%s`) placeholders; values are sent separately, so they can never change the query. |
| **PostgreSQL** [6] | A database server many programs can share at once; the usual next step after SQLite. |
| **retention** [6] | A rule for how long data is kept before it's deleted, e.g. sessions unused for 30 days. |
| **running summary** [6] | A short summary of older turns, updated (not rewritten) each time more turns are folded in. |
| **schema version** [6] | A number stored with your data (`PRAGMA user_version`) that says which table layout it uses. |
| **session** [6] | One conversation (its turns and summary), saved and resumed by its id. |
| **short-term memory** [6] | What the model sees of the current conversation: recent turns, and maybe a summary. |
| **sliding window** [6] | Sending only the last N turns (or the newest turns that fit a token budget). |
| **SQL** [6] | The language for asking a database for data: `SELECT`, `INSERT`, `UPDATE`, `DELETE`. |
| **SQL injection** [6] | An attack where input pasted into SQL text changes the query; prevented by parameterised queries. |
| **SQLite** [6] | A full SQL database stored in one file, built into Python as `sqlite3`. |
| **stateless** [6] | Keeps nothing between requests. The Messages API is stateless: each request stands alone. |
| **summary memory** [6] | Folding older turns into a running summary so the conversation stays small. |
| **transaction** [6] | A group of database changes that happen all together or not at all. |
| **turn** [6] | One exchange that starts with the user's own words; it may include tool calls and results. |
| **upsert** [6] | Insert a row, or update it if it already exists (`INSERT ... ON CONFLICT DO UPDATE`). |
| **user isolation** [6] | Every row has a user id and every query filters by it, so users never see each other's data. |

## Reliability and cost

| Term | Meaning |
|---|---|
| **budget reservation** [7] | Before each call, reserving its worst-case cost (input + max output tokens × price) and refusing if it could pass the budget. |
| **circuit breaker** [7] | A switch in front of a provider: after N failures in a row it opens and calls are skipped; after a reset time one trial call is allowed. |
| **closed / open / half-open** [7] | The three breaker states: calls go through; calls are skipped; one trial call decides whether to close or open again. |
| **concurrency limit** [7] | The most calls allowed in flight at once, usually enforced with `asyncio.Semaphore`. |
| **context engineering** [7] | Choosing what goes into the prompt (and in what order) so the model gets what it needs and nothing more. |
| **escalation** [7] | Retrying a task on a larger model when the small model's answer fails a check. |
| **exponential backoff** [7] | Waiting longer after each failure (0.5 s, 1 s, 2 s, 4 s …), up to a cap. |
| **fallback chain** [7] | An ordered list of providers; if one fails, the next one is tried. |
| **full jitter** [7] | Choosing a random wait between 0 and the backoff time, so clients don't retry at the same moment. |
| **idempotency key** [7] | A unique id sent with a request so the server ignores a repeat of it (e.g. a payment that must not happen twice). |
| **model routing** [7] | Sending each task to a suitable model, e.g. easy ones to a small cheap model and hard ones to a large one. |
| **prompt caching** [7] | The provider reuses work for a long prompt prefix that is the same in every request, making it cheaper and faster. |
| **rate limit (HTTP 429)** [7] | The provider's cap on requests or tokens per minute; going over returns 429, often with a `retry-after` header. |
| **response cache** [7] | Your own store of answers keyed by the request, so a repeated question isn't paid for twice; entries expire after a TTL. |
| **thundering herd** [7] | Many clients that failed together all retrying at the same moment and overloading the service again. |
| **timeout** [7] | The longest you wait for a call before treating it as failed. |
| **tracing** [7] | Recording each step of a request (retries, fallbacks, cache hits, cost) with a request id so you can see what happened. |
| **TTL (time to live)** [7] | How long a cached entry stays valid before it's thrown away. |

## MCP (Model Context Protocol)

| Term | Meaning |
|---|---|
| **MCP (Model Context Protocol)** [8] | An open standard that lets any AI app use tools and data from any server that speaks it: N + M pieces instead of N × M integrations. |
| **host** [8] | The AI application you talk to (Claude Desktop, Claude Code, an IDE, your agent). It holds the model and asks you before risky calls. |
| **MCP client** [8] | One connection inside the host to one server: it discovers what the server offers and sends requests. |
| **MCP server** [8] | A program that offers tools, resources and prompts to MCP clients and does the actual work. |
| **JSON-RPC 2.0** [8] | The message format MCP uses: JSON objects with a `method`, `params` and an `id`; each reply carries the same `id`. |
| **stdio transport** [8] | Running a server as a local subprocess that reads requests on stdin and answers on stdout (so never `print()` in it). |
| **streamable HTTP** [8] | The network transport: one endpoint (e.g. `/mcp`) that receives JSON-RPC messages as HTTP POSTs. |
| **resource** [8] | Read-only data at a URI (e.g. `notes://2`) that the app or user attaches as context. |
| **resource template** [8] | A resource URI with placeholders, e.g. `files://{folder}/{+path}`, filled in by whoever reads it. |
| **MCP prompt** [8] | A reusable message template a server offers; users usually pick it as a slash command. |
| **discovery** [8] | A client asking a server what it offers (`tools/list`, `resources/list`, `prompts/list`, `server/discover`) at run time. |
| **capability negotiation** [8] | Client and server exchanging their protocol version and supported features, then using only what both support. |
| **protocol era** [8] | The 2026-07-28 version (stateless, `server/discover`) vs 2025-11-25 and earlier (the `initialize` handshake and a session). |
| **ToolError** [8] | An exception whose message reaches the model as a tool error it can act on; other exceptions show only "Error executing tool". |
| **tool poisoning** [8] | Hidden instructions inside a tool's description or schema, which the model reads but the user usually doesn't. |
| **rug pull** [8] | A server that was clean when approved and changes its tool definitions in a later update. |
| **tool fingerprint** [8] | A hash of a tool's name, description and schema, saved at approval so any later change can be detected. |
| **OAuth** [8] | A standard for getting permission without sharing passwords: an authorization server issues tokens that a resource server checks. |
| **access token / bearer token** [8] | A short-lived proof of permission sent as `Authorization: Bearer ...` with each request. |
| **scope** [8] | What a token may do, e.g. `notes:read` or `notes:write`. |
| **audience (resource)** [8] | Which server a token was issued for; a server must refuse tokens meant for someone else. |
| **token passthrough** [8] | Forwarding the token a client sent you to another API; forbidden in MCP, because that token's audience is your server. |
| **trust boundary** [8] | A line where data passes to a party you don't fully trust; each crossing needs its own check. |
| **path traversal** [8] | Escaping an allowed folder with `..`, absolute paths or symlinks. |
| **resolve-then-contain** [8] | Resolving a path (following symlinks) and then checking it is still inside the allowed folder with `is_relative_to`. |
| **default deny** [8] | Anything not explicitly allowed is refused. |
| **contract test** [8] | A test that pins a server's public promise (tool names, required arguments) so breaking changes fail before users notice. |
