from dataclasses import dataclass, field
from time import perf_counter
from typing import Any


@dataclass
class Span:
    name: str
    inputs: dict[str, Any]
    started: float
    outputs: Any = None
    error: str | None = None
    duration_ms: float = 0.0

    def finish(self, outputs: Any = None, error: str | None = None) -> None:
        self.outputs = outputs
        self.error = error
        self.duration_ms = (perf_counter() - self.started) * 1000


class Trace:
    def __init__(self) -> None:
        self.spans: list[Span] = []

    def start_span(self, name: str, inputs: dict[str, Any]) -> Span:
        span = Span(name=name, inputs=inputs, started=perf_counter())
        self.spans.append(span)
        return span
