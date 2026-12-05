"""The rules: which folders the assistant may use, which names are off limits, and size limits.

Nothing outside a folder named here can ever be read or written. Folders are read-only unless
they are added as writable.
"""

from __future__ import annotations

from dataclasses import dataclass
from fnmatch import fnmatch
from pathlib import Path

# Names that are refused anywhere inside an allowed folder: secrets and tool internals.
DENIED_NAMES: tuple[str, ...] = (
    ".env",
    ".env.*",
    "*.pem",
    "*.key",
    "id_rsa*",
    ".git",
    ".ssh",
    "*secret*",
)


@dataclass(frozen=True)
class Folder:
    """One allowed folder. `path` is absolute and already resolved (no symlinks, no '..')."""

    name: str
    path: Path
    writable: bool = False


@dataclass(frozen=True)
class Policy:
    folders: dict[str, Folder]
    max_read_bytes: int = 20_000
    max_write_bytes: int = 10_000
    max_results: int = 50
    denied: tuple[str, ...] = DENIED_NAMES
    note_suffixes: tuple[str, ...] = (".md", ".txt")

    def is_denied(self, name: str) -> bool:
        lowered = name.lower()
        return any(fnmatch(lowered, pattern) for pattern in self.denied)


def parse_folder(spec: str, *, writable: bool = False) -> Folder:
    """Turn 'docs=./sample/docs' into a Folder. The folder must already exist."""
    name, sep, raw = spec.partition("=")
    if not sep or not name.isidentifier():
        raise ValueError(f"expected NAME=PATH (NAME like docs or notes), got {spec!r}")
    path = Path(raw).expanduser().resolve()
    if not path.exists():
        raise FileNotFoundError(f"folder {raw!r} does not exist")
    if not path.is_dir():
        raise ValueError(f"{raw!r} is not a folder")
    return Folder(name=name, path=path, writable=writable)


def make_policy(read: list[str], write: list[str] | None = None) -> Policy:
    folders: dict[str, Folder] = {}
    for spec, writable in [(s, False) for s in read] + [(s, True) for s in write or []]:
        folder = parse_folder(spec, writable=writable)
        if folder.name in folders:
            raise ValueError(f"folder name {folder.name!r} is used twice")
        folders[folder.name] = folder
    if not folders:
        raise ValueError("allow at least one folder, e.g. --read docs=./docs")
    return Policy(folders=folders)
