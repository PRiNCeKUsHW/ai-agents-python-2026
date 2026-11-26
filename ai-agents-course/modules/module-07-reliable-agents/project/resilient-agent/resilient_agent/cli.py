"""Command line: replay a failure scenario against offline fake providers and print the trace.

    python -m resilient_agent demo outage
    python -m resilient_agent demo --list
"""
import argparse
import asyncio
import sys

from .agent import ResilientClient
from .clock import FakeClock
from .errors import AgentError
from .models import Request
from .providers import FakeProvider, ModelClient
from .tracing import Tracer

QUESTION = Request("What is a circuit breaker?", max_tokens=200)
JSON_TASK = Request("Summarize this ticket as JSON", json_schema_keys=("summary", "priority"))

# provider scripts per scenario (see FakeProvider for the codes), and the requests to send
SCENARIOS: dict[str, tuple[dict[str, list[str]], list[Request], float]] = {
    "normal": ({}, [QUESTION, QUESTION], 1.0),
    "rate-limit": ({"primary": ["429", "429:2"]}, [QUESTION], 1.0),
    "outage": ({"primary": ["503"] * 12}, [QUESTION, Request("And a retry?"),
                                           Request("And a fallback?"), Request("One more?")], 1.0),
    "escalate": ({"primary": ["bad-json"]}, [JSON_TASK], 1.0),
    "budget": ({}, [QUESTION, Request("Plan a 3-day trip step by step", max_tokens=4000)], 0.05),
}


def build_client(scripts: dict[str, list[str]], budget: float, seed: int,
                 fmt: str = "text") -> ResilientClient:
    clock = FakeClock()

    def fake(name: str, model: str) -> FakeProvider:
        return FakeProvider(name, model, scripts.get(name), clock)

    tiers: dict[str, list[ModelClient]] = {
        "small": [fake("primary", "small"), fake("backup", "small"), fake("local", "local")],
        "large": [fake("primary-large", "large"), fake("backup-large", "large")],
    }
    tracer = Tracer(clock, sys.stdout, fmt)
    return ResilientClient(tiers, clock, tracer, budget_usd=budget, seed=seed)


async def run(name: str, seed: int, fmt: str = "text") -> int:
    scripts, requests, budget = SCENARIOS[name]
    client = build_client(scripts, budget, seed, fmt)
    status = 0
    for request in requests:
        try:
            reply = await client.ask(request)
            print(f"-> {reply.text}{'  (cached)' if reply.cached else ''}")
        except AgentError as err:
            print(f"-> error: {err}")
            status = 1
    print(f"spent {client.spent:.6f} USD of {client.budget_usd} | cache hits {client.cache.hits}")
    return status


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="resilient_agent", description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)
    demo = sub.add_parser("demo", help="replay a failure scenario (offline fakes)")
    demo.add_argument("scenario", nargs="?", choices=sorted(SCENARIOS))
    demo.add_argument("--list", action="store_true", help="list the scenarios")
    demo.add_argument("--seed", type=int, default=7, help="jitter seed, for repeatable output")
    demo.add_argument("--json", action="store_true", help="print the trace as JSON lines")
    args = parser.parse_args(argv)
    if args.list or not args.scenario:
        print("\n".join(sorted(SCENARIOS)))
        return 0
    return asyncio.run(run(args.scenario, args.seed, "json" if args.json else "text"))
