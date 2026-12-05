# try_notes.py: use the server in memory, exactly as a client would
import anyio
from mcp import Client

from notes_server import mcp


async def main() -> None:
    async with Client(mcp) as c:
        crash = await c.call_tool("average_length", {})
        print("crash  ->", crash.content[0].text)

        saved = await c.call_tool("add_note", {"title": "MCP", "body": "Hosts run clients.", "tags": ["MCP"]})
        print("saved  ->", saved.structured_content)
        await c.call_tool("add_note", {"title": "JSON-RPC", "body": "Requests have ids."})
        found = await c.call_tool("find_notes", {"tag": "mcp"})
        print("found  ->", [n["title"] for n in found.structured_content["result"]])

        missing = await c.call_tool("read_note", {"note_id": 7})
        print("error  ->", missing.content[0].text)
        bad = await c.call_tool("add_note", {"title": "", "body": "x"})
        print("bad    ->", bad.content[0].text.splitlines()[2].split(" [")[0].strip())


anyio.run(main)
