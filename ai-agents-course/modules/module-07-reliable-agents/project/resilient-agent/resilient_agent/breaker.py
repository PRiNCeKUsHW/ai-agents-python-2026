"""A circuit breaker: after too many failures in a row, stop calling the provider for a while."""
from .clock import Clock
from .errors import CircuitOpen


class CircuitBreaker:
    def __init__(self, name: str, clock: Clock, failure_threshold: int = 3,
                 reset_after: float = 30.0) -> None:
        self.name, self.clock = name, clock
        self.failure_threshold, self.reset_after = failure_threshold, reset_after
        self.failures = 0
        self.opened_at: float | None = None

    @property
    def state(self) -> str:
        if self.opened_at is None:
            return "closed"
        if self.clock.now() - self.opened_at >= self.reset_after:
            return "half-open"  # allow one trial call
        return "open"

    def before_call(self) -> None:
        if self.state == "open":
            assert self.opened_at is not None
            left = self.reset_after - (self.clock.now() - self.opened_at)
            raise CircuitOpen(self.name, left)

    def record_success(self) -> None:
        self.failures, self.opened_at = 0, None

    def record_failure(self) -> None:
        self.failures += 1
        if self.state == "half-open" or self.failures >= self.failure_threshold:
            self.opened_at = self.clock.now()  # (re)open: the trial failed, or too many failures
