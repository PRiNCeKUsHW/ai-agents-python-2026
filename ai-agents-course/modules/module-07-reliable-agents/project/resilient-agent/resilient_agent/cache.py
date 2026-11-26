"""A response cache: the same request within `ttl` seconds gets the stored reply, at zero cost."""
import hashlib
import json
from dataclasses import asdict, replace

from .clock import Clock
from .models import Reply, Request


def cache_key(request: Request, model: str) -> str:
    """Stable key: the model plus every field that changes the answer, serialised with sorted keys."""
    payload = json.dumps({"model": model, **asdict(request)}, sort_keys=True)
    return hashlib.sha256(payload.encode()).hexdigest()[:16]


class ResponseCache:
    def __init__(self, clock: Clock, ttl: float = 600.0, max_items: int = 1000) -> None:
        self.clock, self.ttl, self.max_items = clock, ttl, max_items
        self.items: dict[str, tuple[float, Reply]] = {}
        self.hits = self.misses = 0

    def get(self, key: str) -> Reply | None:
        found = self.items.get(key)
        if found is None or self.clock.now() - found[0] > self.ttl:
            self.items.pop(key, None)  # expired entries are removed
            self.misses += 1
            return None
        self.hits += 1
        return replace(found[1], cached=True)

    def put(self, key: str, reply: Reply) -> None:
        if len(self.items) >= self.max_items:
            self.items.pop(next(iter(self.items)))  # drop the oldest entry
        self.items[key] = (self.clock.now(), reply)
