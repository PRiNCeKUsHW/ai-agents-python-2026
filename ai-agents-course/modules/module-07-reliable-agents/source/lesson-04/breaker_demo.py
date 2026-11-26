# breaker_demo.py: a circuit breaker in 30 lines, driven by a fake clock
class CircuitBreaker:
    def __init__(self, threshold: int = 3, reset_after: float = 30.0) -> None:
        self.threshold, self.reset_after = threshold, reset_after
        self.failures = 0
        self.opened_at: float | None = None

    def state(self, now: float) -> str:
        if self.opened_at is None:
            return "closed"
        return "half-open" if now - self.opened_at >= self.reset_after else "open"

    def allow(self, now: float) -> bool:
        return self.state(now) != "open"

    def record(self, ok: bool, now: float) -> None:
        if ok:
            self.failures, self.opened_at = 0, None
            return
        self.failures += 1
        if self.state(now) == "half-open" or self.failures >= self.threshold:
            self.opened_at = now


breaker = CircuitBreaker()
service_up_at = 60  # the fake service is down until t=60 s
for now in [0, 5, 10, 15, 25, 40, 45, 75, 80]:
    if not breaker.allow(now):
        print(f"t={now:>2}s  {breaker.state(now):<9}  skipped: no call made")
        continue
    ok = now >= service_up_at
    before = breaker.state(now)
    breaker.record(ok, now)
    print(f"t={now:>2}s  {before:<9}  call {'ok    ' if ok else 'FAILED'} -> {breaker.state(now)}")
