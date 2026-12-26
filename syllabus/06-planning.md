# 6. Planning

A planning agent receives a goal, decomposes it, chooses tools, executes steps, observes results,
and replans after failures.

![Planning agent](../diagrams/planning-agent.svg)

```mermaid
flowchart LR
    Goal --> Decompose
    Decompose --> Select[Select tools]
    Select --> Execute
    Execute --> Observe
    Observe -->|needed| Decompose
    Observe -->|done| Result
```

Run `python examples/06_planning.py`. JSON is easier to validate; code can express loops and
conditions; text is natural but often ambiguous.
