# 1. Foundations

An agentic system combines a goal, a reasoning model, memory, tools, and an action/observation loop.

![Four agent components](../diagrams/four-components.svg)

```mermaid
flowchart LR
    Goal --> Brain[Brain / LLM]
    Brain --> Plan
    Plan --> Action
    Action --> Observation
    Memory --> Brain
    Observation --> Brain
    Brain --> Result
```

| Component | Role |
|---|---|
| Brain | Plans and decides |
| Memory | Remembers context and prior results |
| Tools | Access APIs, search, code, and databases |
| Goal | Defines what success means |

Run `python examples/01_foundations.py`.
