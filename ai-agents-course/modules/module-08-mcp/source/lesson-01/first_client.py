# first_client.py: play the host's part. Launch the server, discover it, call a tool.
import sys

import anyio
from mcp import Client, StdioServerParameters

server = StdioServerParameters(command=sys.executable, args=["hello_server.py"])


async def main() -> None:
    async with Client(server) as client:  # starts the server as a subprocess
        print("server:", client.server_info.name)
        print("protocol:", client.protocol_version)
        tools = await client.list_tools()
        for tool in tools.tools:
            print("tool:", tool.name, "-", tool.description)
        result = await client.call_tool("greet", {"name": "Riya"})
        print("answer:", result.content[0].text)


anyio.run(main)
