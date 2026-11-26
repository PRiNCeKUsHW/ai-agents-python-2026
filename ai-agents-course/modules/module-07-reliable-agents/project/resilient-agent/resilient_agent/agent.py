"""The resilient client: cache -> route -> fallback chain (breaker + retry per provider) ->
check (escalate if it fails) -> budget -> trace. Every step is one small, tested piece."""
import asyncio
import itertools
import random

from .breaker import CircuitBreaker
from .cache import ResponseCache, cache_key
from .clock import Clock
from .errors import (AgentError, AllProvidersFailed, BudgetExceeded, CircuitOpen, ProviderError,
                     Timeout)
from .models import Prices, Reply, Request
from .providers import ModelClient, count_tokens
from .retry import RetryPolicy, call_with_retry
from .router import complexity, passes_check
from .tracing import Tracer


class ResilientClient:
    def __init__(self, tiers: dict[str, list[ModelClient]], clock: Clock, tracer: Tracer,
                 budget_usd: float = 1.0, prices: Prices | None = None,
                 policy: RetryPolicy | None = None, call_timeout: float = 30.0,
                 seed: int | None = None) -> None:
        self.tiers, self.clock, self.tracer = tiers, clock, tracer
        self.budget_usd, self.spent = budget_usd, 0.0
        self.prices = prices or Prices()
        self.policy = policy or RetryPolicy()
        self.call_timeout = call_timeout
        self.rng = random.Random(seed)
        self.cache = ResponseCache(clock)
        self.breakers = {p.name: CircuitBreaker(p.name, clock)
                         for chain in tiers.values() for p in chain}
        self.ids = itertools.count(1)

    async def ask(self, request: Request) -> Reply:
        self.tracer.begin(f"req-{next(self.ids):03d}")
        tier = complexity(request)
        self.tracer.event("route", tier=tier)
        key = cache_key(request, tier)
        cached = self.cache.get(key)
        if cached:
            self.tracer.event("cache_hit", cost=0.0)
            return cached
        reply = await self._call_tier(tier, request)
        if not passes_check(reply, request) and tier == "small":
            self.tracer.event("check_failed", provider=reply.provider, action="escalate")
            reply = await self._call_tier("large", request)
        if not passes_check(reply, request):
            self.tracer.event("check_failed", provider=reply.provider, action="give up")
            raise AgentError("no provider returned a valid answer")
        self.cache.put(key, reply)
        return reply

    def _reserve(self, model: str, request: Request) -> None:
        """Refuse a call that COULD push spending over the budget (worst case: max_tokens out)."""
        worst = self.prices.cost(model, count_tokens(request.system + request.prompt),
                                 request.max_tokens)
        if self.spent + worst > self.budget_usd:
            self.tracer.event("budget_stop", spent=round(self.spent, 6), next_call_max=round(worst, 6))
            raise BudgetExceeded(f"budget {self.budget_usd:.4f} USD would be exceeded "
                                 f"(spent {self.spent:.4f}, next call up to {worst:.4f})")

    async def _call_tier(self, tier: str, request: Request) -> Reply:
        errors: list[ProviderError] = []
        for provider in self.tiers[tier]:
            breaker = self.breakers[provider.name]
            try:
                breaker.before_call()
            except CircuitOpen as err:
                self.tracer.event("skip", provider=provider.name, reason="circuit open")
                errors.append(err)
                continue
            self._reserve(provider.model, request)
            try:
                reply = await call_with_retry(
                    lambda: self._one_call(provider, request), self.policy, self.clock, self.rng,
                    on_retry=lambda n, e, wait: self.tracer.event(
                        "retry", provider=e.provider, attempt=n, error=type(e).__name__,
                        wait=round(wait, 2)))
            except ProviderError as err:
                breaker.record_failure()
                self.tracer.event("fallback", provider=provider.name, error=type(err).__name__,
                                  breaker=breaker.state)
                errors.append(err)
                continue
            breaker.record_success()
            cost = self.prices.cost(reply.model, reply.input_tokens, reply.output_tokens)
            self.spent += cost
            self.tracer.event("ok", provider=reply.provider, model=reply.model,
                              tokens=reply.input_tokens + reply.output_tokens, cost=round(cost, 6))
            return reply
        raise AllProvidersFailed(errors)

    async def _one_call(self, provider: ModelClient, request: Request) -> Reply:
        try:
            return await asyncio.wait_for(provider.complete(request), self.call_timeout)
        except asyncio.TimeoutError:
            raise Timeout(provider.name, self.call_timeout) from None
