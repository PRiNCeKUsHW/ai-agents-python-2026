import asyncio
import random

import pytest

from resilient_agent.clock import FakeClock
from resilient_agent.errors import BadRequest, RateLimited, ServerError
from resilient_agent.retry import RetryPolicy, backoff, call_with_retry


def failing(errors, result="done"):
    calls = []

    async def call():
        calls.append(1)
        if errors:
            raise errors.pop(0)
        return result
    return call, calls


def run(call, policy=RetryPolicy(), clock=None):
    clock = clock or FakeClock()
    return asyncio.run(call_with_retry(call, policy, clock, random.Random(1))), clock


def test_retries_until_success():
    call, calls = failing([ServerError("p"), ServerError("p")])
    result, _ = run(call)
    assert result == "done" and len(calls) == 3


def test_never_retries_a_bad_request():
    call, calls = failing([BadRequest("p")])
    with pytest.raises(BadRequest):
        run(call)
    assert len(calls) == 1


def test_gives_up_after_the_attempt_limit():
    call, calls = failing([ServerError("p")] * 10)
    with pytest.raises(ServerError):
        run(call, RetryPolicy(attempts=3))
    assert len(calls) == 3


def test_waits_at_least_retry_after():
    call, _ = failing([RateLimited("p", retry_after=5)])
    _, clock = run(call)
    assert clock.now() >= 5


def test_too_long_retry_after_is_not_waited_for():
    call, calls = failing([RateLimited("p", retry_after=120)])
    with pytest.raises(RateLimited):
        run(call)
    assert len(calls) == 1


@pytest.mark.parametrize("attempt", range(8))
def test_backoff_is_within_the_capped_window(attempt):
    policy = RetryPolicy(base=0.5, cap=8.0)
    rng = random.Random(attempt)
    for _ in range(50):
        assert 0 <= backoff(attempt, policy, rng) <= min(8.0, 0.5 * 2 ** attempt)
