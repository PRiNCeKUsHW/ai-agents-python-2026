"""Command line: `serve` runs the MCP server over stdio (what a host like Claude launches);
`demo` plays the host's part, launching the server as a subprocess and making real calls."""

from __future__ import annotations

import argparse
import logging
import shutil
import sys
import tempfile
from pathlib import Path
from typing import Any

import anyio
from mcp import Client, StdioServerParameters

from .policy import make_policy
from .server import build_server

PROJECT = Path(__file__).resolve().parent.parent
SAMPLE = PROJECT / "sample"


def serve(args: argparse.Namespace) -> int:
    handler: logging.Handler = (
        logging.FileHandler(args.audit, encoding="utf-8") if args.audit else logging.StreamHandler(sys.stderr)
    )
    handler.setFormatter(logging.Formatter("%(message)s"))
    audit = logging.getLogger("restricted_files.audit")
    audit.addHandler(handler)
    audit.setLevel(logging.INFO)
    audit.propagate = False
    try:
        policy = make_policy(args.read, args.write)
    except (ValueError, OSError) as err:
        print(f"error: {err}", file=sys.stderr)
        return 2
    build_server(policy).run()  # stdio: blocks, reads requests on stdin, answers on stdout
    return 0


def make_sandbox(base: Path) -> tuple[Path, Path]:
    """A copy of sample/ plus two traps a real folder might contain: a secret and a symlink out."""
    docs, notes = base / "docs", base / "notes"
    shutil.copytree(SAMPLE / "docs", docs)
    notes.mkdir()
    (docs / ".env").write_text("DEMO_TOKEN=fake-not-a-real-secret\n", encoding="utf-8")
    (base / "outside.txt").write_text("private: this file is outside every allowed folder\n", encoding="utf-8")
    (docs / "shortcut.txt").symlink_to(base / "outside.txt")
    return docs, notes


def text_of(result: Any) -> str:
    return " ".join(getattr(block, "text", "") for block in result.content)


async def run_demo() -> None:
    with tempfile.TemporaryDirectory(prefix="files-demo-") as tmp:
        docs, notes = make_sandbox(Path(tmp))
        audit = Path(tmp) / "audit.log"
        params = StdioServerParameters(
            command=sys.executable,
            args=["-m", "restricted_files", "serve", "--read", f"docs={docs}",
                  "--write", f"notes={notes}", "--audit", str(audit)],
            cwd=str(PROJECT),
        )
        async with Client(params) as client:
            info = client.server_info.name if client.server_info else "?"
            print(f"connected to {info} over stdio ({client.protocol_version})")
            tools = await client.list_tools()
            print("tools:", ", ".join(t.name for t in tools.tools))

            folders = await client.call_tool("list_folders", {})
            rows = (folders.structured_content or {}).get("result", [])
            print("folders:", ", ".join(f"{f['name']} ({'writable' if f['writable'] else 'read-only'})" for f in rows))
            listing = await client.call_tool("list_files", {"folder": "docs"})
            names = [e["name"] for e in (listing.structured_content or {}).get("result", [])]
            print("docs:", ", ".join(names))

            found = await client.call_tool("search_files", {"folder": "docs", "text": "refund"})
            for hit in (found.structured_content or {}).get("result", []):
                print(f"  found {hit['path']}:{hit['line']}")

            page = await client.call_tool("read_file", {"folder": "docs", "path": "faq.md"})
            data = page.structured_content or {}
            print(f"read faq.md: {data.get('size')} bytes, first line {data.get('text', '').splitlines()[0]!r}")

            print("-- attempts the policy must refuse --")
            attempts: list[tuple[str, dict[str, object]]] = [
                ("read_file", {"folder": "docs", "path": "../outside.txt"}),
                ("read_file", {"folder": "docs", "path": "/etc/passwd"}),
                ("read_file", {"folder": "docs", "path": ".env"}),
                ("read_file", {"folder": "docs", "path": "shortcut.txt"}),
                ("read_file", {"folder": "home", "path": "notes.txt"}),
                ("write_note", {"folder": "docs", "name": "x.md", "text": "hi"}),
            ]
            for tool, arguments in attempts:
                result = await client.call_tool(tool, arguments)
                where = arguments.get("path") or arguments.get("name")
                status = "REFUSED" if result.is_error else "ALLOWED?!"
                print(f"{status} {tool} {arguments['folder']}:{where}")
                print(f"   {text_of(result).replace('Error executing tool ' + tool + ': ', '')}")

            print("-- writing a note --")
            note = {"folder": "notes", "name": "summary.md", "text": "Refunds take 5 days."}
            print(text_of(await client.call_tool("write_note", note)))
            again = await client.call_tool("write_note", note)
            print("again:", text_of(again).replace("Error executing tool write_note: ", ""))

        print("-- audit log --")
        for line in audit.read_text(encoding="utf-8").splitlines():
            print(line)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="restricted_files", description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    s = sub.add_parser("serve", help="run the MCP server over stdio")
    s.add_argument("--read", action="append", default=[], metavar="NAME=PATH", help="a read-only folder")
    s.add_argument("--write", action="append", default=[], metavar="NAME=PATH", help="a folder notes may be written to")
    s.add_argument("--audit", metavar="FILE", help="write the audit log here instead of stderr")
    sub.add_parser("demo", help="launch the server like a host would and make real calls")
    args = parser.parse_args(argv)
    if args.command == "serve":
        return serve(args)
    anyio.run(run_demo)
    return 0
