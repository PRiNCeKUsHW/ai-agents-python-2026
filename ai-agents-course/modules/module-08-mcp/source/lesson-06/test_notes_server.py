# test_notes_server.py: test an MCP server in memory - no subprocess, no network, no model
import pytest
from mcp import Client

from notes_server import mcp

pytestmark = pytest.mark.anyio


@pytest.fixture
def anyio_backend() -> str:
    return "asyncio"


@pytest.fixture(params=["auto", "legacy"])  # every test runs on both protocol eras
async def client(request):
    async with Client(mcp, mode=request.param) as c:
        yield c


async def test_contract(client):
    """Names and required arguments are a promise to every client. Breaking them breaks users."""
    tools = {t.name: t for t in (await client.list_tools()).tools}
    assert sorted(tools) == ["add_note", "average_length", "find_notes", "read_note"]
    assert tools["add_note"].input_schema["required"] == ["title", "body"]


async def test_add_then_find(client):
    saved = await client.call_tool("add_note", {"title": "MCP", "body": "USB-C for AI", "tags": ["mcp"]})
    assert saved.structured_content["title"] == "MCP"
    found = await client.call_tool("find_notes", {"tag": "mcp"})
    assert "MCP" in str(found.structured_content)


async def test_errors_help_the_model(client):
    result = await client.call_tool("read_note", {"note_id": 99})
    assert result.is_error and "call find_notes" in result.content[0].text


async def test_bad_input_is_rejected(client):
    result = await client.call_tool("add_note", {"title": "", "body": "x"})
    assert result.is_error


async def test_both_eras_connect():
    async with Client(mcp) as modern, Client(mcp, mode="legacy") as legacy:
        assert modern.protocol_version == "2026-07-28"  # server/discover, stateless
        assert legacy.protocol_version == "2025-11-25"  # initialize handshake
