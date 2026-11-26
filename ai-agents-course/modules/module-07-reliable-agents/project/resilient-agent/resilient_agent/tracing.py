"""Structured logs and a trace: one JSON line per event, all sharing the request's trace id."""
import json
import sys
from typing import Any, TextIO

from .clock import Clock


class Tracer:
    def __init__(self, clock: Clock, out: TextIO | None = None) -> None:
        self.clock, self.out = clock, out or sys.stderr
        self.events: list[dict[str, Any]] = []
        self.trace_id = ""
        self.start = 0.0

    def begin(self, trace_id: str) -> None:
        self.trace_id, self.start = trace_id, self.clock.now()

    def event(self, name: str, **fields: Any) -> None:
        record = {"trace": self.trace_id, "t": round(self.clock.now() - self.start, 2),
                  "event": name, **fields}
        self.events.append(record)
        print(json.dumps(record), file=self.out)
