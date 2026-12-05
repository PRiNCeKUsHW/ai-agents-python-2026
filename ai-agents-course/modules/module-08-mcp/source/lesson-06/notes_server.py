# notes_server.py: a small notes server, built step by step in lesson 3
from typing import Annotated

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from pydantic import BaseModel, Field

mcp = MCPServer("notes", instructions="Keeps short study notes.", log_level="CRITICAL")


class Note(BaseModel):
    id: int
    title: str
    tags: list[str]


NOTES: dict[int, Note] = {}
BODIES: dict[int, str] = {}


@mcp.tool()
def add_note(
    title: Annotated[str, Field(min_length=1, max_length=80, description="A short title")],
    body: str,
    tags: list[str] = [],
) -> Note:
    """Save a note. Returns the saved note with its id."""
    note = Note(id=len(NOTES) + 1, title=title, tags=[t.lower() for t in tags])
    NOTES[note.id], BODIES[note.id] = note, body
    return note


@mcp.tool()
def find_notes(tag: str | None = None) -> list[Note]:
    """List notes, optionally only those with a tag."""
    return [n for n in NOTES.values() if tag is None or tag.lower() in n.tags]


@mcp.tool()
def read_note(note_id: int) -> str:
    """Read the full text of one note."""
    if note_id not in BODIES:
        raise ToolError(f"no note {note_id}; call find_notes for ids")
    return BODIES[note_id]


@mcp.tool()
def average_length() -> float:
    """Average note length in characters (has a bug on purpose)."""
    return sum(len(b) for b in BODIES.values()) / len(BODIES)  # crashes when there are no notes


@mcp.resource("notes://{note_id}")
def note_resource(note_id: int) -> str:
    """One note, for the app to attach as context."""
    return BODIES.get(note_id, "")


@mcp.prompt()
def revise(tag: str) -> str:
    """Ask the model to quiz you on your notes with a tag."""
    return f"Use find_notes with tag {tag!r}, read each note, then quiz me on them."


if __name__ == "__main__":
    mcp.run()
