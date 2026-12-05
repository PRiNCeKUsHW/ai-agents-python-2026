from __future__ import annotations

import logging
from pathlib import Path
from typing import Any

import pytest
from mcp import Client

from restricted_files import Policy, build_server

pytestmark = pytest.mark.anyio


def text(result: Any) -> str:
    return " ".join(getattr(block, "text", "") for block in result.content)


async def test_the_server_offers_five_tools_with_stable_schemas(client: Client) -> None:
    tools = {t.name: t for t in (await client.list_tools()).tools}
    assert sorted(tools) == ["list_files", "list_folders", "read_file", "search_files", "write_note"]
    # A contract test: clients and models rely on these names. Renaming or making an optional
    # argument required is a breaking change, and this test fails before users notice.
    required = {name: sorted(t.input_schema.get("required", [])) for name, t in tools.items()}
    assert required == {
        "list_files": ["folder"],
        "list_folders": [],
        "read_file": ["folder", "path"],
        "search_files": ["folder", "text"],
        "write_note": ["folder", "name", "text"],
    }
    assert tools["read_file"].description and "text file" in tools["read_file"].description


async def test_list_folders_and_files(client: Client) -> None:
    folders = await client.call_tool("list_folders", {})
    assert folders.structured_content == {
        "result": [{"name": "docs", "writable": False}, {"name": "notes", "writable": True}]
    }
    listing = await client.call_tool("list_files", {"folder": "docs"})
    names = [e["name"] for e in (listing.structured_content or {})["result"]]
    assert names == ["guide.md", "image.bin", "team"]  # .env and the symlink are hidden


async def test_read_file_returns_text_and_size(client: Client) -> None:
    result = await client.call_tool("read_file", {"folder": "docs", "path": "team/roster.md"})
    assert not result.is_error
    assert result.structured_content == {
        "path": "team/roster.md", "text": "Riya: refunds\n", "size": 14, "truncated": False
    }


@pytest.mark.parametrize(
    ("arguments", "message"),
    [
        ({"folder": "docs", "path": "../outside.txt"}, "'..' is not allowed"),
        ({"folder": "docs", "path": "/etc/passwd"}, "absolute paths"),
        ({"folder": "docs", "path": ".env"}, "protected name"),
        ({"folder": "docs", "path": "shortcut.txt"}, "outside the allowed folder"),
        ({"folder": "docs", "path": "image.bin"}, "not a UTF-8 text file"),
        ({"folder": "docs", "path": "team"}, "not a file"),
        ({"folder": "secrets", "path": "a.txt"}, "unknown folder"),
    ],
)
async def test_refusals_reach_the_model_as_tool_errors(
    client: Client, arguments: dict[str, str], message: str
) -> None:
    result = await client.call_tool("read_file", arguments)
    assert result.is_error
    assert "refused:" in text(result) and message in text(result)


async def test_long_files_are_cut_at_the_limit(client: Client, folders: tuple[Path, Path]) -> None:
    docs, _ = folders
    (docs / "big.txt").write_text("x" * 50_000, encoding="utf-8")
    data = (await client.call_tool("read_file", {"folder": "docs", "path": "big.txt"})).structured_content or {}
    assert data["size"] == 50_000 and data["truncated"] is True and len(data["text"]) == 20_000


async def test_search_never_reads_secrets_or_follows_links(client: Client) -> None:
    result = await client.call_tool("search_files", {"folder": "docs", "text": "refund"})
    hits = (result.structured_content or {})["result"]
    assert [(h["path"], h["line"]) for h in hits] == [("guide.md", 2), ("team/roster.md", 1)]
    capped = await client.call_tool("search_files", {"folder": "docs", "text": "refund", "max_results": 1})
    assert len((capped.structured_content or {})["result"]) == 1


async def test_search_arguments_are_validated(client: Client) -> None:
    result = await client.call_tool("search_files", {"folder": "docs", "text": "r"})
    assert result.is_error and "at least 2 characters" in text(result)


async def test_write_note_rules(client: Client, folders: tuple[Path, Path]) -> None:
    _, notes = folders
    ok = await client.call_tool("write_note", {"folder": "notes", "name": "a.md", "text": "hello"})
    assert text(ok) == "saved notes:a.md (5 bytes)"
    assert (notes / "a.md").read_text(encoding="utf-8") == "hello"
    refusals = [
        ({"folder": "notes", "name": "a.md", "text": "again"}, "exists"),
        ({"folder": "docs", "name": "b.md", "text": "x"}, "read-only"),
        ({"folder": "notes", "name": "run.sh", "text": "x"}, "must end in .md or .txt"),
        ({"folder": "notes", "name": "../b.md", "text": "x"}, "file name only"),
        ({"folder": "notes", "name": ".env.md", "text": "x"}, "protected"),
        ({"folder": "notes", "name": "big.md", "text": "x" * 10_001}, "limit is 10000"),
    ]
    for arguments, message in refusals:
        result = await client.call_tool("write_note", arguments)
        assert result.is_error and message in text(result), arguments
    replaced = await client.call_tool(
        "write_note", {"folder": "notes", "name": "a.md", "text": "new", "overwrite": True}
    )
    assert not replaced.is_error and (notes / "a.md").read_text(encoding="utf-8") == "new"


async def test_resources_and_prompt(client: Client) -> None:
    templates = (await client.list_resource_templates()).resource_templates
    assert [t.uri_template for t in templates] == ["files://{folder}/{+path}"]
    page = await client.read_resource("files://docs/team/roster.md")
    assert getattr(page.contents[0], "text", "") == "Riya: refunds\n"
    rules = await client.read_resource("policy://rules")
    assert "docs: read only" in getattr(rules.contents[0], "text", "")
    prompt = await client.get_prompt("summarize_file", {"folder": "docs", "path": "guide.md"})
    assert "read_file" in getattr(prompt.messages[0].content, "text", "")


async def test_resource_reads_go_through_the_same_checks(client: Client) -> None:
    for uri in ["files://docs/.env", "files://docs/shortcut.txt", "files://docs/../outside.txt"]:
        with pytest.raises(Exception):  # noqa: B017 - any error is fine; no content may come back
            await client.read_resource(uri)


async def test_every_call_is_audited(client: Client, caplog: pytest.LogCaptureFixture) -> None:
    with caplog.at_level(logging.INFO, logger="restricted_files.audit"):
        await client.call_tool("read_file", {"folder": "docs", "path": "guide.md"})
        await client.call_tool("read_file", {"folder": "docs", "path": ".env"})
    lines = [r.getMessage() for r in caplog.records if r.name == "restricted_files.audit"]
    assert lines == [
        "ALLOW  read_file docs:guide.md (29 bytes)",
        "REFUSE read_file docs:.env -> '.env' is a protected name",
    ]



async def test_one_server_serves_both_protocol_eras(policy: Policy) -> None:
    server = build_server(policy)
    async with Client(server) as modern, Client(server, mode="legacy") as legacy:
        assert modern.protocol_version == "2026-07-28"  # server/discover, no handshake
        assert legacy.protocol_version == "2025-11-25"  # the initialize handshake
        for c in (modern, legacy):
            result = await c.call_tool("read_file", {"folder": "docs", "path": "guide.md"})
            assert not result.is_error
