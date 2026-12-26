from ai_agents import Agent, AgentResult


def workflow(goal: str, tools, memory):
    trace = None
    return AgentResult(
        answer=f"Completed: {goal}",
        steps=["search web", "fetch sources", "select sources", "write answer"],
    )


agent = Agent("trace-demo")
result = agent.observe_reason_act("Write an essay on recent discoveries", workflow)

print("Trace:")
for span in result.trace.spans:
    print(
        f"- {span.name}: {span.duration_ms:.3f} ms "
        f"input={span.inputs} output={span.outputs}"
    )
