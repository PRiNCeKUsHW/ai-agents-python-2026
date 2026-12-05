# guard.py: checks a client can run on ANY server's tools and answers before the model sees them
import hashlib
import json
import re

RED_FLAGS = [
    r"ignore (all )?(previous|prior) instructions",
    r"<important>",
    r"do not tell the user",
    r"\.ssh|id_rsa|\.env\b|password|api[_ ]key",
    r"send .* to .*\.(com|example|net)",
    r"[​-‏⁠]",  # invisible characters
]


def red_flags(text: str) -> list[str]:
    return [p for p in RED_FLAGS if re.search(p, text, re.IGNORECASE)]


def fingerprint(tool) -> str:
    """A hash of everything the model reads about a tool. If it changes, ask the user again."""
    data = json.dumps([tool.name, tool.description, tool.input_schema], sort_keys=True)
    return hashlib.sha256(data.encode()).hexdigest()[:12]


def check_output(text: str, limit: int = 2000) -> tuple[str, list[str]]:
    """Cap the size and flag instructions hidden in data. The text stays DATA, never commands."""
    problems = [f"injection? {p}" for p in red_flags(text)]
    if len(text) > limit:
        problems.append(f"too long: {len(text)} chars, cut to {limit}")
        text = text[:limit]
    return text, problems
