"""Structured logs and a trace: one JSON line per event, all sharing the request's trace id."""
import json
import sys
from typing import Any, TextIO

from .clock import Clock


class Tracer:
    def __init__(self, clock: Clock, out: TextIO | None = None, fmt: str = "json") -> None:
        self.clock, self.out, self.fmt = clock, out or sys.stderr, fmt
        self.events: list[dict[str, Any]] = []
        self.trace_id = ""
        self.start = 0.0

    def begin(self, trace_id: str) -> None:
        self.trace_id, self.start = trace_id, self.clock.now()

    def event(self, name: str, **fields: Any) -> None:
        record = {"trace": self.trace_id, "t": round(self.clock.now() - self.start, 2),
                  "event": name, **fields}
        self.events.append(record)
        if self.fmt == "json":  # one JSON object per line: easy to search and to ship to a log store
            print(json.dumps(record), file=self.out)
        else:  # compact text, for people reading a terminal
            details = " ".join(f"{k}={_short(v)}" for k, v in fields.items())
            print(f"{self.trace_id} {record['t']:5.2f}s {name:<12} {details}", file=self.out)


def _short(value: Any) -> str:
    """0.000021 instead of 2.1e-05, and 2 instead of 2.0."""
    if isinstance(value, float):
        return f"{value:.6f}".rstrip("0").rstrip(".") or "0"
    return str(value)
