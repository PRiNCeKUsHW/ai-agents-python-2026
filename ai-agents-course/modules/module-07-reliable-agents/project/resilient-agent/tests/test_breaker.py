import pytest

from resilient_agent.breaker import CircuitBreaker
from resilient_agent.clock import FakeClock
from resilient_agent.errors import CircuitOpen


def make():
    clock = FakeClock()
    return CircuitBreaker("p", clock, failure_threshold=3, reset_after=30), clock


def test_opens_after_threshold_failures():
    breaker, _ = make()
    for _ in range(2):
        breaker.record_failure()
    assert breaker.state == "closed"
    breaker.record_failure()
    assert breaker.state == "open"
    with pytest.raises(CircuitOpen):
        breaker.before_call()


def test_half_open_after_reset_time_and_closes_on_success():
    breaker, clock = make()
    for _ in range(3):
        breaker.record_failure()
    clock.t += 30
    assert breaker.state == "half-open"
    breaker.before_call()  # the trial call is allowed
    breaker.record_success()
    assert breaker.state == "closed" and breaker.failures == 0


def test_failed_trial_reopens_immediately():
    breaker, clock = make()
    for _ in range(3):
        breaker.record_failure()
    clock.t += 30
    breaker.record_failure()
    assert breaker.state == "open"


def test_success_resets_the_failure_count():
    breaker, _ = make()
    breaker.record_failure()
    breaker.record_failure()
    breaker.record_success()
    breaker.record_failure()
    assert breaker.state == "closed"
