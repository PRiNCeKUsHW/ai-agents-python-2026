from __future__ import annotations

from collections.abc import AsyncIterator
from pathlib import Path

import pytest
from mcp import Client

from restricted_files import Policy, build_server, make_policy


@pytest.fixture
def anyio_backend() -> str:
    return "asyncio"


@pytest.fixture
def folders(tmp_path: Path) -> tuple[Path, Path]:
    """docs (read-only) with a nested file, a secret and a symlink pointing outside; notes (writable)."""
    docs, notes = tmp_path / "docs", tmp_path / "notes"
    (docs / "team").mkdir(parents=True)
    notes.mkdir()
    (docs / "guide.md").write_text("# Guide\nRefunds take 5 days.\n", encoding="utf-8")
    (docs / "team" / "roster.md").write_text("Riya: refunds\n", encoding="utf-8")
    (docs / ".env").write_text("DEMO_TOKEN=refund-fake\n", encoding="utf-8")
    (tmp_path / "outside.txt").write_text("private\n", encoding="utf-8")
    (docs / "shortcut.txt").symlink_to(tmp_path / "outside.txt")
    (docs / "image.bin").write_bytes(b"\xff\xfe\x00\x01")
    return docs, notes


@pytest.fixture
def policy(folders: tuple[Path, Path]) -> Policy:
    docs, notes = folders
    return make_policy([f"docs={docs}"], [f"notes={notes}"])


@pytest.fixture(params=["auto", "legacy"])
async def client(request: pytest.FixtureRequest, policy: Policy) -> AsyncIterator[Client]:
    """Every server test runs twice: modern (2026-07-28) and legacy (initialize handshake)."""
    server = build_server(policy)
    if request.param == "legacy":
        async with Client(server, mode="legacy") as c:
            yield c
    else:
        async with Client(server, raise_exceptions=True) as c:
            yield c
