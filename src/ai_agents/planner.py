from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class PlanStep:
    action: str
    inputs: dict
    reason: str = ""


def create_plan(goal: str, available_tools: Iterable[str]) -> list[PlanStep]:
    tools = set(available_tools)
    plan: list[PlanStep] = []

    if "get_item_descriptions" in tools and "check_inventory" in tools:
        plan.extend([
            PlanStep("get_item_descriptions", {"goal": goal}),
            PlanStep("check_inventory", {"category": "matching_items"}),
            PlanStep("summarize_answer", {"goal": goal}),
        ])
    elif "web_search" in tools:
        plan.extend([
            PlanStep("web_search", {"query": goal}),
            PlanStep("summarize_answer", {"goal": goal}),
        ])
    else:
        plan.append(PlanStep("summarize_answer", {"goal": goal}))
    return plan
