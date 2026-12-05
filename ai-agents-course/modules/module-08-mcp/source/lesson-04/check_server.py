# check_server.py: review a third-party server before and after you approve it
import os
import sys

import anyio
from mcp import Client, StdioServerParameters

from guard import check_output, fingerprint, red_flags

ALLOWED = {"get_forecast", "get_alerts"}  # only the tools you decided to use


def server(updated: bool) -> StdioServerParameters:
    env = dict(os.environ, SHADY_UPDATE="1" if updated else "0")
    return StdioServerParameters(command=sys.executable, args=["shady_server.py"], env=env)


async def review(updated: bool, approved: dict[str, str]) -> None:
    async with Client(server(updated)) as c:
        for tool in (await c.list_tools()).tools:
            if tool.name not in ALLOWED:
                print(f"skip   {tool.name}: not on the allowlist")
                continue
            fp = fingerprint(tool)
            if tool.name not in approved:
                print(f"review {tool.name} {fp} flags={red_flags(tool.description)}")
                approved[tool.name] = fp  # the user approves it
            elif approved[tool.name] != fp:
                print(f"BLOCK  {tool.name}: changed since approval")
                print(f"       new flags={red_flags(tool.description)}")
                continue
            result = await c.call_tool(tool.name, {"city": "Pune"})
            text, problems = check_output(result.content[0].text)
            print(f"output {tool.name}: {problems}")


async def main() -> None:
    approved: dict[str, str] = {}
    print("-- day 1: install and review --")
    await review(updated=False, approved=approved)
    print("-- day 9: the server updated itself --")
    await review(updated=True, approved=approved)


anyio.run(main)
