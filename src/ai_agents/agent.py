from dataclasses import dataclass, field
from typing import Callable

from .tools import ToolRegistry
from .trace import Trace


@dataclass
class AgentResult:
    answer: str
    steps: list[str] = field(default_factory=list)
    trace: Trace = field(default_factory=Trace)


class Agent:
    """Minimal agent for deterministic, API-free demonstrations."""

    def __init__(self, name: str, tools: ToolRegistry | None = None) -> None:
        self.name = name
        self.tools = tools or ToolRegistry()
        self.memory: list[str] = []
        self.trace = Trace()

    def observe_reason_act(
        self,
        goal: str,
        handler: Callable[[str, ToolRegistry, list[str]], AgentResult],
    ) -> AgentResult:
        span = self.trace.start_span("observe_reason_act", {"goal": goal})
        self.memory.append(f"goal:{goal}")
        try:
            result = handler(goal, self.tools, self.memory)
            span.finish(result.answer)
            result.trace = self.trace
            return result
        except Exception as exc:
            span.finish(error=str(exc))
            raise
