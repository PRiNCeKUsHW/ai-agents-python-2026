# http_demo.py: start the remote server, then knock on its door with different tokens
import re
import subprocess
import sys
import time

import anyio
import httpx2
from mcp import Client
from mcp.client.streamable_http import streamable_http_client

URL = "http://127.0.0.1:8765/mcp"


async def no_token() -> None:
    async with httpx2.AsyncClient() as http:
        r = await http.post(URL, json={})
        hint = re.search(r'resource_metadata="([^"]+)"', r.headers["www-authenticate"])
        print("no token     ->", r.status_code, "look at", hint.group(1) if hint else "?")
        meta = (await http.get("http://127.0.0.1:8765/.well-known/oauth-protected-resource/mcp")).json()
        print("metadata     ->", meta["authorization_servers"], meta["scopes_supported"])


async def with_token(token: str) -> None:
    headers = {"Authorization": f"Bearer {token}"}
    timeout = httpx2.Timeout(30.0, read=300.0)
    try:
        async with httpx2.AsyncClient(headers=headers, timeout=timeout) as http:
            async with Client(streamable_http_client(URL, http_client=http)) as c:
                who = (await c.call_tool("whoami", {})).content[0].text
                add = await c.call_tool("add_note", {"text": "ship it"})
                result = add.content[0].text.replace("Error executing tool add_note: ", "")
                print(f"{token:12} -> {who}")
                print(f"{'':12}    add_note: {'REFUSED ' if add.is_error else ''}{result}")
    except Exception:  # the server answered 401 before any MCP message was handled
        async with httpx2.AsyncClient(headers=headers) as http:
            r = await http.post(URL, json={})
        print(f"{token:12} -> {r.status_code} rejected")


async def main() -> None:
    await no_token()
    for token in ["demo-reader", "demo-writer", "demo-other", "made-up"]:
        await with_token(token)


server = subprocess.Popen([sys.executable, "notes_http_server.py"],
                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    for _ in range(50):  # wait until the port answers
        try:
            httpx2.get("http://127.0.0.1:8765/.well-known/oauth-protected-resource/mcp")
            break
        except httpx2.TransportError:
            time.sleep(0.2)
    anyio.run(main)
finally:
    server.terminate()
    server.wait()
