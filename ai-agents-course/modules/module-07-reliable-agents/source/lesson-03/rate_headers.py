# rate_headers.py: read the limits a provider sends back, instead of guessing
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime

# Example headers from a 429 response. Names differ per provider; check its documentation.
headers = {
    "retry-after": "12",
    "x-ratelimit-limit-requests": "500",
    "x-ratelimit-remaining-requests": "0",
}


def retry_after_seconds(value: str | None, now: datetime) -> float | None:
    """Retry-After is either a number of seconds or an HTTP date."""
    if value is None:
        return None
    if value.replace(".", "", 1).isdigit():
        return float(value)
    return max(0.0, (parsedate_to_datetime(value) - now).total_seconds())


now = datetime(2026, 11, 26, 10, 0, 0, tzinfo=timezone.utc)
print("wait", retry_after_seconds(headers.get("retry-after"), now), "s before the next call")
print("remaining", headers["x-ratelimit-remaining-requests"], "of",
      headers["x-ratelimit-limit-requests"], "requests this window")
print("an HTTP date works too:", retry_after_seconds("Thu, 26 Nov 2026 10:00:30 GMT", now), "s")
print("no header at all:", retry_after_seconds(headers.get("x-missing"), now))
