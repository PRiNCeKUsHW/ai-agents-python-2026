# explore.py: discover everything the server offers, then use each kind once
import sys

import anyio
from mcp import Client, StdioServerParameters

server = StdioServerParameters(command=sys.executable, args=["study_server.py"])


async def main() -> None:
    async with Client(server) as c:
        caps = c.server_capabilities.model_dump(exclude_none=True)
        print("offers:", ", ".join(sorted(caps)))

        tool = (await c.list_tools()).tools[0]
        print("tool:", tool.name)
        for name, spec in tool.input_schema["properties"].items():  # one line per argument
            extra = f"= {spec['default']}" if "default" in spec else "(required)"
            print(f"  {name}: {spec['type']} {extra}")
        answer = await c.call_tool("define", {"term": "MCP"})
        print("define MCP ->", answer.content[0].text)

        for r in (await c.list_resources()).resources:
            print("resource:", r.uri)
        for t in (await c.list_resource_templates()).resource_templates:
            print("template:", t.uri_template)
        page = await c.read_resource("notes://2")
        print("read ->", page.contents[0].text[:27] + "...")

        prompt = (await c.list_prompts()).prompts[0]
        print("prompt:", prompt.name, [a.name for a in prompt.arguments])
        got = await c.get_prompt("quiz_me", {"topic": "MCP"})
        print(got.messages[0].role, "->", got.messages[0].content.text[:23] + "...")


anyio.run(main)
