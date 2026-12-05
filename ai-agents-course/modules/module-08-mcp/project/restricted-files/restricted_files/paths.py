"""Path safety: turn (folder name, relative path) from the model into a real path, or refuse.

Every check runs on every call. Two layers on purpose: the cheap text checks catch the obvious
attacks with a clear message, and the final resolve-and-contain check catches everything else
(symlinks, odd spellings), because it looks at where the path really points on disk.
"""

from __future__ import annotations

from pathlib import Path, PurePosixPath

from .policy import Folder, Policy


class Refused(Exception):
    """A request the policy does not allow. The message is shown to the model."""


def folder_for(policy: Policy, name: str, *, write: bool = False) -> Folder:
    folder = policy.folders.get(name)
    if folder is None:
        allowed = ", ".join(sorted(policy.folders)) or "none"
        raise Refused(f"unknown folder {name!r} (allowed: {allowed})")
    if write and not folder.writable:
        raise Refused(f"folder {name!r} is read-only")
    return folder


def safe_path(policy: Policy, folder_name: str, relative: str, *, write: bool = False) -> Path:
    folder = folder_for(policy, folder_name, write=write)
    if "\x00" in relative:
        raise Refused("path contains a NUL byte")
    text = relative.replace("\\", "/").strip() or "."
    rel = PurePosixPath(text)
    if rel.is_absolute() or (len(text) > 1 and text[1] == ":"):
        raise Refused("absolute paths are not allowed")
    for part in rel.parts:
        if part == "..":
            raise Refused("'..' is not allowed in paths")
        if policy.is_denied(part):
            raise Refused(f"{part!r} is a protected name")
    # The real check: follow symlinks, then make sure we are still inside the folder.
    target = (folder.path / rel).resolve()
    if not target.is_relative_to(folder.path):
        raise Refused("path points outside the allowed folder")
    for part in target.relative_to(folder.path).parts:
        if policy.is_denied(part):
            raise Refused(f"{part!r} is a protected name")
    return target


def shown(folder: Folder, target: Path) -> str:
    """The path as the model sees it: relative to the folder, never the absolute path."""
    rel = target.relative_to(folder.path).as_posix()
    return rel if rel != "." else ""
