# peek_wire.py: same client, but through the spy, then show the JSON-RPC messages
import json
import sys

import anyio
from mcp import Client, StdioServerParameters

spy = StdioServerParameters(command=sys.executable, args=["wire_spy.py", "hello_server.py"])


async def main() -> None:
    async with Client(spy) as client:
        await client.list_tools()
        await client.call_tool("greet", {"name": "Riya"})


anyio.run(main)
for line in open("wire.log", encoding="utf-8"):
    arrow, raw = line.split(" ", 1)
    msg = json.loads(raw)
    what = msg.get("method") or ("result" if "result" in msg else "error")
    print(arrow, "id", msg.get("id"), what)

# the tool call itself, without the _meta bookkeeping
for line in open("wire.log", encoding="utf-8"):
    msg = json.loads(line.split(" ", 1)[1])
    if msg.get("method") == "tools/call":
        print("call:", msg["params"]["name"], msg["params"]["arguments"])
    elif msg.get("id") == 3:
        print("reply:", msg["result"]["structuredContent"]["result"])
