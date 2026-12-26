# 5. Reflection

Reflection means checking a draft with internal criteria or external feedback, then improving it.
External feedback is strongest because code execution, tests, databases, and validators provide
facts the model cannot infer reliably.

![Reflection loop](../diagrams/reflection-loop.svg)

```mermaid
sequenceDiagram
    participant Agent
    participant Check
    Agent->>Agent: Generate draft
    Agent->>Check: Execute or validate
    Check-->>Agent: Output or error
    Agent->>Agent: Reflect and revise
```

Run `python examples/05_reflection.py`.
