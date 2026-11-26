import json

import pytest

from resilient_agent.cache import ResponseCache, cache_key
from resilient_agent.clock import FakeClock
from resilient_agent.context import build_prompt, trim_tool_result
from resilient_agent.errors import BadRequest, RateLimited, ServerError
from resilient_agent.models import Prices, Reply, Request
from resilient_agent.providers import count_tokens, error_from_status
from resilient_agent.router import complexity, passes_check


@pytest.mark.parametrize("status,kind", [(429, RateLimited), (500, ServerError), (503, ServerError),
                                         (400, BadRequest), (401, BadRequest), (404, BadRequest)])
def test_status_codes_map_to_our_errors(status, kind):
    assert isinstance(error_from_status("p", status), kind)


def test_only_temporary_errors_are_retryable():
    assert error_from_status("p", 429).retryable and error_from_status("p", 503).retryable
    assert not error_from_status("p", 400).retryable


def test_cache_key_changes_with_anything_that_changes_the_answer():
    a = Request("hi")
    assert cache_key(a, "small") == cache_key(Request("hi"), "small")
    assert cache_key(a, "small") != cache_key(a, "large")
    assert cache_key(a, "small") != cache_key(Request("hi", max_tokens=5), "small")


def test_cache_hit_then_expiry():
    clock = FakeClock()
    cache = ResponseCache(clock, ttl=60)
    cache.put("k", Reply("x", "p", "small", 1, 1))
    assert cache.get("k").cached is True
    clock.t += 61
    assert cache.get("k") is None and cache.hits == 1 and cache.misses == 1


def test_cache_drops_oldest_when_full():
    cache = ResponseCache(FakeClock(), max_items=2)
    for key in "abc":
        cache.put(key, Reply(key, "p", "small", 1, 1))
    assert cache.get("a") is None and cache.get("c") is not None


@pytest.mark.parametrize("prompt,tier", [("What is a retry?", "small"),
                                         ("Compare retries and breakers", "large"),
                                         ("x" * 700, "large")])
def test_routing(prompt, tier):
    assert complexity(Request(prompt)) == tier


def test_json_check():
    request = Request("t", json_schema_keys=("summary",))
    assert passes_check(Reply(json.dumps({"summary": "s"}), "p", "small", 1, 1), request)
    assert not passes_check(Reply("{oops", "p", "small", 1, 1), request)
    assert not passes_check(Reply(json.dumps({"other": 1}), "p", "small", 1, 1), request)


def test_prices():
    assert Prices().cost("large", 1_000_000, 0) == 3.0
    assert Prices().cost("local", 5000, 5000) == 0.0


def test_trim_keeps_start_and_end():
    text = "START " + "x" * 10_000 + " END"
    trimmed = trim_tool_result(text, max_tokens=100)
    assert trimmed.startswith("START") and trimmed.endswith("END")
    assert count_tokens(trimmed) < 120 and "characters trimmed" in trimmed
    assert trim_tool_result("short", 100) == "short"


def test_build_prompt_fits_the_budget_and_keeps_the_question_last():
    docs = ["relevant " * 30, "also useful " * 30, "barely related " * 200]
    prompt = build_prompt("What is X?", docs, max_tokens=250)
    assert count_tokens(prompt) <= 250
    assert prompt.endswith("Question: What is X?")
    assert "[doc 1]" in prompt and "less relevant documents left out" in prompt
