import asyncio
import io
import json

import pytest

from resilient_agent.agent import ResilientClient
from resilient_agent.clock import FakeClock
from resilient_agent.errors import AgentError, AllProvidersFailed, BudgetExceeded
from resilient_agent.models import Request
from resilient_agent.providers import FakeProvider
from resilient_agent.tracing import Tracer


def make(scripts=None, budget=1.0):
    scripts = scripts or {}
    clock = FakeClock()
    fake = lambda name, model: FakeProvider(name, model, scripts.get(name), clock)
    tiers = {"small": [fake("a", "small"), fake("b", "small")], "large": [fake("big", "large")]}
    log = io.StringIO()
    return ResilientClient(tiers, clock, Tracer(clock, log), budget_usd=budget, seed=1), log


def events(client):
    return [e["event"] for e in client.tracer.events]


def test_happy_path_and_cache():
    client, log = make()
    first = asyncio.run(client.ask(Request("hi")))
    second = asyncio.run(client.ask(Request("hi")))
    assert first.provider == "a" and second.cached and client.cache.hits == 1
    assert all(json.loads(line)["trace"].startswith("req-") for line in log.getvalue().splitlines())


def test_falls_back_when_the_first_provider_keeps_failing():
    client, _ = make({"a": ["503"] * 4})
    reply = asyncio.run(client.ask(Request("hi")))
    assert reply.provider == "b"
    assert events(client).count("retry") == 3 and "fallback" in events(client)


def test_bad_request_falls_back_without_retrying():
    client, _ = make({"a": ["400"]})
    reply = asyncio.run(client.ask(Request("hi")))
    assert reply.provider == "b" and "retry" not in events(client)


def test_breaker_skips_a_dead_provider():
    client, _ = make({"a": ["503"] * 50})
    for i in range(4):
        asyncio.run(client.ask(Request(f"q{i}")))
    assert client.breakers["a"].state == "open"
    assert "skip" in events(client)


def test_all_providers_failed():
    client, _ = make({"a": ["400"], "b": ["400"]})
    with pytest.raises(AllProvidersFailed) as info:
        asyncio.run(client.ask(Request("hi")))
    assert len(info.value.errors) == 2


def test_escalates_to_large_when_json_check_fails():
    client, _ = make({"a": ["bad-json"]})
    reply = asyncio.run(client.ask(Request("t", json_schema_keys=("summary",))))
    assert reply.model == "large" and "check_failed" in events(client)


def test_gives_up_when_even_the_large_model_fails_the_check():
    client, _ = make({"a": ["bad-json"], "big": ["bad-json"]})
    with pytest.raises(AgentError, match="no provider returned a valid answer"):
        asyncio.run(client.ask(Request("t", json_schema_keys=("summary",))))


def test_budget_stops_a_call_that_could_overspend():
    client, _ = make(budget=0.01)
    with pytest.raises(BudgetExceeded):
        asyncio.run(client.ask(Request("Plan it step by step", max_tokens=4000)))
    assert client.spent == 0.0


def test_spending_is_tracked():
    client, _ = make()
    asyncio.run(client.ask(Request("hi")))
    assert 0 < client.spent < 0.001
