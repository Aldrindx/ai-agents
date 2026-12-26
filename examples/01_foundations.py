from ai_agents import Agent, AgentResult


def run(goal: str, tools, memory):
    return AgentResult(
        answer=f"Goal received: {goal}",
        steps=["observe goal", "use memory", "reason", "return answer"],
    )


agent = Agent("foundations")
result = agent.observe_reason_act("Book the cheapest flight to Tokyo", run)
print(result.answer)
print("Steps:", " -> ".join(result.steps))
