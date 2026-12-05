"""Restricted File Assistant: an MCP server that lets an AI read a few allowed folders, safely."""

from .paths import Refused, safe_path
from .policy import Folder, Policy, make_policy
from .server import build_server

__all__ = ["Folder", "Policy", "Refused", "build_server", "make_policy", "safe_path"]
