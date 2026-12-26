# 13. End-to-End Workflow Design

Good agent workflows start with a measurable outcome, then decompose that outcome into components
that can be tested independently.

## Example: customer service agent

![Customer service planning](../diagrams/planning-agent.svg)

For a sunglasses inventory query, the workflow might be:

1. Parse the requested style and price limit.
2. Search item descriptions.
3. Filter inventory.
4. Check item prices and availability.
5. Return a concise answer.
6. Escalate or report uncertainty when inventory is insufficient.

The code should not assume an LLM wrote an exact answer. Tool outputs remain observations, and
the agent's final answer should be based on those observations.

## Recommended project checklist

- Define success and failure outcomes.
- Separate goal interpretation, planning, tool execution, and final response.
- Add input and output schemas.
- Keep memory bounded.
- Record traces and spans.
- Set cost, latency, and retry limits.
- Add objective tests for normal, empty, and adversarial cases.
- Sandbox any generated code.
- Require human approval for irreversible actions.

## Communication topologies

- Use a hierarchy when clear ownership matters.
- Use a pipeline for repeatable assembly-line work.
- Use all-to-all collaboration for brainstorming or conflict resolution.
- Avoid unnecessary communication; it adds latency and failure modes.
