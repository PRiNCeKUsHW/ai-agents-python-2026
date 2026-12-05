# study_server.py: one server offering all three things: a tool, resources and a prompt
from mcp.server import MCPServer

mcp = MCPServer("study-helper", log_level="WARNING")

GLOSSARY = {"mcp": "Model Context Protocol", "rpc": "remote procedure call"}


@mcp.tool()
def define(term: str, short: bool = True) -> str:
    """Look up a term in the course glossary."""
    meaning = GLOSSARY.get(term.lower(), "not in the glossary")
    return meaning if short else f"{term}: {meaning} (from the course glossary)"


@mcp.resource("syllabus://module-8")
def syllabus() -> str:
    """This module's lesson list."""
    return "1 What MCP is\n2 Tools, resources, prompts\n3 Build a server"


@mcp.resource("notes://{lesson}")
def lesson_notes(lesson: str) -> str:
    """Your notes for one lesson."""
    return f"Notes for lesson {lesson}: hosts run clients; clients talk to servers."


@mcp.prompt()
def quiz_me(topic: str) -> str:
    """Ask the model for three quiz questions on a topic."""
    return f"Ask me three short quiz questions about {topic}, one at a time."


if __name__ == "__main__":
    mcp.run()
