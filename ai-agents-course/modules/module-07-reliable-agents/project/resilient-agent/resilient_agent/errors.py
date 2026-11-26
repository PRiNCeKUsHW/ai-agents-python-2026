"""One set of errors for every provider, so the rest of the code never sees provider-specific ones."""


class AgentError(Exception):
    """Base class for every error this package raises on purpose."""


class ProviderError(AgentError):
    """A model call failed. `retryable` says whether trying again can help."""

    retryable = False

    def __init__(self, provider: str, message: str) -> None:
        super().__init__(f"{provider}: {message}")
        self.provider = provider


class RateLimited(ProviderError):
    """HTTP 429: too many requests. `retry_after` is the wait the provider asked for, if any."""

    retryable = True

    def __init__(self, provider: str, retry_after: float | None = None) -> None:
        super().__init__(provider, "rate limited (429)")
        self.retry_after = retry_after


class Timeout(ProviderError):
    retryable = True

    def __init__(self, provider: str, seconds: float) -> None:
        super().__init__(provider, f"no answer within {seconds:g} s")


class ServerError(ProviderError):
    """HTTP 5xx: the provider failed. Often temporary."""

    retryable = True

    def __init__(self, provider: str, status: int = 503) -> None:
        super().__init__(provider, f"server error ({status})")
        self.status = status


class BadRequest(ProviderError):
    """HTTP 4xx (not 429): our request is wrong. Retrying sends the same wrong request again."""

    def __init__(self, provider: str, message: str = "bad request (400)") -> None:
        super().__init__(provider, message)


class CircuitOpen(ProviderError):
    """The breaker for this provider is open: we skip it without calling it."""

    def __init__(self, provider: str, seconds_left: float) -> None:
        super().__init__(provider, f"circuit open, next try in {seconds_left:.0f} s")


class AllProvidersFailed(AgentError):
    def __init__(self, errors: list[ProviderError]) -> None:
        super().__init__("all providers failed: " + "; ".join(str(e) for e in errors))
        self.errors = errors


class BudgetExceeded(AgentError):
    pass
