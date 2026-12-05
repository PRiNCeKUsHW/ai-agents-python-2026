# notes_http_server.py: a remote MCP server over Streamable HTTP that checks OAuth bearer tokens.
# The tokens below are MADE UP for the lesson. A real server asks your authorization server instead.
from pydantic import AnyHttpUrl

from mcp.server import MCPServer
from mcp.server.auth.middleware.auth_context import get_access_token
from mcp.server.auth.provider import AccessToken, TokenVerifier
from mcp.server.auth.settings import AuthSettings
from mcp.server.mcpserver.exceptions import ToolError

PORT = 8765
RESOURCE = f"http://127.0.0.1:{PORT}/mcp"  # this server's own address: tokens must name it

FAKE_TOKENS = {
    "demo-reader": AccessToken(token="demo-reader", client_id="riya-laptop",
                               scopes=["notes:read"], resource=RESOURCE),
    "demo-writer": AccessToken(token="demo-writer", client_id="build-bot",
                               scopes=["notes:read", "notes:write"], resource=RESOURCE),
    "demo-other": AccessToken(token="demo-other", client_id="riya-laptop",
                              scopes=["notes:read"], resource="http://127.0.0.1:9999/mcp"),
}


class FakeVerifier(TokenVerifier):
    async def verify_token(self, token: str) -> AccessToken | None:
        return FAKE_TOKENS.get(token)  # real life: introspect or check a signed JWT


mcp = MCPServer(
    "notes-remote",
    log_level="WARNING",
    token_verifier=FakeVerifier(),
    auth=AuthSettings(
        issuer_url=AnyHttpUrl("https://auth.example.com"),  # who hands out tokens
        resource_server_url=AnyHttpUrl(RESOURCE),           # who we are
        required_scopes=["notes:read"],                     # the minimum to connect at all
        validate_token_resource=True,                       # refuse tokens minted for other servers
    ),
)
NOTES = ["Refunds take 5 days"]


@mcp.tool()
def whoami() -> str:
    """Who is calling, and with which scopes."""
    token = get_access_token()
    return "nobody" if token is None else f"{token.client_id} {token.scopes}"


@mcp.tool()
def add_note(text: str) -> str:
    """Save a note. Needs the notes:write scope."""
    token = get_access_token()
    if token is None or "notes:write" not in token.scopes:
        raise ToolError("needs scope notes:write")
    NOTES.append(text)
    return f"saved, {len(NOTES)} notes"


if __name__ == "__main__":
    mcp.run(transport="streamable-http", port=PORT)
