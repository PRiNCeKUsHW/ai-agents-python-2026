"""Retries done right: only retryable errors, exponential backoff with full jitter, a cap, a limit."""
import random
from collections.abc import Awaitable, Callable
from dataclasses import dataclass
from typing import TypeVar

from .clock import Clock
from .errors import ProviderError, RateLimited

T = TypeVar("T")


@dataclass(frozen=True)
class RetryPolicy:
    attempts: int = 4  # 1 call + 3 retries
    base: float = 0.5  # first backoff ceiling, seconds
    cap: float = 8.0  # never wait longer than this
    max_retry_after: float = 30.0  # longer Retry-After than this: give up and fall back


def backoff(attempt: int, policy: RetryPolicy, rng: random.Random) -> float:
    """Full jitter: a random wait between 0 and min(cap, base * 2**attempt)."""
    return rng.uniform(0, min(policy.cap, policy.base * 2 ** attempt))


async def call_with_retry(call: Callable[[], Awaitable[T]], policy: RetryPolicy, clock: Clock,
                          rng: random.Random,
                          on_retry: Callable[[int, ProviderError, float], None] | None = None) -> T:
    for attempt in range(policy.attempts):
        try:
            return await call()
        except ProviderError as err:
            last_try = attempt == policy.attempts - 1
            if not err.retryable or last_try:
                raise
            wait = backoff(attempt, policy, rng)
            if isinstance(err, RateLimited) and err.retry_after is not None:
                if err.retry_after > policy.max_retry_after:
                    raise
                wait = max(wait, err.retry_after)  # the provider knows best
            if on_retry:
                on_retry(attempt + 1, err, wait)
            await clock.sleep(wait)
    raise AssertionError("unreachable")
