"""The MCP server: five tools, one resource template, one resource and one prompt.

Every tool goes through paths.safe_path() before touching the disk. A refusal becomes a
ToolError, so the model reads why and can try something allowed. Every call is written to the
audit log (stderr), allowed or refused.
"""

from __future__ import annotations

import logging
import os
from typing import Annotated, Literal

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from pydantic import BaseModel, Field

from .paths import Refused, folder_for, safe_path, shown
from .policy import Policy

audit = logging.getLogger("restricted_files.audit")

INSTRUCTIONS = (
    "Read-only access to a few named folders, plus writing notes to writable folders. "
    "Call list_folders first. Paths are always relative to a folder."
)


class FolderInfo(BaseModel):
    name: str
    writable: bool


class Entry(BaseModel):
    name: str
    kind: Literal["file", "folder"]
    size: int


class FileText(BaseModel):
    path: str
    text: str
    size: int
    truncated: bool


class Match(BaseModel):
    path: str
    line: int
    text: str


FolderArg = Annotated[str, Field(description="Folder name from list_folders, e.g. 'docs'")]
PathArg = Annotated[str, Field(description="Path inside the folder, e.g. 'guide.md' or 'team/roster.md'")]


def build_server(policy: Policy) -> MCPServer:
    mcp = MCPServer("restricted-files", instructions=INSTRUCTIONS, log_level="WARNING")

    def allow(tool: str, detail: str) -> None:
        audit.info("ALLOW  %s %s", tool, detail)

    def refuse(tool: str, detail: str, err: Refused) -> ToolError:
        audit.warning("REFUSE %s %s -> %s", tool, detail, err)
        return ToolError(f"refused: {err}")

    def read_text(folder: str, path: str, tool: str) -> FileText:
        try:
            target = safe_path(policy, folder, path)
            if not target.is_file():
                raise Refused(f"{path!r} is not a file")
            size = target.stat().st_size
            with target.open("rb") as f:
                raw = f.read(policy.max_read_bytes)
            try:
                text = raw.decode("utf-8")
            except UnicodeDecodeError:
                raise Refused(f"{path!r} is not a UTF-8 text file") from None
        except Refused as err:
            raise refuse(tool, f"{folder}:{path}", err) from None
        allow(tool, f"{folder}:{path} ({size} bytes)")
        rel = shown(policy.folders[folder], target)
        return FileText(path=rel, text=text, size=size, truncated=size > policy.max_read_bytes)

    @mcp.tool()
    def list_folders() -> list[FolderInfo]:
        """List the folders this assistant may use. Call this first."""
        allow("list_folders", "")
        return [FolderInfo(name=f.name, writable=f.writable) for f in policy.folders.values()]

    @mcp.tool()
    def list_files(folder: FolderArg, path: PathArg = ".") -> list[Entry]:
        """List the files and subfolders in a folder (protected names are hidden)."""
        try:
            target = safe_path(policy, folder, path)
            if not target.is_dir():
                raise Refused(f"{path!r} is not a folder")
        except Refused as err:
            raise refuse("list_files", f"{folder}:{path}", err) from None
        entries = []
        for child in sorted(target.iterdir()):
            if policy.is_denied(child.name) or child.is_symlink():
                continue
            kind: Literal["file", "folder"] = "folder" if child.is_dir() else "file"
            entries.append(Entry(name=child.name, kind=kind, size=child.stat().st_size if kind == "file" else 0))
        allow("list_files", f"{folder}:{path} ({len(entries)} entries)")
        return entries[: policy.max_results]

    @mcp.tool()
    def read_file(folder: FolderArg, path: PathArg) -> FileText:
        """Read a UTF-8 text file. Long files are cut at the size limit (truncated=true)."""
        return read_text(folder, path, "read_file")

    @mcp.tool()
    def search_files(
        folder: FolderArg,
        text: Annotated[str, Field(min_length=2, description="Text to find (case-insensitive)")],
        max_results: Annotated[int, Field(ge=1, le=50)] = 20,
    ) -> list[Match]:
        """Find lines containing some text, in every text file of a folder."""
        try:
            root = folder_for(policy, folder)
        except Refused as err:
            raise refuse("search_files", folder, err) from None
        needle, hits = text.lower(), []
        for dirpath, dirnames, filenames in os.walk(root.path):  # never follows symlinked folders
            dirnames[:] = sorted(d for d in dirnames if not policy.is_denied(d))
            for name in sorted(filenames):
                file = root.path / os.path.relpath(os.path.join(dirpath, name), root.path)
                if policy.is_denied(name) or file.is_symlink() or file.stat().st_size > policy.max_read_bytes:
                    continue
                try:
                    lines = file.read_text(encoding="utf-8").splitlines()
                except UnicodeDecodeError:
                    continue
                for number, line in enumerate(lines, 1):
                    if needle in line.lower():
                        hits.append(Match(path=shown(root, file), line=number, text=line.strip()[:120]))
                        if len(hits) >= max_results:
                            allow("search_files", f"{folder} {text!r} ({len(hits)} hits, limit)")
                            return hits
        allow("search_files", f"{folder} {text!r} ({len(hits)} hits)")
        return hits

    @mcp.tool()
    def write_note(
        folder: FolderArg,
        name: Annotated[str, Field(description="File name like 'summary.md' (.md or .txt, no folders)")],
        text: str,
        overwrite: bool = False,
    ) -> str:
        """Save a text note in a writable folder. Never overwrites unless overwrite=true."""
        try:
            if "/" in name or "\\" in name:
                raise Refused("give a file name only, not a path")
            if not name.endswith(policy.note_suffixes):
                raise Refused(f"notes must end in {' or '.join(policy.note_suffixes)}")
            data = text.encode("utf-8")
            if len(data) > policy.max_write_bytes:
                raise Refused(f"note is {len(data)} bytes; the limit is {policy.max_write_bytes}")
            target = safe_path(policy, folder, name, write=True)
            if target.exists() and not overwrite:
                raise Refused(f"{name!r} exists; set overwrite=true to replace it")
        except Refused as err:
            raise refuse("write_note", f"{folder}:{name}", err) from None
        target.write_bytes(data)
        allow("write_note", f"{folder}:{name} ({len(data)} bytes)")
        return f"saved {folder}:{name} ({len(data)} bytes)"

    @mcp.resource("files://{folder}/{+path}")
    def file_resource(folder: str, path: str) -> str:
        """A text file from an allowed folder, for the app to attach as context."""
        try:
            return read_text(folder, path, "resource").text
        except ToolError as err:
            raise ValueError(str(err)) from None

    @mcp.resource("policy://rules")
    def rules() -> str:
        """The access rules this server enforces, in plain words."""
        lines = [f"- {f.name}: {'read and write notes' if f.writable else 'read only'}" for f in policy.folders.values()]
        lines.append(f"- protected names: {', '.join(policy.denied)}")
        lines.append(f"- reads stop at {policy.max_read_bytes} bytes; notes up to {policy.max_write_bytes} bytes")
        return "Folders:\n" + "\n".join(lines)

    @mcp.prompt()
    def summarize_file(folder: str, path: str) -> str:
        """Ask the model to read one file and summarise it in five bullet points."""
        return (
            f"Use the read_file tool to read {path!r} from the {folder!r} folder. "
            "Summarise it in five short bullet points. If the read is refused, say so and stop."
        )

    return mcp
