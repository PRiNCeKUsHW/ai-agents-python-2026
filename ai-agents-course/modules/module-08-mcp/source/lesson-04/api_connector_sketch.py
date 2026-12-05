# api_connector_sketch.py: a SKETCH, not run in this lesson (it needs an API key and a public server).
# The Claude API can call a REMOTE MCP server for you: no client code, the API connects to it.
import anthropic

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from the environment
reply = client.beta.messages.create(
    model="claude-opus-5-5",
    max_tokens=1024,
    betas=["mcp-client-2025-11-20"],
    mcp_servers=[{
        "type": "url",
        "url": "https://notes.example.com/mcp",          # must be reachable from the internet
        "name": "notes",
        "authorization_token": "YOUR_OAUTH_TOKEN",       # placeholder, never commit real tokens
    }],
    tools=[{"type": "mcp_toolset", "mcp_server_name": "notes"}],
    messages=[{"role": "user", "content": "What do my notes say about refunds?"}],
)
print(reply.content)
