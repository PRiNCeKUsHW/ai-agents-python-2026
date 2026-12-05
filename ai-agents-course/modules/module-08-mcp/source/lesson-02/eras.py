# eras.py: one server, two ways to connect: the 2026 discover call, or the older handshake
import anyio
from mcp import Client

from study_server import mcp


async def main() -> None:
    async with Client(mcp) as modern:  # in memory: no subprocess, no network
        print("auto  ->", modern.protocol_version)
    async with Client(mcp, mode="legacy") as legacy:
        print("legacy ->", legacy.protocol_version)


anyio.run(main)
