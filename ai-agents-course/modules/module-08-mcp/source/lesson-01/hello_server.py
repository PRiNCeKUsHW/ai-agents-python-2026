# hello_server.py: the smallest useful MCP server (one tool)
from mcp.server import MCPServer

mcp = MCPServer("hello", instructions="Says hello.", log_level="WARNING")


@mcp.tool()
def greet(name: str) -> str:
    """Greet someone by name."""
    return f"Hello, {name}, from an MCP server!"


if __name__ == "__main__":
    mcp.run()  # stdio: read requests on stdin, answer on stdout
