"""One small interface for every model provider, and an offline fake that behaves like one.

The fake is NOT a language model: it answers with fixed text and fails exactly when its script
says so. That makes every outage, 429 and timeout in the demos repeatable, with no API key."""
import json
from collections import deque
from typing import Protocol

from .clock import Clock
from .errors import BadRequest, ProviderError, RateLimited, ServerError, Timeout
from .models import Reply, Request


class ModelClient(Protocol):
    name: str
    model: str

    async def complete(self, request: Request) -> Reply: ...


def error_from_status(provider: str, status: int, retry_after: float | None = None) -> ProviderError:
    """Turn any provider's HTTP status into one of OUR errors (provider-independent handling)."""
    if status == 429:
        return RateLimited(provider, retry_after)
    if status >= 500:
        return ServerError(provider, status)
    return BadRequest(provider, f"bad request ({status})")


def count_tokens(text: str) -> int:
    """A rough estimate (about 4 characters per token for English). Providers count exactly."""
    return max(1, (len(text) + 3) // 4)


class FakeProvider:
    """Scripted outcomes, one per call: "ok", "429", "429:2" (retry-after 2 s), "500", "503",
    "400", "timeout", "slow:1.5" (answers after 1.5 s), "bad-json". After the script: "ok"."""

    def __init__(self, name: str, model: str = "small", script: list[str] | None = None,
                 clock: Clock | None = None, latency: float = 0.2, timeout: float = 10.0) -> None:
        self.name, self.model = name, model
        self.script = deque(script or [])
        self.clock = clock or Clock()
        self.latency, self.timeout = latency, timeout
        self.calls = 0

    async def complete(self, request: Request) -> Reply:
        self.calls += 1
        step = self.script.popleft() if self.script else "ok"
        kind, _, arg = step.partition(":")
        if kind == "timeout":
            await self.clock.sleep(self.timeout)
            raise Timeout(self.name, self.timeout)
        await self.clock.sleep(float(arg) if kind == "slow" else self.latency)
        if kind.isdigit():
            raise error_from_status(self.name, int(kind), float(arg) if arg else None)
        if request.json_schema_keys:
            text = "{not json" if kind == "bad-json" else json.dumps(
                {key: f"{key} from {self.name}" for key in request.json_schema_keys})
        else:
            text = f"[{self.name}/{self.model}] answer to: {request.prompt[:40]}"
        return Reply(text, self.name, self.model, count_tokens(request.system + request.prompt),
                     count_tokens(text))
