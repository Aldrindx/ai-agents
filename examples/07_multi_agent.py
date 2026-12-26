from ai_agents import Agent, AgentResult


def researcher(goal, tools, memory):
    return AgentResult("Facts: launch in 2026; audience: developers", ["collect facts"])


def writer(goal, tools, memory):
    facts = memory[-1] if memory else ""
    return AgentResult(f"Campaign brief based on: {facts}", ["draft content"])


research_agent = Agent("researcher")
writing_agent = Agent("writer")
research = research_agent.observe_reason_act("collect product facts", researcher)
writing_agent.memory.extend(research.steps)
writing_agent.memory.append(research.answer)
campaign = writing_agent.observe_reason_act("write campaign brief", writer)

print(campaign.answer)
