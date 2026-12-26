"""A small framework for teaching agentic AI concepts."""

from .agent import Agent, AgentResult
from .tools import Tool, ToolRegistry
from .trace import Trace

__all__ = ["Agent", "AgentResult", "Tool", "ToolRegistry", "Trace"]
